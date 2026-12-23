import os,sys,json; os.environ['TOT']='346.67'; os.chdir('/home/claude/nb'); exec(open('sfxlib.py').read())
D=json.load(open('en/shots.json')); SH={s['id']:s for s in D['shots']}; TT0,TT1=D['title']; LN={(l['sc'],l['k']):l for l in json.load(open('en/time.json'))['lines']}
T=lambda i:SH[i]['t']; E=lambda i:SH[i]['e']; A0=lambda s,k:LN[(s,k)]['t0']; A1=lambda s,k:LN[(s,k)]['t1']
import re
def WD(s,k,w,n=0): return [x[1] for x in LN[(s,k)]['w'] if re.sub("[^a-z']","",x[0].lower().replace('é','e')).startswith(w)][n]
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

def crowd(sec,cheer=1.0):
    n=int(sec*SR); t=np.arange(n)/SR; x=0.8*norm(bp(noise(sec),350,2600))[:n]*(0.75+0.25*np.sin(2*np.pi*0.7*t))
    for v in range(16):
        f0=170+r.rand()*330; ph=np.cumsum(f0*(1+0.05*np.sin(2*np.pi*(0.5+r.rand())*t+v)+0.25*np.exp(-((t-r.rand()*sec)/0.3)**2)))/SR; y=2*(ph%1)-1; g=np.interp(t,np.arange(0,sec+.4,.35),r.rand(len(np.arange(0,sec+.4,.35)))**2); x+=0.16*cheer*bp(y,500,2300,1)*g
    return norm(x)
def ooh(sec=.8,f=300):
    n=int(sec*SR); t=np.arange(n)/SR; x=0
    for v in range(12): f0=f*(0.6+0.9*r.rand()); ph=np.cumsum(f0*(1+0.12*np.exp(-t*5)))/SR; x=x+bp(2*(ph%1)-1,300,1100,1)
    x=x+3*bp(noise(sec),900,3000)[:n]*np.exp(-t*8)*0.1; return norm(x*np.minimum(1,t/.05)*np.minimum(1,(sec-t)/.3))
def clap(sec):
    x=np.zeros(int(sec*SR)+3000)
    for i in range(int(sec*70)): d=norm(bp(noise(.03),800+r.rand()*900,3500))*np.exp(-np.arange(int(.03*SR))/SR*120); j=int(r.rand()*sec*SR); x[j:j+len(d)]+=d*(.3+.7*r.rand())
    return norm(x)
def shot():
    n=int(.9*SR); t=np.arange(n)/SR; x=noise(.9)[:n]*np.exp(-t*38)+1.1*np.sin(2*np.pi*(70+120*np.exp(-t*40))*t)*np.exp(-t*14); e=bp(noise(.9),200,1800)[:n]*np.exp(-t*7)*.35; e=np.roll(e,int(.11*SR)); e[:int(.11*SR)]=0; return norm(x+e)
def putt(sec,rate=11.0,f=78):                         # brass-era car engine
    n=int(sec*SR); x=np.zeros(n+4000); tt=np.arange(int(.075*SR))/SR; i=0; a=0.
    while a<sec: p=(np.sin(2*np.pi*f*(1+.12*r.rand())*tt)+.6*bp(noise(.075),180,1400)[:len(tt)])*np.exp(-tt*46)*(1 if i%4 else 1.35); j=int(a*SR); x[j:j+len(p)]+=p; a+=(1/rate)*(1+.05*r.randn()); i+=1
    return norm(x[:n])
def honk(): n=int(.34*SR); t=np.arange(n)/SR; x=2*((np.cumsum(330-70*np.maximum(0,t-.2)/.14)/SR)%1)-1; return norm(bp(x,350,1900,1)*np.minimum(1,t/.012)*np.minimum(1,(.34-t)/.06))
def bark(f=430):
    n=int(.2*SR); t=np.arange(n)/SR; fr=f*(1+.5*np.sin(np.pi*np.minimum(1,t/.13)))*(1-.5*np.maximum(0,t-.1)/.1); ph=np.cumsum(fr)/SR; x=(2*(ph%1)-1)+.7*r.randn(n); x=bp(x,500,2200,1)+.6*bp(x,900,1500,2); return norm(x*np.minimum(1,t/.008)*np.exp(-t*13))
