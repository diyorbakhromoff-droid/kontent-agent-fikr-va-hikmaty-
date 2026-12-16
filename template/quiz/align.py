# Plug the real voice into a quiz reel.
# usage: python3 align.py <reel_dir> <voice.mp3> <transcript.json>
#   transcript.json: list of {"w"/"text", "s"/"start", "e"/"end"} word timings (ElevenLabs transcription)
# Inserts a 3.2 s silence (timer pause) after each options line, writes audio/voice.mp3, words.json/words.js,
# then rebuilds index.html. Render afterwards with: node render.js <DUR> 2 ; encode per CLAUDE.md.
import sys, os, json, subprocess, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quizbuild import parse, toks, norm, write_words, build
PAUSE = 3.2

rd, mp3, tj = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3]
L, kinds = parse(open(f'{rd}/voice.txt').read())
script = [(li, k, w) for li, l in enumerate(L) for k, w in enumerate(toks(l))]
raw = json.load(open(tj)); raw = raw.get('words', raw) if isinstance(raw, dict) else raw
tr = [{'w': x.get('w', x.get('text', '')), 's': float(x.get('s', x.get('start'))), 'e': float(x.get('e', x.get('end')))} for x in raw]
tr = [x for x in tr if norm(x['w'])]
# sequence-align script tokens to transcript tokens
sm = difflib.SequenceMatcher(None, [norm(w) for _, _, w in script], [norm(x['w']) for x in tr], autojunk=False)
m = {}
for a, b, n in sm.get_matching_blocks():
    for i in range(n): m[a + i] = b + i
# interpolate unmatched script tokens
out = []
for i, (li, k, w) in enumerate(script):
    if i in m: s, e = tr[m[i]]['s'], tr[m[i]]['e']
    else:
        p = max([j for j in m if j < i], default=None); q = min([j for j in m if j > i], default=None)
        s0 = tr[m[p]]['e'] if p is not None else 0; s1 = tr[m[q]]['s'] if q is not None else s0 + .4
        span = (q - p) if p is not None and q is not None else 2
        s = s0 + (s1 - s0) * (i - (p if p is not None else i - 1)) / span; e = s + .3
    out.append({'w': w, 's': s, 'e': e, 'l': li, 'k': k})
print('matched', len(m), 'of', len(script))
# silence insertion points: end of each options line
cuts = sorted(max(w['e'] for w in out if w['l'] == li) + .1 for li, kk in enumerate(kinds) if kk == 'opts')
for w in out:
    sh = PAUSE * sum(1 for c in cuts if w['s'] > c)
    w['s'] = round(w['s'] + sh, 3); w['e'] = round(w['e'] + sh, 3)
os.makedirs(f'{rd}/audio', exist_ok=True)
segs, prev, fc = [], 0, []
for i, c in enumerate(cuts):
    fc.append(f'[0:a]atrim={prev}:{c},asetpts=PTS-STARTPTS[a{i}];aevalsrc=0:d={PAUSE}:s=44100:c=mono[s{i}]'); segs += [f'[a{i}]', f'[s{i}]']; prev = c
fc.append(f'[0:a]atrim=start={prev},asetpts=PTS-STARTPTS[z]'); segs.append('[z]')
f = ';'.join(fc) + ';' + ''.join(segs) + f'concat=n={len(segs)}:v=0:a=1[out]'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp3, '-filter_complex', f, '-map', '[out]', '-ac', '1', '-ar', '44100', f'{rd}/audio/voice.mp3'], check=True)
write_words(rd, out, kinds)
d = build(rd)
print(f'DUR={d:.1f}')
