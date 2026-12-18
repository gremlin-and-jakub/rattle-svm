"""OPUS GENESIS / RATTLE-SVM. Original deterministic code print.

Python 3.11, pillow, numpy and opencv-python. Supply a monospaced TTF via
--font if Consolas is unavailable. No images, downloads or input programs.
"""
import argparse
import math
import random
from pathlib import Path
import cv2 as cv
import numpy as np
from PIL import Image, ImageFont, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument('--out', type=Path, default=Path('rattle-svm-opus-genesis.png'))
ap.add_argument('--font', default='C:/Windows/Fonts/consolab.ttf' if
                Path('C:/Windows/Fonts/consolab.ttf').exists() else 'DejaVuSansMono.ttf')
args = ap.parse_args()
S = 2
W,H = 1280*S,640*S
rnd=random.Random(0x0B07_1795)
rng=np.random.default_rng(19264)
Y,X = np.meshgrid(np.arange(H,dtype=np.float32)/S-230,
                  np.arange(W,dtype=np.float32)/S-640,indexing='ij')
U=np.abs(X)
def unit(t):
    return np.clip(t,0,1)
def exp(t):
    return np.exp(-t*t)
def ink(field, color):
    return field[...,None]*np.array(color,np.float32)
def pixel(x,y):
    return (int((x+640)*S),int((y+230)*S))
def pts(x,y):
    return np.int32(np.c_[x+640,y+230]*S)
def line(im,x,y,col,thick=1):
    cv.polylines(im,[pts(x,y)],False,col,thick,cv.LINE_AA)
def star(im,x,y,n,col):
    cv.line(im,pixel(x-n,y),pixel(x+n,y),col,1,cv.LINE_AA)
    cv.line(im,pixel(x,y-n),pixel(x,y+n),col,1,cv.LINE_AA)

# The byte stream behind the engraving. Each slot has eight bytes.
# mov64 r0,5 | sub64 r0,2 | exit. Also include the Phase 0 instruction set.
program="b700000005000000 1700000002000000 9500000000000000".upper()
ops="07 0F 17 1F B7 BF 05 15 1D 55 5D 79 7B 95"
assembly=("MOV64 R0, 5    SUB64 R0, 2    EXIT    "
          "LDXDW R1, [R10-8]    ADD64 R0, R1    STXDW [R10-8], R0    "
          "JEQ R0, R1, +1    JNE R0, 0, -2    JA +1    ")
def typeset(size):
    paper=Image.new("L",(W,H))
    d=ImageDraw.Draw(paper)
    font=ImageFont.truetype(args.font,round(size*S))
    for i in range(0,H,int((size+1.5)*S)):
        row=rnd.choice([program,ops,assembly,program,ops])
        d.text((-rnd.randint(0,460),i-3), (row+"  ")*15, 248,font)
    return np.float32(paper)/255
