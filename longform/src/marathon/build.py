import sys,os,re,json,glob,numpy as np,soundfile as sf; sys.path.insert(0,'/home/claude/nb/en'); from script import V,L; import scipy.signal as sg
os.chdir('/home/claude/nb/en'); SR=44100; START=1.0
SG={1:3.75,2:1.5,3:1.3,4:1.4,5:1.4,6:1.4,7:1.4,8:1.4,9:1.5,10:1.5}   # scene gaps (title card sits before scene 1)
t=START; out=[]; tr=[]; ks={}; ps=None; miss=0
for li,(sc,who,S,g) in enumerate(L):
    if ps is not None and sc!=ps: t+=SG[sc]
    ps=sc; k=ks.get(sc,0); ks[sc]=k+1; words=[]; t0=None
    for si,s in enumerate(S):
        m=re.match(r'~([\d.]+) (.*)',s); ex=float(m[1]) if m else 0; tx=m[2] if m else s; f=glob.glob(f'clips/{li:02d}_{si}_*.wav')
        if not f: miss+=1; continue
        a,r=sf.read(f[0]); tm=json.load(open(f[0][:-3]+'tm.json')); a=sg.resample_poly(a,147,80); a=a/np.sqrt((a[np.abs(a)>.02]**2).mean())*(.105 if who!='HI' else .09)
        t+=ex+(0.2 if si else 0); t0=t if t0 is None else t0
        grp=[]; cur=None
        for p,x,y in tm:
            if p==' ': cur=None; continue
            if p in '.,!?…;:—"': continue
            if cur is None: cur=[x,y]; grp.append(cur)
            cur[1]=y
        W=tx.split(); n=len(W)
        if len(grp)==n: st=[q[0] for q in grp]
        else:
            tot=grp[-1][1]-grp[0][0]; c=np.cumsum([0]+[len(w)+1 for w in W]); st=[grp[0][0]+tot*c[i]/c[-1] for i in range(n)]; st=[min([q[0] for q in grp],key=lambda z:abs(z-x)) for x in st]
        words+=[[w,round(t+x,3)] for w,x in zip(W,st)]; tr.append((t,a)); t+=len(a)/SR
    if words: out.append(dict(sc=sc,k=k,who=who,t0=round(t0,3),t1=round(t,3),text=' '.join(re.sub(r'^~[\d.]+ ','',s) for s in S),w=words))
    t+=g
TOT=round(t+9.0,2); N=int(TOT*SR); v=np.zeros(N)
for a0,a in tr: i=int(a0*SR); f=int(.004*SR); a=a.copy(); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f); v[i:i+len(a)]+=a
sf.write('voice.wav',v.astype(np.float32),SR); n=int(TOT*15); h=SR//15; e=np.array([np.sqrt((v[i*h:(i+1)*h]**2).mean()) if (i+1)*h<N else 0 for i in range(n)]); e=np.clip(e/np.percentile(e[e>.01],88),0,1)
json.dump(dict(TOTAL=TOT,lines=out,env=[round(float(x),2) for x in e]),open('time.json','w')); print('missing',miss,'total',TOT); [print(l['sc'],l['k'],l['who'],l['t0'],l['t1'],l['text'][:60]) for l in out]
