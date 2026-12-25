import os,json; os.chdir('/home/claude/nb/hb')
TL=json.load(open('tl.json')); D=TL['TOTAL']; os.environ['TOT']=str(D)
exec(open('../sfxlib.py').read())
LN={l['f']:l for l in TL['LN']}; W=[w for c in TL['caps'] for w in c['w']]
def wt(f,s,n=0): l=LN[f]; return [w[0] for w in W if l['t0']-.1<=w[0]<=l['t1'] and w[2].lower().startswith(s)][n]
voc=load('voice.wav')[:N]; voc=np.pad(voc,((0,N-len(voc)),(0,0)))
mus=np.zeros(N)
def midi(m): return 440*2**((m-69)/12)
def add(t0,x,v):
    j=int(t0*SR); k=min(len(x),N-j)
    if k>0 and j>=0: mus[j:j+k]+=x[:k]*v
def T(d): return np.arange(int(d*SR))/SR
def pluck(m,d=.5,b=3.5): f=midi(m); t=T(d); return sum((1/h)*np.sin(2*np.pi*f*h*t)*np.exp(-t*(b+h*2.2)) for h in range(1,7))*np.minimum(1,t/.002)
def brass(m,d=.3): f=midi(m); t=T(d); x=sum((1/h**1.15)*np.sin(2*np.pi*f*h*t*(1+.0015*np.sin(2*np.pi*5.5*t))) for h in range(1,10)); return x*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)*.55
def bass(m,d=.32): f=midi(m); t=T(d); return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t))*np.exp(-t*4.2)*np.minimum(1,t/.004)
def clar(m,d=.3): f=midi(m); t=T(d); return sum(a*np.sin(2*np.pi*f*h*t*(1+.002*np.sin(2*np.pi*5*t))) for h,a in [(1,1),(3,.42),(5,.2),(7,.08)])*np.minimum(1,t/.018)*np.minimum(1,(d-t)/.05)*.6
def strn(m,d): f=midi(m); t=T(d); return sum((1/h)*np.sin(2*np.pi*f*h*t*(1+.0022*np.sin(2*np.pi*5.2*t+h))) for h in range(1,8))*np.minimum(1,t/.18)*np.minimum(1,(d-t)/.25)*.45
def kick(): t=T(.28); return np.sin(2*np.pi*(48*t+26*(1-np.exp(-t*30))/3))*np.exp(-t*13)
def snare(): t=T(.2); return (bp(noise(.2),1200,7000)*np.exp(-t*24)*1.0+np.sin(2*np.pi*190*t)*np.exp(-t*30)*.7)
def hat(): t=T(.06); return bp(noise(.06),6000,12000)*np.exp(-t*70)
def snap(): t=T(.09); return bp(noise(.09),1600,4200)*np.exp(-t*60)*1.4
# ---- 1: the arena march (D minor, 132 bpm)
def arena(a,b,lead=True):
    q=60/132/2; k=0; t=a
    br=[50,None,50,53,None,55,50,None,48,None,48,50,None,53,45,None]
    while t<b-.05:
        if k%4==0: add(t,kick(),.85)
        if k%8==4: add(t,snare(),.32)
        if k%8==7: add(t,snare(),.16)
        add(t,hat(),.10 if k%2 else .05)
        m=br[k%16]
        if m: add(t,bass(m-12,.26),.42); lead and add(t,brass(m+12,.2),.13); lead and add(t,brass(m+19,.2),.08)
        t+=q;k+=1