glyph=typeset(7.4)
# Curved arrays of individually scored metal nibs. The two sides share
# one profile, but the specular grain comes from the disassembly mask.
nibs=np.zeros((H,W,3),np.uint8)
t=np.linspace(0,1,140,dtype=np.float32)
for side in (-1,1):
    for layer in range(3):
        cuts=[0,0.062,0.105,0.151,0.223,0.264,0.344,0.39,0.463,0.51,0.56,
              0.64,0.697,0.74,0.79,0.85,0.88,0.92,0.97,1.]
        for j in range(len(cuts)-2,-1,-1):
            u=(cuts[j]+cuts[j+1])/2
            width=350*(cuts[j+1]-cuts[j])*.9+3
            start=340*u
            sky=(side<0)
            length=rnd.uniform(.32,.8)+(.48 if j%3==1 else 0)
            if layer==0: length*=1.63
            if layer==2: length*=.73
            sweep=(27+u*283)*length
            rise=(83+72*(1-u)+58*u*u)*length*(1 if sky else .62)
            if sky and j%4==2:
                sweep*=1.4
            if not sky:
                rise+=17*np.sin(9*u)
            x=start+sweep*(.42*t+.58*t*t)
            y=side*(98*(1-u**1.48)-19+rise*t**1.14)-42*u**2
            y+=side*(17+20*u)*np.sin(t*math.pi)
            w=width*(1-t)**1.22*(1+.55*np.sin(math.pi*t))
            dx,dy=np.gradient(x),np.gradient(y)
            den=np.hypot(dx,dy)
            nx,ny=-dy/den,dx/den
            col=rnd.choice([(169,213,220),(209,222,219),(107,166,179),
                            (225,228,218),(112,171,180)])
            gain=(.71,1,.87)[layer]*rnd.uniform(.65,1.2)
            def face(a,b):
                ax=x+nx*w*a
                ay=y+ny*w*a
                bx=x+nx*w*b
                by=y+ny*w*b
                return pts(np.r_[ax,bx[::-1]],np.r_[ay,by[::-1]])
            for a,b,l in [(-1,1,.022),(-.99,-.9,.66),(-.9,-.63,.22),(-.66,-.25,.08),
                          (-.25,-.2,.88),(-.18,.3,.32),(.3,.5,.11),(.88,1,.26)]:
                cv.fillPoly(nibs,[face(a,b)],tuple(c*l*gain for c in col),cv.LINE_AA)
            for k in range(19):
                z=rnd.uniform(-1,1)
                m=rnd.randint(54,139)
                a=rnd.randint(0,m-10)
                sl=slice(a,m)
                intensity=rnd.choice([.05,.08,.15,.45,.84])
                line(nibs,(x+nx*w*z)[sl],(y+ny*w*z)[sl],tuple(c*gain*intensity for c in col))
            line(nibs,x+nx*w*.88,y+ny*w*.88,(126*gain,157*gain,167*gain))
            if j%3==1:
                line(nibs,x-nx*w*.84,y-ny*w*.84,(241,173,65),2)

# Curved, pulled-back brow and cheek vanes.
for k in range(24):
    upper=k%2==0
    i=k//2
    extent=rnd.uniform(380,725)
    x=50+t*extent
    y=(1 if not upper else -1)*(117-3.6*i)*(1-(x/332)**1.6)
    y-=44*(x/332)**2
    if upper:
        y-=np.maximum(0,x-245)**1.55*.039
    else:
        y+=np.maximum(0,x-230)**1.7*.031
    y+=np.sin(t*4.3+i)*t*18
    width=rnd.uniform(1,8)*unit(np.sin(t*math.pi))**.8
    p=pts(np.r_[x,x[::-1]],np.r_[y-width,(y+width)[::-1]])
    cv.fillPoly(nibs,[p],(2,9,13),cv.LINE_AA)
    line(nibs,x,y-width,rnd.choice([(66,98,109),(223,235,225),(247,168,50),
                                    (160,190,193)]),rnd.choice([1,1,2,3]))
    line(nibs,x,y+width,(47,79,86))
