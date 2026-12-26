from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, subprocess, math, random
def F(q,s): return ImageFont.truetype(subprocess.check_output(["fc-match","-f","%{file}",q]).decode(),s)
W,H=540,960
def scene(seed,sky1,sky2,glow):
    random.seed(seed); y=np.linspace(0,1,H)[:,None,None]
    img=np.repeat(np.array(sky1)*(1-y)+np.array(sky2)*y,W,axis=1)
    xx,yy=np.meshgrid(np.arange(W),np.arange(H)); d=np.sqrt((xx-W*0.62)**2+(yy-H*0.38)**2)
    img=img+np.exp(-d/160)[...,None]*np.array(glow)
    im=Image.fromarray(np.clip(img,0,255).astype('uint8')); dr=ImageDraw.Draw(im)
    for k,(base,col) in enumerate([(0.52,(40,30,45)),(0.62,(22,18,28)),(0.74,(8,6,12))]):
        pts=[(0,H)]; x=0
        while x<=W:
            pts.append((x,H*base+math.sin(x/70+k*2+seed)*40*(k+1)+random.randint(-20,20))); x+=30
        pts.append((W,H)); dr.polygon(pts,fill=col)
    dr.ellipse([300,560,330,592],fill=(5,4,8)); dr.rectangle([296,590,334,690],fill=(5,4,8))
    n=np.random.default_rng(seed).normal(0,9,(H,W,1)); return Image.fromarray(np.clip(np.array(im)+n,0,255).astype('uint8'))
def grad(im,top,bottom):
    y=(np.arange(H)/H)[:,None]*np.ones((1,W))
    a=np.clip((y-0.45)/0.55,0,1)**1.3*bottom+np.clip((0.25-y)/0.25,0,1)*top
    return Image.composite(Image.new("RGB",(W,H),(0,0,0)),im,Image.fromarray((np.clip(a,0,1)*255).astype('uint8')))
Y=(255,214,0)
a=grad(scene(1,(30,40,90),(230,110,60),(255,170,80)),0.5,0.95); d=ImageDraw.Draw(a)
d.rectangle([32,60,40,96],fill=Y); d.text((52,62),"NOUVEAU TRAILER",font=F("Inter:bold",24),fill=(255,255,255))
d.text((32,640),"THE",font=F("Inter Display:black",44),fill=Y)
d.text((28,680),"WITCHER IV",font=F("Inter Display:black",78),fill=(255,255,255))
d.text((32,780),"Ciri revient. Et ce n'est pas joli.",font=F("Inter:semibold",27),fill=(230,230,230))
d.line([32,835,508,835],fill=(120,120,120),width=1)
for i,(l,v) in enumerate([("SORTIE","2027"),("SUR","PS5 · XBOX · PC")]):
    d.text((32+i*200,850),l,font=F("Inter:bold",18),fill=Y); d.text((32+i*200,872),v,font=F("Inter:bold",26),fill=(255,255,255))
d.text((32,925),"DAY ONE",font=F("Inter Display:black",18),fill=(255,255,255))
b=grad(scene(5,(10,30,40),(40,90,90),(80,255,220)),0.4,0.85); d=ImageDraw.Draw(b); C=(64,240,210)
for yy in range(0,H,6): d.line([0,yy,W,yy],fill=(0,0,0),width=1)
for (x,y,sx,sy) in [(24,24,1,1),(W-24,24,-1,1),(24,H-24,1,-1),(W-24,H-24,-1,-1)]:
    d.line([x,y,x+40*sx,y],fill=C,width=3); d.line([x,y,x,y+40*sy],fill=C,width=3)
d.text((44,50),"● REC   TRAILER OFFICIEL",font=F("Inter:bold",20),fill=C)
d.text((44,600),"NOUVELLE QUÊTE DÉBLOQUÉE",font=F("Inter:bold",20),fill=C)
d.text((40,632),"THE WITCHER IV",font=F("Inter Display:black",56),fill=(255,255,255))
d.text((44,710),"Objectif : tenir jusqu'en 2027",font=F("Inter:semibold",26),fill=(220,255,250))
d.text((44,780),"CHARGEMENT DE LA SORTIE",font=F("Inter:bold",18),fill=C)
d.rectangle([44,806,496,822],outline=C,width=2); d.rectangle([48,810,48+int(444*0.72),818],fill=C)
d.text((44,836),"72 %   ·   PS5 · XBOX · PC",font=F("Inter:bold",22),fill=(255,255,255))
d.text((44,900),"DAY ONE",font=F("Inter Display:black",18),fill=C)
c=scene(9,(60,20,70),(200,60,90),(255,90,140)); d=ImageDraw.Draw(c,"RGBA")
d.text((10,120),"412",font=F("Inter Display:black",250),fill=(255,255,255,70))
d.text((24,390),"JOURS AVANT LA SORTIE",font=F("Inter:bold",24),fill=(255,255,255,230))
box=(24,620,W-24,920); g=c.crop(box).filter(ImageFilter.GaussianBlur(18))
c.paste(Image.blend(g,Image.new("RGB",g.size,(20,10,25)),0.45),box[:2])
d=ImageDraw.Draw(c,"RGBA"); d.rounded_rectangle(box,radius=22,outline=(255,255,255,90),width=2); P=(255,90,140)
d.text((48,645),"TRAILER · 2027",font=F("Inter:bold",20),fill=P)
d.text((46,672),"THE WITCHER IV",font=F("Inter Display:black",56),fill=(255,255,255))
d.text((48,742),"Ciri revient. On a tout décrypté.",font=F("Inter:semibold",25),fill=(235,235,235))
d.text((48,800),"PS5 · XBOX · PC",font=F("Inter:bold",24),fill=(255,255,255)); d.text((48,862),"DAY ONE",font=F("Inter Display:black",18),fill=P)
cv=Image.new("RGB",(3*W+160,H+130),(24,24,24)); dc=ImageDraw.Draw(cv)
for i,(im,t) in enumerate([(a,"1 — CINÉMA"),(b,"2 — HUD DE JEU"),(c,"3 — COMPTE À REBOURS")]):
    x=40+i*(W+40); cv.paste(im,(x,40)); dc.text((x,H+65),t,font=F("Inter Display:black",34),fill=(255,255,255))
cv.save("options_immersif.png")
