from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, subprocess, math, random
def F(q,s): return ImageFont.truetype(subprocess.check_output(["fc-match","-f","%{file}",q]).decode(),s)
A=lambda s:F("Anton",s)
W,H=540,960; BG=(6,26,30); AC=(46,230,200); WH=(255,255,255)
def keyart(w,h,seed,c1,c2):
    rng=np.random.default_rng(seed); y=np.linspace(0,1,h)[:,None,None]
    img=np.repeat(np.array(c1)*(1-y)+np.array(c2)*y,w,axis=1)
    xx,yy=np.meshgrid(np.arange(w),np.arange(h)); d=np.sqrt((xx-w*0.7)**2+(yy-h*0.3)**2)
    img=img+np.exp(-d/(w*0.35))[...,None]*np.array([90,140,130])
    im=Image.fromarray(np.clip(img+rng.normal(0,7,(h,w,1)),0,255).astype('uint8')); d=ImageDraw.Draw(im)
    # silhouette héros (placeholder du key art)
    cx=int(w*0.62); d.ellipse([cx-45,int(h*0.22),cx+45,int(h*0.22)+100],fill=(12,14,18))
    d.polygon([(cx-120,h),(cx-70,int(h*0.34)),(cx+70,int(h*0.34)),(cx+130,h)],fill=(12,14,18))
    d.polygon([(cx+60,int(h*0.4)),(cx+200,int(h*0.15)),(cx+212,int(h*0.18)),(cx+80,int(h*0.46))],fill=(170,180,190))
    return im
def fade(im,top=0.0,bot=0.0,col=BG):
    h=im.size[1]; y=(np.arange(h)/h)[:,None]*np.ones((1,im.size[0]))
    a=np.clip((y-(1-bot))/bot,0,1) if bot else 0*y
    if top: a=np.maximum(a,np.clip((top-y)/top,0,1))
    return Image.composite(Image.new("RGB",im.size,col),im,Image.fromarray((a*255).astype('uint8')))
def glowtext(base,xy,txt,font,fill,glow):
    lay=Image.new("RGBA",base.size,(0,0,0,0)); ImageDraw.Draw(lay).text(xy,txt,font=font,fill=glow+(255,))
    base.paste(lay.filter(ImageFilter.GaussianBlur(14)),(0,0),lay.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(base).text(xy,txt,font=font,fill=fill)
def header(d,y=40):
    d.text((32,y),"DAY ONE",font=A(26),fill=WH); d.line([150,y+18,330,y+18],fill=(90,120,120),width=1)
    d.rounded_rectangle([342,y+4,508,y+34],radius=15,fill=(14,50,54)); d.text((356,y+8),"@dayone.fr",font=F("Inter:bold",17),fill=AC)
def pill(d,xy,txt):
    x,y=xy; w=d.textlength(txt,font=F("Inter:bold",20))+48
    d.rounded_rectangle([x,y,x+w,y+44],radius=22,outline=AC,width=2,fill=(10,40,44)); d.ellipse([x+14,y+15,x+28,y+29],outline=AC,width=2)
    d.text((x+38,y+10),txt,font=F("Inter:bold",20),fill=WH)
# 1 annonce
a=Image.new("RGB",(W,H),BG); a.paste(fade(keyart(W,620,1,(20,60,70),(10,30,35)),top=0.15,bot=0.4),(0,0)); d=ImageDraw.Draw(a)
header(d)
d.rectangle([32,520,32+250,556],fill=AC); d.text((42,522),"NOUVEAU TRAILER",font=A(28),fill=BG)
d.text((32,578),"THE WITCHER IV",font=A(80),fill=WH)
glowtext(a,(32,680),"CIRI EST DE RETOUR",A(58),AC,AC)
d=ImageDraw.Draw(a)
d.text((32,770),"Date, plateformes, ce qu'on a vu :",font=F("Inter:semibold",24),fill=(210,225,225))
d.text((32,802),"on t'explique tout en 30 secondes.",font=F("Inter:semibold",24),fill=(210,225,225))
pill(d,(32,870),"Tu l'attends ? Dis-le en commentaire")
# 2 compte à rebours
b=Image.new("RGB",(W,H),BG); kb=keyart(W,H,7,(60,30,90),(10,20,40)); b.paste(fade(kb,top=0.2,bot=0.45),(0,0)); d=ImageDraw.Draw(b)
header(d)
d.text((32,300),"IL RESTE",font=A(64),fill=WH)
num=Image.new("RGBA",(W,300),(0,0,0,0)); ImageDraw.Draw(num).text((0,0),"58",font=A(270),fill=(255,255,255,255))
g=np.zeros((300,W,3)); t=np.linspace(0,1,300)[:,None,None]; g=np.array([255,200,60])*(1-t)+np.array([255,60,150])*t
grad=Image.fromarray(np.repeat(g,W,axis=1).astype('uint8')); b.paste(grad,(26,370),num)
d=ImageDraw.Draw(b); d.text((32,690),"JOURS",font=A(96),fill=WH)
glowtext(b,(32,800),"AVANT FABLE",A(60),AC,AC); d=ImageDraw.Draw(b)
d.text((32,880),"23 février 2027 · Xbox · PC · PS5",font=F("Inter:bold",22),fill=(210,225,225))
# 3 prochaines sorties
c=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(c); header(d)
games=[("FABLE","23 FÉV.",(90,120,60),(20,40,20)),("RE VERONICA","2027",(120,30,30),(30,10,10)),("THE WITCHER IV","2027",(40,70,110),(10,20,40))]
y=110
for i,(n,dt,c1,c2) in enumerate(games):
    band=fade(keyart(W,210,20+i,c1,c2),bot=0.0); ov=Image.new("RGB",band.size,(0,0,0))
    m=Image.fromarray((np.clip(1-np.linspace(0,1,W)*1.4,0,0.85)[None,:]*np.ones((210,1))*255).astype('uint8'))
    band=Image.composite(ov,band,m); c.paste(band,(0,y)); d=ImageDraw.Draw(c)
    d.text((32,y+60),n,font=A(56),fill=WH); d.text((32,y+136),dt,font=F("Inter:bold",22),fill=AC); y+=226
d.text((32,792),"PROCHAINES",font=A(64),fill=WH); glowtext(c,(32,862),"SORTIES 2027",A(64),AC,AC)
cv=Image.new("RGB",(3*W+160,H+130),(20,20,20)); dc=ImageDraw.Draw(cv)
for i,(im,t) in enumerate([(a,"1 — ANNONCE / TRAILER"),(b,"2 — COMPTE À REBOURS"),(c,"3 — PROCHAINES SORTIES")]):
    x=40+i*(W+40); cv.paste(im,(x,40)); dc.text((x,H+60),t,font=A(40),fill=WH)
cv.save("options_levelup.png")
