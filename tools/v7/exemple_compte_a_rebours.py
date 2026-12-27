import json
U=lambda t,x=656:["untildawn2",t,x]
dm="font:700 {s}px/1.12 'Liberation Mono';letter-spacing:{l}px;color:#f2f2f2;-webkit-mask:radial-gradient(circle,#000 52%,#0000 58%) 0 0/5px 5px;mask:radial-gradient(circle,#000 52%,#0000 58%) 0 0/5px 5px"
D=lambda s,l=0:dm.format(s=s,l=l)
lab=f"""<div style="position:absolute;left:60px;top:150px;width:740px;padding:34px 36px 30px;border-radius:22px;background:linear-gradient(125deg,#ffffff40,#ffffff12 38%,#ffffff08 60%,#ffffff35);border:2px solid #ffffff70;box-shadow:inset 0 0 40px #ffffff30,0 20px 40px #0008;transform:rotate(-2deg)">
<div style="position:absolute;inset:0;border-radius:22px;background:linear-gradient(100deg,#0000 30%,#ffffff55 36%,#0000 44%)"></div>
<div style="{D(30,1)}">À CONSOMMER À PARTIR DU</div><div style="{D(104,-4)};padding:6px 0 10px">28.01.27</div>
<div style="{D(30,1)}">LOT : UNTIL DAWN 2</div><div style="{D(30,1)}">PS5 UNIQUEMENT</div><div style="{D(30,1)};padding-top:14px">À CONSERVER DANS LE NOIR.</div></div>"""
S={"out":"PIV_compte_a_rebours.mp4","vdir":"../qvd","srcdir":"/home/claude/src7","label_until":1,"tail":1.8,"label":lab,
"minis":[{"t":"UNTIL DAWN 2","a":"28 janv. 2027","b":"PS5"}],
"lines":[
 {"shot":U(30.0),"ov":{"type":"big","small":"Plus que","words":["32 jours"],"g":.3},"gap":.5},
 {"shot":U(44.5),"ov":{"type":"sub","a":"Des chasseurs de fantômes,","b":"sur une île abandonnée.","bf":.45},"mini":0},
 {"shot":U(85.0),"ov":{"type":"sub","a":"Chaque choix peut","b":"coûter une vie.","bf":.45},"mini":0},
 {"shot":U(117.0),"ov":{"type":"sub","a":"Exclusivité","b":"PS5.","bf":.6},"mini":0,"gap":.6},
 {"shot":U(127.0),"ov":{"type":"big","small":"Conseil : commence à","words":["dormir","maintenant."],"g":.5},"mini":0,"gap":.6},
 {"shot":["untildawn2",105.0,420,150],"ov":{}}],
"end":{"line":5,"pre":["J-32"],"qwords":["Tu le prends","ou pas ?"],"q":[5,.05],"rows":[["Sortie","28 janvier 2027",[5,0.02]],["Se joue sur","PS5",[5,.3]]]}}
json.dump(S,open('spec.json','w'),ensure_ascii=False)
