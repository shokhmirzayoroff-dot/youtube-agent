import sys,json,re,subprocess,numpy as np,sherpa_onnx
take=sys.argv[1]; part=int(take[1])
import importlib; sys.path.insert(0,'.'); from voice_text import L,PARTS
x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',take+'.mp3','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
D='/home/claude/nb/tts/omni/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12/'
import glob
D=glob.glob('/home/claude/nb/tts/omni/*/')[0]
rec=sherpa_onnx.OfflineRecognizer.from_omnilingual_asr_ctc(model=D+'model.int8.onnx',tokens=D+'tokens.txt',num_threads=1)
h=160; e=np.sqrt(np.convolve(x**2,np.ones(400)/400,'same'))[::h]; thr=max(0.004,np.percentile(e,95)*0.04); sp=e>thr
# speech runs, joined over gaps < 0.28 s
runs=[];i=0;n=len(sp)
while i<n:
    if sp[i]:
        j=i;last=i
        while j<n and j-last<28:
            if sp[j]: last=j
            j+=1
        if last-i>8: runs.append((i/100,(last+1)/100))
        i=j
    else: i+=1
C=[]
for a,b in runs:
    # long runs are decoded whole up to 28 s
    s=rec.create_stream(); s.accept_waveform(16000,x[int(max(0,a-0.12)*16000):int((b+0.15)*16000)]); rec.decode_stream(s); r=s.result
    for tk,ts in zip(r.tokens,r.timestamps): C+= [(c,ts+max(0,a-0.12)) for c in tk.lower()]
    C.append((' ',b))
norm=lambda s:re.sub(r"[^a-z0-9 ]","",re.sub(r"\[[a-z ]+\]","",s).lower().replace("‘","").replace("'",""))
hyp=[(c,t) for c,t in C if re.match(r"[a-z]",c)]
lines=[l for l in L if l[1] in PARTS[part-1]]; ref=[];own=[]
for k,(_,_,t) in enumerate(lines):
    for c in norm(t).replace(' ',''): ref.append(c);own.append(k)
n,m=len(ref),len(hyp); H=np.array([ord(c) for c,_ in hyp]); dp=np.zeros((n+1,m+1),np.int32); dp[:,0]=np.arange(n+1); dp[0]=np.arange(m+1)
for i in range(1,n+1):
    sub=dp[i-1,:-1]+(H!=ord(ref[i-1])); up=dp[i-1,1:]+1; b=np.minimum(sub,up); row=dp[i]
    cur=row[0]
    for j in range(m): cur=min(cur+1,b[j]); row[j+1]=cur
i,j=n,m; hit=[[] for _ in lines]; bad=[0]*len(lines); txt=[[] for _ in lines]; last=len(lines)-1
while i>0 or j>0:
    if i>0 and j>0 and dp[i,j]==dp[i-1,j-1]+(H[j-1]!=ord(ref[i-1])):
        k=own[i-1]; last=k; hit[k].append(hyp[j-1][1]); txt[k].append(hyp[j-1][0]); bad[k]+= H[j-1]!=ord(ref[i-1]); i-=1;j-=1
    elif i>0 and dp[i,j]==dp[i-1,j]+1: bad[own[i-1]]+=1; last=own[i-1]; i-=1
    else: txt[last].append(hyp[j-1][0]); bad[last]+=1; j-=1
out=[]
for k,(w,sc,t) in enumerate(lines):
    N=len(norm(t).replace(' ','')); out.append(dict(who=w,scene=sc,text=re.sub(r"\[[a-z ]+\] ?","",t),t0=min(hit[k]) if hit[k] else None,t1=max(hit[k]) if hit[k] else None,err=round(bad[k]/N,2),hyp=''.join(reversed(txt[k]))))
json.dump(dict(runs=runs,lines=out,chars=[(c,round(float(t),3)) for c,t in C]),open(take+'.json','w'),ensure_ascii=False)
print(take,'mean err',round(sum(bad)/n,3),'| worst:',[(o['err'],o['text'][:45],o['hyp'][:60]) for o in sorted(out,key=lambda o:-o['err'])[:4]],flush=True)
