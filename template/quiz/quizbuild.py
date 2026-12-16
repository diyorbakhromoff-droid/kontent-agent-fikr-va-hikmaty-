# Islomiy test (quiz) montage generator — themes: metal, milky (sut rang qog'oz), app (ilova ekrani, 3 rang).
# usage: python3 quizbuild.py <reel_dir> [--fake]
#   reel_dir must contain voice.txt and quiz.json; words.json is produced by --fake
#   (estimated timings, silent preview) or by align.py from real ElevenLabs timings.
import sys, os, json, re, shutil, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from mdraw import P, FC, TX, check, circ, G, S, E, C, DARK
import mdraw
from qicons import icon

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


LET = 'ABCD'

def grad(i, stops):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="60" y2="220" spreadMethod="reflect">{s}</linearGradient>'
def solid_defs(g, s, c, e, d, glow, glow_op, blur):
    f = (f'<filter id="fg" filterUnits="userSpaceOnUse" x="-2000" y="-2000" width="5000" height="5000"><feGaussianBlur stdDeviation="{blur}" result="b"/>'
         '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>') if blur else \
        '<filter id="fg"><feMerge><feMergeNode in="SourceGraphic"/></feMerge></filter>'
    return ('<svg width="0" height="0" style="position:absolute"><defs>' +
            grad('gG', [(0, g), (1, g)]) + grad('gS', [(0, s), (1, s)]) + grad('gC', [(0, c), (1, c)]) + grad('gE', [(0, e), (1, e)]) +
            f'<linearGradient id="gD"><stop offset="0" stop-color="{d}"/><stop offset="1" stop-color="{d}"/></linearGradient>'
            f'<radialGradient id="gGlow"><stop offset="0" stop-color="{glow}" stop-opacity="{glow_op}"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="gFire"><stop offset="0" stop-color="{g}"/><stop offset="1" stop-color="{g}" stop-opacity="0"/></radialGradient>'
            + f + '</defs></svg>')

THEMES = {
    'metal': dict(defs=mdraw.DEFS, layers='<div id="dust"></div><div class="grain"></div><div class="vign"></div>',
                  bg=['radial-gradient(ellipse at 50% 35%,#1E2A3A 0%,#0B0E13 70%)', 'radial-gradient(ellipse at 50% 35%,#2B2416 0%,#0C0B09 70%)',
                      'radial-gradient(ellipse at 50% 35%,#16302A 0%,#090F0D 70%)', 'radial-gradient(ellipse at 50% 35%,#251F33 0%,#0C0B11 70%)',
                      'radial-gradient(ellipse at 50% 35%,#2E1C1A 0%,#0E0909 70%)', 'radial-gradient(ellipse at 50% 35%,#1C2733 0%,#0A0D11 70%)']),
    'milky': dict(defs=solid_defs('#E2A63A', '#2A2724', '#C4553B', '#2E6B5B', '#FBF7EE', '#F0C25A', .28, 0),
                  layers='<div class="grain"></div><div class="grain2"></div><div class="vign"></div>',
                  bg=['radial-gradient(ellipse at 50% 38%,#FBF6EC 0%,#F1E7D7 75%)', 'radial-gradient(ellipse at 50% 38%,#F8F4EA 0%,#ECE6D8 75%)',
                      'radial-gradient(ellipse at 50% 38%,#FAF3EA 0%,#F0E2D4 75%)', 'radial-gradient(ellipse at 50% 38%,#F6F5EC 0%,#E7EADB 75%)']),
    'app': dict(defs=solid_defs('#FFD25A', '#FFFFFF', '#FFFFFF', '#FFD25A', '#0E5E57', '#FFFFFF', .14, 0),
                layers='<div id="pat"></div><div class="blob" style="left:-260px;top:200px;width:700px;height:700px"></div><div class="blob" style="left:640px;top:1150px;width:620px;height:620px"></div>',
                bg=['#0E5E57']),
}

def qsize(txt):
    n = len(txt)
    return 58 if n < 60 else 52 if n < 95 else 46 if n < 130 else 41
def osize(txt):
    n = len(txt)
    return 46 if n <= 22 else 42 if n <= 26 else 38 if n <= 30 else 34

