import sys,json,re,numpy as np
from voice_text import L,PARTS
CY=dict(zip("абвгдезийклмнопрстуфхцыэқғҳўіһңөүjšёжчшщъьяю",["a","b","v","g","d","e","z","i","y","k","l","m","n","o","p","r","s","t","u","f","x","s","i","e","q","g","h","o","i","h","n","o","u","j","sh","yo","j","ch","sh","sh","","","ya","yu"]))
AR=dict(zip("ابپتجچحخدذرزژسشغفقكکگلمنوۇۆۈېىيیهھەئںعصڭ",["a","b","p","t","j","ch","h","x","d","z","r","z","j","s","sh","g","f","q","k","k","g","l","m","n","u","u","o","u","e","i","y","i","h","h","a","","n","","s","n"]))
norm=lambda s:re.sub(r"[^a-z]","",re.sub(r"\[[a-z ]+\]","",s).lower())
def run(take):
    part=int(take[1]); d=json.load(open(take+'.json')); hyp=[]
    for c,t in d['chars']:
        for q in CY.get(c,AR.get(c,c)):
            if 'a'<=q<='z': hyp.append((q,t))
    lines=[l for l in L if l[1] in PARTS[part-1]]; ref=[];own=[]
    for k,l in enumerate(lines):
        for c in norm(l[2]): ref.append(c); own.append(k)
    n,m=len(ref),len(hyp); H=np.array([ord(c) for c,_ in hyp]); dp=np.zeros((n+1,m+1),np.int32); dp[:,0]=range(n+1); dp[0]=range(m+1); J=np.arange(1,m+1)
    for i in range(1,n+1):
        b=np.minimum(dp[i-1,:-1]+(H!=ord(ref[i-1])),dp[i-1,1:]+1)
        dp[i,1:]=np.minimum(np.minimum.accumulate(b-J)+J,i+J)
    i,j=n,m; hit=[[] for _ in lines]; bad=[0]*len(lines); txt=[[] for _ in lines]; last=len(lines)-1; ct=[None]*n
    while i>0 or j>0:
        if i>0 and j>0 and dp[i,j]==dp[i-1,j-1]+(H[j-1]!=ord(ref[i-1])):
            last=own[i-1]; same=H[j-1]==ord(ref[i-1]); ct[i-1]=hyp[j-1][1]
            if same: hit[last].append(hyp[j-1][1])
            txt[last].append(hyp[j-1][0]); bad[last]+=not same; i-=1;j-=1
        elif i>0 and dp[i,j]==dp[i-1,j]+1: last=own[i-1]; bad[last]+=1; i-=1
        else: txt[last].append(hyp[j-1][0]); bad[last]+=1; j-=1
    out=[];p=0
    for k,(w,sc,t) in enumerate(lines):
        N=len(norm(t)); out.append(dict(who=w,scene=sc,text=re.sub(r"\[[a-z ]+\] ?","",t),t0=min(hit[k],default=None),t1=max(hit[k],default=None),ct=ct[p:p+N],err=round(bad[k]/N,2),hyp=''.join(reversed(txt[k])))); p+=N
    json.dump(dict(runs=d['runs'],lines=out),open(take+'_al.json','w'),ensure_ascii=False); return out
if __name__=="__main__":
    for a,b in (('p1a','p1b'),('p2a','p2b'),('p3a','p3b')):
        A,B=run(a),run(b); f=lambda o:np.average([x['err'] for x in o],weights=[len(x['hyp'])+1 for x in o])
        print(f"== {a} {f(A):.3f}   {b} {f(B):.3f}")
        for x,y in zip(A,B):
            if max(x['err'],y['err'])>0.17: print(f"  {x['who']} {x['text'][:60]!r}\n     a {x['err']:.2f} {x['hyp'][:75]}\n     b {y['err']:.2f} {y['hyp'][:75]}")
