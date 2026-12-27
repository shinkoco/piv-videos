import json
U=lambda t,x=656:["untildawn2",t,x]
dm="font:700 {s}px/1.12 'Liberation Mono';letter-spacing:{l}px;color:#f2f2f2;-webkit-mask:radial-gradient(circle,#000 52%,#0000 58%) 0 0/5px 5px;mask:radial-gradient(circle,#000 52%,#0000 58%) 0 0/5px 5px"
D=lambda s,l=0:dm.format(s=s,l=l)
lab="""<div style="position:absolute;inset:0;background:linear-gradient(#200a2a88,#200a2a55 32%,#0000 48%)"></div><img src=film.png style="position:absolute;inset:0;width:1080px;height:1920px"><div style="position:absolute;inset:0;transform:rotate(-2deg);transform-origin:0 0;filter:drop-shadow(0 3px 3px #0008)"><img src=b1.png style="position:absolute;left:70px;top:170px"><img src=b2.png style="position:absolute;left:72px;top:330px"><img src=b3.png style="position:absolute;left:72px;top:410px"><img src=b4.png style="position:absolute;left:70px;top:490px"><img src=b5.png style="position:absolute;left:72px;top:650px"></div>"""
S={"out":"PIV_compte_a_rebours.mp4","vdir":"../qvd2","vspeed":1.08,"srcdir":"/home/claude/src7","label_until":1,"label_fixed":1,"tail":1.8,"label":lab,
"minis":[{"t":"UNTIL DAWN 2","a":"28 janv. 2027","b":"PS5"}],
"lines":[
 {"shot":U(30.0),"ov":{"type":"big","small":"Plus que","words":["32 jours"],"g":.3},"gap":.3},
 {"shot":U(62.0),"silent":1.8,"ov":{},"gap":0},
 {"shot":U(44.5),"ov":{"type":"sub","a":"Des chasseurs de fantômes,","b":"sur une île abandonnée.","bf":.45},"mini":0},
 {"shot":U(52.0),"silent":1.6,"ov":{},"gap":0,"mini":0},
 {"shot":U(85.0),"ov":{"type":"sub","a":"Chaque choix peut","b":"coûter une vie.","bf":.45},"mini":0},
 {"shot":U(117.0),"ov":{"type":"sub","a":"Exclusivité","b":"PS5.","bf":.6},"mini":0,"gap":.6},
 {"shot":U(97.0),"silent":1.8,"ov":{},"gap":0,"mini":0},
 {"shot":U(127.0),"ov":{"type":"big","small":"Conseil : commence à","words":["dormir","maintenant."],"g":.5},"mini":0,"gap":.3},
 {"shot":U(135.0),"silent":1.6,"ov":{},"gap":0,"mini":0},
 {"shot":["untildawn2",105.0,420,150],"ov":{}}],
"end":{"line":9,"pre":["J-32"],"qwords":["Tu le prends","ou pas ?"],"q":[9,.05],"rows":[["Sortie","28 janvier 2027",[9,0.02]],["Se joue sur","PS5",[9,.3]]]}}
json.dump(S,open('spec.json','w'),ensure_ascii=False)