arena(.0,6.82); arena(20.40,24.90); 
# ---- 2: playful room tune (C major pizzicato, 116 bpm)
def room(a,b,mel,ch,v=1.0,q=60/116/2):
    t=a;k=0
    while t<b-.06:
        c=ch[(k//8)%len(ch)]
        if k%4==0: add(t,bass(c-24 if c>=60 else c-12,.3),.34*v)
        if k%4==2: [add(t,pluck(c+i,.22,9),.10*v) for i in (0,4 if c not in(57,62,64) else 3,7)]
        m=mel[k%len(mel)]
        if m: add(t,pluck(m,.45,5),.24*v)
        if k%8==4: add(t,snap(),.12*v)
        t+=q;k+=1
A=[76,None,79,76,72,None,74,None,77,None,81,77,74,None,71,None,72,76,79,None,84,None,79,None,77,74,71,74,72,None,None,None]
room(10.35,17.30,A,[60,62,60,67])
# "hit the books?!": sneaky tip-toe, then the shaking strings of the frightened books
for k,m in enumerate([45,48,51,54]): add(16.58+k*.2,pluck(m,.5,4),.34)
tb=wt('u003','ur?!')-.12
for m in (75,81): x=strn(m,.92); add(tb,x*(.5+.5*np.sign(np.sin(2*np.pi*14*T(.92)))),.10)
for k,m in enumerate([60,64,67,72,76,79,84]): add(18.93+k*.13,pluck(m,.5,5),.26)
# knock-out: held breath, slam, march of the winner
x=strn(74,.55); add(24.92,x,.10); arena(26.62,28.02)
for k,m in enumerate([62,66,69,74]): add(26.62+k*.12,brass(m+12,.7 if k==3 else .14),.16)
# ---- 3: grandma: worried, sad, laughing, cool
for k,m in enumerate([84,83,79,76,72,71,67,64,60,59,55]): add(27.92+k*.045,pluck(m,.9,3),.17)
room(28.55,32.05,[69,None,None,72,None,None,71,None,68,None,None,71,None,None,69,None],[57,64],.7)
for t,ms,d in [(32.15,(57,60,64),1.6),(33.7,(53,57,60),1.6)]: [add(t,strn(m,d),.055) for m in ms]
for k,m in enumerate([76,72,69,71,72,69,65,64]): add(32.2+k*.39,strn(m,.5),.09)
room(35.35,42.35,A,[60,62,60,67],.85)
def cool(a,b):
    q=60/104; t=a;k=0; wb=[45,48,50,51,52,55,52,50]
    while t<b-.1:
        add(t,bass(wb[k%8]-0,.5),.5); add(t+q*.66,hat(),.10); add(t,hat(),.07)
        if k%2: add(t,snap(),.30)
        if k%4==1: [add(t+q*.66,brass(m,.13),.10) for m in (64,67,72,74)]
        t+=q;k+=1
cool(42.86,45.6)
# ---- 4: study tune, phone, scream, ending
room(45.72,51.45,[79,None,76,79,84,None,83,81,79,None,76,None,77,79,81,None,79,76,72,None,74,None,71,None,72,None,None,None,67,None,71,None],[60,65,62,67],.85,60/122/2)
for m in (50,56,59,65): add(52.36,brass(m,.6),.11)
q=.13
for k in range(int((54.45-53.35)/q)): add(53.35+k*q,pluck([62,65,68,71][k%4]+12*(k//8),.2,8),.2); k%2==0 and add(53.35+k*q,kick(),.35)
room(54.62,57.4,A,[60,67],.8)
for k,m in enumerate([72,76,79,84]): add(57.42+k*.1,pluck(m,1.1,2.4),.26)
[add(57.82,brass(m,.5),.09) for m in (60,64,67,72)]; add(57.82,kick(),.5)
ir=np.random.RandomState(5).randn(int(1.1*SR))*np.exp(-np.arange(int(1.1*SR))/SR*5.2); ir/=np.sqrt((ir**2).sum())
mus=mus+.16*sg.fftconvolve(mus,ir)[:N]; mus=lp(mus,9000); mus=mus/np.percentile(np.abs(mus),99.7)*.30
# ---- crowd
def crowd(d,seed,br=1.0):
    R=np.random.RandomState(seed); n=int(d*SR); x=np.zeros(n); t=np.arange(n)/SR
    for (lo,hi,g) in [(260,700,1),(800,1500,.75),(1900,3000,.35)]:
        z=bp(R.randn(n),lo,hi); m=lp(R.randn(n),3.5); m=1+.35*m/np.abs(m).max(); x+=z/np.std(z)*m*g
    # single voices calling "o-o-o" inside the noise
    for _ in range(int(d*7*br)):
        t0=R.rand()*max(.1,d-.7); L=.35+R.rand()*.35; tt=np.arange(int(L*SR))/SR; f=R.uniform(230,520); ph=2*np.pi*np.cumsum(f*(1+.12*np.sin(np.pi*tt/L)))/SR; v=sum(a*np.sin(h*ph) for h,a in [(1,1),(2,.7),(3,.35),(4,.15)])*np.sin(np.pi*tt/L); i=int(t0*SR); v=v[:n-i]; x[i:i+len(v)]+=v*.55
    return x/np.abs(x).max()
def fade(x,a,b): n=len(x); t=np.arange(n)/SR; return x*np.minimum(1,t/a)*np.minimum(1,(n/SR-t)/b)
put(0,fade(crowd(6.9,1),.05,.08),.20); put(1.85,fade(crowd(1.5,2,2),.12,.8),.26); put(4.05,fade(crowd(1.4,3,2),.12,.7),.26)
put(20.35,fade(crowd(5.2,4),.12,.3),.085); put(25.5,fade(crowd(2.75,6,2.2),.1,.35),.17)
# ---- effects
def bell(): t=T(1.3); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in [(1180,1,3),(2360,.5,4.5),(3120,.45,6),(4700,.2,9)])*.5
def ring(): t=T(.42); return norm((np.sin(2*np.pi*1320*t)+np.sin(2*np.pi*1560*t))*(np.sin(2*np.pi*22*t)>0)*np.minimum(1,(.42-t)/.03))
def slide(f0,f1,d): t=T(d); f=f0*(f1/f0)**(t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)
def punch(): t=T(.3); return norm(np.sin(2*np.pi*np.cumsum(150*np.exp(-t*16)+48)/SR)*np.exp(-t*12)+.55*bp(noise(.3),500,2600)*np.exp(-t*45))
def bonk(): t=T(.3); return (np.sin(2*np.pi*310*t)+.5*np.sin(2*np.pi*742*t))*np.exp(-t*18)
def ding(f=1760): t=T(.8); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*4))*np.exp(-t*5.5)
def flip(): return norm(bp(noise(.16),1500,7000)*np.sin(np.pi*T(.16)/.16)**1.5)
for k in range(3): put(.03+k*.17,bell(),.26)
put(wt('u000',"so'roqbek")-.12,whoosh(.35),.22); put(wt('u000','kitobi')-.15,impact(),.42)
[put(5.1+k*.225,thump(),.20) for k in range(4)]; put(6.12,whoosh(.6),.34)
put(6.82,slide(420,46,.55),.34); put(6.82,impact(),.36)
[put(7.05+k*.8,tick(),.10) for k in range(3)]
put(9.45,slide(180,1500,.48),.12); [put(9.47+k*.055,flip(),.20) for k in range(9)]; put(9.75,whoosh(.4),.28)
put(9.93,ring(),.13); 
put(12.62,pop(),.26); put(wt('u003','ur')-.05,punch(),.30); put(wt('u003','books'),pop(),.26); put(wt('u003','kitoblar.')-.06,chime(1318),.20)
put(tb,riser(.35),.10); [put(tb+.12+k*.075,clank(700+90*(k%3)),.05) for k in range(8)]
[put(18.82+k*.16,thump(),.32) for k in range(2)]; put(19.50,whoosh(.45),.26); put(20.18,whoosh(.5),.34); put(20.42,bell(),.24)
H=[wt('u005','mana')+.36,wt('u005','mana',1)+.34]
for h in H: put(h-.2,whoosh(.25),.26); put(h-.01,punch(),.55); put(h,bonk(),.12); put(h+.05,rustle(.5),.14)
put(22.9,slide(760,190,.5),.10)
put(24.93,slide(300,900,.25),.14); put(25.12,slide(1500,240,.36),.16); put(25.46,punch(),1.0); put(25.46,impact(),.7); put(25.48,rustle(.8),.22)
for k in range(3): put(25.56+k*.12,bell(),.09)
put(26.62,ding(2093),.12)
[put(28.2+k*.19,thump(),.17) for k in range(4)]; put(28.12,whoosh(.5),.22); put(28.4,door(),.22); [put(28.34+k*.13,clank(420+60*k),.05) for k in range(4)]
put(wt('u010','bu')-.05,pop(),.24); put(wt('u010',"o'qi")-.55,chime(1568),.22); put(37.55,rustle(.4),.10)
put(39.93,slide(420,980,.16),.13)
put(42.40,whoosh(.36),.28); put(42.76,punch(),.26); put(42.80,ding(2350),.20); put(42.88,ding(3136),.12)
put(45.50,whoosh(.45),.30); put(45.87,pop(),.24); put(wt('u012','astoydil')-.05,chime(1568),.24); [put(t,flip(),.15) for t in (46.6,47.7,48.8)]
put(49.12,ring(),.12); put(wt('e003','break')-.04,punch(),.34)
put(52.36,impact(),.40); [put(53.45+k*.349,thump(),.24) for k in range(3)]
put(wt('u014','buning')-.05,pop(),.24); put(wt('u014','buning')+.45,chime(1175),.18); put(56.55,pop(),.26); put(57.50,tick(),.6); put(57.52,ding(1976),.20)
# ---- mix: music and effects step back under the voice
e=np.abs(voc).max(1); k=int(.18*SR); e=np.convolve(e,np.ones(k)/k,'same'); sp=np.clip(e/.028,0,1); k2=int(.12*SR); sp=np.convolve(sp,np.ones(k2)/k2,'same')
out=voc*1.08+np.stack([mus,mus],1)*(1-.74*sp)[:,None]*.62+fx*(1-.68*sp)[:,None]*.62
n=int(.45*SR); out[-n:]*=np.linspace(1,0,n)[:,None]**.7
pk=np.abs(out).max(); print('peak',pk.round(2)); out=np.tanh(out*1.02)/np.tanh(1.02*max(1,pk)) if pk>1 else out
wf.write('mix.wav',SR,out.astype(np.float32))
def db(x): return round(20*np.log10(np.sqrt(np.mean(x**2))+1e-9),1)
bed=out-0; b2=np.stack([mus,mus],1)*(1-.74*sp)[:,None]*.62+fx*(1-.68*sp)[:,None]*.62
for f,l in LN.items(): i,j=int(l['t0']*SR),int(l['t1']*SR); print(f,'voice',db(voc[i:j]),'under it',db(b2[i:j]))
