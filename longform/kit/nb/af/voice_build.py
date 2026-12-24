import json,subprocess,numpy as np,scipy.io.wavfile as wf,re
SR=44100
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def fx(x,af): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-ar',str(SR),'-ac','1','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).copy()
P=lambda st,tempo=1.0:f"rubberband=pitch={2**(st/12):.4f}:tempo={tempo}:formant=shifted"
FX={'S':P(4.2),'D':P(1.6),'I':P(-1.8),'V':P(2.2),'J':P(-1.2),'N':P(1.4),'Q':P(2.6),'B':"highpass=f=350,lowpass=f=4200,"+P(-1.0),'T':"highpass=f=500,lowpass=f=5200,"+P(2.8)+",aecho=0.8:0.5:14:0.35"}
# extra silence BEFORE a line (seconds); default 0.28, new scene 1.5
PRE={(0,1):.55,(0,2):.5,(0,3):.9,(0,4):.55,(1,1):.8,(1,5):.45,(1,6):.5,(2,1):.45,(2,3):.5,(2,5):.5,(3,3):.5,(3,6):.5,(3,7):.75,(4,2):.35,(4,4):.55,(4,5):.8,(4,6):.6,(4,10):.45,(4,11):.6,(5,5):.7,(5,7):.55,(5,8):.5,(6,1):1.3,(6,3):.5,(6,5):.5,(6,6):.75,(7,1):.6,(7,2):1.5,(8,1):.4,(8,2):.55,(8,3):.75,(8,4):2.6,(8,5):.5,(8,7):.45,(8,8):.7,(8,9):.7}
START=1.4; SCENEGAP=1.7; GAPS={1:4.6,7:1.3,8:2.0}
lines=[]
for part in (1,2,3):
    x=load(f'p{part}b.mp3'); d=json.load(open(f'p{part}b_al.json'))['lines']; e=np.sqrt(np.convolve(x**2,np.ones(882)/882,'same'))
    cut=[max(0,d[0]['t0']-0.25)]
    for a,b in zip(d,d[1:]):
        i,j=int((a['t1']+0.02)*SR),int((b['t0'])*SR)
        if j-i<200: i,j=j-3000,i+3000
        seg=e[i:j]; q=np.where(seg<=seg.min()*1.6+1e-4)[0]; cut.append((i+int(np.median(q)))/SR)
    cut.append(len(x)/SR)
    for k,l in enumerate(d):
        s,t=cut[k],cut[k+1]; y=x[int(s*SR):int(t*SR)].copy(); ee=e[int(s*SR):int(t*SR)]; on=np.where(ee>0.006)[0]; a0,b0=max(0,on[0]-int(.05*SR)),min(len(y),on[-1]+int(.12*SR)); y=y[a0:b0]; f=int(.012*SR); y[:f]*=np.linspace(0,1,f); y[-f*3:]*=np.linspace(1,0,f*3)
        lines.append(dict(who=l['who'],scene=l['scene'],text=l['text'],y=y,off=s+a0/SR,ct=l['ct']))
T=START; prev=0; cnt=0; out=[]; segs=[]
for l in lines:
    if l['scene']!=prev: T+=GAPS.get(l['scene'],SCENEGAP); prev=l['scene']; cnt=0
    elif cnt>0: T+=PRE.get((l['scene'],cnt),.28)
    y=l['y']; n0=len(y); g=np.sqrt((y**2).mean()); y=y*(0.085/g) if g>0 else y
    if l['who'] in FX: y=fx(y,FX[l['who']])
    segs.append((T,y)); w=[]; ci=0; txt=l['text']
    # word times from character times
    for m in re.finditer(r"\S+",txt):
        n=len(re.sub(r"[^a-z]","",m[0].lower())); c=[v for v in l['ct'][ci:ci+n] if v is not None]; ci+=n; w.append([m[0],c[0] if c else None])
    for i,q in enumerate(w):
        if q[1] is None: q[1]=w[i-1][1]+.15 if i and w[i-1][1] is not None else l['off']+.05
    out.append(dict(who=l['who'],sc=l['scene'],k=cnt,t0=round(T,3),t1=round(T+len(y)/SR,3),text=txt,w=[[a,round(T+max(0,b-l['off']),3)] for a,b in w])); T+=len(y)/SR; cnt+=1
TOT=T+8.5; v=np.zeros(int(TOT*SR)+SR,np.float32)
for t,y in segs: i=int(t*SR); v[i:i+len(y)]+=y
wf.write('voice.wav',SR,v[:int(TOT*SR)])
# mouth envelope at 15 fps
n=int(TOT*15)+1; env=[float(np.sqrt((v[int(i/15*SR):int((i+1)/15*SR)]**2).mean()+1e-12)) for i in range(n)]; m=np.percentile([e for e in env if e>.01],85); env=[round(min(1,e/m),2) for e in env]
json.dump(dict(TOTAL=round(TOT,2),lines=out,env=env),open('time.json','w'),ensure_ascii=False)
print('TOTAL',round(TOT,1),'peak',round(float(abs(v).max()),2))
for o in out: print(o['sc'],o['k'],o['who'],o['t0'],o['t1'],o['text'][:50])
