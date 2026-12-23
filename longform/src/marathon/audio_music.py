import os,sys,json; os.environ['TOT']='346.67'; os.chdir('/home/claude/nb'); exec(open('sfxlib.py').read())
from scipy.signal import fftconvolve
J=json.load(open('en/shots.json')); SH={s['id']:s for s in J['shots']}; TT0,TT1=J['title']; T=lambda i:SH[i]['t']; E=lambda i:SH[i]['e']
import re
LN={(l['sc'],l['k']):l for l in json.load(open('en/time.json'))['lines']}
def WD(s,k,w,n=0): return [x[1] for x in LN[(s,k)]['w'] if re.sub("[^a-z']","",x[0].lower().replace('é','e')).startswith(w)][n]
def midi(m): return 440*2**((m-69)/12)
mus=np.zeros((N,2)); C={}
def add(t0,x,vol,pan=0.0):
    j=int(t0*SR)
    if j<0 or j>=N: return
    k=min(len(x),N-j); mus[j:j+k,0]+=x[:k]*vol*(1-max(0,pan)); mus[j:j+k,1]+=x[:k]*vol*(1+min(0,pan))
def pluck(m,d=1.2,br=0.5,dec=0.996):
    key=(m,d,br,dec)
    if key in C: return C[key]
    f=midi(m); n=int(d*SR); p=int(round(SR/f)); rs=np.random.RandomState(m); ex=rs.uniform(-1,1,p); ex=lp(np.tile(ex,3),min(9000,f*8*(0.5+br)))[p:2*p]; ex-=ex.mean()
    b=np.zeros(p+2); a=np.zeros(p+2); a[0]=1; a[p]=-dec*0.5; a[p+1]=-dec*0.5; x=np.zeros(n); x[:p]=ex; y=sg.lfilter([1.0],a,x); e=np.minimum(1,(n-np.arange(n))/(0.05*SR)); C[key]=norm(y*e); return C[key]
def pno(m,d=0.9):                                   # old upright piano, slightly out of tune
    k=('p',m,round(d,2))
    if k in C: return C[k]
    n=int(d*SR); t=np.arange(n)/SR; f=midi(m); x=np.zeros(n)
    for det in(-0.0016,0.0019):
        for h,a in((1,1),(2,.55),(3,.32),(4,.2),(5,.12),(6,.08),(8,.04)):
            fh=f*h*(1+det)*np.sqrt(1+0.0004*h*h)
            if fh<9000: x+=a*np.sin(2*np.pi*fh*t+h)*np.exp(-t*(2.2+h*0.9+f/500))
    x+=0.25*bp(noise(d),1200,5000)[:n]*np.exp(-t*140); C[k]=norm(x*np.minimum(1,t/0.002)*np.minimum(1,(d-t)/0.06)); return C[k]
def P(t,m,v=0.2,d=0.9,pan=0.0): add(t,pno(m,d),v,pan+(m-64)/90)
def bj(t,m,v=0.2,pan=0.3): add(t,pluck(m,0.6,0.9,0.985),v,pan)
def tuba(t,m,v=0.3,d=0.32):
    k=('t',m,round(d,2))
    if k not in C: n=int(d*SR); tt=np.arange(n)/SR; f=midi(m); x=np.sin(2*np.pi*f*tt)+0.6*np.sin(4*np.pi*f*tt)+0.3*np.sin(6*np.pi*f*tt)+0.12*np.sin(8*np.pi*f*tt); C[k]=norm(x*np.minimum(1,tt/0.02)*np.exp(-tt*2.2)*np.minimum(1,(d-tt)/0.07))
    add(t,C[k],v,-0.05)
def clar(t,m,d,v=0.1,pan=-0.2):
    n=int(d*SR); tt=np.arange(n)/SR; vib=1+0.004*np.sin(2*np.pi*5.4*tt)*np.minimum(1,tt/0.25); ph=2*np.pi*np.cumsum(midi(m)*vib)/SR; x=np.sin(ph)+0.36*np.sin(3*ph)+0.16*np.sin(5*ph)+0.06*np.sin(2*ph); add(t,x*np.minimum(1,tt/0.03)*np.minimum(1,(d-tt)/0.06),v,pan)
