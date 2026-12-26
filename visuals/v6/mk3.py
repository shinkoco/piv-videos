exec(open("mk2.py").read().split("# 1 annonce")[0])
Y=(255,214,0); K=(10,10,10); IDB=lambda s:F("Inter Display:black",s)
def stamp(d,x,y,day,mon,yr,col=Y):
    d.rectangle([x,y,x+120,y+140],fill=col); d.rectangle([x,y,x+120,y+30],fill=K)
    d.text((x+12,y+3),mon,font=F("Inter:bold",20),fill=col); d.text((x+10,y+30),day,font=IDB(78),fill=K); d.text((x+12,y+112),yr,font=F("Inter:bold",18),fill=K)
def logo(d,x=32,y=40,col=WH):
    d.rectangle([x,y,x+12,y+36],fill=Y); d.text((x+22,y-2),"DAY ONE",font=IDB(32),fill=col)
def cut(im):
    m=Image.new("L",im.size,0); ImageDraw.Draw(m).polygon([(0,0),(W,0),(W,560),(0,640)],fill=255)
    out=Image.new("RGB",im.size,K); out.paste(im,(0,0),m); return out
# 1 trailer : image coupée en biais + tampon date
a=cut(keyart(W,H,1,(40,50,60),(15,15,20))); d=ImageDraw.Draw(a); logo(d)
stamp(d,W-152,470,"??","DATE","2027")
d.text((32,668),"TRAILER",font=F("Inter:bold",22),fill=Y)
d.text((30,694),"THE WITCHER IV",font=IDB(62),fill=WH)
d.text((32,772),"Ciri revient. Voilà ce qu'on a vu.",font=F("Inter:semibold",25),fill=(220,220,220))
d.line([32,830,508,830],fill=(60,60,60)); d.text((32,846),"PS5 · XBOX · PC",font=F("Inter:bold",24),fill=WH)
d.text((32,900),"Tu l'attends ? Dis-le en commentaire",font=F("Inter:bold",22),fill=Y)
# 2 compte à rebours : jour J-
b=cut(keyart(W,H,7,(70,60,40),(15,15,20))); d=ImageDraw.Draw(b); logo(d)
stamp(d,W-152,470,"23","FÉV.","2027")
d.text((26,640),"J-59",font=IDB(170),fill=Y)
d.text((32,840),"AVANT FABLE",font=IDB(52),fill=WH); d.text((32,906),"Xbox · PC · PS5",font=F("Inter:bold",22),fill=(200,200,200))
# 3 sorties de la semaine : liste façon calendrier
c=Image.new("RGB",(W,H),K); d=ImageDraw.Draw(c); logo(d)
d.text((32,120),"CETTE SEMAINE",font=F("Inter:bold",22),fill=Y); d.text((30,146),"ÇA SORT",font=IDB(84),fill=WH)
y=280
for i,(dd,mm,n,p) in enumerate([("14","JAN.","ANANTA","PC · PS5"),("15","JAN.","STRANGER THAN HEAVEN","PS5 · XBOX"),("17","JAN.","JEU C","SWITCH 2")]):
    th=keyart(260,150,30+i,(60,60,70),(20,20,25)).crop((0,0,180,150)); c.paste(th,(W-212,y)); d=ImageDraw.Draw(c)
    stamp(d,32,y,dd,mm,"2027"); d.text((170,y+30),n if len(n)<14 else n[:13]+"…",font=IDB(30),fill=WH); d.text((170,y+74),p,font=F("Inter:bold",20),fill=(190,190,190)); y+=190
cv=Image.new("RGB",(3*W+160,H+130),(26,26,26)); dc=ImageDraw.Draw(cv)
for i,(im,t) in enumerate([(a,"1 — TRAILER"),(b,"2 — J-COMPTE À REBOURS"),(c,"3 — ÇA SORT CETTE SEMAINE")]):
    x=40+i*(W+40); cv.paste(im,(x,40)); dc.text((x,H+60),t,font=IDB(34),fill=WH)
cv.save("options_dayone.png")