def moo(sec=1.3):
    n=int(sec*SR); t=np.arange(n)/SR; fr=138+46*np.sin(np.pi*np.minimum(1,t/(sec*.9)))-22*t/sec; ph=np.cumsum(fr*(1+.012*np.sin(2*np.pi*6*t)))/SR; x=2*(ph%1)-1; op=np.minimum(1,t/.35); x=bp(x,120,480,1)*(1-.4*op)+op*(bp(x,380,900,1)*.9+.25*bp(x,1000,1800,1)); return norm(x*np.minimum(1,t/.12)*np.minimum(1,(sec-t)/.3))
def snore():
    n=int(1.5*SR); t=np.arange(n)/SR; x=np.zeros(n); k=t<.85; ph=np.cumsum(62+10*np.sin(2*np.pi*3*t))/SR; b0=(2*(ph%1)-1)*(.6+.4*r.rand(n)); x+=bp(b0+.5*r.randn(n),180,1100,1)*np.where(k,np.sin(np.pi*t/.85),0); w=np.where(~k,np.sin(np.pi*(t-.85)/.65),0); x=norm(x)+.4*w*np.sin(2*np.pi*np.cumsum(760-240*(t-.85))/SR); return norm(x)
def gulp(): n=int(.22*SR); t=np.arange(n)/SR; return norm(np.sin(2*np.pi*np.cumsum(230+520*(t/.22)**2)/SR)*np.sin(np.pi*t/.22)**.6)
def dice(sec=.8):
    x=np.zeros(int(sec*SR)+4000); a=0.
    while a<sec: d=clank(1800+r.randint(900))[:int(.05*SR)]; d=d*np.exp(-np.arange(len(d))/SR*90); j=int(a*SR); x[j:j+len(d)]+=d*(1-a/sec*.6); a+=.05+.05*r.rand()+a*.09
    return norm(x)
def runs(a,b,rate,g,pan=0.0,k=1):
    t=a
    while t<b: 
        for q in range(k): put(t+r.rand()*.05*(q>0),step(),g*(.8+.4*r.rand()),max(-1,min(1,pan+(r.rand()-.5)*.5*(k>1))))
        t+=1/rate