def auto_hook(cfg, theme, tk, find, L0toks, nq=2):
    """hook built from cfg['topic'] / cfg['hook_icon'] and token anchors in line 0"""
    def at(pred, default):
        try: return tk(0, find(0, pred))
        except Exception: return default
    t0 = tk(0, 0)
    ic, w, h = icon(cfg.get('hook_icon', 'q'), t0 + .3)
    sc = 1.9
    it = A(t0, f'<div class="label">{html.escape(cfg.get("topic", "ISLOMIY TEST"))}</div>', 'stamp', style='top:330px', cls='cx', d='.35')
    it += A(t0 + .2, svg(ic, round(w * sc), round(h * sc), f'0 0 {w} {h}'), 'none', style='top:480px', cls='cx')
    t2 = at(lambda x: x in ('ikkita', 'ikki'), t0 + .8)
    it += A(t2, f'<div class="chip" style="font-size:52px"><span class="mg" style="font-size:74px">{nq}</span> ta savol</div>', 'pop', style='top:850px', cls='cx')
    t3 = at(lambda x: x.startswith('topsangiz') or x.startswith('ikkalasini'), None)
    if t3 is not None:
        it += A(t3, ('<div class="mg" style="font-size:230px;line-height:1">2/2</div>' if nq == 2 else '<div class="mg" style="font-size:170px;line-height:1">«TOPDIM»</div>'), 'pop', style='top:1010px', cls='cx')
        t4 = at(lambda x: x == 'izohga', t3 + .6)
        it += A(t4, '<div class="label">IZOHGA YOZING</div>', 'stamp', style='top:1290px', cls='cx', d='.35')
    else:
        t4 = at(lambda x: x == 'javobni', t2 + .8)
        it += A(t4, '<div class="label">JAVOBNI O\'YLAB TURING</div>', 'stamp', style='top:1060px', cls='cx', d='.35')
    return it

