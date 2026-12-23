import os,sys,json; os.environ['TOT']='287.45'; os.chdir('/home/claude/nb'); exec(open('sfxlib.py').read())
D=json.load(open('af/shots.json')); SH={s['id']:s for s in D['shots']}; TT0,TT1=D['title']; LN={(l['sc'],l['k']):l for l in json.load(open('af/time.json'))['lines']}
T=lambda i:SH[i]['t']; E=lambda i:SH[i]['e']; A0=lambda s,k:LN[(s,k)]['t0']; A1=lambda s,k:LN[(s,k)]['t1']
import re
def WD(s,k,w,n=0): return [x[1] for x in LN[(s,k)]['w'] if re.sub("[^a-z']","",x[0].lower()).startswith(w)][n]
def bed(a,b,x,g,f=0.8):
    n=int((b-a)*SR); x=x[:n]; m=len(x); tt=np.arange(m)/SR; put(a,x*np.minimum(1,tt/f)*np.minimum(1,(m/SR-tt)/f),g)
def step(): n=int(0.09*SR); return norm(bp(noise(0.09),180,1400)*np.exp(-np.arange(n)/SR*55))
def hoof(): n=int(0.08*SR); t=np.arange(n)/SR; return norm(np.sin(2*np.pi*620*t)*np.exp(-t*70)+0.5*bp(noise(0.08),600,2500)*np.exp(-t*80))
def splash(): n=int(1.5*SR); t=np.arange(n)/SR; x=bp(noise(1.5),350,5200)*(np.minimum(1,t/0.012)*np.exp(-t*4.2))+0.7*np.sin(2*np.pi*(120*np.exp(-t*6)+45)*t)*np.exp(-t*8); 
def splash():
    n=int(1.5*SR); t=np.arange(n)/SR; x=norm(bp(noise(1.5),350,5200))*np.minimum(1,t/0.012)*np.exp(-t*4.2)+0.7*np.sin(2*np.pi*(120*np.exp(-t*6)+45)*t)*np.exp(-t*8)
    for i in range(14): a=0.25+r.rand()*0.9; d=pop()*0.16*r.rand(); j=int(a*SR); x[j:j+len(d)]+=d[:len(x)-j]
    return norm(x)
def bray(k=2):
    out=[]
    for i in range(k):
        for kind in('hee','haw'):
            sec=0.30 if kind=='hee' else 0.42; n=int(sec*SR); t=np.arange(n)/SR; f=(620+260*t/sec) if kind=='hee' else (330-90*t/sec); ph=np.cumsum(f)/SR; saw=2*(ph%1)-1; am=1-0.45*(np.sin(2*np.pi*(34 if kind=='hee' else 27)*t)>0)
            x=saw*am+0.35*r.randn(n); x=bp(x,500,2600,1)+0.7*bp(x,900,1500,2) if kind=='hee' else bp(x,220,1500,1)+0.8*bp(x,600,1050,2)
            out.append(norm(x)*np.minimum(1,t/0.03)*np.minimum(1,(sec-t)/0.08)*(0.7 if kind=='hee' else 1)); out.append(np.zeros(int(0.04*SR)))
    return np.concatenate(out)
def boing(): n=int(0.45*SR); t=np.arange(n)/SR; return norm(np.sin(2*np.pi*np.cumsum(220+260*t/0.45+40*np.sin(2*np.pi*16*t))/SR)*np.exp(-t*6))
def ring(sec): t=np.arange(int(sec*SR))/SR; x=np.sin(2*np.pi*880*t)*(np.sin(2*np.pi*9*t)>0)+np.sin(2*np.pi*1108*t)*(np.sin(2*np.pi*9*t)<=0)+0.7*np.sin(2*np.pi*1480*t)*(np.sin(2*np.pi*6.3*t)>0.2); return norm(lp(x,5000)*np.minimum(1,t/0.02)*np.minimum(1,(sec-t)/0.08))
def murmur(sec):
    n=int(sec*SR); x=np.zeros(n)
    for v in range(9):
        f0=110+v*22; t=np.arange(n)/SR; ph=np.cumsum(f0*(1+0.06*np.sin(2*np.pi*(0.4+0.13*v)*t+v)))/SR; s=2*(ph%1)-1; g=np.interp(t,np.arange(0,sec+0.2,0.16),r.rand(len(np.arange(0,sec+0.2,0.16)))**2); x+=bp(s,300+60*v,1300+130*v,1)*g
    return norm(x)
