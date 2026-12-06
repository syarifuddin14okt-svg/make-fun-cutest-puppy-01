#!/usr/bin/env python3
"""Draw one original cute puppy with PIL — supersampled, soft shading."""
from PIL import Image, ImageDraw, ImageFilter
import math, random
random.seed(7)
S=2; W=H=1024*S
img=Image.new("RGB",(W,H),(255,240,220))
d=ImageDraw.Draw(img,"RGBA")
def sc(v): return v*S
def ell(box,fill,outline=None,width=1):
    d.ellipse([sc(x) for x in box],fill=fill,outline=outline,width=sc(width))
def circ(cx,cy,r,fill): ell((cx-r,cy-r,cx+r,cy+r),fill)
def poly(pts,fill): d.polygon([(sc(x),sc(y)) for x,y in pts],fill=fill)
def line(pts,fill,width=5):
    d.line([(sc(x),sc(y)) for x,y in pts],fill=fill,width=sc(width),joint="curve")
def arc(box,a,b,fill,width=5): d.arc([sc(x) for x in box],a,b,fill=fill,width=sc(width))
def rrect(box,rad,fill): d.rounded_rectangle([sc(x) for x in box],radius=sc(rad),fill=fill)

# sky gradient peach -> mint
for y in range(H):
    t=y/H
    if t<0.62:
        u=t/0.62
        c=(int(255-45*u),int(226-10*u),int(196+34*u))
    else:
        u=(t-0.62)/0.38
        c=(int(210-70*u),int(216-20*u),int(230-90*u))
    d.line([(0,y),(W,y)],fill=c)
# sun glow
glow=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(glow)
gd.ellipse([sc(700),sc(40),sc(980),sc(320)],fill=(255,214,120,150))
img.paste(Image.alpha_composite(img.convert("RGBA"),glow.filter(ImageFilter.GaussianBlur(sc(45)))).convert("RGB"),(0,0))
d=ImageDraw.Draw(img,"RGBA")
circ(840,180,72,(255,220,130,255)); circ(840,180,58,(255,232,160,255))
# clouds
for cx,cy,s in [(170,140,1),(330,95,.7),(640,120,.8)]:
    for dx,dy,r in [(-70,10,48),(0,-18,62),(70,8,50),(0,18,55)]:
        circ(cx+dx*s,cy+dy*s,r*s,(255,255,255,225))
# distant hills + meadow
ell((-220,560,520,900),(168,216,160,255))
ell((480,540,1240,920),(150,205,150,255))
ell((-180,700,1200,1120),(126,196,128,255))
# path / soft ground shadow
ell((230,860,800,980),(105,175,112,120))
# flowers & grass (behind puppy)
cols=[(255,150,175),(255,205,90),(255,255,255),(200,170,255),(255,130,130)]
for _ in range(90):
    x=random.uniform(20,1004); y=random.uniform(730,1000); r=random.uniform(5,11)
    if 300<x<730 and y<930: continue
    c=random.choice(cols)
    for a in range(5):
        ang=a*72*math.pi/180
        circ(x+math.cos(ang)*r,y+math.sin(ang)*r,r*0.75,c+(255,))
    circ(x,y,r*0.55,(255,190,70,255))
for _ in range(160):
    x=random.uniform(10,1014); y=random.uniform(760,1020); h=random.uniform(18,42)
    line([(x,y),(x+random.uniform(-8,8),y-h)],(80,160,90,200),3)

CREAM=(255,238,205,255); CREAM2=(255,226,180,255); GOLD=(240,190,120,255)
BROWN=(165,105,65,255); DBROWN=(125,75,45,255); PINK=(255,165,175,255)
OUT=(110,70,45,255)

# tail wagging right, behind body
for i in range(28):
    t=i/27; ang=-0.4-1.5*t
    x=700+150*math.sin(t*2.2); y=820-150*t
    circ(x,y,34-10*t,GOLD)
circ(838,668,30,CREAM)
# body sitting
ell((335,610,700,930),CREAM)
ell((390,680,645,925),(255,246,224,255))  # belly
# haunches
ell((300,760,470,930),CREAM2); ell((565,760,735,930),CREAM2)
# front legs + oversized paws
rrect((425,760,500,905),36,CREAM); rrect((535,760,610,905),36,CREAM)
ell((390,875,525,955),CREAM); ell((510,875,645,955),CREAM)
for x in (435,470,555,590):
    line([(x,908),(x,928)],(205,160,120,255),4)
for cx in (458,578):
    ell((cx-22,905,cx+22,940),(255,190,190,220))
# chest fluff zigzag
poly([(430,640),(470,700),(505,650),(540,705),(575,650),(605,640),(580,740),(520,770),(455,740)],(255,250,235,255))

# floppy ears (behind head) — layered teardrops
def ear(cx,flip):
    for i in range(40):
        t=i/39
        x=cx+flip*(30*math.sin(t*2.4)+55*t)
        y=300+300*t
        r=88-38*t
        circ(x,y,r,BROWN)
    for i in range(30):
        t=i/29
        x=cx+flip*(18*math.sin(t*2.4)+38*t)
        y=340+230*t
        circ(x,y,52-24*t,(205,145,95,255))
