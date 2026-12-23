import os,sys,json; os.environ['TOT']='287.45'; os.chdir('/home/claude/nb'); exec(open('sfxlib.py').read())
from scipy.signal import fftconvolve
SH={s['id']:s for s in json.load(open('af/shots.json'))['shots']}; TT0,TT1=json.load(open('af/shots.json'))['title']
def midi(m): return 440*2**((m-69)/12)
mus=np.zeros((N,2)); C={}
def add(t0,x,vol,pan=0.0):
    j=int(t0*SR)
    if j<0: return
    k=min(len(x),N-j)
    if k>0: mus[j:j+k,0]+=x[:k]*vol*(1-max(0,pan)); mus[j:j+k,1]+=x[:k]*vol*(1+min(0,pan))
def pluck(m,d=1.2,br=0.5,dec=0.996):          # Karplus-Strong string: dutar / pizzicato
    key=(m,d,br,dec)
    if key in C: return C[key]
    f=midi(m); n=int(d*SR); p=int(round(SR/f)); rs=np.random.RandomState(m); ex=rs.uniform(-1,1,p); ex=lp(np.tile(ex,3),min(9000,f*8*(0.5+br)))[p:2*p]; ex-=ex.mean()
    x=np.zeros(n); x[:p]=ex; b=np.zeros(p+2); b[0]=1; a=np.zeros(p+2); a[0]=1; a[p]=-dec*0.5; a[p+1]=-dec*0.5; y=sg.lfilter([1.0],a,x); e=np.minimum(1,(n-np.arange(n))/(0.05*SR)); C[key]=norm(y*e); return C[key]
def dut(t,m,v=0.3,d=1.2,pan=0.1): add(t,pluck(m,d),v,pan); add(t+0.012,pluck(m+0,d,0.8),v*0.35,-pan)
def piz(t,m,v=0.3,pan=-0.15): add(t,pluck(m,0.45,0.25,0.97),v,pan)
def doi(t,hi,v=0.3):
    k=('doi',hi)
    if k not in C: tt=np.arange(int(0.3*SR))/SR; C[k]=norm(np.sin(2*np.pi*(85+40*np.exp(-tt*40))*tt)*np.exp(-tt*15)+0.12*bp(noise(0.3),300,1500)*np.exp(-tt*40)) if not hi else norm(0.5*np.sin(2*np.pi*230*tt)*np.exp(-tt*30)+bp(noise(0.3),2200,7000)*np.exp(-tt*38))
    add(t,C[k],v,-0.1 if hi else 0.05)
def flute(t,m,d,v=0.1,pan=0.2):
    n=int(d*SR); tt=np.arange(n)/SR; vib=1+0.005*np.sin(2*np.pi*5.2*tt)*np.minimum(1,tt/0.3); ph=2*np.pi*np.cumsum(midi(m)*vib)/SR; x=np.sin(ph)+0.28*np.sin(2*ph)+0.08*np.sin(3*ph)+0.05*bp(noise(d),1500,5000)[:n]
    add(t,x*np.minimum(1,tt/0.06)*np.minimum(1,(d-tt)/0.12),v,pan)
def pad(a,b,ms,v):
    n=int((b-a)*SR); tt=np.arange(n)/SR; x=sum(np.sin(2*np.pi*midi(m)*tt*(1+0.0008*np.sin(tt*0.7+m)))+0.3*np.sin(4*np.pi*midi(m)*tt) for m in ms)/len(ms); add(a,x*np.minimum(1,tt/0.8)*np.minimum(1,(b-a-tt)/0.8),v)
def seq(a,b,bt,f):
    k=0; t=a
    while t<b-0.05: f(t,k); t+=bt; k+=1
