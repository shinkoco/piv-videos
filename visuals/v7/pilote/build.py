import subprocess,numpy as np,soundfile as sf,json,os,sys
from scipy.signal import resample_poly,butter,sosfilt
sys.path.insert(0,'.'); SR=48000; V=sys.argv[1] if len(sys.argv)>1 else '9'
W=[resample_poly(sf.read(f'/home/claude/tts/st{V}/{i}.wav')[0],160,147) for i in range(7)]
gap=[.55,.45,.35,.55,.55,1.15,1.7]; t=.12; T=[]
for w,g in zip(W,gap): T.append((t,t+len(w)/SR)); t+=len(w)/SR+g
END=t
cut=[0]+[T[i][0]-.08 for i in range(1,7)]+[END]
json.dump(dict(T=T,cut=cut,END=END),open('t.json','w')); print([round(x,2) for x in cut])
# --- fond : (début source, x du cadrage)
B=[(150.0,690),(211.2,600),(432.4,656),(437.2,656),(446.2,600),(449.6,650),(464.2,600)]
if not os.path.exists('bg.mp4') or V=='9':
    f=''
    for i,(s,x) in enumerate(B): f+=(f'[{i}:v]fps=30,crop=1080:660:270:300,eq=saturation=1.12:contrast=1.05:brightness=0.03,pad=1080:1920:0:0:0x101018,setsar=1[b{i}];' if i==6 else '') or f'[{i}:v]fps=30,crop=608:1080:{x}:0,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,eq=saturation=1.12:contrast=1.05,setsar=1[b{i}];'
    n=[round(c*30) for c in cut]
    a=['ffmpeg','-v','error','-y']
    for i,(s,x) in enumerate(B): a+=['-ss',str(s),'-t',f'{(n[i+1]-n[i])/30+.2:.3f}','-i','/home/claude/test6/src.mp4']
    f+=''.join(f'[b{i}]trim=end_frame={n[i+1]-n[i]},setpts=PTS-STARTPTS[c{i}];' for i in range(7))+''.join(f'[c{i}]' for i in range(7))+'concat=n=7[v]'
    subprocess.run(a+['-filter_complex',f,'-map','[v]','-c:v','libx264','-crf','14','-preset','veryfast','bg.mp4'],check=True)
# --- son
r=np.random.default_rng(3); N=int((END+.05)*SR); mix=np.zeros(N); fx=np.zeros(N)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def add(b,x,at,g): i=int(at*SR); x=x[:len(b)-i]; b[i:i+len(x)]+=x*g
e=lambda n,d:np.exp(-np.arange(n)/SR/d)
def slap(): n=int(.16*SR); return bp(r.standard_normal(n),700,6500)*e(n,.018)+np.sin(2*np.pi*150*np.arange(n)/SR)*e(n,.03)*.5
def hit(): n=int(.7*SR); k=np.arange(n)/SR; return np.sin(2*np.pi*(48*k+9*(1-np.exp(-k*16))))*e(n,.17)*1.3+bp(r.standard_normal(n),200,3000)*e(n,.02)*.7
def paper(): n=int(.42*SR); x=bp(r.standard_normal(n),1800,9000)*(.35+.65*(np.abs(np.interp(np.arange(n),np.linspace(0,n,26),r.uniform(0,1,26)))))*np.sin(np.pi*np.linspace(0,1,n))**.7; return x*.6
for w,(a,b) in zip(W,T): add(mix,w,a,.95)
G0=T[0][0]+(T[0][1]-T[0][0])*.36; G5=T[5][0]+(T[5][1]-T[5][0])*.55
S=[(slap,0.0,.55),(hit,G0,.6),(paper,cut[1]-.18,.5),(hit,G5,.75),(paper,cut[6]-.05,.7),(slap,cut[6]+.24,.55)]
for f_,a,g in S: x=f_(); add(fx,x/abs(x).max(),max(0,a),g)
subprocess.run('ffmpeg -v error -y -i /mnt/user-data/uploads/d2459086-Musique_tension.mp3 -ac 1 -ar 48000 mus.wav',shell=True); m,_=sf.read('mus.wav'); m=np.tile(m,int(N/len(m))+1)[:N]
env=np.convolve(np.abs(mix),np.ones(7200)/7200,'same'); duck=1-.55*np.clip(env/.06,0,1); hole=np.ones(N); i=int(G5*SR); hole[i:int(cut[6]*SR)]=.0; hole=np.convolve(hole,np.ones(2400)/2400,'same')
out=mix+fx+m/np.abs(m).max()*.17*duck*hole; out=np.tanh(out*1.05); out[-2400:]*=np.linspace(1,0,2400); sf.write('a.wav',np.stack([out]*2,1),SR)
json.dump(dict(T=T,cut=cut,END=END,G0=G0,G5=G5),open('t.json','w'))
