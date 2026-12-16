/*
 * 节奏分析 + 关卡生成
 * 浏览器里是全局 RhythmAnalysis，Node 里 require('./analysis.js')。
 *
 *   analyze(monoSamples @ 22050Hz) -> { bpm, beats, downbeats, bars, env... }
 *   generateChart(analysis, 'easy' | 'normal' | 'hard') -> { notes, coins, ... }
 */
(function (root, factory) {
  var api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  else root.RhythmAnalysis = api;
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  var SR = 22050, N = 1024, HOP = 256, FPS = SR / HOP;

  // ---------- FFT ----------
  var twRe, twIm;
  function initTwiddles() {
    twRe = new Float64Array(N / 2); twIm = new Float64Array(N / 2);
    for (var k = 0; k < N / 2; k++) { twRe[k] = Math.cos(-2 * Math.PI * k / N); twIm[k] = Math.sin(-2 * Math.PI * k / N); }
  }
  function fft(re, im) {
    var n = re.length, i, j = 0, t;
    for (i = 1; i < n; i++) {
      var bit = n >> 1;
      for (; j & bit; bit >>= 1) j ^= bit;
      j ^= bit;
      if (i < j) { t = re[i]; re[i] = re[j]; re[j] = t; t = im[i]; im[i] = im[j]; im[j] = t; }
    }
    for (var len = 2; len <= n; len <<= 1) {
      var half = len >> 1, step = n / len;
      for (var s = 0; s < n; s += len) {
        for (var k = 0; k < half; k++) {
          var a = s + k, b = a + half, wr = twRe[k * step], wi = twIm[k * step];
          var xr = re[b] * wr - im[b] * wi, xi = re[b] * wi + im[b] * wr;
          re[b] = re[a] - xr; im[b] = im[a] - xi;
          re[a] += xr; im[a] += xi;
        }
      }
    }
  }

  // ---------- 帧特征：分频段的频谱通量（起音强度）+ 音量 ----------
  function features(x) {
    if (!twRe) initTwiddles();
    var len = x.length, peak = 1e-9, i;
    for (i = 0; i < len; i++) { var a = Math.abs(x[i]); if (a > peak) peak = a; }
    var gain = 1 / peak;
    var nF = Math.floor(len / HOP) + 1;
    var win = new Float64Array(N);
    for (i = 0; i < N; i++) win[i] = 0.5 - 0.5 * Math.cos(2 * Math.PI * i / N);
    var re = new Float64Array(N), im = new Float64Array(N), prev = new Float64Array(N / 2 + 1);
    var low = new Float32Array(nF), mid = new Float32Array(nF), high = new Float32Array(nF),
        all = new Float32Array(nF), rms = new Float32Array(nF);
    var hz = function (f) { return Math.round(f * N / SR); };
    var bLow0 = Math.max(1, hz(30)), bLow1 = hz(150), bMid1 = hz(2500), bHigh0 = hz(5000), bTop = N / 2;

    for (var t = 0; t < nF; t++) {
      var start = t * HOP - N / 2, e = 0;
      for (i = 0; i < N; i++) {
        var s = start + i, v = (s >= 0 && s < len) ? x[s] * gain : 0;
        e += v * v; re[i] = v * win[i]; im[i] = 0;
      }
      rms[t] = Math.sqrt(e / N);
      fft(re, im);
      var sl = 0, sm = 0, sh = 0, sa = 0;
      for (var k = bLow0; k <= bTop; k++) {
        var c = Math.log(1 + Math.sqrt(re[k] * re[k] + im[k] * im[k]));
        var d = c - prev[k]; prev[k] = c;
        if (t === 0 || d <= 0) continue;
        sa += d;
        if (k < bLow1) sl += d; else if (k < bMid1) sm += d; else if (k >= bHigh0) sh += d;
      }
      low[t] = sl; mid[t] = sm; high[t] = sh; all[t] = sa;
    }
    return { nF: nF, low: low, mid: mid, high: high, all: all, rms: rms };
  }

  // ---------- 小工具 ----------
  function movingMean(a, w) {
    var n = a.length, out = new Float32Array(n), acc = 0, h = Math.floor(w / 2), lo = 0, hi = -1;
    for (var i = 0; i < n; i++) {
      var L = Math.max(0, i - h), R = Math.min(n - 1, i + h);
      while (hi < R) acc += a[++hi];
      while (lo < L) acc -= a[lo++];
      out[i] = acc / (R - L + 1);
    }
    return out;
  }
  function percentile(a, p) {
    var b = Array.prototype.slice.call(a).sort(function (x, y) { return x - y; });
    if (!b.length) return 0;
    return b[Math.min(b.length - 1, Math.max(0, Math.floor(p * (b.length - 1))))];
  }
  // 去掉局部均值、半波整流，再按"强起音"的典型高度归一化，1.0 ≈ 一个明显的鼓点
  function normalizeEnv(e) {
    var m = movingMean(e, Math.round(FPS * 1.0)), out = new Float32Array(e.length), pos = [];
    for (var i = 0; i < e.length; i++) { var v = e[i] - m[i]; out[i] = v > 0 ? v : 0; if (v > 0) pos.push(v); }
    var ref = percentile(pos, 0.95) || 1;
    for (i = 0; i < out.length; i++) out[i] /= ref;
    return out;
  }
  function frameMax(env, time, rad) {
    var f = Math.round(time * FPS), m = 0;
    for (var i = f - rad; i <= f + rad; i++) if (i >= 0 && i < env.length && env[i] > m) m = env[i];
    return m;
  }

  // ---------- 速度估计：起音包络自相关 + 以 120 BPM 为中心的先验 ----------
  function estimateTempo(env) {
    var n = env.length, minL = Math.floor(FPS * 60 / 220), maxL = Math.ceil(FPS * 60 / 55);
    var ac = new Float64Array(maxL + 2), best = -1, bestL = minL;
    for (var L = minL - 1; L <= maxL + 1; L++) {
      var s = 0;
      for (var t = L; t < n; t++) s += env[t] * env[t - L];
      ac[L] = s / (n - L);
    }
    for (L = minL; L <= maxL; L++) {
      var bpm = 60 * FPS / L, oct = Math.log2(bpm / 120);
      var w = Math.exp(-0.5 * (oct / 0.9) * (oct / 0.9));
      // 同时参考两倍周期，减少"半速/倍速"误判
      var s2 = (2 * L <= maxL + 1) ? ac[2 * L] : ac[L];
      var sc = w * (ac[L] + 0.5 * s2);
      if (sc > best) { best = sc; bestL = L; }
    }
    var y0 = ac[bestL - 1], y1 = ac[bestL], y2 = ac[bestL + 1], den = y0 - 2 * y1 + y2;
    var shift = den !== 0 ? 0.5 * (y0 - y2) / den : 0;
    if (Math.abs(shift) > 1) shift = 0;
    var period = bestL + shift, outBpm = 60 * FPS / period;
    while (outBpm < 70) { outBpm *= 2; period /= 2; }
    while (outBpm > 190) { outBpm /= 2; period *= 2; }
    return { bpm: outBpm, period: period };
  }

  // ---------- 拍点追踪：动态规划（Ellis 2007） ----------
  function trackBeats(env, P, activeStart, activeEnd) {
    var n = env.length, tight = 100;
    var ls = new Float64Array(n);
    for (var t = 0; t < n; t++) ls[t] = 0.25 * (env[t - 1] || 0) + 0.5 * env[t] + 0.25 * (env[t + 1] || 0);
    var score = new Float64Array(n), back = new Int32Array(n).fill(-1);
    var lo = Math.max(1, Math.round(P / 2)), hi = Math.round(2 * P);
    for (t = 0; t < n; t++) {
      var best = -Infinity, arg = -1;
      for (var tau = t - hi; tau <= t - lo; tau++) {
        if (tau < 0) continue;
        var r = Math.log((t - tau) / P), v = score[tau] - tight * r * r;
        if (v > best) { best = v; arg = tau; }
      }
      if (arg >= 0 && best > 0) { score[t] = ls[t] + best; back[t] = arg; } else score[t] = ls[t];
    }
    var end = Math.min(n - 1, activeEnd), endBest = -Infinity, cur = end;
    for (t = Math.max(0, end - Math.round(P)); t <= end; t++) if (score[t] > endBest) { endBest = score[t]; cur = t; }
    var frames = [];
    while (cur >= 0) { frames.push(cur); cur = back[cur]; }
    frames.reverse();
    // 前后静音段里的拍点不要
    return frames.filter(function (f) { return f >= activeStart - P * 0.5 && f <= activeEnd + P * 0.5; });
  }

  // ---------- 主分析 ----------
  function analyze(samples, opts) {
    opts = opts || {};
    var t0 = Date.now();
    var F = features(samples);
    var envAll = normalizeEnv(F.all), envLow = normalizeEnv(F.low), envMid = normalizeEnv(F.mid), envHigh = normalizeEnv(F.high);

    // 有声区间（相对最大音量 -40dB）
    var rmsS = movingMean(F.rms, Math.round(FPS * 0.3)), rmax = 0, i;
    for (i = 0; i < rmsS.length; i++) if (rmsS[i] > rmax) rmax = rmsS[i];
    var gate = rmax * 0.01, aS = 0, aE = rmsS.length - 1;
    while (aS < aE && rmsS[aS] < gate) aS++;
    while (aE > aS && rmsS[aE] < gate) aE--;

    var tempo = estimateTempo(envAll);
    if (opts.bpm) tempo = { bpm: opts.bpm, period: 60 * FPS / opts.bpm }; // 已知速度（曲库标注的 BPM）：直接用，只让拍点追踪去找相位
    var beatFrames = trackBeats(envAll, tempo.period, aS, aE);
    // 半速检查：如果两拍正中间的起音和拍点上一样强（比如军鼓落在中间），说明速度抓成了一半
    if (!opts.bpm && tempo.bpm * 2 <= 190 && beatFrames.length > 8) {
      // 只看底鼓和军鼓频段，避免密集的镲片把"中间"抬高
      var drum = function (f) {
        var m = 0;
        for (var q = f - 1; q <= f + 1; q++) m = Math.max(m, envLow[q] || 0, envMid[q] || 0);
        return m;
      };
      var onB = 0, onM = 0;
      for (i = 0; i + 1 < beatFrames.length; i++) {
        var fa = beatFrames[i], fb = beatFrames[i + 1];
        onB += drum(fa); onM += drum(Math.round((fa + fb) / 2));
      }
      if (onM / Math.max(1e-9, onB) > 0.85) {
        tempo = { bpm: tempo.bpm * 2, period: tempo.period / 2 };
        beatFrames = trackBeats(envAll, tempo.period, aS, aE);
      }
    }
    // 4/3 检查：带三连音的歌容易把速度抓成真实速度的 4/3（例如 76 BPM 被读成 100）。
    // 试一下 1.5 倍速度（对应真实速度的两倍），拍点落在底鼓/军鼓上更强就换过去
    if (!opts.bpm && tempo.bpm * 1.5 <= 190 && beatFrames.length > 8) {
      var drumAt = function (f) { var m = 0; for (var q = f - 1; q <= f + 1; q++) m = Math.max(m, envLow[q] || 0, envMid[q] || 0); return m; };
      var fast = { bpm: tempo.bpm * 1.5, period: tempo.period / 1.5 };
      var bf2 = trackBeats(envAll, fast.period, aS, aE);
      var sal1 = 0, sal2 = 0;
      beatFrames.forEach(function (f) { sal1 += drumAt(f); }); bf2.forEach(function (f) { sal2 += drumAt(f); });
      sal1 /= beatFrames.length; sal2 /= Math.max(1, bf2.length);
      if (sal2 > sal1 * 1.05) { tempo = fast; beatFrames = bf2; }
    }
    // 反拍检查（2026-10-15）：已知速度时只追相位，扫弦、反拍贝斯很强的歌偶尔会把拍点追到反拍上（敌人全落在"嗒"之间）。
    // 底鼓 + 军鼓在两拍正中间比在拍点上还强、而且低频或中频有一个强很多 → 整体挪半拍。测过：14 首里只有 Glitter Blast、Chee Zee Beach 命中，其余不受影响
    var phaseShifted = false;
    if (beatFrames.length > 16) {
      var fmx = function (arr, f) { var m = 0; for (var q = f - 1; q <= f + 1; q++) m = Math.max(m, arr[q] || 0); return m; };
      var onL = 0, onM2 = 0, offL = 0, offM2 = 0;
      for (i = 0; i + 1 < beatFrames.length; i++) {
        var f0 = beatFrames[i], fh = Math.round((beatFrames[i] + beatFrames[i + 1]) / 2);
        onL += fmx(envLow, f0); onM2 += fmx(envMid, f0); offL += fmx(envLow, fh); offM2 += fmx(envMid, fh);
      }
      var rl = offL / Math.max(1e-9, onL), rm = offM2 / Math.max(1e-9, onM2), rlm = (offL + offM2) / Math.max(1e-9, onL + onM2);
      if (rlm >= 0.95 && Math.max(rl, rm) >= 1.5) {
        var halfF = []; for (i = 0; i + 1 < beatFrames.length; i++) halfF.push(Math.round((beatFrames[i] + beatFrames[i + 1]) / 2));
        beatFrames = halfF; phaseShifted = true;
      }
    }
    var beats = beatFrames.map(function (f) { return f / FPS; });
    var dur = samples.length / SR;

    // 帧量化有 ±6ms 抖动：速度稳定的地方用前后 4 拍做直线拟合把拍点拉平
    if (beats.length > 9) {
      var fitted = beats.slice();
      for (i = 0; i < beats.length; i++) {
        var lo = Math.max(0, i - 4), hi = Math.min(beats.length - 1, i + 4), n = hi - lo + 1;
        var mx = 0, my = 0, sxx = 0, sxy = 0, j;
        for (j = lo; j <= hi; j++) { mx += j; my += beats[j]; }
        mx /= n; my /= n;
        for (j = lo; j <= hi; j++) { sxx += (j - mx) * (j - mx); sxy += (j - mx) * (beats[j] - my); }
        var slope = sxy / sxx, maxRes = 0;
        for (j = lo; j <= hi; j++) maxRes = Math.max(maxRes, Math.abs(my + slope * (j - mx) - beats[j]));
        if (maxRes < 0.02) fitted[i] = my + slope * (i - mx);
      }
      beats = fitted;
    }

    // 实际平均速度（以追踪结果为准）
    var bpm = tempo.bpm;
    if (beats.length > 8) {
      var ivs = [];
      for (i = 1; i < beats.length; i++) ivs.push(beats[i] - beats[i - 1]);
      var med = percentile(ivs, 0.5), sum = 0, cnt = 0;
      ivs.forEach(function (v) { if (Math.abs(v - med) < med * 0.08) { sum += v; cnt++; } });
      bpm = 60 / (cnt ? sum / cnt : med);
    }

    // 小节重拍：哪个相位上的低频（底鼓）最强。M = 一小节几拍（opts.meter，默认 4；Cat-Tower 404 加的，三拍子用 3）
    var M = opts.meter || 4;
    var phaseScore = [], phaseCnt = [];
    for (i = 0; i < M; i++) { phaseScore.push(0); phaseCnt.push(0); }
    for (i = 0; i < beats.length; i++) {
      phaseScore[i % M] += frameMax(envLow, beats[i], 2) - 0.5 * frameMax(envMid, beats[i], 2);
      phaseCnt[i % M]++;
    }
    var phase = 0, pbest = -1;
    for (i = 0; i < M; i++) { var ps = phaseScore[i] / Math.max(1, phaseCnt[i]); if (ps > pbest) { pbest = ps; phase = i; } }

    // 小节 + 每小节强度
    var bars = [];
    var startIdx = phase > 0 ? phase - M : 0;
    for (var b = startIdx; b < beats.length; b += M) {
      var s = Math.max(0, b), e = Math.min(beats.length - 1, b + M);
      if (e <= s) break;
      var tS = beats[s], tE = b + M < beats.length ? beats[b + M] : Math.min(dur, beats[beats.length - 1] + 60 / bpm);
      var fS = Math.floor(tS * FPS), fE = Math.max(fS + 1, Math.floor(tE * FPS)), sumR = 0, sumO = 0;
      for (var f = fS; f < fE; f++) { sumR += F.rms[f] || 0; sumO += envAll[f] || 0; }
      var meanR = sumR / (fE - fS), meanO = sumO / (fE - fS);
      bars.push({ t: tS, end: tE, beatIndex: s, db: 20 * Math.log10(meanR + 1e-6), onset: meanO });
    }
    var dbs = bars.map(function (x) { return x.db; }), ons = bars.map(function (x) { return x.onset; });
    var dLo = percentile(dbs, 0.1), dHi = percentile(dbs, 0.9), oLo = percentile(ons, 0.1), oHi = percentile(ons, 0.9);
    bars.forEach(function (x) {
      var a = (x.db - dLo) / Math.max(4, dHi - dLo), o = (x.onset - oLo) / Math.max(0.3 * oHi, oHi - oLo, 1e-6);
      x.intensity = Math.max(0, Math.min(1, 0.65 * a + 0.35 * o));
    });
    // 平滑后分三档：0 平静 / 1 正常 / 2 激烈，太短的段并入前一段
    var sm = bars.map(function (x, k) {
      var acc = 0, c = 0;
      for (var j = k - 1; j <= k + 1; j++) if (bars[j]) { acc += bars[j].intensity; c++; }
      return acc / c;
    });
    // 整首歌响度差不到 4dB：没有明显段落，全部按"正常"处理
    var flat = dHi - dLo < 4;
    bars.forEach(function (x, k) { x.level = flat ? 1 : sm[k] < 0.33 ? 0 : sm[k] < 0.68 ? 1 : 2; });
    for (var pass = 0; pass < 2; pass++) {
      var runStart = 0;
      for (var k = 1; k <= bars.length; k++) {
        if (k === bars.length || bars[k].level !== bars[runStart].level) {
          if (k - runStart < 2 && runStart > 0) for (var j = runStart; j < k; j++) bars[j].level = bars[runStart - 1].level;
          runStart = k;
        }
      }
    }
    var sections = [];
    bars.forEach(function (x, k) {
      if (k === 0 || x.level !== bars[k - 1].level) sections.push({ t: x.t, level: x.level, barIndex: k });
    });

    // 律动：直拍（半拍细分）还是三连音/shuffle（三分之一拍细分）
    var prof = new Float64Array(12);
    for (i = 0; i + 1 < beats.length; i++)
      for (var pp = 0; pp < 12; pp++) prof[pp] += frameMax(envAll, beats[i] + (beats[i + 1] - beats[i]) * pp / 12, 1);
    var trip = (prof[4] + prof[8]) / 2, straight = Math.max(prof[6], (prof[3] + prof[9]) / 2);
    var subdivision = trip > 1.8 * straight && trip > 0.12 * Math.max(1, beats.length - 1) ? 3 : 2;

    var downbeats = [];
    for (i = (phase % M); i < beats.length; i += M) downbeats.push(beats[i]);

    return {
      version: 1, sampleRate: SR, fps: FPS, duration: dur,
      bpm: bpm, meter: M, beats: beats, downbeatPhase: phase, downbeats: downbeats, subdivision: subdivision, phaseShifted: phaseShifted,
      bars: bars, sections: sections,
      env: { all: envAll, low: envLow, mid: envMid, high: envHigh },
      activeStart: aS / FPS, activeEnd: aE / FPS,
      ms: Date.now() - t0
    };
  }

  // ---------- 关卡生成：AI 负责"听"，规则负责"能玩" ----------
  var DIFFICULTY = {
    //            细分  最小间隔(拍)  每拍音符目标[平静,正常,激烈]  反拍权重  同类最多连续
    easy:   { subdiv: 1, minGap: 2.0, density: [0.15, 0.25, 0.35], offbeat: 0.0, maxRun: 3 },
    normal: { subdiv: 2, minGap: 1.0, density: [0.25, 0.40, 0.55], offbeat: 0.5, maxRun: 3 },
    hard:   { subdiv: 2, minGap: 0.5, density: [0.40, 0.65, 0.90], offbeat: 0.85, maxRun: 4 }
  };

  function rng(seed) {
    var s = seed >>> 0 || 1;
    return function () { s ^= s << 13; s >>>= 0; s ^= s >> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; };
  }

  function generateChart(A, difficulty, seed) {
    var D = DIFFICULTY[difficulty] || DIFFICULTY.normal;
    var rand = rng(seed || 12345);
    var beats = A.beats, nb = beats.length;
    var beatDur = 60 / A.bpm;
    var jumpDur = Math.max(0.3, Math.min(0.5, 0.85 * beatDur));
    if (nb < 4) return { difficulty: difficulty, notes: [], coins: [], jumpDur: jumpDur, beatDur: beatDur };

    var beatTime = function (x) { // x 是带小数的拍序号
      var i = Math.floor(x), fr = x - i;
      if (i >= nb - 1) return beats[nb - 1] + (x - (nb - 1)) * beatDur;
      return beats[i] + fr * (beats[i + 1] - beats[i]);
    };

    // 候选格点
    var cands = [], coinsC = [];
    A.bars.forEach(function (bar, bi) {
      var b0 = bar.beatIndex, b1 = bi + 1 < A.bars.length ? A.bars[bi + 1].beatIndex : nb;
      for (var b = b0; b < b1; b++) {
        var subN = A.subdivision || 2;
        for (var sd = 0; sd < subN; sd++) {
          var x = b + sd / subN, t = beatTime(x);
          if (t > A.activeEnd) continue;
          var kick = frameMax(A.env.low, t, 2), snare = frameMax(A.env.mid, t, 2),
              hat = frameMax(A.env.high, t, 2), any = frameMax(A.env.all, t, 2);
          if (sd > 0) coinsC.push({ t: t, s: hat, bar: bi });
          if (sd > 0 && D.subdiv < 2) continue;
          var isDown = ((b - A.downbeatPhase) % 4 + 4) % 4 === 0;
          var pos = sd > 0 ? D.offbeat : isDown ? 1.25 : 1.0;
          var strength = Math.max(kick, snare, 0.8 * any);
          if (strength < 0.15 || pos === 0) continue;
          cands.push({ t: t, beat: x, bar: bi, kick: kick, snare: snare, score: strength * pos, down: isDown && sd === 0 });
        }
      }
    });

    // 每小节按密度目标挑最强的格点，同时满足间隔和跳跃落地约束
    var accepted = [];
    var minGap = (D.minGap < 1 && A.subdivision === 3 ? 1 / 3 : D.minGap) * beatDur * 0.97;
    // 底鼓/军鼓按这首歌自己的水平归一化再比，避免某个频段整体偏弱时操作全是一种
    var kMed = percentile(cands.map(function (c) { return c.kick; }), 0.6) || 1;
    var sMed = percentile(cands.map(function (c) { return c.snare; }), 0.6) || 1;
    // 位置先验：第 2、4 拍通常是军鼓，第 1、3 拍通常是底鼓
    function typeOf(c) {
      var inBar = (((Math.round(c.beat * 12) / 12 - A.downbeatPhase) % 4) + 4) % 4;
      var back = Math.abs(inBar - 1) < 1e-6 || Math.abs(inBar - 3) < 1e-6, front = Math.abs(inBar) < 1e-6 || Math.abs(inBar - 2) < 1e-6;
      var sr = c.snare / sMed * (back ? 1.35 : 1), kr = c.kick / kMed * (front ? 1.35 : 1);
      return sr > kr * 1.05 ? 'jump' : 'attack';
    }
    function fits(c, type) {
      for (var i = 0; i < accepted.length; i++) {
        var o = accepted[i], dt = c.t - o.t, ad = Math.abs(dt);
        if (ad < minGap) return false;
        if (o.type === 'jump' && dt > 0 && dt < jumpDur + 0.06) return false;
        if (type === 'jump' && dt < 0 && -dt < jumpDur + 0.06) return false;
      }
      return true;
    }
    // 乐句重复：音乐里相似的小节用同一套操作，玩家能学会、能预判
    var subN = A.subdivision || 2;
    var slotsOf = function (bi) { // 这个小节每个格点的 [底鼓, 军鼓] 强度
      var bar = A.bars[bi], b1 = bi + 1 < A.bars.length ? A.bars[bi + 1].beatIndex : nb, v = [];
      for (var x = bar.beatIndex; x < b1; x += 1 / subN) { var t = beatTime(x); v.push(frameMax(A.env.low, t, 2), frameMax(A.env.mid, t, 2)); }
      return v;
    };
    var cosine = function (a, b) {
      if (a.length !== b.length) return 0;
      var d = 0, na = 0, nb2 = 0;
      for (var i = 0; i < a.length; i++) { d += a[i] * b[i]; na += a[i] * a[i]; nb2 += b[i] * b[i]; }
      return na && nb2 ? d / Math.sqrt(na * nb2) : 0;
    };
    var barVec = [], barPattern = [];
    var carry = 0;
    A.bars.forEach(function (bar, bi) {
      var b1 = bi + 1 < A.bars.length ? A.bars[bi + 1].beatIndex : nb;
      barVec[bi] = slotsOf(bi);
      barPattern[bi] = [];
      var want = D.density[bar.level] * (b1 - bar.beatIndex) + carry;
      var budget = Math.floor(want); carry = want - budget;
      var list = cands.filter(function (c) { return c.bar === bi; });

      // 在同一个 8 小节乐句组里，找同一强度档、听起来很像的小节，照抄它的操作；每组开头重新生成
      var secStart = 0;
      A.sections.forEach(function (sc) { if (sc.barIndex <= bi) secStart = sc.barIndex; });
      var block = Math.floor((bi - secStart) / 8);
      var src = -1, bestSim = 0.9;
      [4, 2, 1, 3, 5, 6, 7].forEach(function (back) {
        var a = bi - back;
        if (a < secStart || Math.floor((a - secStart) / 8) !== block) return;
        if (A.bars[a].level !== bar.level || !barPattern[a].length) return;
        var sim = cosine(barVec[a], barVec[bi]);
        if (sim > bestSim + 0.02 || (sim > bestSim && src < 0)) { bestSim = sim; src = a; }
      });
      if (src >= 0) {
        var copied = 0;
        barPattern[src].forEach(function (pt) {
          var x = bar.beatIndex + pt.off;
          if (x >= b1) return;
          var c = list.filter(function (q) { return Math.abs(q.beat - x) < 1e-6; })[0];
          var t = beatTime(x);
          if (t > A.activeEnd) return;
          var cc = c || { t: t, beat: x, bar: bi, kick: 0, snare: 0, score: 0.3, down: false };
          if (!fits(cc, pt.type)) return;
          accepted.push({ t: cc.t, beat: x, type: pt.type, down: cc.down, score: cc.score, bar: bi, kick: cc.kick, snare: cc.snare, copied: true });
          barPattern[bi].push(pt); copied++;
        });
        if (copied >= barPattern[src].length * 0.7) return;
      }

      list.sort(function (a, b) { return b.score - a.score; });
      for (var i = 0; i < list.length && budget > 0; i++) {
        var c = list[i], ty = typeOf(c);
        if (c.score < 0.22) break;
        if (accepted.some(function (o) { return Math.abs(o.t - c.t) < 1e-4; })) continue;
        if (!fits(c, ty)) {
          ty = ty === 'jump' ? 'attack' : 'jump';
          if (!fits(c, ty) || ty === 'jump') continue;
        }
        accepted.push({ t: c.t, beat: c.beat, type: ty, down: c.down, score: c.score, bar: bi, kick: c.kick, snare: c.snare });
        barPattern[bi].push({ off: c.beat - bar.beatIndex, type: ty });
        budget--;
      }
      var mine = accepted.filter(function (o) { return o.bar === bi && !o.copied; });
      if (mine.length >= 2 && mine.every(function (o) { return o.type === mine[0].type; })) {
        var other = mine[0].type === 'jump' ? 'attack' : 'jump';
        mine.sort(function (a, b) { return (b.snare / sMed - b.kick / kMed) * (other === 'jump' ? 1 : -1) - (a.snare / sMed - a.kick / kMed) * (other === 'jump' ? 1 : -1); });
        for (var m = 0; m < mine.length; m++) {
          var o = mine[m], idx = accepted.indexOf(o);
          accepted.splice(idx, 1);
          if (fits(o, other)) {
            o.type = other; accepted.push(o);
            barPattern[bi].forEach(function (pt) { if (Math.abs(pt.off - (o.beat - bar.beatIndex)) < 1e-6) pt.type = other; });
            break;
          }
          accepted.push(o);
        }
      }
    });
    accepted.sort(function (a, b) { return a.t - b.t; });

    // 防止同一种操作连续太多：翻转相对不那么"偏"的那个
    var run = 1;
    for (var i = 1; i < accepted.length; i++) {
      var n = accepted[i], p = accepted[i - 1];
      run = n.type === p.type ? run + 1 : 1;
      if (run > D.maxRun && !n.copied) {
        var flip = n.type === 'jump' ? 'attack' : 'jump';
        var nx = accepted[i + 1];
        var ok = flip === 'attack' || ((!nx || nx.t - n.t >= jumpDur + 0.06) && (n.t - p.t >= minGap));
        if (ok) { n.type = flip; run = 1; }
      }
    }

    // 段落开头的重拍攻击 = 大怪（伤害 x2），跳跃里间隔够长的做成坑
    var sectionBars = {};
    A.sections.forEach(function (s) { if (s.level >= 1) sectionBars[s.barIndex] = true; });
    var seenBar = {};
    accepted.forEach(function (n, k) {
      n.big = false;
      if (n.type === 'attack' && sectionBars[n.bar] && !seenBar[n.bar]) { n.big = true; }
      seenBar[n.bar] = true;
      if (n.type === 'jump') {
        var nx = accepted[k + 1];
        n.variant = (nx && nx.t - n.t >= beatDur * 1.4 && rand() < 0.6) ? 'pit' : 'rock';
      } else {
        n.variant = rand() < 0.5 ? 'a' : 'b';
      }
    });

    // 连打：激烈段落（至少 4 小节）的最后一小节；段落很长时每 16 小节一段，普通段落超过 32 小节时每 32 小节一段
    var nBars = A.bars.length, mashes = [];
    A.sections.forEach(function (sc, si) {
      var end = si + 1 < A.sections.length ? A.sections[si + 1].barIndex : nBars, len = end - sc.barIndex;
      var every = sc.level >= 2 ? 16 : 32;
      if ((sc.level < 2 && len < 32) || len < 4) return;
      var at = [];
      for (var b = sc.barIndex + every - 1; b < end - 4; b += every) at.push(b);
      if (sc.level >= 2) at.push(end - 1);
      at.forEach(function (bi) {
        var B = A.bars[bi]; if (!B || B.end > A.activeEnd) return;
        var T = B.t, bl = B.end - B.t;
        accepted = accepted.filter(function (o) { return o.t < T - beatDur * 0.75 || o.t >= B.end + beatDur * 0.25; });
        mashes.push({ t: T, type: 'mash', t2: T + bl * 0.875, grid: difficulty === 'hard' ? beatDur / 4 : beatDur / 2 });
      });
    });
    // 空中攻击：跳完半拍后打天上的飞虫，跳后至少一拍空当
    var airP = { easy: 0.15, normal: 0.25, hard: 0.35 }[difficulty] || 0.25, lastAir = -99, airs = [];
    accepted.forEach(function (n, k) {
      if (n.type !== 'jump') return;
      var nx = accepted[k + 1];
      if (beatDur / 2 > jumpDur - 0.06 || (nx && nx.t - n.t < 1.5 * beatDur - 0.01) || A.bars[n.bar].level < 1 || n.t - lastAir < 8 * beatDur) return;
      if (rand() > airP) return;
      lastAir = n.t;
      airs.push({ t: beatTime(n.beat + (A.subdivision === 3 ? 1 / 3 : 0.5)), type: 'attack', air: true, big: false, variant: 'a', bar: n.bar });
    });
    accepted = accepted.concat(airs, mashes).sort(function (a, b) { return a.t - b.t; });

    // 金币：反拍上明显的镲片，不需要操作，用来把细碎节奏"画"出来
    var coins = [];
    coinsC.forEach(function (c) {
      if (c.s < 0.45 || A.bars[c.bar].level === 0) return;
      for (var i = 0; i < accepted.length; i++) if (Math.abs(accepted[i].t - c.t) < beatDur * 0.3) return;
      coins.push({ t: c.t });
    });

    return {
      difficulty: difficulty, beatDur: beatDur, jumpDur: jumpDur,
      notes: accepted.map(function (n) {
        var o = { t: +n.t.toFixed(4), type: n.type, big: !!n.big, variant: n.variant || 'a', down: !!n.down };
        if (n.air) o.air = true;
        if (n.type === 'mash') { o.t2 = +n.t2.toFixed(4); o.grid = +n.grid.toFixed(5); }
        return o;
      }),
      coins: coins.map(function (c) { return { t: +c.t.toFixed(4) }; })
    };
  }

  // 导出给引擎用的精简 JSON
  function exportChart(A, chart) {
    var r4 = function (x) { return +x.toFixed(4); };
    return {
      format: 'beat-runner-chart', version: 1,
      bpm: +A.bpm.toFixed(2), duration: r4(A.duration),
      beats: A.beats.map(r4), downbeats: A.downbeats.map(r4),
      subdivision: A.subdivision || 2,
      sections: A.sections.map(function (s) { return { t: r4(s.t), level: s.level }; }),
      difficulty: chart.difficulty, jumpDur: r4(chart.jumpDur),
      notes: chart.notes, coins: chart.coins
    };
  }


  // ---------- 和声 + 响度（真实歌曲关卡用；可以离线预先算好存成 JSON） ----------
  // 和声分析：整首歌的调 + 每小节的和弦（色度图 + 三和弦模板），让贝斯、旋律、主唱的音不跑调
  function harmony(mono, A) {
    var N = 4096, HOPH = 2048, sr = SR, nF = Math.floor((mono.length - N) / HOPH), re = new Float64Array(N), im = new Float64Array(N);
    var win = new Float64Array(N); for (var i = 0; i < N; i++) win[i] = 0.5 - 0.5 * Math.cos(2 * Math.PI * i / N);
    var binPc = new Int8Array(N / 2).fill(-1), binW = new Float64Array(N / 2);
    for (var b = 1; b < N / 2; b++) { var f = b * sr / N; if (f < 55 || f > 2000) continue; var m = 69 + 12 * Math.log2(f / 440); binPc[b] = ((Math.round(m) % 12) + 12) % 12; binW[b] = 1 - Math.min(1, Math.abs(m - Math.round(m)) * 2); }
    var frames = [];
    for (var fi = 0; fi < nF; fi++) {
      var o = fi * HOPH; for (var j = 0; j < N; j++) { re[j] = mono[o + j] * win[j]; im[j] = 0; }
      fftInPlace(re, im);
      var ch = new Float64Array(12);
      for (var k = 1; k < N / 2; k++) if (binPc[k] >= 0) ch[binPc[k]] += Math.sqrt(re[k] * re[k] + im[k] * im[k]) * binW[k];
      frames.push({ t: (o + N / 2) / sr, c: ch });
    }
    var total = new Float64Array(12); frames.forEach(function (fr) { for (var q = 0; q < 12; q++) total[q] += fr.c[q]; });
    var KMAJ = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88], KMIN = [6.33, 2.68, 3.52, 5.38, 2.6, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17];
    var corr = function (x, y) { var mx = 0, my = 0, n = 12, sxy = 0, sx = 0, sy = 0; for (var q = 0; q < n; q++) { mx += x[q] / n; my += y[q] / n; } for (q = 0; q < n; q++) { sxy += (x[q] - mx) * (y[q] - my); sx += (x[q] - mx) * (x[q] - mx); sy += (y[q] - my) * (y[q] - my); } return sxy / Math.sqrt(sx * sy + 1e-12); };
    var key = { tonic: 0, minor: false, r: -9 };
    for (var t0 = 0; t0 < 12; t0++) [false, true].forEach(function (mn) { var prof = []; for (var q = 0; q < 12; q++) prof.push((mn ? KMIN : KMAJ)[(q - t0 + 12) % 12]); var r = corr(total, prof); if (r > key.r) key = { tonic: t0, minor: mn, r: r }; });
    var scale = (key.minor ? [0, 2, 3, 5, 7, 8, 10] : [0, 2, 4, 5, 7, 9, 11]).map(function (d) { return (d + key.tonic) % 12; });
    var bars = A.bars.map(function (bar, bi) {
      var t1 = bi + 1 < A.bars.length ? A.bars[bi + 1].t : bar.t + 4 * 60 / A.bpm, ch = new Float64Array(12);
      frames.forEach(function (fr) { if (fr.t >= bar.t && fr.t < t1) for (var q = 0; q < 12; q++) ch[q] += fr.c[q]; });
      var sum = 0; for (var q = 0; q < 12; q++) sum += ch[q]; if (sum > 0) for (q = 0; q < 12; q++) ch[q] /= sum;
      var best = { root: key.tonic, minor: key.minor, sc: -9 };
      for (var r = 0; r < 12; r++) [false, true].forEach(function (mn) {
        var tones = [r, (r + (mn ? 3 : 4)) % 12, (r + 7) % 12], sc = ch[tones[0]] * 1.2 + ch[tones[1]] + ch[tones[2]];
        if (tones.every(function (x) { return scale.indexOf(x) >= 0; })) sc += 0.06; // 调内的和弦优先
        if (sc > best.sc) best = { root: r, minor: mn, sc: sc };
      });
      return { t: bar.t, root: best.root, minor: best.minor };
    });
    return { tonic: key.tonic, minor: key.minor, bars: bars };
  }
  function fftInPlace(re, im) {
    var n = re.length;
    for (var i = 1, j = 0; i < n; i++) { var bit = n >> 1; for (; j & bit; bit >>= 1) j ^= bit; j ^= bit; if (i < j) { var tr = re[i]; re[i] = re[j]; re[j] = tr; var ti = im[i]; im[i] = im[j]; im[j] = ti; } }
    for (var len = 2; len <= n; len <<= 1) {
      var ang = -2 * Math.PI / len, wr = Math.cos(ang), wi = Math.sin(ang);
      for (var a = 0; a < n; a += len) { var cr = 1, ci = 0; for (var k = 0; k < len / 2; k++) {
        var ur = re[a + k], ui = im[a + k], vr = re[a + k + len / 2] * cr - im[a + k + len / 2] * ci, vi = re[a + k + len / 2] * ci + im[a + k + len / 2] * cr;
        re[a + k] = ur + vr; im[a + k] = ui + vi; re[a + k + len / 2] = ur - vr; im[a + k + len / 2] = ui - vi;
        var nr = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = nr; } }
    }
  }
  // 响度包络：每 50 毫秒的均方根（乘上游戏里音乐总线的增益 1.4），以及中位数
  function loudness(mono) {
    var stepE = Math.floor(SR * 0.05), nE = Math.ceil(mono.length / stepE), env = new Float32Array(nE);
    for (var w = 0; w < nE; w++) { var ss = 0, cn = 0; for (var q = w * stepE; q < Math.min(mono.length, (w + 1) * stepE); q += 2) { ss += mono[q] * mono[q]; cn++; } env[w] = Math.sqrt(ss / Math.max(1, cn)) * 1.4; }
    var srt = Array.prototype.slice.call(env).filter(function (x) { return x > 0.005; }).sort(function (a, b) { return a - b; });
    return { env: env, median: srt.length ? srt[srt.length >> 1] : 0.1 };
  }

  return { SR: SR, FPS: FPS, analyze: analyze, generateChart: generateChart, exportChart: exportChart, DIFFICULTY: DIFFICULTY, harmony: harmony, loudness: loudness };
});
