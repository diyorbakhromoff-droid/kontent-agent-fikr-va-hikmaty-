# Theme-neutral line icons for quiz videos. Colours come from the theme's DEFS (url(#gG) etc.).
# icon(name, t) -> (svg_inner, vb_w, vb_h)
import math
from mdraw import P, F, FC, TX, G, S, E, C, DARK, circ, spark, glow
import mdraw

def _stars11(t):
    s = F('M118 40 A46 46 0 1 0 118 132 A32 46 0 0 1 118 40Z', t + .3, G) + P('M118 40 A46 46 0 1 0 118 132 A32 46 0 0 1 118 40Z', t, G, 5, .5)
    s += FC(215, 86, 30, t + .4, G, 'pop') + P(circ(215, 86, 30), t + .3, G, 5, .4)
    for i in range(8):
        a = i * math.pi / 4; s += P(f'M{215+40*math.cos(a):.0f} {86+40*math.sin(a):.0f} L{215+52*math.cos(a):.0f} {86+52*math.sin(a):.0f}', t + .5 + i * .03, G, 4, .12)
    for i in range(11):
        a = math.pi * (1.05 + .9 * i / 10); x = 160 + 150 * math.cos(a) * 1.0; y = 205 + 150 * math.sin(a) * .95
        s += spark(round(x), round(y), 9, t + .7 + i * .07, S, 4)
    return s, 320, 230
def _wheat(t):
    s = P('M100 200 C100 150 100 100 100 30', t, G, 6, .5)
    for i in range(5):
        y = 50 + i * 28
        s += F(f'M100 {y+18} C78 {y+12} 72 {y-6} 80 {y-16} C94 {y-8} 100 {y+4} 100 {y+18}Z', t + .4 + i * .08, G, .9)
        s += F(f'M100 {y+18} C122 {y+12} 128 {y-6} 120 {y-16} C106 {y-8} 100 {y+4} 100 {y+18}Z', t + .45 + i * .08, G, .9)
    s += F('M100 32 C92 22 94 8 100 0 C106 8 108 22 100 32Z', t + .8, G)
    return s, 200, 210
def _paw(t):
    s = F('M100 180 C60 180 45 150 60 125 C75 100 125 100 140 125 C155 150 140 180 100 180Z', t + .3, G) + P('M100 180 C60 180 45 150 60 125 C75 100 125 100 140 125 C155 150 140 180 100 180Z', t, S, 5, .5)
    for i, (x, y) in enumerate([(45, 85), (80, 55), (120, 55), (155, 85)]):
        s += FC(x, y, 20, t + .4 + i * .1, G, 'pop')
    return s, 200, 200
def _drop(t):
    d = 'M100 20 C100 20 40 95 40 135 A60 60 0 0 0 160 135 C160 95 100 20 100 20Z'
    return F(d, t + .3) + P(d, t, S, 6, .6) + P('M70 140 C70 160 85 172 100 174', t + .6, G, 6, .3), 200, 210
def _cave(t):
    s = F('M10 200 L80 60 L120 100 L150 50 L230 200Z', t + .3) + P('M10 200 L80 60 L120 100 L150 50 L230 200Z', t, S, 6, .7)
    s += F('M90 200 L90 160 A30 30 0 0 1 150 160 L150 200Z', t + .6, G, .9) + P('M90 200 L90 160 A30 30 0 0 1 150 160 L150 200', t + .5, G, 5, .4)
    return s, 240, 210
def _fish(t):
    d = 'M30 100 C70 40 150 40 190 100 C150 160 70 160 30 100Z'
    s = F(d, t + .3) + P(d, t, S, 6, .6) + P('M190 100 L230 65 L230 135 Z', t + .4, S, 6, .4) + FC(70, 90, 8, t + .6, G, 'pop')
    s += P('M110 70 C125 90 125 110 110 130', t + .6, G, 4, .3)
    for i in range(3): s += P(f'M{30-i*4} {60-i*22} a8 8 0 1 0 1 0', t + .8 + i * .1, G, 4, .2)
    return s, 240, 200