nibs[:,:W//2]=nibs[:,W//2:][:,::-1]
r=np.hypot(X,Y)
a=np.arctan2(Y,X)
space=ink(np.ones_like(X),(3,6,10))+ink(exp(r/244),(12,37,44))
space+=ink(glyph*(.075+.31*exp(Y/150)),(43,84,96))
# Refract the rows along the curvature of the mask.
warped=cv.remap(glyph, (X+640)*S,(230+Y+np.sign(Y)*np.abs(X/97)**2*1.22)*S,cv.INTER_LINEAR,borderMode=cv.BORDER_WRAP)
im=space+np.float32(nibs)*(.52+1.58*warped[...,None])
del nibs
# Shape of the eyelid, and radiating inner membranes.
h0=109*(1-(U/339)**1.6)
slant=39*(U/339)**2
d=np.abs(Y+slant)-h0
brow=exp((d-9)/18)
rib=(np.sin(d*1.12+np.sin(U*.035)*2)+1)**3*.125
im+=ink(brow*(.07+.54*rib+warped*.73),(148,181,180))
socket=ink(.09+exp((r-137)/73)*(.48+glyph*.34),(8,21,27))
lines=(np.sin(310*a+np.sin(r*.042)*3)+1)*.5
socket+=ink(exp((r-152)/91)*(.08+warped*.95)*lines**3,(148,186,189))
socket+=ink(exp((d+10)/14)*(.24+.18*np.cos(d*2)),(69,109,124))
socket+=ink(exp((d+5)/1.3),(239,211,136))
vis=unit(.5-d)
im=im*(1-vis[...,None])+socket*vis[...,None]
im+=ink(exp(d/1.3)+.18*exp(d/7),(245,228,175))
# Annular fibers and a slit pupil.
phi=a+.038*np.sin(r*.066+np.sin(13*a)*.8)+.009*np.cos(21*a+r*.01)
fib=np.zeros_like(X)
for n,w in [(43,.38),(118,.3),(237,.18),(352,.16),(619,.16)]:
    fib+=w*(.5+.5*np.cos(n*phi+np.sin(a*17+n)*3+r*.017*n**.26))**3
iris=ink((.13+fib*1.5+glyph*.33)*(.32+exp((r-60)/28)),(198,89,12))
iris+=ink(exp((r-81-8*fib)/19)*(.05+.87*fib+glyph*.2),(138,198,173))
iris+=ink(exp((r-96)/1.6)+.3*exp((r-94)/5),(255,211,103))
iris+=ink(exp((r-44-10*fib)/8)*(.25+fib),(229,134,37))
iris+=ink(exp((r-103)/.45)+exp((r-112)/.6)*.6,(252,214,151))
p=U-25*unit(1-(Y/81)**2)**1.7
iris+=ink(exp((p-5)/4)*.87,(255,213,95))
iris+=ink(exp((p-3)/1.2),(255,255,203))
iris*=unit(p*.73+.02+np.maximum(np.abs(Y)-81,0))[...,None]
iris+=ink(exp(X/1.3)*exp(Y/41),(245,161,38))
mask=unit(115-r)*vis
im=im*(1-mask[...,None])+iris*mask[...,None]
del mask,socket,iris,vis
# The program trace enters in gold, converges through the pupil, then fans out.
wire=np.zeros((H,W,3),np.uint8)
s=np.linspace(-644,644,2400)
b=np.abs(s)
for k in range(18):
    q=rnd.uniform(-1,1)
    wave=np.sign(s)*(b/640)**1.3*(np.sin(.011*b+q*.5)*52+q*26)
    trace=wave+np.sin(s*.031+q*3)*np.minimum(1,b/400)*6
    line(wire,s,trace,(113,53,11),1)
    if k in (3,7,15):
        line(wire,s,trace,(240,146,29),2)
        for j in range(35):
            j=rnd.randrange(len(s))
            star(wire,s[j],trace[j],rnd.uniform(.7,3.5),(255,214,136))
for j in range(1800):
    x=rnd.uniform(-638,638)
    y=rnd.gauss(0,86)
    if abs(x)>118 and -218<y<183:
        v=rnd.random()**4
        color=rnd.choice([(222,150,57),(147,179,189)])
        cv.line(wire,pixel(x,y),pixel(x+rnd.random()*4,y),tuple(k*v for k in color),
                rnd.choice([1,2]),cv.LINE_AA)
# Dotted paths and a quiet, readable byte register.
for sign in [-1,1]:
    for k in range(4):
        xx=np.linspace(50,634,1280)
        yy=-166+(-48+k*12)*np.cos((xx/560)**1.1*np.pi)
        yy+=np.sin(xx*.015)*6
        line(wire,xx*sign,yy,(15,28,29))
        for idx in range(k*3,1260,5+k):
            tone=rnd.random()**2
            spot=pixel(xx[idx]*sign,yy[idx])
            cv.circle(wire,spot,2 if idx%7==1 else 1,(87*tone,169*tone,187*tone),-1)
    for off in (0,1):
        x0=sign*430
        dx=sign*210
        for j in range(200):
            fx=rnd.random()
            px=x0+fx*dx
            py=(1 if off else -1)*(80+fx*37)+rnd.normalvariate(0,18)
            l=rnd.random()**4
            star(wire,px,py,rnd.uniform(.5,2.4),(128*l,212*l,227*l))

im+=wire*1.22
del wire
im+=ink(exp(Y/.7)*exp(X/295),(247,149,35))
im+=ink(exp(X/3)*exp(Y/3)*1.5,(255,250,214))
im+=ink(exp(Y/1.3)*exp(X/39),(238,152,52))
fade=unit((203-Y)/68)*unit((Y+250)/65)
im=im*fade[...,None]+(1-fade[...,None])*space*.68
# Photographic halation, no pasted elements.
hot=np.maximum(im-120,0)
for blur,gain in [(2.5,.27),(8,.26),(30,.27)]:
    small=cv.resize(hot,(W//4,H//4),interpolation=cv.INTER_AREA)
    im+=gain*cv.resize(cv.GaussianBlur(small,(0,0),blur*S/4),(W,H))
im+=rng.normal(0,1.6,(H,W,1)).astype(np.float32)
im=np.uint8(np.clip(im,0,255))
# The display type is an original polygon alphabet on a 100 by 82 grid.
forms={
'R': [[(0,0),(86,0),(99,13),(99,43),(83,55),(103,82),(72,82),(53,56),(26,56),(26,82),(0,82)],
      [(26,18),(70,18),(74,22),(74,34),(70,38),(26,38)]],
'A': [[(0,82),(36,0),(72,0),(109,82),(80,82),(74,67),(34,67),(28,82)],
      [(41,49),(54,18),(67,49)]],
'T': [[(0,0),(98,0),(98,20),(62,20),(62,82),(36,82),(36,20),(0,20)]],
'L': [[(0,0),(26,0),(26,62),(91,62),(91,82),(0,82)]],
'E': [[(0,0),(96,0),(96,18),(26,18),(26,32),(88,32),(88,49),(26,49),(26,64),(96,64),(96,82),(0,82)]],
'-': [[(0,33),(48,33),(48,50),(0,50)]],
'S': [[(13,0),(97,0),(97,18),(28,18),(24,22),(24,29),(28,32),(83,32),(98,46),(98,68),(84,82),(0,82),(0,64),(70,64),(74,61),(74,53),(70,50),(14,50),(0,37),(0,13)]],
'V': [[(0,0),(29,0),(54,62),(79,0),(108,0),(72,82),(36,82)]],
'M': [[(0,82),(0,0),(35,0),(60,43),(85,0),(120,0),(120,82),(95,82),(95,31),(70,72),(50,72),(25,31),(25,82)]],
}
name="RATTLE-SVM"
margins=[7,-1,7,8,9,14,14,7,7,0]
widths=[max(x for x,y in forms[k][0])+m for k,m in zip(name,margins)]
scale=.94
x=(1280-sum(widths)*scale)/2
for k,advance in zip(name,widths):
    for idx,polygon in enumerate(forms[k]):
        col=(245,166,47) if k=='-' else (222,232,227)
        px=np.int32([(round((x+u*scale)*S),round((443+v*.875)*S)) for u,v in polygon])
        cv.fillPoly(im,[px],col if idx==0 else (2,6,9),cv.LINE_AA)
    x+=advance*scale
card=Image.fromarray(im)
draw=ImageDraw.Draw(card)
def label(x,y,title,size,spacing,color):
    font=ImageFont.truetype(args.font,int(size*S))
    advance=font.getlength('A')+spacing*S
    x=x*S-(len(title)-1)*advance*.5
    for ch in title:
        draw.text((round(x),y*S),ch,font=font,anchor='mm',fill=color)
        x+=advance
label(640,564,'OPUS GENESIS',23,9,(255,187,77))
for sgn in [-1,1]:
    draw.line(((640+sgn*151)*S,564*S,(640+sgn*351)*S,564*S),fill=(140,96,35),width=2)
    draw.rectangle(((640+sgn*160)*S-3,564*S-3,(640+sgn*160)*S+3,564*S+3),fill=(255,201,85))
label(213,565,'B700000005000000',11,1.3,(113,152,157))
label(1067,565,'9500000000000000',11,1.3,(113,152,157))
card=card.resize((1280,640),Image.Resampling.LANCZOS)
card.save(args.out,optimize=True)
if args.out.stat().st_size>=1_000_000:
    card.quantize(256,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).save(args.out,optimize=True)
