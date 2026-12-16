# Islomiy test (quiz) montage generator — metal style.
# usage: python3 quizbuild.py <reel_dir> [--fake]
#   reel_dir must contain voice.txt and quiz.json; words.json is produced by --fake
#   (estimated timings, silent preview) or by align.py from real ElevenLabs timings.
import sys, os, json, re, shutil, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mdraw import DEFS, P, FC, TX, check, circ, G, S, E, C, DARK

def norm(w): return re.sub(r"[^\w']", '', w.lower().replace('’', "'").replace('ʻ', "'"))
def toks(line): return [w for w in line.split() if norm(w)]

# ---------------- line parsing ----------------
def parse(voice):
    L = [l.strip() for l in voice.strip().split('\n') if l.strip()]
    kinds = ['?'] * len(L)
    kinds[0] = 'hook'
    for i, l in enumerate(L):
        if l.startswith('A —'): kinds[i] = 'opts'; kinds[i-1] = 'q'
        elif l.startswith('Javobingiz tayyormi'): kinds[i] = 'ans'
    ans = [i for i, k in enumerate(kinds) if k == 'ans']
    for i in range(ans[0]+1, len(L)):
        if kinds[i] == '?': kinds[i] = 'trans' if i < ans[-1] else 'cta'
    cta = [i for i, k in enumerate(kinds) if k == 'cta']
    names = ['score', 'app', 'join', 'share']
    for j, i in enumerate(cta): kinds[i] = names[j]
    return L, kinds

# ---------------- fake timings ----------------
def fake_words(L, kinds):
    t = 0.4; out = []
    for li, l in enumerate(L):
        if kinds[li] == 'ans': t += 3.2          # timer pause before the answer
        for k, w in enumerate(toks(l)):
            d = 0.09 + 0.047 * len(norm(w))
            out.append({'w': w, 's': round(t, 3), 'e': round(t + d, 3), 'l': li, 'k': k})
            t += d + 0.04
            if w[-1] in '.?!:': t += 0.22
            elif w[-1] in ',—': t += 0.12
        t += 0.35
    return out

def chunks_for(words, kinds, skip):
    ch, cur, n = [], [], 0
    for i, w in enumerate(words):
        if skip(w):
            if cur: ch.append(cur); cur, n = [], 0
            continue
        if cur and (n + len(w['w']) > 28 or len(cur) >= 4 or words[cur[-1]]['l'] != w['l']):
            ch.append(cur); cur, n = [], 0
        cur.append(i); n += len(w['w']) + 1
        if w['w'][-1] in '.?!': ch.append(cur); cur, n = [], 0
    if cur: ch.append(cur)
    return ch

# ---------------- html helpers ----------------
def oo(o): return f' data-o="{o:.2f}"' if o is not None else ''
def A(t, inner, a='pop', o=None, style='', cls='', d=None):
    dd = f' data-d="{d}"' if d else ''
    return f'<div class="a {cls}" data-t="{t:.2f}" data-a="{a}"{dd}{oo(o)} style="{style}">{inner}</div>'
def rel(t, inner, a='pop', o=None, style='', cls='', d=None): return A(t, inner, a, o, 'position:relative;' + style, cls, d)
def rv_span(words, t0, t1):
    n = len(words); out = []
    for i, w in enumerate(words):
        t = t0 + (t1 - t0) * i / max(n, 1)
        out.append(f'<span class="rv" data-t="{t:.2f}">{html.escape(w)}</span>')
    return ' '.join(out)
def svg(inner, w, h, vb=None):
    vb = vb or f'0 0 {w} {h}'
    return f'<svg width="{w}" height="{h}" viewBox="{vb}" style="overflow:visible;display:block">{inner}</svg>'

BG = ['radial-gradient(ellipse at 50% 35%,#1E2A3A 0%,#0B0E13 70%)', 'radial-gradient(ellipse at 50% 35%,#2B2416 0%,#0C0B09 70%)',
      'radial-gradient(ellipse at 50% 35%,#16302A 0%,#090F0D 70%)', 'radial-gradient(ellipse at 50% 35%,#251F33 0%,#0C0B11 70%)',
      'radial-gradient(ellipse at 50% 35%,#2E1C1A 0%,#0E0909 70%)', 'radial-gradient(ellipse at 50% 35%,#1C2733 0%,#0A0D11 70%)']
