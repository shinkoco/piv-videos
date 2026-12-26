import json
S={"out":"PIV_court_witcher4.mp4","vdir":"../vf_c","srcdir":"/home/claude/src7","label_until":1,"tail":1.6,
"label":"<div class=n style='transform:rotate(-2.5deg)'><h1 style='font-size:92px;letter-spacing:-4.5px'>THE WITCHER 4</h1><p>Valeurs pour 1 trailer (3 min 46)</p><i class=big></i><div class=r><span>Sortie prévue</span><b>2028</b></div><div class=r><span>Se joue sur</span><b>PS5, Xbox, PC</b></div><i></i><div class=r><span>Neige</span><b>38 %</b></div><div class=r><span>Monstres</span><b>41 %</b></div><div class=r><span>Lady Gaga</span><b>100 %</b></div><i></i><small>Peut contenir des traces de gouverneure.</small><div class=tx style='background-image:url(../paper.png)'></div></div>",
"minis":[{"t":"WITCHER 4","a":"Sortie prévue 2028","b":"PS5, Xbox, PC"}],
"lines":[
 {"shot":["witcher4",205.3,400],"ov":{"type":"big","small":"Dans The Witcher 4, il y a","words":["Lady","Gaga"],"g":.62},"gap":.5},
 {"shot":["witcher4",189.4,486],"ov":{"type":"sub","a":"Elle joue la gouverneure","b":"de Cintra.","bf":.55},"mini":0},
 {"shot":["witcher4",194.0,560],"ov":{"type":"sub","a":"Une femme politique,","b":"donc.","bf":.8},"mini":0},
 {"shot":["witcher4",180.3,752],"ov":{"type":"sub","a":"Elle mange","b":"un cadavre.","bf":.45},"mini":0,"gap":.55},
 {"shot":["witcher4",210.0,464],"ov":{"type":"big","small":"","words":["Normal."],"g":.05},"mini":0,"gap":.7},
 {"shot":["witcher4",112.2,656],"ov":{"type":"big","small":"Sortie prévue en","words":["2028."],"g":.6},"mini":0,"gap":.5},
 {"shot":["witcher4",117.8,420,200],"ov":{}}],
"end":{"line":6,"pre":["Tu as","le temps"],"qwords":["T’y joues","ou pas ?"],"q":[6,.58],"rows":[["Sortie prévue","2028",[6,0.02]],["Se joue sur","PS5, Xbox, PC",[6,.3]]]}}
json.dump(S,open('spec.json','w'),ensure_ascii=False)
