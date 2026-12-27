import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont
import subprocess
r=np.random.default_rng(7)
def noise(h,w,s,sx=1,sy=1):
    return cv2.GaussianBlur(cv2.resize(r.standard_normal((max(2,int(h/s/sy)),max(2,int(w/s/sx)))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC),(0,0),1)
def crumple(w,h,n,k,name):
    x,y=np.meshgrid(np.arange(w,dtype='f4'),np.arange(h,dtype='f4')); H=np.zeros((h,w),'f4')
    for _ in range(n):
        t=r.uniform(0,np.pi); px,py=r.uniform(0,w),r.uniform(0,h)
        d=(x-px)*np.cos(t)+(y-py)*np.sin(t)+18*noise(h,w,160); H+=np.abs(d)*r.uniform(-1,1)
    gx,gy=np.gradient(cv2.GaussianBlur(H,(0,0),1.6)); L=gx*.7+gy*.7; L=(L-L.mean())/L.std()
    im=1-.045*k+L*.028*k+noise(h,w,2)*.012; cv2.imwrite(name,np.clip(im*255,0,255).astype('u1'))
crumple(800,1100,16,1.5,'paper.png'); crumple(800,1300,30,2.6,'crumple.png')
# film plastique : plis brillants
W,H=1080,1920; x,y=np.meshgrid(np.arange(W,dtype='f4'),np.arange(H,dtype='f4'))
def rot(im,a): 
    M=cv2.getRotationMatrix2D((1200,1200),a,1); return cv2.warpAffine(im,M,(2400,2400))[240:240+H,660:660+W]
A=np.zeros((H,W),'f4')
for ang,sx,p in ((64,5,9),(-52,4,11)):
    n=cv2.GaussianBlur(noise(2400,2400,120,sx,1),(0,0),3); n/=n.std(); rd=np.clip(1-np.abs(n),0,1)**p; A+=.42*rot(rd,ang)*np.clip(noise(H,W,300)*1.6+.35,0,1)
edge=np.clip(np.maximum(np.abs(x-W/2)/(W/2),np.abs(y-H/2)/(H/2))*1.7-.55,0.12,1)
sheen=np.exp(-((x*.8+y*.45-760)/120)**2)*.16+np.exp(-((x*.8+y*.45-980)/36)**2)*.13
al=np.clip(cv2.GaussianBlur(A,(0,0),2)*edge*.8+sheen,0,.92)
seal=np.where(((y<92)|(y>H-92)),.30+.22*np.sign(np.sin(y*.42)),0); al=np.maximum(al,seal)
cv2.imwrite('film.png',np.dstack([np.full((H,W,3),255,'u1'),(al*255).astype('u1')]))
# tissage
w,h=760,900; x,y=np.meshgrid(np.arange(w),np.arange(h)); a=((x//4+y//4)%2)*.16+np.sin(x*1.57)*.05+np.sin(y*1.57)*.05+noise(h,w,3)*.05+noise(h,w,60,1,.4)*.06
cv2.imwrite('weave.png',np.clip((.80+a)*255,0,255).astype('u1'))
# impression jet d'encre à points
def dots(txt,name,step=10,size=15):
    f=ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}','DejaVu Sans Mono:bold']).decode(),size)
    b=f.getbbox(txt); m=Image.new('1',(b[2]+2,b[3]+2),0); d=ImageDraw.Draw(m); d.fontmode='1'; d.text((1,0),txt,font=f,fill=1); m=m.crop(m.getbbox()); a=np.array(m)
    o=np.zeros((a.shape[0]*step+8,a.shape[1]*step+8),'u1')
    for j,i in zip(*np.nonzero(a)): cv2.circle(o,(int((i*step+step/2+4+r.normal(0,.5))*8),int((j*step+step/2+4+r.normal(0,.5))*8)),int(step*.5*8*r.uniform(.84,1.02)),int(r.uniform(215,255)),-1,cv2.LINE_AA,3)
    cv2.imwrite(name,np.dstack([np.full(o.shape+(3,),255,'u1'),o]))
dots('A CONSOMMER','d1.png',6,14); dots('A PARTIR DU','d2.png',6,14); dots('23.02.27','d3.png',13,15); dots('FABLE','d4.png',13,15); dots('LOT J-59  XBOX PS5 PC','d5.png',5,12)