def build(rd):
    cfg = json.load(open(f'{rd}/quiz.json'))
    theme = cfg.get('theme', 'metal')
    if theme == 'pop':
        pb, ps, pi = cfg['palette']
        TH = dict(defs=solid_defs(pi, pi, pi, pi, ps, ps, .0, 0), layers='', bg=[pb],
                  css=f':root{{--bg:{pb};--sf:{ps};--ink:{pi}}}')
    else:
        TH = THEMES[theme]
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

    secs = []
    qi = [i for i, k in enumerate(kinds) if k == 'q']
    # ---------- HOOK ----------
    s0, e0 = 0, le(0) + .3
    if 'hook' in cfg:
        items = ''.join(A(tk(0, it['k']), it['html'], it.get('a', 'pop'), style=f"top:{it['top']}px", cls='cx', d=it.get('d')) for it in cfg['hook'])
    else:
        items = auto_hook(cfg, theme, tk, find, toks(L[0]), len([k for k in kinds if k == 'q']))
    secs.append((s0, e0, items))
    # ---------- QUESTIONS ----------
    for n, li in enumerate(qi):
        q = cfg['q'][n]; ol, al = li + 1, li + 2
        lt = toks(L[li]); qs = 2 if norm(lt[0]) in ('birinchi', 'ikkinchi') else 1 if norm(lt[0]) == 'savol' else 0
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
        lab = (f'{n+1}-SAVOL · ' if len(qi) > 1 else 'SAVOL · ') + html.escape(q['cat'])
        col = rel(ls(li), f'<div class="label">{lab}</div>', 'left', style='align-self:flex-start')
        qic = ''
        if q.get('icon'):
            ic, w, h = icon(q['icon'], t_q0 + .1); hh = 165; ww = round(w * hh / h)
            qic = f'<div class="qic">{svg(ic, ww, hh, f"0 0 {w} {h}")}</div>'
        col += rel(t_q0 - .1, f'<div class="card tape qcard">{qic}<div class="serif qtx" style="font-size:{qsize(q["q"])}px">{rv_span(q["q"].split(), t_q0, t_q1 - .3)}</div></div>')
        for j, txt in enumerate(q['opts']):
            fs = osize(txt)
            base = f'<div class="tile"><div class="let">{LET[j]}</div><div class="otx" style="font-size:{fs}px">{html.escape(txt)}</div></div>'
            if j == ok:
                inner = (f'<div class="tile ok"><div class="let">{LET[j]}</div><div class="otx" style="font-size:{fs}px">{html.escape(txt)}</div>'
                         f'<div class="ck">{svg(check(6, 40, 62, t_rev + .25, E if theme != "app" else DARK, 11), 80, 80)}</div></div>')
                ov = A(t_rev, inner, 'stamp', style='inset:0', d='.35')
                if theme == 'milky':
                    ov += A(t_rev + .2, svg(P('M20 80 C10 20 300 6 600 12 C900 18 985 40 980 86 C975 150 700 168 480 166 C200 164 30 150 24 100', t_rev + .2, C, 6, .6), 1000, 170), 'none', cls='ring', style='left:-30px;top:-24px')
                if theme == 'app':
                    ov += A(t_rev - .25, '', 'ripple', cls='ripple', style='left:760px;top:61px', d='.6')
                    ov += A(t_rev + .3, '<div class="plus10">+10</div>', 'drop', style='right:-10px;top:-70px', d='.5')
            else:
                ov = A(t_rev + .1, '', 'fade', style='inset:0', cls='dim', d='.3')
                if theme == 'milky':
                    ov += f'<div class="strike wstrike" data-t="{t_rev + .15 + j * .05:.2f}" data-d=".35"></div>'
            col += rel(t_opt[j], base + ov, 'left')
        qcol = A(ls(li) - .2, f'<div class="col">{col}</div>', 'none', o=t_swap, style='left:70px;top:250px;width:940px')
        # timer 3-2-1
        pd = t_ans - t_pause0
        tm = FC(120, 120, 104, t_pause0, DARK, 'pop', o=t_ans + .1) + P(circ(120, 120, 104), t_pause0, G, 10, round(pd, 2))
        for j, dgt in enumerate('321'):
            t = t_pause0 + pd * j / 3
            tm += TX(120, 160, dgt, t, G if theme != 'milky' else S, 120, 'pop', o=(t_pause0 + pd * (j + 1) / 3) if j < 2 else t_ans + .1)
        timer = A(t_pause0, svg(tm, 200, 200, '0 0 240 240'), 'none', o=t_ans + .1, style='top:1450px', cls='cx')
        hint = A(t_pause0 + .1, '<div class="caps" style="font-size:30px">O\'ylab ko\'ring…</div>', 'fade', o=t_ans, style='top:1680px', cls='cx')
        # explanation column
        xw = q['x'].split()
        ex = rel(t_x0, f'<div class="label green">TO\'G\'RI JAVOB · {q["ok"]}</div>', 'left', style='align-self:flex-start')
        ex += rel(t_x0 + .1, f'<div class="ansbig mg">{html.escape(q["opts"][ok])}</div>', 'pop')
        if q.get('icon'):
            ic, w, h = icon(q['icon'], t_x0 + .2); hh = 190 if len(q['x']) < 170 else 130; ww = round(w * hh / h)
            ex += rel(t_x0 + .2, svg(ic, ww, hh, f'0 0 {w} {h}'), 'none')
        ex += rel(t_x0 + .3, f'<div class="card xcard"><div class="xtx">{rv_span(xw, t_x0 + .3, t_src - .2)}</div></div>', 'pop')
        ex += rel(t_src, f'<div class="chip src"><span class="caps" style="font-size:24px">MANBA</span> {html.escape(q["src"])}</div>', 'pop')
        xcol = A(t_x0, f'<div class="col">{ex}</div>', 'none', style='left:70px;top:250px;width:940px')
        extra = ''
        if theme == 'app':
            prog = f'<div class="pbar"><i style="width:{(n + 1) * 50}%"></i></div>'
            extra = A(ls(li) - .2, prog, 'fade', style='top:1840px', cls='cx')
        secs.append((ls(li) - .2, t_end + .4, qcol + timer + hint + xcol + extra))
    # ---------- TRANSITION ----------
    for li, k in enumerate(kinds):
        if k == 'trans':
            it = A(ls(li), '<div class="stamp" style="font-size:78px"><span class="t-terra">ENDI QIYINROQ</span></div>', 'stamp', style='top:700px', cls='cx', d='.35')
            it += A(ls(li) + .5, svg(''.join(P(f'M{x} 60 l40 -40 l40 40', ls(li) + .5 + j * .15, C, 9, .3) for j, x in enumerate((20, 140, 260))), 360, 80), 'none', style='top:930px', cls='cx')
            secs.append((ls(li) - .2, le(li) + .3, it))
    # ---------- CTA ----------
    ix = {k: i for i, k in enumerate(kinds)}
    li = ix['score']; t = ls(li)
    one = len(qi) == 1
    it = A(t, f'<div class="card tape" style="width:900px;text-align:center;padding:40px"><div class="serif" style="font-size:66px;line-height:1.15">{"Topdingizmi?" if one else "Nechtasini<br>topdingiz?"}</div></div>', 'pop', style='top:420px', cls='cx')
    opts_sc = ['TOPDIM', 'TOPOLMADIM'] if one else ['0/2', '1/2', '2/2']
    for j, s_ in enumerate(opts_sc):
        cls = 'mg' if j == len(opts_sc) - 1 and not one or (one and j == 0) else 'ms'
        x = (110 + j * 300) if not one else (90 + j * 450)
        it += A(t + .5 + j * .25, f'<div class="chip" style="padding:26px 40px"><span class="{cls}" style="font-size:{84 if not one else 54}px">{s_}</span></div>', 'pop', style=f'left:{x}px;top:800px')
    it += A(tk(li, find(li, lambda x: x == 'izohda')), '<div class="label">IZOHDA YOZING</div>', 'stamp', style='top:1080px', cls='cx', d='.35')
    secs.append((t - .2, le(li) + .3, it))
    li = ix['app']; t = ls(li)
    def T_(word): return tk(li, find(li, lambda x: x.startswith(word)))
    if theme == 'app':
        it = A(t, '<div class="notif"><div class="ico">Z</div><div><div class="t1">ZIKR MARAFONI · 09:30</div><div class="t2">Bugungi 5 ta savol tayyor!</div></div></div>', 'down', style='top:300px', cls='cx', d='.5')
    else:
        it = A(t, '<div class="caps" style="font-size:30px;text-align:center">Ilovada</div>', 'fade', style='top:300px', cls='cx')
        it += A(t + .2, '<div class="mg" style="font-size:96px;line-height:1;white-space:nowrap">ZIKR MARAFONI</div>', 'pop', style='top:350px', cls='cx')
    if theme == 'pop':
        rows = [('beshta', 'Har kuni 5 ta yangi savol'), ("o'n", "To'g'ri javobga +10 ball"), ('reytingda', 'Yaqinlaringiz bilan reyting'), ("to'qqiz", "9 mavzu · 2000+ savol")]
        for j, (wd, txt) in enumerate(rows):
            it += A(T_(wd), f'<div class="row"><span class="dot">{j+1}</span>{txt}</div>', 'left', style=f'left:90px;top:{560 + j * 190}px')
        secs.append((t - .2, le(li) + .3, it))
    tiles = [] if theme == 'pop' else [('beshta', '5', 'ta yangi savol<br>har kuni ertalab', 'mg'), ("o'n", '+10', 'ball har<br>to\'g\'ri javobga', 'mg'),
             ('reytingda', 'TOP', 'reytingda<br>yaqinlaringiz bilan', 'ms'), ("to'qqiz", '9', 'mavzu bo\'yicha<br>savollar', 'ms')]
    for j, (wd, big, cap, cls) in enumerate(tiles):
        x, y = 70 + (j % 2) * 480, 560 + (j // 2) * 380
        it += A(T_(wd), f'<div class="stat"><div class="{cls}" style="font-size:130px;line-height:1">{big}</div><div class="scap">{cap}</div></div>', 'pop', style=f'left:{x}px;top:{y}px')
    if theme != 'pop':
        it += A(T_('ikki'), '<div class="chip" style="font-size:44px"><span class="mc" style="font-size:72px">2000+</span> savol bazasi</div>', 'pop', style='top:1340px', cls='cx')
        secs.append((t - .2, le(li) + .3, it))
    li = ix['join']; t = ls(li)
    plus = FC(150, 150, 130, t, DARK if theme != 'app' else G, 'pop') + P(circ(150, 150, 130), t, G, 9, .6) + TX(150, 205, '+', t + .3, G if theme != 'app' else DARK, 210)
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
    BG = TH['bg']
    bgl = ''.join(f'<div class="bg" data-s="{a:.2f}" data-e="{b:.2f}" style="background:{BG[i % len(BG)]}"></div>'
                  for i, (a, b, _) in enumerate(sorted(secs)))
    sc = ''.join(f'<section class="scene" data-s="{a:.2f}" data-e="{b:.2f}">{x}</section>' for a, b, x in secs)
    ban = f'<div id="banner" data-s="0" data-e="{end:.2f}">{html.escape(cfg["banner"])}</div>'
    page = ('<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"><link rel="stylesheet" href="quiz.css">'
            '<script src="words.js"></script><script src="engine.js"></script><style>svg .a{transform-box:fill-box;transform-origin:center}'
            '.ripple{transform-origin:center}' + TH.get('css', '') + '</style>'
            '</head><body><div id="stage">' + TH['defs'] + bgl + TH['layers'] + ban + sc +
            f'<div id="sub" data-hide="{end:.2f}"><div id="subbox"></div></div></div><script src="fx.js"></script><script>window.render(0)</script></body></html>')
    open(f'{rd}/index.html', 'w').write(page)
    for f in ['engine.js', 'render.js', 'snap.js']:
        shutil.copy(f'{HERE}/{f}', f'{rd}/{f}')
    for f in ['style.css', 'quiz.css', 'fx.js']:
        shutil.copy(f'{HERE}/themes/{theme}/{f}', f'{rd}/{f}')
    for old in ['metal.js']:
        if os.path.exists(f'{rd}/{old}'): os.remove(f'{rd}/{old}')
    if not os.path.exists(f'{rd}/fonts'): shutil.copytree(f'{HERE}/../fonts', f'{rd}/fonts')
    os.makedirs(f'{rd}/snaps', exist_ok=True); os.makedirs(f'{rd}/frames', exist_ok=True)
    print(f'built {rd} [{theme}] dur={end:.1f}s')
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