def _leaf(t):
    d = 'M100 190 C30 150 20 70 100 10 C180 70 170 150 100 190Z'
    s = F(d, t + .3, G, .9) + P(d, t, S, 5, .6) + P('M100 190 L100 30', t + .5, S, 4, .4)
    for i in range(4):
        y = 60 + i * 30; s += P(f'M100 {y+20} L{60+i*3} {y}', t + .6 + i * .07, S, 3, .2) + P(f'M100 {y+20} L{140-i*3} {y}', t + .62 + i * .07, S, 3, .2)
    return s, 200, 200
def _bubble(t):
    d = 'M30 30 h180 a20 20 0 0 1 20 20 v90 a20 20 0 0 1 -20 20 h-120 l-40 34 l6 -34 h-26 a20 20 0 0 1 -20 -20 v-90 a20 20 0 0 1 20 -20z'
    s = F(d, t + .3) + P(d, t, S, 6, .7)
    for i in range(3): s += FC(80 + i * 40, 95, 11, t + .6 + i * .12, G, 'pop')
    return s, 250, 200
def _ship(t):
    s = F('M20 130 L220 130 L190 180 L50 180Z', t + .3) + P('M20 130 L220 130 L190 180 L50 180Z', t, S, 6, .5)
    s += P('M120 130 L120 20', t + .3, S, 6, .3) + F('M124 26 L124 118 L196 118Z', t + .5, G, .9) + P('M124 26 L124 118 L196 118Z', t + .45, G, 5, .4)
    for i in range(3): s += P(f'M{10+i*80} 200 q20 -12 40 0 t40 0', t + .7 + i * .1, G, 4, .3)
    return s, 240, 210
def _mountain(t):
    s = F('M10 190 L95 40 L135 100 L165 60 L240 190Z', t + .3) + P('M10 190 L95 40 L135 100 L165 60 L240 190Z', t, S, 6, .7)
    s += P('M70 85 L95 40 L118 80 L102 74 L88 88 Z', t + .6, G, 4, .3)
    for i in range(3): s += P(f'M{40+i*70} 205 l20 -8 l20 8', t + .8 + i * .08, G, 4, .2)
    return s, 250, 215
def _palm(t):
    s = P('M120 200 C115 150 110 110 118 70', t, S, 8, .5)
    for a in (-150, -110, -60, -20, 20):
        r = math.radians(a); x = 118 + 90 * math.cos(r); y = 70 + 60 * math.sin(r) + 30
        s += P(f'M118 70 Q{118+50*math.cos(r):.0f} {70+50*math.sin(r)-10:.0f} {x:.0f} {y:.0f}', t + .4 + (a + 150) / 600, G, 7, .35)
    for i, (x, y) in enumerate([(108, 86), (126, 88), (117, 98)]): s += FC(x, y, 8, t + .9 + i * .08, G, 'pop')
    s += P('M40 205 C90 195 150 195 200 205', t + .3, S, 5, .4)
    return s, 240, 215
def _cradle(t):
    s = F('M50 80 h140 v40 a70 50 0 0 1 -140 0z', t + .3) + P('M50 80 h140 v40 a70 50 0 0 1 -140 0z', t, S, 6, .6)
    s += P('M30 190 C80 160 160 160 210 190', t + .4, G, 6, .4) + P('M80 150 L70 175 M160 150 L170 175', t + .5, S, 5, .2)
    s += P('M50 80 C50 30 120 20 150 40', t + .5, S, 5, .4) + spark(190, 40, 12, t + .8, G)
    return s, 240, 200
def _crescent(t):
    s = F('M140 20 A80 80 0 1 0 140 180 A58 80 0 0 1 140 20Z', t + .3, G, .95) + P('M140 20 A80 80 0 1 0 140 180 A58 80 0 0 1 140 20Z', t, G, 5, .6)
    s += spark(170, 70, 14, t + .7, S)
    return s, 220, 200
def _scroll(t):
    s = F('M50 30 h120 v150 h-120z', t + .3) + P('M40 30 h140 M40 180 h140', t, S, 8, .3) + P('M50 30 v150 M170 30 v150', t + .2, S, 5, .4)
    for i in range(5): s += P(f'M70 {60+i*24} h{80 - (i%2)*24}', t + .5 + i * .08, G, 5, .2)
    s += P('M150 150 L200 90', t + .9, G, 6, .25)
    return s, 220, 210