def ding(f=1760): return chime(f)
def shutter(): x=np.zeros(int(0.2*SR)); a=tick(); x[:len(a)]=a; j=int(0.07*SR); x[j:j+len(a)]+=0.8*a; return x
def munch(sec): 
    x=np.zeros(int(sec*SR)+4000)
    for i in range(int(sec/0.26)): b=norm(bp(noise(0.11),900,4200)*np.sin(np.pi*np.arange(int(0.11*SR))/int(0.11*SR))); j=int(i*0.26*SR); x[j:j+len(b)]+=b
    return x
# 0 --------------------------------------------------------------
bed(0,TT0,crickets(TT0+0.1),0.028,1.2); [put(0.15+i*0.35,step(),0.13) for i in range(9)]; [put(0.3+i*0.35,hoof(),0.07,-0.2) for i in range(10)]
put(T('0b')+0.1,ding(1568),0.12); put(T('0b')+0.22,ding(2093),0.09)
w=WD(0,2,'tashladi'); put(WD(0,2,'ilgakni')-0.05,whoosh(0.5),0.3); put(WD(0,2,'toshga')+0.05,clank(700),0.22); put(WD(0,2,'tortdi'),creak(0.8),0.16); put(WD(0,2,'tortdi',1),creak(1.0),0.24)
u=WD(0,2,'uzildi'); put(u,pop(),0.4); put(u,whoosh(0.35),0.3); put(u+0.4,thump(),0.75); put(u+0.42,rustle(0.4),0.12); [put(u+0.9+i*0.22,chirp(),0.08) for i in range(4)]
put(T('0m')+0.05,ding(1318),0.16); put(T('0m')+0.2,ding(1976),0.12); put(T('0f')+0.1,whoosh(0.3),0.12)
q=WD(0,4,'quduq'); [put(WD(0,4,'ikki')+i*0.3,step(),0.2) for i in range(int((WD(0,4,'orqada')-WD(0,4,'ikki'))/0.3))]; put(q,whoosh(0.5),0.35); put(q+0.55,splash(),0.62)
s=WD(0,4,'sakradi')-0.35; [put(T('0i')+i*0.12,hoof(),0.22) for i in range(int((s-T('0i'))/0.12))]; put(s,whoosh(0.55),0.35); put(s+0.68,splash(),0.75)
# title
put(TT0-0.45,riser(0.7),0.22); put(TT0+0.12,whoosh(0.8),0.3); put(TT0+0.62,impact(),0.42); put(TT0+0.66,ding(1568),0.2); put(TT0+0.76,ding(2349),0.15); put(TT1-0.4,whoosh(0.6),0.3)
# 1
bed(TT1-0.1,T('3a'),city(T('3a')-TT1+0.2),0.055,0.6)
for a,g in((TT1+0.12,0.2),(TT1+0.62,0.14),(WD(1,0,'minglab')+1.3,0.1),(WD(1,0,'hammasi')+0.35,0.14),(WD(1,0,'hammasi')+0.8,0.11),(T('1e')-0.55,0.22),(T('1e')-0.1,0.2),(A1(1,5)+0.12,0.1)): put(a,horn(0.22+r.rand()*0.2),g,r.rand()*0.6-0.3)
for a in(T('1b'),T('1c'),T('1d')): put(a-0.15,whoosh(0.4),0.13)
w=WD(1,6,'lekin'); [put(w+i*0.16,hoof(),0.2) for i in range(8)]; put(A1(1,6)+0.06,bray(1)[:int(0.62*SR)],0.2,0.15)
# 2
[put(T('2a')+0.05+i*0.2,step(),0.2,0.2) for i in range(4)]; put(T('2e')+0.1,rustle(0.4),0.22); put(WD(2,4,'jarima'),thump(),0.3)
e=WD(2,5,'eshakka')+0.25; put(e,rustle(0.35),0.25,-0.2); put(e+0.35,munch(A1(2,5)-e+0.5),0.09,-0.2); put(T('2d'),whoosh(0.3),0.08)
# 3
[put(T('3a')+0.05+i*0.12,step(),0.18,-0.3) for i in range(6)]
for i in range(11): put(T('3a')+0.6+i*2.35+r.rand(),np.concatenate([chirp(),np.zeros(1500),chirp()]),0.035,0.5 if i%2 else -0.5)
put(A0(3,2)-0.15,pop(),0.32); put(T('3p')-0.12,whoosh(0.35),0.2); put(A0(3,6)-0.16,ding(1760),0.16); put(A0(3,6)-0.05,ding(2217),0.12); put(T('3f')+0.02,whoosh(0.3),0.12)
# 4
put(T('4a')+0.05,door(),0.22); [put(T('4a')+0.35+i*0.3,step(),0.12) for i in range(5)]
for i,f in enumerate((784,988,1175,1568)): put(T('4b')-0.42+i*0.11,ding(f),0.13)
put(T('4c')+0.05,whoosh(0.25),0.08); tr=A0(4,5); te=WD(4,5,"oyog'iga")
def whir(sec): t=np.arange(int(sec*SR))/SR; x=np.sin(2*np.pi*np.cumsum(172+6*np.sin(2*np.pi*1.7*t))/SR)+0.5*np.sin(2*np.pi*345*t)+0.7*norm(bp(noise(sec),700,3000)); return norm(x)
bed(tr+0.3,T('5a')-0.05,whir(T('5a')-tr),0.036,0.7); put(te+0.12,thump(),0.4); put(T('4g')+0.02,boing(),0.3); put(T('4g')+0.62,thump(),0.35)
j=WD(4,10,'tezroq')+0.1; [put(j+i*0.14,hoof(),0.2,0.3) for i in range(4)]; put(A1(4,10)+0.06,bray(1)[:int(0.36*SR)],0.13,0.3)
# 5
put(T('5a')+0.03,ding(1318),0.13); put(T('5a')+0.17,ding(1046),0.12); [put(T('5a')+0.1+i*0.2,hoof(),0.12,-0.3) for i in range(5)]
put(WD(5,1,"o'n")+0.05,ding(1976),0.12); put(T('5d')+0.02,whoosh(0.3),0.12); put(A1(5,4)+0.12,pop(),0.25)
c=[WD(5,5,'bitta'),WD(5,5,'uchta')]; put(T('5k')+0.05,whoosh(0.35),0.18); [put(T('5k')+0.6+i*0.1,tick(),0.16) for i in range(12)]; put(c[0],pop(),0.3); [put(c[1]+i*0.28,pop(),0.34) for i in range(3)]; put(c[1]+0.72,ding(2093),0.2)
put(A1(5,7)+0.1,ding(440),0.05); put(WD(5,8,'eshagimni')+0.2,boing(),0.2,-0.2); put(A1(5,8)+0.08,bray(1),0.24,-0.25)
# 6 the silence is the joke
bed(T('6a'),T('8f'),crickets(T('8f')-T('6a')+0.1),0.016,1.0)
for i in range(46): a=T('6b')+0.2+i*0.31+r.rand()*0.1; (a<T('7a')) and put(a,tick(),0.05,r.rand()*1.2-0.6)
for a,f in((T('6c')+0.25,1568),(T('6d')+0.3,1760),(T('6e')+0.2,1397),(T('6g')+1.0,1568)): put(a,ding(f),0.07,r.rand()-0.5)
put(T('6h')+0.05,whoosh(0.3),0.13); put(T('6h')+0.2,pop(),0.25)
# 7
[put(A0(7,0)+0.5+i*0.55,clank(1500),0.11,(-0.3,0.3,-0.5,0.5)[i]) for i in range(4)]
put(T('7c')-0.25,riser(0.4),0.12); put(T('7c')-0.05,whoosh(0.6),0.25); bed(T('7c'),T('7h'),norm(bp(noise(E('7g')-T('7c')+0.1),1500,6000)),0.012,0.5)
for i in range(8): put(T('7c')+0.5+i*1.45+r.rand()*0.5,ding(2600+r.randint(500)),0.03,r.rand()-0.5)
put(WD(7,1,'oltmish')+0.02,ding(1976),0.13); put(WD(7,1,'ahmoq'),thump(),0.4); put(WD(7,1,'lungining')-0.05,pop(),0.32); put(T('7g')+0.02,whoosh(0.35),0.15); put(E('7g')-0.55,impact(),0.3)
put(T('7h')-0.12,whoosh(0.45),0.22); bed(T('7h'),T('8a')-0.3,murmur(T('8a')-T('7h')),0.1,0.3); [put(T('7h')+0.3+i*0.42,clink(),0.07,r.rand()-0.5) for i in range(14)]
put(T('7i')+0.05,clink(),0.13); put(T('7j')-0.02,ring(E('7j')-T('7j')),0.13); put(T('7k'),lp(ring(1.9),1800),0.05,0.2)
# 8
[put(T('8e')+0.25+i*0.3,rustle(0.25),0.03) for i in range(2)]
z=A0(8,4); put(T('8f')-0.3,whoosh(0.6),0.3); put(z-0.32,splash(),0.6); put(z+0.9,whoosh(0.4),0.2); put(z+1.7,step(),0.4); bed(WD(8,4,'butun')-0.4,TOT,murmur(TOT-WD(8,4,'butun')+0.5),0.05,1.0)
[put(T('8g')+0.35+i*1.15,shutter(),0.3) for i in range(3)]; put(T('8h')+0.03,whoosh(0.25),0.1); put(T('8j')-0.05,whoosh(0.35),0.2); [put(T('8j')+0.05+i*0.17,hoof(),0.25,0.2) for i in range(6)]
put(T('8l')+0.05,bray(2),0.3,0.2); put(T('8m')+0.3,ding(1318),0.13); put(T('8m')+0.42,ding(1976),0.12); [put(T('8m')+0.6+i*0.07,pop(),0.1,(i%5-2)/3) for i in range(10)]
# scene wipes
for i in('2a','3a','4a','5a','6a','7a','8a'): put(T(i)-0.28,whoosh(0.5),0.2)
# mix -------------------------------------------------------------
from scipy.ndimage import maximum_filter1d,uniform_filter1d
sr,v=wf.read('af/voice.wav'); v=v.astype(np.float64); v=v/32768 if np.abs(v).max()>4 else v; v=v[:,0] if v.ndim>1 else v; v=np.pad(v,(0,max(0,N-len(v))))[:N]
b,a=sg.butter(2,75/(SR/2),'high'); v=sg.lfilter(b,a,v); en=np.sqrt(np.maximum(uniform_filter1d(v**2,int(0.05*SR)),0)+1e-9); th=0.13; g=np.where(en>th,(th/en)**0.45,1.0); v=v*g; v=v/np.percentile(np.abs(v),99.9)*0.62
voc=np.stack([v,v],1); w=int(0.35*SR); act=uniform_filter1d((en>0.012).astype(float),w); act=np.clip(act*2.2,0,1)
mus=np.load('af/mus.npy').astype(np.float64); out=voc+mus*(0.62-0.40*act)[:,None]*0.62+fx*(1.0-0.38*act)[:,None]*0.72
def limiter(x,c=0.89):
    p=np.abs(x).max(1); L=int(0.006*SR); from scipy.ndimage import maximum_filter1d,uniform_filter1d; p=maximum_filter1d(p,2*L+1); g=np.minimum(1,c/np.maximum(p,1e-6)); return x*uniform_filter1d(g,L)[:,None]
out=limiter(out*1.25); f=int(0.35*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; wf.write('af/mix.wav',SR,out.astype(np.float32)); wf.write('af/bg.wav',SR,((out-voc*1.25)).astype(np.float32)); print('ok',np.abs(out).max())