ear(330,-1); ear(700,1)

# head — big round
ell((285,205,745,675),CREAM)
# soft shading sides
sh=Image.new("RGBA",(W,H),(0,0,0,0)); sd=ImageDraw.Draw(sh)
sd.ellipse([sc(285),sc(205),sc(745),sc(675)],fill=(240,190,130,70))
sh=sh.filter(ImageFilter.GaussianBlur(sc(28)))
# keep shading only near edges by masking center out roughly via paste with offset alpha is fine
img.paste(Image.alpha_composite(img.convert("RGBA"),sh).convert("RGB"),(0,0))
d=ImageDraw.Draw(img,"RGBA")
ell((320,230,710,650),CREAM)
# forehead spot patch over left eye area (viewer left)
ell((330,235,520,430),(242,196,135,255))
ell((355,250,500,410),(248,208,150,255))
# muzzle
ell((405,470,630,650),(255,250,238,255))
# blush
for cx in (375,655):
    for r,a in [(46,70),(34,90),(22,110)]:
        ell((cx-r,500-r*0.55,cx+r,500+r*0.55),(255,150,160,a))
# eyes — huge, glossy
for cx in (425,610):
    ell((cx-52,360,cx+52,490),(62,38,28,255))
    ell((cx-44,368,cx+44,482),(88,52,34,255))
    ell((cx-36,378,cx+36,472),(45,26,20,255))
    circ(cx-16,402,17,(255,255,255,255))
    circ(cx+18,442,9,(255,255,255,235))
    circ(cx+8,392,6,(255,240,210,255))
    # upper lash line
    arc((cx-56,352,cx+56,492),185,355,(80,48,30,255),9)
    # brow dot / brow
    arc((cx-38,318,cx+38,368),200,340,(170,115,70,255),8)
# nose heart-ish
ell((472,478,563,545),(70,42,38,255))
ell((485,486,535,518),(105,68,62,255))
circ(500,498,10,(255,255,255,220))
# mouth + tongue out
arc((455,520,520,585),10,150,OUT,7)
arc((515,520,580,585),30,170,OUT,7)
rrect((488,552,548,640),28,(255,140,155,255))
line([(518,575),(518,622)],(230,105,125,255),6)
ell((498,560,538,590),(255,175,185,255))
# freckles
for x,y in [(445,535),(465,548),(580,535),(562,550)]:
    circ(x,y,5,(205,155,110,255))
# head tuft
for cx,cy,r in [(465,225,34),(512,205,40),(558,225,34)]:
    circ(cx,cy,r,GOLD)
circ(512,232,42,CREAM)
# collar + heart tag
arc((380,590,655,730),15,165,(240,95,115,255),30)
# heart
hx,hy=518,700
circ(hx-16,hy-8,18,(255,205,80,255)); circ(hx+16,hy-8,18,(255,205,80,255))
poly([(hx-32,hy),(hx+32,hy),(hx,hy+42)],(255,205,80,255))
circ(hx-10,hy-12,6,(255,240,190,255))

# butterfly near right ear
bx,by=790,300
for dx,dy,rx,ry,c in [(-38,-24,42,28,(170,150,255)),(38,-24,42,28,(170,150,255)),(-32,22,34,24,(255,170,205)),(32,22,34,24,(255,170,205))]:
    ell((bx+dx-rx,by+dy-ry,bx+dx+rx,by+dy+ry),c+(240,))
rrect((bx-7,by-34,bx+7,by+38),7,(90,65,90,255))
circ(bx,by-40,11,(90,65,90,255))
line([(bx-4,by-48),(bx-26,by-72)],(90,65,90,255),4)
line([(bx+4,by-48),(bx+26,by-72)],(90,65,90,255),4)
# sparkles / hearts floating
for x,y,s in [(205,420,1),(825,500,.8),(250,600,.7)]:
    circ(x-12*s,y-6*s,14*s,(255,150,170,220)); circ(x+12*s,y-6*s,14*s,(255,150,170,220))
    poly([(x-24*s,y),(x+24*s,y),(x,y+34*s)],(255,150,170,220))
for x,y in [(150,300),(880,430),(120,520)]:
    poly([(x,y-22),(x+6,y-6),(x+22,y),(x+6,y+6),(x,y+22),(x-6,y+6),(x-22,y),(x-6,y-6)],(255,215,110,230))
# foreground flowers bottom corners
for x,y,r in [(90,950,20),(170,985,16),(930,955,20),(850,990,15)]:
    for a in range(6):
        ang=a*60*math.pi/180
        circ(x+math.cos(ang)*r,y+math.sin(ang)*r,r*0.8,(255,170,195,255))
    circ(x,y,r*0.6,(255,205,90,255))

img=img.resize((1024,1024),Image.LANCZOS)
img.save("entry.png",optimize=True)
print("saved entry.png",img.size)