T=lambda i:SH[i]['t']
# 0 night at the well: sly hijaz tune (D Eb F# G A)
hj=[62,63,66,67,69,67,66,63]; tn=[74,75,78,75,74,69,70,69]
pad(0,T('0d'),[38,45,50],0.09)
def s0(t,k):
    if k%2==0: dut(t,[50,57,51,57][(k//2)%4],0.26,1.4)
    if k%8 in(1,3,6): dut(t,hj[(k*3)%8]+12,0.15,1.0,-0.2)
    if k%16==8: flute(t,tn[(k//16)%8],1.5,0.055)
seq(0.3,T('0d'),0.42,s0)
def s0b(t,k):
    piz(t,[50,57,50,58][k%4],0.3); (k%2) and piz(t,hj[k%8]+12,0.2,0.2); doi(t,k%4==2,0.12)
seq(T('0d'),T('0e'),0.36,s0b); pad(T('0e'),T('0f'),[50,57,62],0.08); [flute(T('0m')+i*0.42,m,0.5,0.08) for i,m in enumerate([74,78,81])]
seq(T('0f'),T('0i')+0.5,0.36,s0b)
# title
def gr(t,k,root=50,v=1.0,mel=(74,76,78,81,78,76,74,73)):
    dut(t,[root,root+7,root+12,root+7,root+14,root+7,root+12,root+10][k%8],0.24*v if k%4 else 0.34*v,0.8); doi(t,k%4 in(1,3),(0.13 if k%4 in(1,3) else 0.28)*v)
    if k%4==0: dut(t,mel[(k//4)%len(mel)],0.24*v,1.2,-0.25)
    if k%8==6: dut(t,mel[(k//4)%len(mel)]+3-1,0.12*v,0.7,-0.25)
for i in range(8): doi(TT0-0.55+i*0.075,1,0.05+i*0.02)
seq(TT0+0.05,TT1-0.35,0.2,lambda t,k:gr(t,k,50,1.7,(74,78,81,86)))
[dut(TT1-0.3,m,0.4,1.6) for m in(50,57,62,66,74)]
# 1 traffic: bouncy
seq(TT1+0.6,T('2a')-0.2,0.27,lambda t,k:gr(t,k,48 if (k//32)%2 else 50,0.72))
# 2 inspector: tiptoe pizzicato
def s2(t,k):
    p=[45,0,52,0,45,0,51,0,43,0,50,0,45,0,52,53]; m=[69,0,0,72,0,71,0,0,67,0,0,71,0,69,0,0]
    if p[k%16]: piz(t,p[k%16],0.42)
    if m[k%16]: piz(t,m[k%16],0.26,0.25)
    if k%4==2: doi(t,1,0.08)
seq(T('2a')+0.1,T('3a')-0.2,0.24,s2)
# 3 So'roqbek: bright, curious
def s3(t,k):
    ch=[(48,64,67),(45,60,64),(41,60,65),(43,59,62)][(k//8)%4]
    if k%4==0: dut(t,ch[0],0.3,1.4)
    if k%4==2: piz(t,ch[1]+12,0.2); piz(t,ch[2]+12,0.18,0.2)
    if k%8 in(3,5,6): dut(t,ch[k%3 if k%3 else 1]+12,0.1,0.8,-0.3)
    if k%8==4: doi(t,1,0.07)
seq(T('3a')+0.1,T('3p')-0.1,0.27,s3); pad(T('3p'),T('3f'),[52,59,64],0.05); seq(T('3f'),T('4a')-0.2,0.27,s3)
# 4 flat: cosy waltz
def s4(t,k):
    ch=[(43,59,62),(40,59,64),(45,60,64),(50,60,66)][(k//6)%4]
    if k%3==0: dut(t,ch[0],0.3,1.2)
    else: piz(t,ch[1]+12,0.15); piz(t,ch[2]+12,0.15,0.2)
    if k%6==0: flute(t,[74,71,72,69][(k//6)%4],0.95,0.04)
seq(T('4a')+0.1,T('4f'),0.33,s4)
def rob(t,k): piz(t,[45,46,47,48,49,50,51,52][k%8]+(k//8)%2*2,0.32); (k%2) and piz(t,[57,58,59,60][k%4],0.16,0.2)
seq(T('4f'),T('4g')-0.25,0.24,rob); seq(T('4g')+0.5,T('5a')-0.2,0.33,s4)
# 5 shop
seq(T('5a')+0.1,T('5g')-0.35,0.25,lambda t,k:gr(t,k,45,0.55,(69,72,76,74,72,71,69,67))); seq(T('5h')+0.1,T('6a')-0.5,0.25,lambda t,k:gr(t,k,45,0.7,(69,72,76,81)))
# 6 silent teahouse: almost nothing
pad(T('6a'),T('6c'),[45,52,57],0.05); [dut(T('6a')+0.3+i*1.1,m,0.16,2.0) for i,m in enumerate([57,60,64,62])]
[piz(T('6h')+1.25+i*0.33,m,0.4) for i,m in enumerate([57,56,55,50])]
# 7 the joke
seq(T('7a')+0.1,T('7b')-0.1,0.3,s2); pad(T('7c'),T('7f'),[38,45,50],0.06)
seq(T('7c')+0.05,T('7f'),0.4,lambda t,k:(dut(t,[50,57,51,57][k%4],0.2,1.0),(k%4==2) and flute(t,tn[(k//4)%8],0.7,0.035)))
seq(T('7f'),T('7g')-0.1,0.3,lambda t,k:(piz(t,38+(k%8),0.3),doi(t,0,0.12)))
[dut(T('7g'),m,0.3,1.4) for m in(50,57,62,66)]
b=SH['7g']['e']-0.75
[doi(b-0.5+i*0.07,1,0.05+0.02*i) for i in range(7)]
seq(T('7h')+0.02,T('8a')-0.55,0.2,lambda t,k:gr(t,k,50,1.35,(74,78,81,86,85,81,78,76))); [dut(T('8a')-0.5,m,0.35,1.8) for m in(50,57,62,66,74)]
# 8 goodbye: tender
pad(T('8a')+0.3,T('8f')-0.1,[50,57,62,66],0.07)
def s8(t,k):
    ch=[(50,62,66,69),(47,59,62,66),(43,59,62,67),(45,61,64,69)][(k//8)%4]; dut(t,ch[[0,1,2,3,2,1,2,3][k%8]],0.24 if k%8 else 0.34,1.8,0.1)
    if k%8==4: flute(t,[81,78,79,76][(k//8)%4],1.3,0.045)
seq(T('8a')+0.4,T('8e')+0.2,0.36,s8); seq(T('8e')+0.4,T('8f')-0.6,0.5,s8)
[doi(T('8f')-0.45+i*0.06,1,0.04+0.02*i) for i in range(7)]
seq(T('8f'),T('8j')-0.05,0.22,lambda t,k:gr(t,k,50,0.8)); seq(T('8j')+0.05,T('8k'),0.24,lambda t,k:(piz(t,[38,45,41,45][k%4],0.4),doi(t,k%2,0.2)))
seq(T('8k'),T('8l')-0.05,0.22,lambda t,k:gr(t,k,50,0.7)); seq(T('8l'),TOT-1.9,0.2,lambda t,k:gr(t,k,50,1.5,(74,78,81,86,85,81,78,81)))
[dut(TOT-1.85,m,0.5,1.8) for m in(38,50,57,62,66,74)]; [doi(TOT-1.85,h,0.4) for h in(0,1)]
irn=int(1.6*SR); ir=np.random.RandomState(3).randn(irn)*np.exp(-np.arange(irn)/SR*3.4); wet=np.stack([fftconvolve(mus[:,c],np.roll(ir,c*37))[:N] for c in(0,1)],1)/np.sqrt((ir**2).sum())
mus=mus+0.16*wet; mus=np.stack([lp(mus[:,c],9500,1) for c in(0,1)],1); np.save('af/mus.npy',mus.astype(np.float32)); print('music peak',np.abs(mus).max(),'rms',np.sqrt((mus**2).mean()))
