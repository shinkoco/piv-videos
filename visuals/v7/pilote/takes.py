import re,io,contextlib
s=open('gen.py').read()
i=s.index('L=['); j=s.index('\n',i)
s=s[:i]+'''L=["Il s'est garé deux minutes à l'aéroport.","Il s'est fait arrêter.","Donc il a volé un avion de chasse.","Logique.","Puis il l'a perdu.","Petit détail : il se pose où, exactement ?","Gé, té, a, six. T'y joues, ou pas ?"]'''+s[j:]
a=s.index('for s in range(st.num_speakers): save'); b=s.index('import glob,re'); c=s.index('for s in range(st.num_speakers):\n    sc=[]')
s=s[:a]+s[b:c]+'''
for s in (9,5,8,0):
    os.makedirs(f'st{s}',exist_ok=True); o=[]
    for i,t in enumerate(L):
        if i<6: continue
        best=None
        for k in range(7):
            g=so.GenerationConfig(); g.sid=s; g.speed=1.12; g.num_steps=12; g.extra={"lang":"fr"}; a=st.generate(t,g); x=np.array(a.samples,dtype='f4'); sr=a.sample_rate
            nz=np.where(abs(x)>.01)[0]; x=x[max(0,nz[0]-400):nz[-1]+1500]; x*=.85/abs(x).max()
            q=r.create_stream(); q.accept_waveform(sr,np.concatenate([np.zeros(sr//3,'f4'),x,np.zeros(sr//2,'f4')])); r.decode_stream(q); h=q.result.text; v=difflib.SequenceMatcher(None,'gta6tyjouesoupas',n(h).replace(' ','')).ratio()
            if best is None or v>best[0]: best=(v,x,h)
            if v>.995: break
        sf.write(f'st{s}/{i}.wav',best[1],sr); o.append((round(best[0],2),best[2].strip()))
    print('VOIX',s,o)
'''
exec(s)