def brass(t,m,d,v=0.1,pan=0.1):
    n=int(d*SR); tt=np.arange(n)/SR; ph=np.cumsum(midi(m)*(1+0.003*np.sin(2*np.pi*5.5*tt)))/SR; x=2*(ph%1)-1; x=lp(x,min(5200,midi(m)*5)); add(t,norm(x)*np.minimum(1,tt/0.025)*(0.75+0.25*np.exp(-tt*6))*np.minimum(1,(d-tt)/0.06),v,pan)
def wb(t,v=0.12,f=1050,pan=0.25):
    k=('wb',f)
    if k not in C: tt=np.arange(int(0.08*SR))/SR; C[k]=norm(np.sin(2*np.pi*f*tt)*np.exp(-tt*70))
    add(t,C[k],v,pan)
def sn(t,v=0.1):
    if 'sn' not in C: tt=np.arange(int(0.12*SR))/SR; C['sn']=norm(bp(noise(0.12),1800,8500)[:len(tt)]*np.exp(-tt*42)+0.4*np.sin(2*np.pi*190*tt)*np.exp(-tt*50))
    add(t,C['sn'],v,0.1)
def bd(t,v=0.25):
    if 'bd' not in C: tt=np.arange(int(0.25*SR))/SR; C['bd']=norm(np.sin(2*np.pi*(52+45*np.exp(-tt*45))*tt)*np.exp(-tt*17))
    add(t,C['bd'],v)
def pad(a,b,ms,v):
    n=int((b-a)*SR); tt=np.arange(n)/SR; x=sum(np.sin(2*np.pi*midi(m)*tt*(1+0.0008*np.sin(tt*0.7+m)))+0.3*np.sin(4*np.pi*midi(m)*tt) for m in ms)/len(ms); add(a,x*np.minimum(1,tt/0.8)*np.minimum(1,(b-a-tt)/0.8),v)
