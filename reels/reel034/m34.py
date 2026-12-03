import sys; sys.path.insert(0,'/home/claude/metal')
import buildm
from buildm import *
load_words('reel34'); W=buildm.W
def gift(t,c=G):
    s=glow(100,110,90,t+.4)+F('M30 80 h140 v100 h-140z',t+.3)+P('M30 80 h140 v100 h-140z',t,c,6,.5)+P('M20 55 h160 v25 h-160z',t+.2,c,6,.4)
    s+=P('M100 55 v125',t+.4,S,6,.3)+P('M100 55 C80 20 50 30 70 55 M100 55 C120 20 150 30 130 55',t+.5,S,5,.4)
    return s  # 200x190
def knife(t):
    return P('M30 150 L150 30 C170 20 180 40 165 55 L60 160',t,S,6,.6)+P('M30 150 l-15 15 M45 165 l-15 15',t+.4,C,8,.2)+F('M30 150 L150 30 C170 20 180 40 165 55 L60 160Z',t+.3,'#2A3038')  # 200x200
def rise(t):
    s=''
    for i,x in enumerate([60,100,140]):
        s+=P(f'M{x} 230 C{x-20} 170 {x+20} 120 {x} 40',t+i*.2,G,5,.8)+FC(x,34,7,t+.8+i*.2,G)
    return glow(100,60,90,t+1.2)+s  # 200x240
h=[]
h.append(scene(-1,8.9,
  title(0.0,'Duoim nega <span class="t-terra">qabul bo‘lmayapti</span>?',top=290,fs=64),
  box(rise(0.6),(200,240),0.6,560,300,f=3),
  box(qmark(2.8,C,150),(200,200),2.8,620,220,left=720,o=5.8,f=3),
  stamp(5.92,'JAVOBSIZ QOLMAYDI',1020,72)))
icons=[(gift,(200,190),14.08,'🎁 tezda'),(chest,(220,180),16.24,'🏦 oxiratga'),(shield,(200,200),18.44,'🛡 balo qaytadi')]
row=[]
for i,(fn,vb,t,lb) in enumerate(icons):
    x=40+i*340
    row.append(box(fn(t),vb,t,600,260,left=x+10,f=2))
    row.append(chip(t+.1,lb,880,left=x,fs=30))
h.append(scene(8.9,28.8,
  title(8.96,'Har bir duoga — <span class="t-gold">3 javobdan biri</span>',caps='Imom Buxoriy · «Al-Adab al-Mufrad» · 710',top=290,fs=58),
  *row,
  chip(21.76,'💬 Sahobalar: «Unda ko‘p duo qilamiz»',1040,fs=38),
  stamp(25.76,'ALLOH UNDAN HAM KO‘PROQ BERADI',1180,46)))
h.append(scene(28.8,35.6,
  title(28.8,W(28.7,30.9,{'pichoq':'t-terra'}),top=300,fs=60),
  box(knife(29.72)+cross(40,40,120,31.2),(200,200),29.72,560,340,o=34.2,f=2),
  title(32.0,W(31.9,35.5,{'sevgani':'t-gold'}),top=960,fs=60),
  box(f'<g transform="scale(1)">{shield(34.32,G,TX(100,125,"♥",34.6,G,90))}</g>',(200,200),34.32,560,340,f=3)))
h.append(scene(35.6,50.3,
  ayah(35.66,'Baqara surasi · 216-oyat','وَعَسَىٰ أَن تَكْرَهُوا شَيْئًا وَهُوَ خَيْرٌ لَّكُمْ ۖ وَعَسَىٰ أَن تُحِبُّوا شَيْئًا وَهُوَ شَرٌّ لَّكُمْ',W(36.9,50.2,{'yaxshidir.':'t-green','yomondir.':'t-terra','biladi,':'t-gold'}),fs=46,arfs=42),
  stamp(47.26,'ALLOH BILADI',1120,84)))
h.append(scene(50.3,58.3,
  title(50.38,'Faqat bitta shart: <span class="t-gold">shoshilmang</span>',caps='Imom Buxoriy · 6340',top=290,fs=60),
  box(hourglass(51.9),(180,200),51.9,560,300,f=3),
  chip(53.02,'<span class="t-terra">✗</span> «Duo qildim, ijobat bo‘lmadi»',960,fs=40),
  chip(56.22,'<span class="t-green">✓</span> duongiz ijobat qilinadi',1090,fs=40)))
h.append(scene(58.3,65.4,
  ayah(58.38,'Baqara surasi · 186-oyat','فَإِنِّي قَرِيبٌ ۖ أُجِيبُ دَعْوَةَ الدَّاعِ إِذَا دَعَانِ',W(58.3,65.3,{'yaqinman.':'t-gold','javob':'t-green','beraman.»':'t-green'}),fs=50,arfs=50),
  box(rays(61.5),(160,160),61.5,860,320,f=3)))
row2=[box(gift(67.98),(200,190),67.98,620,240,left=60,f=2),chip(68.1,'bugun keladi',860,left=60,fs=30),
      box(shield(69.66),(200,200),69.66,610,240,left=420,f=2),chip(69.8,'balodan asraydi',860,left=385,fs=30),
      box(chest(70.7),(220,180),70.7,630,260,left=760,f=2),chip(70.8,'jannatda kutadi',860,left=740,fs=30)]
h.append(scene(65.4,72.9,
  title(65.5,W(65.4,67.0,{'yo‘qolmaydi.':'t-gold'}),top=300,fs=66),
  *row2))
extra=f'''<div class="a cx" data-t="{T('Videoni',80)}" data-a="pop" style="top:290px;display:flex;gap:22px"><div class="chip" style="font-size:34px">📌 Saqlab qo‘ying</div><div class="a chip" data-t="{T('yaqinlaringizga',80)}" data-a="pop" style="position:relative;font-size:34px">📤 Yaqinlarga yuboring</div></div>
<div class="a cx" data-t="{T('izohlarga',73)}" data-a="pop" data-o="{T('sahifamiz',73)-.2}" style="top:1250px"><div class="chip" style="font-size:42px">💬 Izohlarga <span class="t-gold" style="font-size:56px">«+»</span> qoldiring</div></div>'''
cuts=[8.9,28.8,35.6,50.3,58.3,65.4,72.9]
build('reel34','',''.join(h),cuts,('Duoim nega qabul bo‘lmayapti?',8.9,72.8),
      {'s':72.9,'tas':73.5,'zikr':T('Zikr',73),'hav':T('sahifamiz',73),'btn':T('havola',73)},extra)