def _fig(t):
    d = 'M100 40 C150 60 170 120 150 160 C135 190 65 190 50 160 C30 120 50 60 100 40Z'
    s = F(d, t + .3, G, .9) + P(d, t, S, 6, .6) + P('M100 40 L100 15', t + .4, S, 6, .2)
    s += P('M100 22 C120 0 150 5 160 15 C140 30 115 30 100 22Z', t + .5, S, 4, .3)
    for i in range(5): s += FC(80 + (i % 3) * 20, 115 + (i // 3) * 26, 4, t + .7 + i * .05, S, 'pop')
    return s, 200, 200
def _sandal(t):
    d = 'M70 20 C110 15 130 50 125 100 C120 150 125 190 95 195 C60 200 55 160 55 120 C55 70 40 25 70 20Z'
    s = F(d, t + .3) + P(d, t, S, 6, .6) + P('M55 85 C80 70 110 70 128 85', t + .5, G, 8, .3) + P('M60 140 C80 130 105 130 124 140', t + .6, G, 8, .3)
    return s, 180, 210
def _minaret(t):
    s = F('M80 200 V70 h40 V200z', t + .3) + P('M80 200 V70 h40 V200 M70 70 h60 M70 120 h60', t, S, 6, .6)
    s += P('M80 70 C80 40 120 40 120 70', t + .4, S, 6, .3) + P('M100 40 V20', t + .5, G, 5, .2) + F('M108 0 a12 12 0 1 0 0 20 a9 9 0 1 1 0 -20z', t + .6, G)
    for i, r in enumerate((40, 65, 90)): s += P(f'M{140} {110-r*.5:.0f} A{r} {r} 0 0 1 {140} {110+r*.5:.0f}', t + .8 + i * .15, G, 4, .3)
    return s, 240, 210
def _moon_split(t):
    s = F('M100 30 A70 70 0 0 0 100 170Z', t + .3, G, .95) + P('M100 30 A70 70 0 0 0 100 170Z', t, G, 5, .5)
    s += F('M130 30 A70 70 0 0 1 130 170Z', t + .5, G, .95) + P('M130 30 A70 70 0 0 1 130 170Z', t + .2, G, 5, .5)
    for x, y in [(30, 40), (210, 60), (200, 170)]: s += spark(x, y, 9, t + .7, S)
    return s, 230, 200
def _camel(t):
    s = P('M30 170 C40 120 70 110 90 120 C100 80 130 80 140 115 C150 100 165 100 170 115 L190 60 L215 62', t, S, 6, .8)
    s += P('M215 62 L205 78 M170 115 C175 150 165 165 150 170 L40 170', t + .5, S, 6, .5) + P('M10 185 h220', t + .6, G, 6, .3)
    s += FC(203, 66, 4, t + .8, S, 'pop')
    return s, 230, 200
def _dome(t): return mdraw.crescent_dome(t), 200, 170
def _heart(t):
    d = 'M100 168 C40 126 10 92 10 58 C10 30 32 12 58 12 C78 12 92 24 100 40 C108 24 122 12 142 12 C168 12 190 30 190 58 C190 92 160 126 100 168Z'
    return F(d, t + .4, G, .9) + P(d, t, S, 6, .8) + P('M52 46 C44 52 40 62 42 72', t + .9, S, 5, .3), 200, 180
def _hourglass(t): return mdraw.hourglass(t), 180, 200
def _book(t): return mdraw.book(t), 200, 170
def _flame(t): return mdraw.flame(t), 140, 180
def _web(t): return mdraw.web(t), 200, 200
def _staff(t): return mdraw.staff(t), 200, 240
def _q(t): return mdraw.qmark(t), 200, 200

ICONS = {k[1:]: v for k, v in globals().items() if k.startswith('_') and callable(v) and not k.startswith('__')}
def icon(name, t):
    return ICONS.get(name, _q)(t)
