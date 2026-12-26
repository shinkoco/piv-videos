import subprocess,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
an=subprocess.check_output(['fc-match','-f','%{file}','Anton']).decode(); it=subprocess.check_output(['fc-match','-f','%{file}','Inter Display:semibold']).decode()
lst=''
for n,(s,d) in enumerate([(9,'homme, grave et posé'),(5,'homme, plus vif'),(8,'homme, neutre'),(0,'femme')],1):
    x=[]; 
    for i in range(7): w,sr=sf.read(f'/home/claude/tts/st{s}/{i}.wav'); x+=[w*.9,np.zeros(int(.3*sr))]
    sf.write(f'v{n}.wav',np.concatenate([np.zeros(int(.5*sr))]+x+[np.zeros(int(.5*sr))]),sr)
    im=Image.new('RGB',(1080,1920),(12,12,12)); D=ImageDraw.Draw(im); D.text((60,560),'VOIX',font=ImageFont.truetype(an,200),fill='#fff'); D.text((60,740),str(n),font=ImageFont.truetype(an,560),fill='#fff'); D.text((66,1370),d,font=ImageFont.truetype(it,60),fill='#fff'); im.save(f'v{n}.png')
    subprocess.run(f'ffmpeg -v error -y -loop 1 -framerate 30 -i v{n}.png -i v{n}.wav -shortest -c:v libx264 -tune stillimage -preset veryfast -pix_fmt yuv420p -af loudnorm=I=-15:TP=-1.5 -ar 48000 -ac 2 -c:a aac v{n}.mp4',shell=True,check=True); lst+=f"file v{n}.mp4\n"
open('l.txt','w').write(lst); subprocess.run('ffmpeg -v error -y -f concat -i l.txt -c copy -movflags +faststart 4_voix.mp4',shell=True,check=True)