CH={'C':(36,43,(60,64,67)),'G':(43,38,(59,62,65)),'A':(45,40,(61,64,67)),'D':(38,45,(60,62,66)),'F':(41,36,(60,65,69)),'f':(41,36,(60,65,68)),'E':(40,47,(59,62,68)),'a':(45,40,(60,64,69)),'d':(38,45,(62,65,69))}
RA=[('C',(76,79,76,72,76)),('C',(79,84,79,76,79)),('G',(77,79,77,74,71)),('G',(74,77,79,83,79)),('C',(76,79,84,88,84)),('A',(85,81,79,76,73)),('D',(74,78,81,84,81)),('G',(83,81,79,77,74))]
RB=[('F',(81,84,81,77,81)),('F',(84,89,84,81,77)),('C',(79,84,79,76,72)),('A',(76,79,81,85,81)),('D',(78,81,84,86,84)),('G',(83,86,83,79,77)),('C',(76,79,84,79,76)),('G',(74,77,83,79,74))]
def rag(a,b,s=0.125,v=1.0,form=(RA,RB),tr=0,drum=0.6,mel=1.0,end=True):     # 2/4 bars of 8 sixteenths
    t=a; i=0
    while t<b-s*2:
        ch,m=form[(i//8)%len(form)][i%8]; r,f5,c=CH[ch]
        for q in range(8):
            u=t+q*s
            if u>b-s*1.5: break
            if q==0: tuba(u,r+tr,0.3*v); bd(u,0.18*v*drum)
            if q==4: tuba(u,f5+tr,0.26*v); bd(u,0.14*v*drum)
            if q in(2,6): [P(u,x+tr,0.085*v,0.35) for x in c]; sn(u,0.06*v*drum); bj(u,c[1]+12+tr,0.05*v)
            if q in(0,1,3,4,6): P(u,m[(0,1,3,4,6).index(q)]+tr,0.2*v*mel*(1.15 if q in(1,4) else 1),0.7)
            if q%2 and drum: wb(u,0.025*v*drum,1500)
        t+=8*s; i+=1
    if end: [P(b,x+tr,0.17*v,1.2) for x in(48,60,64,67,72)]; tuba(b,36+tr,0.28*v,0.6)
HB=[('a',(76,72,69,76)),('E',(74,71,68,74)),('E',(76,74,71,68)),('a',(72,71,69,64)),('d',(77,74,69,77)),('a',(76,72,69,72)),('E',(71,74,71,68)),('a',(69,72,76,81))]
def hab(a,b,s=0.16,v=1.0,mel=1,sw=1):
    v=v*0.64
    t=a; i=0
    while t<b-s*2:
        ch,m=HB[i%8]; r,f5,c=CH[ch]
        for q in range(8):
            u=t+q*s
            if u>b-s: break
            if q in(0,3,4,6): add(u,pluck(r+(0 if q in(0,3) else 7 if q==4 else 12),0.8,0.4),0.26*v,-0.1)
            if q in(2,5,7): [bj(u,x,0.06*v,0.25) for x in c]
            if q in(0,3,6): wb(u,0.05*v,1250 if q else 950)
            if mel and q in(0,3,4,6): k=(0,3,4,6).index(q); clar(u,m[k],s*(2.7 if q==0 else 0.9 if q==3 else 1.8),0.06*v)
        t+=8*s; i+=1
def tip(a,b,s=0.24,v=1.0,tr=0):                                       # tiptoe, minor
    p=[45,0,52,0,44,0,52,0,43,0,50,0,41,0,40,0]; m=[69,0,72,71,0,69,68,0,67,0,71,74,0,72,71,68]; k=0; t=a
    while t<b-0.08:
        if p[k%16]: add(t,pluck(p[k%16]+tr,0.45,0.25,0.97),0.42*v,-0.15)
        if m[k%16]: add(t,pluck(m[k%16]+tr,0.45,0.3,0.97),0.24*v,0.25)
        if k%4==2: wb(t,0.05*v,820)
        t+=s; k+=1
def gallop(a,b,s=0.105,v=1.0,root=45,rise=0):
    seq=[('a',(81,80,81,84)),('a',(83,81,80,76)),('d',(77,81,86,84)),('E',(83,80,76,74)),('a',(76,81,84,88)),('d',(86,84,81,77)),('E',(76,80,83,86)),('E',(88,86,83,80))]; t=a; i=0
    while t<b-s*2:
        ch,m=seq[i%8]; r,f5,c=CH[ch]; tr=(i//8)*rise
        for q in range(8):
            u=t+q*s
            if u>b-s: break
            if q in(0,4): tuba(u,(r if q==0 else f5)+tr,0.28*v,0.18); bd(u,0.16*v)
            if q in(2,6): [P(u,x+tr,0.09*v,0.22) for x in c]; sn(u,0.09*v)
            if q in(3,7): sn(u,0.045*v)
            P(u,m[(q//2)%4]+tr+(12 if q%4==3 else 0),(0.16 if q%2==0 else 0.09)*v,0.3)
        t+=8*s; i+=1
def lull(a,b,s=0.42,v=1.0):
    ch=[(48,64,67,72),(45,60,64,69),(41,57,60,65),(43,59,62,67)]; mel=[79,76,72,74,76,72,69,72,77,72,69,72,74,71,67,71]; t=a; k=0
    while t<b-0.2:
        c=ch[(k//4)%4]; add(t,pluck(c[(0,1,2,3)[k%4]],2.2,0.25),0.24*v,0.0); (k%2==0) and P(t,mel[(k//2)%16],0.12*v,1.6); t+=s; k+=1
def fan(t,v=1.0,tr=0):
    for d,n,l in((0,67,.13),(.15,67,.08),(.25,67,.08),(.35,72,.28),(.66,76,.28),(.97,79,.62)): [brass(t+d,n+tr-i,l,0.085*v,p) for i,p in((0,.2),(3 if n!=79 else 3,-.2),(12,0))]; sn(t+d,0.08*v)
def march(a,b,s=0.24,v=1.0):
    mel=[(0,79,2),(2,76,1),(3,79,1),(4,84,3),(7,83,1),(8,81,2),(10,77,1),(11,81,1),(12,79,4),(16,76,2),(18,72,1),(19,76,1),(20,81,3),(23,79,1),(24,77,1),(25,74,1),(26,71,1),(27,74,1),(28,72,4)]; chs=['C','C','F','C','C','A','G','C']; t=a; L=32*s
    while t<b-s:
        for q in range(32):
            u=t+q*s
            if u>b-s*.8: break
            r,f5,c=CH[chs[q//4]]
            if q%2==0: tuba(u,r if q%4==0 else f5,0.3*v,0.24); bd(u,0.2*v)
            else: [brass(u,x,0.12,0.03*v,-.2) for x in c]; sn(u,0.09*v)
            sn(u+s/2,0.03*v)
        for q,n,l in mel:
            u=t+q*s
            if u<b-s: brass(u,n,min(l*s*.92,b-u),0.075*v,.15); brass(u,n-12,min(l*s*.92,b-u),0.05*v,-.1)
        t+=L
# ---- score
s0=T('0a')+0.15; rag(s0,T('0b')-0.05,0.135,0.6,drum=0.25,end=False)
rag(T('0b')+0.05,T('0c')-0.12,0.115,0.65,(RB,),drum=.4,end=False); tip(T('0c')+0.05,T('0d')-0.1,0.24,0.8); lull(T('0d')+0.05,T('0e')-0.1,0.3,0.8)
rag(T('0e')+0.05,T('0f')-0.1,0.125,0.6,drum=.4,end=False); [P(T('0f')+.28,m,.16,1.8) for m in(48,60,63,67,72)]
for i in range(7): sn(TT0-.5+i*.07,.03+.02*i)
rag(TT0+.05,TT1-.42,0.1,1.55,(RB,),drum=1.1); 
rag(TT1+.45,T('Ic')-.35,0.138,0.62,drum=.45)
hab(T('Ic')+.05,T('Id')-.1,.15,1.0); rag(T('Id')+.05,WD(2,0,'cent')+.55,0.12,0.75,(RB,),tr=-2,drum=.6,end=False); [P(WD(2,0,'game')+.18+i*.22,m,.22,.6) for i,m in enumerate((67,66,65,60))]
hab(T('Iw')+.05,T('2a')+.0,.14,.8); rag(T('2a')+.1,T('3a')-.4,0.14,0.55,drum=.35)
for i in range(9): sn(T('3a')-.05+i*.095,.03+.008*i)
b=WD(3,0,'and')+.05; gallop(b,WD(3,0,'in',2)-.12,.1,1.05); tip(WD(3,0,'in',2)+.55,T('3f'),.22,.8); gallop(T('3f')+.05,T('3g')-.12,.13,.6)
pad(T('3g'),T('3i')-.1,[45,52,57,60],.05); [add(LN[(3,2)]['t0']-.05+i*.0,pluck(m,.9,.4),.3) for i,m in enumerate((45,57,60))]
tip(T('3i')+.1,T('3m')+.1,.27,.75); [P(WD(3,3,'eighteen')+i*.42,m,.17,1.2) for i,m in enumerate((64,62,60,59,57,52,45))]
rag(T('4a')+.05,WD(4,0,'cramp')-.05,0.115,.7,drum=.6,end=False); [P(WD(4,0,'cramp')+.02,m,.18,.7) for m in(59,60,65,66)]
rag(T('4b')+.95,T('4i')-.0,0.122,.72,(RA,RB),drum=.6,end=False); g=WD(4,2,'broke')
rag(T('4i')+.02,g-.08,0.122,.72,drum=.6,end=False); [tuba(g+.45+i*.26,m,.32,.24) for i,m in enumerate((45,44,43,38))]
rag(T('4j')+.3,T('5a')-.45,0.14,.6,drum=.45)
hab(T('5a')+.1,T('5e')-.1,.155,1.05); [add(T('5e')+.35+i*.36,pluck(m,.7,.25,.98),.32) for i,m in enumerate((57,56,55,54,53,52,51))]
lull(T('5f')+.1,T('6a')-.6,.43,.95)
rag(T('6a')+.1,T('6b')-.05,.14,.55,drum=.4,end=False); pad(T('6b')-.2,T('6c'),[48,55,60,64],.055); [brass(T('6b')+.25+q*.62,m,.58*l,.035,.1) for q,m,l in((0,67,2),(2,72,1),(3,76,1),(4,79,3),(7,77,1),(8,76,2),(10,74,1.8))]
rag(T('6c')+.0,WD(6,0,'until')-.12,.135,.55,drum=.4,end=False); [tuba(T('6d')+.1+i*.3,m,.34,.24) for i,m in enumerate((33,34,33,34))]
gallop(T('6e')-.02,T('6h')+.3,.098,1.0,rise=1); gallop(T('6h')+.3,WD(6,2,'ninth')-.05,.115,.7); [P(WD(6,2,'ninth')+.45,m,.15,1.2) for m in(48,60,64,67)]
lull(T('6i')+.35,T('6j')-.05,.4,.6); [tuba(T('6j')+.25+i*.42,m,.26,.24) for i,m in enumerate((45,44,43,42,41,40,33))]
tip(T('7a')+.1,T('7e')-.1,.255,.9); pad(T('7a')+.1,T('7c'),[45,52,56],.035); pad(T('7c'),T('7e'),[45,51,57],.035)
[add(T('7e')+.1+i*.8,pluck(m,1.2,.2),.26) for i,m in enumerate((45,44,43,42,41,40,39,38,37,36,35,34))]
n=int((T('7i')-T('7h')+.6)*SR); tt=np.arange(n)/SR
for m in(57,60,63,66): ph=2*np.pi*np.cumsum(midi(m)*(1+.035*np.sin(2*np.pi*1.1*tt+m)))/SR; add(T('7h')-.1,(np.sin(ph)+.3*np.sin(3*ph))*np.minimum(1,tt/.25)*np.minimum(1,(n/SR-tt)/.4),.045,(m-61)/12)
tip(T('7i')+.35,T('8a')-.4,.25,.7)
fan(T('8a')+.12,1.1); march(T('8a')+1.75,WD(8,0,'somebody')-.12,.235,.72)                 # stops dead when somebody speaks up
[tuba(T('8g')+.3+i*.5,m,.2,.22) for i,m in enumerate((45,44))]; [P(LN[(8,2)]['t1']+.1,m,.2,.9) for m in(47,53,56,62)]
rag(T('In')+.35,T('9a')-.4,.128,.6,(RB,RA),drum=.45)
pad(T('9a'),T('9b')+.2,[45,52,57],.05); wind=0
march(T('9b')+.95,T('9e')-.15,.31,.42); fan(T('9e')-.0,.65,-2); march(T('9e')+1.6,T('9f')-.1,.26,.45)
hab(T('9f')+.75,T('9g')+1.1,.14,1.0); [P(T('9g')+1.25,m,.18,1.4) for m in(45,57,60,64,69)]
rag(T('Aa')+.1,T('Ab')-.05,.135,.6,drum=.45,end=False); rag(T('Ab')+.05,T('Ac')-.05,.115,.62,(RB,),drum=.45,end=False); tip(T('Ac')+.05,T('Ad')-.05,.24,.8); hab(T('Ad')+.05,T('Ae')-.1,.155,.9)
lull(T('Ae')+.2,338.2,.42,.85); rag(338.35,TOT-1.75,.125,1.05,(RA,),drum=.7)
irn=int(1.3*SR); ir=np.random.RandomState(3).randn(irn)*np.exp(-np.arange(irn)/SR*4.2); wet=np.stack([fftconvolve(mus[:,c],np.roll(ir,c*37))[:N] for c in(0,1)],1)/np.sqrt((ir**2).sum())
mus=mus+0.13*wet; mus=np.stack([lp(mus[:,c],9500,1) for c in(0,1)],1); np.save('en/mus.npy',mus.astype(np.float32)); print('music peak',np.abs(mus).max(),'rms',np.sqrt((mus**2).mean()))
rm=np.sqrt((mus[:int(TOT)*SR].reshape(int(TOT),SR,2)**2).mean((1,2))); print(' '.join(f'{x*100:.0f}' for x in rm))
