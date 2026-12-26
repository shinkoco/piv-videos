exec(open("mk2.py").read().split("# 1 annonce")[0])
def ctext(d,y,t,font,fill): w=d.textlength(t,font=font); d.text(((W-w)/2,y),t,font=font,fill=fill)
def cglow(im,y,t,font,col):
    w=ImageDraw.Draw(im).textlength(t,font=font); glowtext(im,((W-w)/2,y),t,font,col,col)
def head(d,y=36):
    ctext(d,y,"DAY ONE",A(24),WH); d.line([60,y+56,W-60,y+56],fill=(40,90,90))
    t="@dayone.fr"; w=d.textlength(t,font=F("Inter:bold",15))+24; d.rounded_rectangle([(W-w)/2,y+44,(W+w)/2,y+68],radius=12,fill=(8,40,44),outline=AC); ctext(d,y+47,t,F("Inter:bold",15),AC)
def cpill(d,y,t):
    f=F("Inter:bold",19); w=d.textlength(t,font=f)+56; x=(W-w)/2
    d.rounded_rectangle([x,y,x+w,y+42],radius=21,fill=(8,40,44),outline=AC,width=2); d.polygon([(x+16,y+13),(x+16,y+29),(x+30,y+21)],fill=AC); d.text((x+40,y+10),t,font=f,fill=WH)
def motif(d):  # notre signature : chevrons « play » au lieu de leurs cœurs pixel
    for (x,y,s) in [(28,250,26),(W-60,420,34),(40,700,20),(W-52,820,24)]:
        d.polygon([(x,y),(x,y+s),(x+s*0.8,y+s/2)],outline=AC,width=3)
def frame(im,y0,y1,r=26):
    m=Image.new("L",(W,H),0); ImageDraw.Draw(m).rounded_rectangle([40,y0,W-40,y1],radius=r,fill=255); return m
# 1 trailer
a=Image.new("RGB",(W,H),BG); art=keyart(W,H,1,(30,80,90),(6,26,30)); a.paste(fade(art,top=0.25,bot=0.45),(0,0)); d=ImageDraw.Draw(a); motif(d); head(d)
ctext(d,560,"NOUVEAU TRAILER",F("Inter:bold",22),AC)
ctext(d,592,"THE WITCHER IV",A(80),WH); cglow(a,690,"CIRI EST DE RETOUR",A(60),AC); d=ImageDraw.Draw(a)
ctext(d,782,"Date, plateformes, ce qu'on a vu :",F("Inter:semibold",22),(210,230,230)); ctext(d,810,"tout en 30 secondes.",F("Inter:semibold",22),(210,230,230))
cpill(d,868,"Tu l'attends ? Dis-le en commentaire")
# 2 compte à rebours
b=Image.new("RGB",(W,H),BG); b.paste(fade(keyart(W,H,7,(90,50,120),(6,26,30)),top=0.3,bot=0.5),(0,0)); d=ImageDraw.Draw(b); motif(d); head(d)
ctext(d,200,"FABLE",A(54),WH); ctext(d,262,"IL RESTE",A(74),WH)
num=Image.new("RGBA",(W,330),(0,0,0,0)); dn=ImageDraw.Draw(num); w=dn.textlength("59",font=A(300)); dn.text(((W-w)/2,0),"59",font=A(300),fill=(255,255,255,255))
t=np.linspace(0,1,330)[:,None,None]; g=np.array([255,190,70])*(1-t)+np.array([255,70,160])*t
b.paste(Image.fromarray(np.repeat(g,W,axis=1).astype('uint8')),(0,350),num); d=ImageDraw.Draw(b)
ctext(d,700,"JOURS",A(96),WH); cglow(b,810,"AVANT LA SORTIE",A(52),AC); d=ImageDraw.Draw(b)
cpill(d,890,"23 février 2027 · Xbox · PC · PS5")
# 3 prochaines sorties (cartes encadrées)
c=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(c); motif(d); head(d)
ctext(d,120,"PROCHAINES",A(66),WH); cglow(c,192,"SORTIES",A(66),AC); d=ImageDraw.Draw(c)
y=290
for i,(n,dt,c1) in enumerate([("FABLE","23 FÉVRIER",(70,120,60)),("RE VERONICA","2027",(130,40,40)),("THE WITCHER IV","2027",(40,80,130))]):
    art=keyart(W,170,20+i,c1,(10,20,25))
    m=Image.new("L",(W,170),0); ImageDraw.Draw(m).rounded_rectangle([40,0,W-40,170],radius=22,fill=255); c.paste(art,(0,y),m)
    ov=Image.new("RGBA",(W,170),(0,0,0,0)); ImageDraw.Draw(ov).rounded_rectangle([40,92,W-40,170],radius=22,fill=(0,0,0,170)); c.paste(ov,(0,y),ov)
    d=ImageDraw.Draw(c); d.rounded_rectangle([40,y,W-40,y+170],radius=22,outline=AC,width=2)
    ctext(d,y+94,n,A(40),WH); ctext(d,y+140,dt,F("Inter:bold",18),AC); y+=186
cpill(d,y+6,"Lequel tu prends day one ?")
cv=Image.new("RGB",(3*W+160,H+130),(20,20,20)); dc=ImageDraw.Draw(cv)
for i,(im,t) in enumerate([(a,"1 — TRAILER"),(b,"2 — COMPTE À REBOURS"),(c,"3 — PROCHAINES SORTIES")]):
    x=40+i*(W+40); cv.paste(im,(x,40)); dc.text((x,H+60),t,font=A(40),fill=WH)
cv.save("options_levelup.png")
