#!/usr/bin/env node
// Beat grid for a song, in the format demo/audio/songs/*.json uses:
//   { bpm, beats, downbeats, bars: [{t, level}], sections: [{t, level, barIndex}] }
// usage: node grid.js song.mp3 [out.json] [--meter 3] [--bpm 120]     (needs ffmpeg; --meter = beats per bar, default 4)
const { execFileSync } = require('child_process');
const fs = require('fs');
const RA = require('./vendor/analysis.js');
const argv = process.argv.slice(2), mi = argv.indexOf('--meter');
const meter = mi >= 0 ? +argv.splice(mi, 2)[1] : 4;
const bi = argv.indexOf('--bpm'), bpmHint = bi >= 0 ? +argv.splice(bi, 2)[1] : 0;   // known tempo: only the phase is tracked
const [file, out = file.replace(/\.[^.]+$/, '.json')] = argv;
const raw = execFileSync('ffmpeg', ['-v', 'error', '-i', file, '-ac', '1', '-ar', String(RA.SR), '-f', 'f32le', '-'], { maxBuffer: 1 << 30 });
const A = RA.analyze(new Float32Array(raw.buffer, raw.byteOffset, raw.byteLength / 4), { meter, ...(bpmHint ? { bpm: bpmHint } : {}) });
const r4 = x => +x.toFixed(4);
const g = {
  bpm: r4(A.bpm), ...(meter !== 4 ? { meter } : {}), beats: A.beats.map(r4), downbeats: A.downbeats.map(r4),
  bars: A.bars.map(b => ({ t: r4(b.t), level: b.level })),
  sections: A.sections.map(s => ({ t: r4(s.t), level: s.level, barIndex: s.barIndex })),
};
fs.writeFileSync(out, JSON.stringify(g));
console.log(`${g.bpm} BPM, ${g.beats.length} beats, ${g.bars.length} bars, ${g.sections.length} sections → ${out}`);
