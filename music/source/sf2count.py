"""Count distinct recorded samples and velocity layers behind GM presets in an sf2."""
import struct, sys
data = open(sys.argv[1], 'rb').read()
def chunks(buf, off, end):
    while off < end:
        cid, size = buf[off:off+4], struct.unpack('<I', buf[off+4:off+8])[0]
        yield cid, off+8, size
        off += 8 + size + (size & 1)
pd = {}
for cid, o, s in chunks(data, 12, len(data)):
    if cid == b'LIST' and data[o:o+4] == b'pdta':
        for c2, o2, s2 in chunks(data, o+4, o+s):
            pd[c2.decode()] = data[o2:o2+s2]
rec = lambda name, fmt: [struct.unpack(fmt, pd[name][i:i+struct.calcsize(fmt)]) for i in range(0, len(pd[name]), struct.calcsize(fmt))]
phdr = rec('phdr', '<20sHHHIII'); pbag = rec('pbag', '<HH'); pgen = rec('pgen', '<HH')
inst = rec('inst', '<20sH'); ibag = rec('ibag', '<HH'); igen = rec('igen', '<HH')
shdr = rec('shdr', '<20sIIIIIBbHH')
def gens(gl, a, b): return [(gl[i][0], gl[i][1]) for i in range(a, b)]
def inst_samples(ii):
    out = []
    for z in range(inst[ii][1], inst[ii+1][1]):
        g = dict(gens(igen, ibag[z][0], ibag[z+1][0]))
        if 53 in g:
            vr = g.get(44, 127 << 8); out.append((g[53], (vr & 255, vr >> 8)))
    return out
want = [(0, 4, 'Rhodes'), (0, 28, 'muted guitar'), (0, 59, 'muted trumpet'), (0, 61, 'brass section'), (0, 56, 'trumpet'),
        (0, 60, 'french horn'), (0, 66, 'tenor sax'), (0, 65, 'alto sax'), (0, 71, 'clarinet'), (0, 73, 'flute'),
        (0, 12, 'marimba'), (0, 11, 'vibraphone'), (0, 32, 'acoustic bass'), (0, 33, 'finger bass'), (0, 24, 'nylon guitar'),
        (0, 45, 'pizz strings'), (0, 48, 'strings'), (128, 0, 'standard kit'), (128, 32, 'jazz kit'), (128, 40, 'brush kit')]
for bank, prog, label in want:
    for pi in range(len(phdr) - 1):
        if phdr[pi][2] == bank and phdr[pi][1] == prog:
            ss, vel = set(), set()
            for z in range(phdr[pi][3], phdr[pi+1][3]):
                g = dict(gens(pgen, pbag[z][0], pbag[z+1][0]))
                if 41 in g:
                    for sid, vr in inst_samples(g[41]):
                        nm = shdr[sid][0].split(b'\0')[0].decode(errors='replace')
                        ss.add(nm.rstrip('LR').rstrip()); vel.add(vr)
            pn = phdr[pi][0].split(b'\0')[0].decode(); print(f"{label:15s} {pn:22s} {len(ss):3d} recordings  {len(vel)} velocity layer(s)")
            break
    else:
        print(f"{label:15s} (not in this bank)")