def snip(): x=np.zeros(int(.3*SR)); a=clank(3200)[:int(.06*SR)]; x[:len(a)]+=a*np.exp(-np.arange(len(a))/SR*60); j=int(.11*SR); c=norm(bp(noise(.05),3000,9000))[:int(.05*SR)]; x[j:j+len(c)]+=c*.8; return x
def record(): n=int(.5*SR); t=np.arange(n)/SR; f=np.where(t<.18,900+3200*t/.18,4100-3600*(t-.18)/.32); return norm(np.sin(2*np.pi*np.cumsum(f)/SR)*.4+bp(noise(.5),900,6000)[:n])*np.minimum(1,(0.5-t)/.1)
def stomach(sec=1.0): n=int(sec*SR); t=np.arange(n)/SR; f=70+45*np.abs(np.sin(2*np.pi*2.3*t))+25*np.sin(2*np.pi*7*t); return norm(lp(2*((np.cumsum(f)/SR)%1)-1,520)*(0.3+.7*np.abs(np.sin(2*np.pi*4.3*t)))*np.sin(np.pi*t/sec))
cut=lambda i,g=.13: put(T(i)-.12,whoosh(.32),g)
# 0 cold open
bed(0,T('0b')-.02,crowd(T('0b')+.1),.05,.5); [put(.3+i*1.7,chirp(),.03,.4) for i in range(3)]
bed(T('0b')-.05,T('0c'),putt(T('0c')-T('0b')+.1),.17,.1); put(T('0b')+.15,honk(),.22,.2); put(WD(0,0,'poison')-.05,gulp(),.22); put(WD(0,0,'poison')+.42,ding(2349),.09); put(T('0d')+.35,snore(),.2,-.2)
bed(T('0e')-.05,T('0f'),clap(T('0f')-T('0e')+.1),.06,.3); put(WD(0,0,'fourth')-.05,pop(),.34); put(WD(0,0,'fourth')+.03,ding(1976),.13)
put(T('0f')+.22,shutter(),.45); put(T('0f')+.22,thump(),.2); put(WD(0,0,'true')-.05,impact(),.22)
put(TT0-.4,riser(.6),.2); runs(TT0+.1,TT1-.3,9,.12,0,3); put(TT0+.18+.24,impact(),.36); put(TT0+.52+.24,impact(),.42); put(TT0+1.0,ding(1568),.16); [put(TT0+.35+i*.31,bark(400+60*(i%2)),.12,-.5) for i in range(5)]; put(TT1-.35,whoosh(.55),.3)
# 1
bed(TT1-.05,T('1f'),crowd(T('1f')-TT1+.1,.5),.032,.6); bed(T('1f')-.1,T('Ib'),crowd(T('Ib')-T('1f')+.2,.4),.018,.3); bed(T('1g')-.1,T('Ic'),crowd(T('Ic')-T('1g')+.2,.4),.018,.3)
bed(T('1c'),T('1e'),norm(sum(np.sin(2*np.pi*(4100+300*i)*np.arange(int(4.8*SR))/SR) for i in range(3))*(np.sin(2*np.pi*17*np.arange(int(4.8*SR))/SR)>0)),.006,.4)
for q in(1,2): put(WD(1,0,('saint','ninety','twenty')[q])-.06,pop(),.28)
put(WD(1,0,'saint')+.08,pop(),.28); put(T('1d')+.5,moo(1.1),.05,.5); [put(WD(1,0,'plan')-.55+i*.22,pop(),.22,(-.3,0,.3)[i]) for i in range(3)]
for w,n in(('fred',0),('thomas',0),('felix',0)): put(WD(1,1,w,n)-.06,pop(),.3); put(WD(1,1,w,n),ding(1760),.07)
bed(T('Ib'),T('1g'),crickets(2.5),.022,.2); runs(T('Ib')+.1,T('1g')-.05,3.9,.22,0); cut('Ib'); cut('1g')
# 2
bed(T('Ic'),T('Id'),norm(lp(noise(7),900)*(0.6+.4*np.sin(2*np.pi*.33*np.arange(int(7*SR))/SR))),.04,.5); runs(56.3,60.6,3.9,.13); [put(59.15+i*.17+.55,ding(2093+ (i%3)*260),.09,(i%2)*.4-.2) for i in range(9) if 59.7+i*.17<T('Id')]
cut('Id',.2); bed(T('Id'),T('Iw'),murmur(T('Iw')-T('Id')+.1),.035,.4); put(61.8,pop(),.26); [put(63.5+i*.13,clink(),.09,.3) for i in range(7)]; put(64.15,dice(.8),.26); put(65.0,buzz()[:int(.35*SR)],.07); put(WD(2,0,'game')+.15,ooh(.7,260),.08)
cut('Iw',.2); runs(T('Iw')+.1,67.3,3.2,.16); put(67.35,pop(),.22); bed(67.35,T('2a'),creak(.9).repeat(1) if 0 else norm(np.concatenate([creak(.8)]*4)),.05,.1); [put(67.4+i*.19,hoof(),.1,.2) for i in range(11)]
bed(T('2a'),T('3a'),crowd(T('3a')-T('2a')+.1,.4),.018,.4); [put(T('2a')+i*.24,step(),.17) for i in range(5)]; [put(WD(2,0,w,n)-.03,pop(),.26,.3) for w,n in(('long',0),('long',1),('street',0))]
put(WD(2,0,'scissors')+.02,snip(),.3,.3); [put(T('2d')+.12+i*.28,snip(),.34,.1) for i in range(4)]; put(WD(2,0,'shorts')-.05,pop(),.3); put(WD(2,0,'shorts')+.1,rustle(.4),.2); put(LN[(2,2)]['t0']-.1,snip(),.2,.2)
# 3 the start
put(WD(3,0,'bang')-.02,shot(),.8); bed(WD(3,0,'bang')+.1,T('3c')+.1,crowd(T('3c')-T('3a')+.2,1.0),.12,.25); runs(T('3b'),T('3d'),9.5,.12,0,3); put(T('3b')-.05,whoosh(.5),.2)
bed(T('3c')-.05,T('3f')-.02,putt(T('3f')-T('3c')+.1,12),.12,.3); put(T('3d')+.3,honk(),.17,-.2); put(T('3d')+.65,honk(),.14,-.2); put(T('3e')+.12,ding(1568),.05); cut('3e')
runs(T('3f'),T('3g'),7,.11,0,3); [put(WD(3,0,'breathed')-.35+i*.42,norm(bp(noise(.16),500,2600)*np.exp(-np.arange(int(.16*SR))/SR*22)),.17,(-.3,.2,-.1)[i]) for i in range(3)]
bed(T('3g'),T('3i'),norm(lp(noise(5),700)),.03,.5); put(LN[(3,2)]['t1']+.02,moo(1.0),.2,.4)
for i in range(4): put(T('3i')+.6+i*1.1,chirp(),.03,.5)
put(T('3j')+.1,splash()*.6,.08,.3); put(WD(3,3,'well')+.35,gulp(),.12,.3); put(T('3k')+3.6,thump(),.0); put(WD(3,3,'he')+.02,thump(),.34); put(WD(3,3,'eighteen')-.05,pop(),.3); [put(T('3m')+.35+i*.8,thump(),.2,(-.3,.3,0)[i]) for i in range(3)]
# 4 Lorz
runs(T('4a'),WD(4,0,'cramp'),5.2,.2,0); put(WD(4,0,'cramp')-.04,boing(),.24); put(WD(4,0,'idea')-.1,ding(1568),.2); put(WD(4,0,'idea')+.0,ding(2349),.16)
bed(T('4c'),T('4h'),putt(T('4h')-T('4c')+.1,10.5),.12,.3); put(T('4c')+.35,honk(),.2,-.2); put(WD(4,0,'car')-.12,whoosh(.35),.25); put(WD(4,0,'car')+.22,boing(),.12); put(WD(4,2,'ten')-.06,pop(),.28)
bed(T('4f')-.05,T('4g'),clap(T('4g')-T('4f')+.1),.09,.3); bed(T('4f')-.05,T('4g'),crowd(T('4g')-T('4f')+.1),.05,.3); runs(T('4g'),T('4i'),5.5,.15,0,2); put(T('4g')+.4,honk(),.13,.2); cut('4h')
g=WD(4,2,'broke'); bed(T('4i')-.02,g-.02,putt(max(.2,g-T('4i')),10.5),.13,.1); [put(g-.25+i*.21,bang()*.9,.3-.06*i) for i in range(2)]; put(g+.3,norm(putt(1.1,5)*np.linspace(1,.2,int(1.1*SR))),.11); put(g+.35,norm(bp(noise(2.2),2500,8000)*np.exp(-np.arange(int(2.2*SR))/SR*1.6)),.07)
put(T('4j')+.1,whoosh(.3),.14); put(T('4j')+.75,thump(),.26); put(WD(4,2,'stretched'),creak(.8),.13); runs(T('4k'),T('5a')-.05,5,.17)
# 5 Felix
[put(T('5a')+.4+i*1.3+r.rand()*.5,np.concatenate([chirp(),np.zeros(1400),chirp()]),.045,(i%2)*.8-.4) for i in range(18) if T('5a')+.4+i*1.3<T('6a')-1]
runs(T('5a'),T('5b')-.1,4.8,.15); bed(T('5b')+.4,WD(5,0,'but')-.3,murmur(4.5),.05,.4); put(T('5b')+2.6,moo(1.2),.11,-.5); put(WD(5,0,'starving')-.05,stomach(.95),.2); put(WD(5,0,'orchard')-.28,ding(1760),.13); put(WD(5,0,'orchard')-.16,ding(2217),.11)
put(T('5d')+.0,munch(1.9),.17); put(WD(5,0,'apples')+.35,stomach(1.2),.26); put(WD(5,0,'agree')+.1,stomach(.8),.18)
put(T('5g')+1.5,rustle(.4),.0); put(WD(5,2,'lay')+.85,thump(),.24); put(WD(5,2,'lay')+.7,rustle(.6),.13); [put(WD(5,2,'asleep')+.5+i*1.62,snore(),.17,-.1) for i in range(4) if WD(5,2,'asleep')+2+i*1.62<T('6a')+.3]
# 6 the dogs
runs(T('6a'),T('6b')-.05,5.7,.17); runs(T('6a'),T('6b')-.05,5.4,.08,-.4); put(WD(6,0,'len')-.06,pop(),.28); bed(T('6b'),T('6c'),clap(T('6c')-T('6b')+.1),.028,.8); put(WD(6,0,'jan')-.06,pop(),.24); bed(T('6b'),T('6c'),crowd(T('6c')-T('6b')+.1,.6),.022,.6); runs(T('6c'),T('6d')-.05,5.7,.17)
put(T('6d')-.03,record(),.14); [put(WD(6,0,'dogs')+.25+i*.23,bark((390,520,450)[i%3]),.32,(-.4,0,.4)[i%3]) for i in range(4)]
a=T('6e'); i=0
while a<T('6h')-.2: put(a,bark((390,540,450)[i%3]*(1+.1*r.rand())),.17 if a<T('6g') else .1,-.3+.2*(i%3)); a+=.2+.22*r.rand(); i+=1
runs(T('6e'),T('6h'),7.2,.17,.2); runs(T('6e'),T('6h'),11,.07,-.3,2); put(WD(6,2,'mile')-.06,pop(),.26); runs(T('6h'),WD(6,2,'ninth')+.4,5.7,.16); put(WD(6,2,'ninth')-.05,pop(),.28); put(WD(6,2,'ninth')+.03,ding(1976),.1)
put(T('6j')+.2,chirp(),.05); put(WD(6,2,'apologized')+.85,bark(480),.26,.1)
# 7 the strychnine
runs(T('7a'),T('7b'),3.6,.16,0,2); bed(T('7a'),T('Ip'),crickets(9),.012,.8); put(WD(7,0,'well')+.75,ding(440),.06); cut('Ip',.18)
e=229.45; put(e+.12,tick(),.35); put(e+.14,norm(bp(noise(.12),1500,7000)*np.exp(-np.arange(int(.12*SR))/SR*50)),.25); put(e+.95,gulp(),.24); [put(230.95+i*.17,ding(1200+r.randint(500)),.045) for i in range(7)]; bed(231.2,T('7c'),norm(sum(np.pad(gulp()*(.4+.6*r.rand()),(int(q*SR),0))[:int(3.6*SR)] if len(np.pad(gulp(),(int(q*SR),0)))>=int(3.6*SR) else np.pad(gulp()*(.4+.6*r.rand()),(int(q*SR),int(3.6*SR)-int(q*SR)-len(gulp()))) for q in np.arange(.05,3.3,.19))),.05,.3)
put(WD(7,0,'strychnine',1)-.0,whoosh(.25),.12); put(WD(7,0,'rat')-.04,impact(),.34); put(WD(7,0,'rat')+.12,norm(np.sin(2*np.pi*np.cumsum(2300+900*np.sin(np.pi*np.arange(int(.22*SR))/(.22*SR)))/SR)*np.sin(np.pi*np.arange(int(.22*SR))/(.22*SR))),.13,-.5); [put(233.72+i*.055,tick(),.13,-.6) for i in range(9)]
put(WD(7,0,'tiny')-.05,ding(2093),.06); put(WD(7,0,'brandy')-.1,pop(),.3); put(WD(7,0,'brandy')+.35,gulp(),.24); put(WD(7,0,'brandy')+.6,gulp(),.2)
bed(T('7e'),T('8a')-.4,crickets(T('8a')-T('7e')),.014,.8); put(T('7h')-.1,whoosh(.7),.2); put(T('7h')+.35,moo(1.4),.17,-.3); put(T('7i')-.1,whoosh(.35),.16); put(WD(7,4,'please')-.06,pop(),.32); put(WD(7,4,'please'),ding(988),.1); put(WD(7,4,'please')+.16,ding(784),.1)
# 8 the winner
bed(T('8a')-.1,T('8e')+1.0,crowd(T('8e')-T('8a')+1.2),.075,.6); put(WD(8,0,'roared')-.15,ooh(1.2,380),.12); put(WD(8,0,'winner')+.4,ooh(1.0,430),.1); runs(T('8a'),T('8b')+1.3,5,.1); put(T('8b')+1.15,pop(),.25); bed(T('8b')+1.0,T('8d')+1.5,clap(6.4),.08,.5); [put(WD(8,0,'clean')-.12+i*.16,ding(2093+i*330),.09,(i%2)*.4-.2) for i in range(4)]
put(WD(8,0,"president's")-.06,pop(),.26); put(WD(8,0,'congratulate')+.05,rustle(.3),.12); put(WD(8,0,'medal'),ding(1760),.1); put(WD(8,0,'somebody')-.12,record(),.24)
put(LN[(8,1)]['t1']+.03,ooh(.75,330),.24); [put(T('8g')+.32+i*.0,tick(),.0) for i in range(1)]; [put(T('8g')+.25+i*.9,np.concatenate([chirp()]),.0) for i in range(1)]; put(LN[(8,2)]['t1']+.12,ooh(.5,240),.1)
for a in(T('In')-.02,284.73,286.88): put(a-.05,whoosh(.45),.26); put(a+.3,thump(),.4); put(a+.3,rustle(.2),.2)
put(WD(8,3,'won'),ding(1568),.1); put(WD(8,3,'won')+.12,ding(2093),.1); bed(WD(8,3,'won'),T('8h'),clap(2.4),.05,.4); runs(T('8h'),T('9a')-.1,5.6,.2)
# 9 Hicks
[put(T('9a')+.3+i*.9,chirp(),.05,.4) for i in range(3)]; put(WD(9,0,'comes')+.35,creak(.8),.07); bed(WD(9,0,'here',1),T('9f')-.1,crowd(T('9f')-WD(9,0,'here',1)+.1,.7),.045,1.0); runs(T('9b')+.6,T('9d')+2.4,3.0,.17,0,2); [put(T('9c')+.1+i*.115,norm(bp(noise(.05),700,2500)*np.exp(-np.arange(int(.05*SR))/SR*70)),.09,(i%2)*.5-.25) for i in range(44)]
put(WD(9,0,'three')-.05,pop(),.3); put(WD(9,0,'it')-.1,ding(1318),.08); bed(T('9e')-.4,T('9f')-.05,clap(T('9f')-T('9e')+.5),.05,.6)
put(T('9f')-.1,snore(),.2,-.1); put(WD(9,1,'woke')-.1,ding(1976),.13); put(WD(9,1,'woke')+.05,rustle(.35),.16); put(WD(9,1,'stretched')-.1,creak(.7),.12); put(T('9f')+.9,chirp(),.05,.4); bed(T('9g')-.1,T('Aa')+.3,crowd(T('Aa')-T('9g')+.5),.045,.4); put(WD(9,1,'fourth')-.33,pop(),.32); put(WD(9,1,'fourth')+.05,ding(2093),.12)
# A
bed(T('Aa'),T('Ab'),crickets(T('Ab')-T('Aa')+.1),.014,.8); bed(T('Ab')-.05,T('Ac'),putt(T('Ac')-T('Ab')+.1),.12,.15); put(T('Ab')+.3,honk(),.16,.2); put(WD(10,0,'poison')-.05,gulp(),.2); put(T('Ad')+.3,snore(),.16,-.1); runs(T('Ad')+2.0,T('Ae')-.2,5,.07,.3)
bed(T('Ae'),TOT-.4,crickets(TOT-T('Ae')),.02,.8); put(337.55,snore(),.15,-.1); put(338.3,whoosh(.4),.2); put(338.62,ding(1318),.13); put(338.74,ding(1976),.12); put(340.1,moo(1.1),.12,-.4); [put(341.9+i*.3,bark(470),.1,.4) for i in range(2)]
for i in('Ic','3a','4a','5a','6a','7a','8a','9a','Aa'): put(T(i)-.28,whoosh(.5),.2)
# mix -------------------------------------------------------------
from scipy.ndimage import maximum_filter1d,uniform_filter1d
sr,v=wf.read('en/voice.wav'); v=v.astype(np.float64); v=v/32768 if np.abs(v).max()>4 else v; v=v[:,0] if v.ndim>1 else v; v=np.pad(v,(0,max(0,N-len(v))))[:N]
b,a=sg.butter(2,75/(SR/2),'high'); v=sg.lfilter(b,a,v); en=np.sqrt(np.maximum(uniform_filter1d(v**2,int(0.05*SR)),0)+1e-9); th=0.13; g=np.where(en>th,(th/en)**0.45,1.0); v=v*g; v=v/np.percentile(np.abs(v),99.9)*0.62
voc=np.stack([v,v],1); w=int(0.35*SR); act=uniform_filter1d((en>0.012).astype(float),w); act=np.clip(act*2.2,0,1)
mus=np.load('en/mus.npy').astype(np.float64); out=voc+mus*(0.62-0.45*act)[:,None]*0.62+fx*(1.0-0.46*act)[:,None]*0.72
def limiter(x,c=0.89):
    p=np.abs(x).max(1); L=int(0.006*SR); from scipy.ndimage import maximum_filter1d,uniform_filter1d; p=maximum_filter1d(p,2*L+1); g=np.minimum(1,c/np.maximum(p,1e-6)); return x*uniform_filter1d(g,L)[:,None]
out=limiter(out*1.08); f=int(0.35*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; wf.write('en/mix.wav',SR,out.astype(np.float32)); wf.write('en/bg.wav',SR,((out-voc*1.08)).astype(np.float32)); print('ok',np.abs(out).max())