LET = 'ABCD'

def build(rd):
    cfg = json.load(open(f'{rd}/quiz.json'))
    L, kinds = parse(open(f'{rd}/voice.txt').read())
    W = json.load(open(f'{rd}/words.json'))['words']
    byl = {}
    for w in W: byl.setdefault(w['l'], []).append(w)
    def ls(li): return byl[li][0]['s']
    def le(li): return byl[li][-1]['e']
    def tk(li, k): return byl[li][min(k, len(byl[li]) - 1)]['s']
    def find(li, pred, last=False):
        ix = [w['k'] for w in byl[li] if pred(norm(w['w']))]
        return ix[-1] if last else ix[0]

    secs, cuts = [], []
    qi = [i for i, k in enumerate(kinds) if k == 'q']
    # ---------- HOOK ----------
    h = cfg['hook']; s0, e0 = 0, le(0) + .3
    items = ''.join(A(tk(0, it['k']), it['html'], it.get('a', 'pop'), style=f"top:{it['top']}px", cls='cx', d=it.get('d')) for it in h)
    secs.append((s0, e0, items))
    # ---------- QUESTIONS ----------
    for n, li in enumerate(qi):
        q = cfg['q'][n]; ol, al = li + 1, li + 2
        lt = toks(L[li]); qs = 2 if norm(lt[0]) in ('birinchi', 'ikkinchi') else 0
        t_q0, t_q1 = tk(li, qs), le(li)
        letters = [k for k, w in enumerate(toks(L[ol])) if norm(w) in ('a', 'be', 'se', 'de')]
        t_opt = [tk(ol, k) for k in letters]
        t_pause0, t_ans = le(ol) + .15, ls(al)
        at = toks(L[al]); k_rev = find(al, lambda x: x == "to'g'ri")
        k_end = next(k for k in range(k_rev + 3, len(at)) if at[k][-1] in '.!')
        k_src = find(al, lambda x: x == 'bu', last=True)
        t_rev, t_x0, t_src, t_end = tk(al, k_rev), tk(al, k_end + 1), tk(al, k_src), le(al)
        ok = LET.index(q['ok'])
        t_swap = t_x0 - .15
        # question column
        col = rel(ls(li), f'<div class="label">{n+1}-SAVOL · {html.escape(q["cat"])}</div>', 'left', style='align-self:flex-start')
        col += rel(t_q0 - .1, f'<div class="card tape qcard"><div class="serif qtx">{rv_span(q["q"].split(), t_q0, t_q1 - .3)}</div></div>')
        for j, txt in enumerate(q['opts']):
            base = f'<div class="tile"><div class="let">{LET[j]}</div><div class="otx">{html.escape(txt)}</div></div>'
            if j == ok:
                ov = A(t_rev, f'<div class="tile ok"><div class="let">{LET[j]}</div><div class="otx">{html.escape(txt)}</div>'
                       f'<div class="ck">{svg(check(6, 40, 62, t_rev + .25, E, 11), 80, 80)}</div></div>', 'stamp', style='inset:0', d='.35')
            else:
                ov = A(t_rev + .1, '', 'fade', style='inset:0;background:rgba(7,9,12,.66);border-radius:18px', d='.3')
            col += rel(t_opt[j], base + ov, 'left')
        qcol = A(ls(li) - .2, f'<div class="col">{col}</div>', 'none', o=t_swap, style='left:70px;top:270px;width:940px')
        # timer 3-2-1
        pd = t_ans - t_pause0
        tm = FC(120, 120, 104, t_pause0, DARK, 'pop', o=t_ans + .1) + P(circ(120, 120, 104), t_pause0, G, 10, round(pd, 2))
        for j, dgt in enumerate('321'):
            t = t_pause0 + pd * j / 3
            tm += TX(120, 160, dgt, t, G, 120, 'pop', o=(t_pause0 + pd * (j + 1) / 3) if j < 2 else t_ans + .1)
        timer = A(t_pause0, svg(tm, 240, 240), 'none', o=t_ans + .1, style='top:1440px', cls='cx')
        hint = A(t_pause0 + .1, '<div class="caps" style="font-size:30px">O\'ylab ko\'ring…</div>', 'fade', o=t_ans, style='top:1700px', cls='cx')
        # explanation column
        xw = q['x'].split()
        ex = rel(t_x0, f'<div class="label green">TO\'G\'RI JAVOB · {q["ok"]}</div>', 'left', style='align-self:flex-start')
        ex += rel(t_x0 + .1, f'<div class="ansbig mg">{html.escape(q["opts"][ok])}</div>', 'pop')
        ex += rel(t_x0 + .3, f'<div class="card xcard"><div class="xtx">{rv_span(xw, t_x0 + .3, t_src - .2)}</div></div>', 'pop')
        ex += rel(t_src, f'<div class="chip src"><span class="caps" style="font-size:24px">MANBA</span> {html.escape(q["src"])}</div>', 'pop')
        xcol = A(t_x0, f'<div class="col">{ex}</div>', 'none', style='left:70px;top:270px;width:940px')
        secs.append((ls(li) - .2, t_end + .4, qcol + timer + hint + xcol))
    # ---------- TRANSITION ----------
    for li, k in enumerate(kinds):
        if k == 'trans':
            it = A(ls(li), '<div class="stamp" style="font-size:78px"><span class="t-terra">ENDI QIYINROQ</span></div>', 'stamp', style='top:700px', cls='cx', d='.35')
            it += A(ls(li) + .5, svg(''.join(P(f'M{x} 60 l40 -40 l40 40', ls(li) + .5 + j * .15, C, 9, .3) for j, x in enumerate((20, 140, 260))), 360, 80), 'none', style='top:930px', cls='cx')
            secs.append((ls(li) - .2, le(li) + .3, it))
    # ---------- CTA ----------
    ix = {k: i for i, k in enumerate(kinds)}
    li = ix['score']; t = ls(li)
    it = A(t, '<div class="card tape" style="width:900px;text-align:center;padding:40px"><div class="serif" style="font-size:66px;line-height:1.15">Nechtasini<br>topdingiz?</div></div>', 'pop', style='top:420px', cls='cx')
    for j, s in enumerate(['0/2', '1/2', '2/2']):
        cls = 'mg' if j == 2 else 'ms'
        it += A(t + .5 + j * .25, f'<div class="chip" style="padding:26px 40px"><span class="{cls}" style="font-size:84px">{s}</span></div>', 'pop', style=f'left:{110 + j * 300}px;top:800px')
    it += A(tk(li, find(li, lambda x: x == 'izohda')), '<div class="label">IZOHDA YOZING</div>', 'stamp', style='top:1080px', cls='cx', d='.35')
    secs.append((t - .2, le(li) + .3, it))
    li = ix['app']; t = ls(li)
    def T_(word): return tk(li, find(li, lambda x: x.startswith(word)))
    it = A(t, '<div class="caps" style="font-size:30px;text-align:center">Ilovada</div>', 'fade', style='top:300px', cls='cx')
    it += A(t + .2, '<div class="mg" style="font-size:96px;line-height:1;white-space:nowrap">ZIKR MARAFONI</div>', 'pop', style='top:350px', cls='cx')
    tiles = [('beshta', '5', 'ta yangi savol<br>har kuni ertalab', 'mg'), ("o'n", '+10', 'ball har<br>to\'g\'ri javobga', 'mg'),
             ('reytingda', 'TOP', 'reytingda<br>yaqinlaringiz bilan', 'ms'), ("to'qqiz", '9', 'mavzu bo\'yicha<br>savollar', 'ms')]
    for j, (wd, big, cap, cls) in enumerate(tiles):
        x, y = 70 + (j % 2) * 480, 560 + (j // 2) * 380
        it += A(T_(wd), f'<div class="stat"><div class="{cls}" style="font-size:130px;line-height:1">{big}</div><div class="scap">{cap}</div></div>', 'pop', style=f'left:{x}px;top:{y}px')
    it += A(T_('ikki'), '<div class="chip" style="font-size:44px"><span class="mc" style="font-size:72px">2000+</span> savol bazasi</div>', 'pop', style='top:1340px', cls='cx')
    secs.append((t - .2, le(li) + .3, it))
    li = ix['join']; t = ls(li)
    plus = FC(150, 150, 130, t, DARK, 'pop') + P(circ(150, 150, 130), t, G, 9, .6) + TX(150, 205, '+', t + .3, G, 210)
    it = A(t, svg(plus, 300, 300), 'none', style='top:380px', cls='cx')
    it += A(t + .4, '<div class="card tape" style="width:900px;text-align:center;padding:34px"><div class="serif" style="font-size:58px">Izohga <span class="t-gold">«+»</span> yozing</div></div>', 'pop', style='top:760px', cls='cx')
    th = tk(li, find(li, lambda x: x == 'yoki'))
    it += A(th, '<div class="caps" style="font-size:34px">yoki</div>', 'fade', style='top:1010px', cls='cx')
    it += A(th + .3, '<div class="chip" style="font-size:46px">Profildagi havola ↑</div>', 'pop', style='top:1080px', cls='cx')
    secs.append((t - .2, le(li) + .3, it))
    li = ix['share']; t = ls(li)
    send = P('M30 110 L250 30 L170 220 L130 140 Z', t, G, 9, .7) + P('M130 140 L250 30', t + .5, G, 7, .3)
    it = A(t, svg(send, 280, 250), 'none', style='top:420px', cls='cx')
    it += A(t + .3, '<div class="card tape" style="width:900px;text-align:center;padding:36px"><div class="serif" style="font-size:56px;line-height:1.2">Yaqinlaringizga<br>yuboring</div></div>', 'pop', style='top:760px', cls='cx')
    it += A(tk(li, find(li, lambda x: x == 'kim')), '<div class="chip" style="font-size:46px">Kim ko\'proq topar ekan?</div>', 'pop', style='top:1080px', cls='cx')
    end = le(li) + 1.2
    secs.append((t - .2, end, it))

    # ---------- page ----------
    cuts = [s for s, e, _ in secs]
    bgl = ''.join(f'<div class="bg" data-s="{a:.2f}" data-e="{b:.2f}" style="background:{BG[i % len(BG)]}"></div>'
                  for i, (a, b, _) in enumerate(secs))
    sc = ''.join(f'<section class="scene" data-s="{a:.2f}" data-e="{b:.2f}">{x}</section>' for a, b, x in secs)
    ban = f'<div id="banner" data-s="0" data-e="{end:.2f}">{html.escape(cfg["banner"])}</div>'
    page = ('<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="quiz.css">'
            '<script src="words.js"></script><script src="engine.js"></script><style>svg .a{transform-box:fill-box;transform-origin:center}</style>'
            '</head><body><div id="stage">' + DEFS + bgl + '<div id="dust"></div><div class="grain"></div><div class="vign"></div>' + ban + sc +
            f'<div id="sub" data-hide="{end:.2f}"><div id="subbox"></div></div></div><script src="metal.js"></script><script>window.render(0)</script></body></html>')
    open(f'{rd}/index.html', 'w').write(page)
    for f in ['style.css', 'engine.js', 'metal.js', 'render.js', 'snap.js', 'quiz.css']:
        shutil.copy(f'{HERE}/{f}', f'{rd}/{f}')
    if not os.path.exists(f'{rd}/fonts'): shutil.copytree(f'{HERE}/../fonts', f'{rd}/fonts')
    os.makedirs(f'{rd}/snaps', exist_ok=True); os.makedirs(f'{rd}/frames', exist_ok=True)
    print(f'built {rd}  dur={end:.1f}s  answers at', [round(s[0], 1) for s in secs])
    return end

def write_words(rd, words, kinds):
    sub_kinds = {'hook', 'trans', 'score', 'app', 'join', 'share', 'ans_head'}
    # subtitles: everything except question / options / explanation (those are on cards)
    def skip(w):
        k = kinds[w['l']]
        return k not in sub_kinds
    ch = chunks_for(words, kinds, skip)
    json.dump({'words': words, 'chunks': ch}, open(f'{rd}/words.json', 'w'), ensure_ascii=False)
    open(f'{rd}/words.js', 'w').write('window.WORDS=' + json.dumps({'words': [{k: w[k] for k in 'wse'} for w in words], 'chunks': ch}, ensure_ascii=False))

if __name__ == '__main__':
    rd = os.path.abspath(sys.argv[1])
    L, kinds = parse(open(f'{rd}/voice.txt').read())
    if '--fake' in sys.argv:
        write_words(rd, fake_words(L, kinds), kinds)
    build(rd)
