# voice track + word times + lip-sync data for the special "hb"
import json,subprocess,numpy as np,scipy.io.wavfile as wf
SR=48000
def load(f): 
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
# file, who, gap before, trim(a,b), segments [(t0,t1,text)] in file time, small translation, level
L=[
("u000","N",.30,(0,4.48),[(0,2.04,"Ringning bir burchagida: So'roqbek!"),(2.31,4.41,"Ikkinchi burchagida: ingliz tili kitobi!")],None),
("u001","S",.30,(.05,.97),[(.09,.92,"Hozir ko'rasan!")],None),
("u002","N",1.05,(.10,2.45),[(.19,2.36,"Xo'sh, bu ahvolga qanday tushib qoldik?")],None),
("e000","T",1.0,(0,1.86),[(0,.86,"Big exam tomorrow!","Ertaga katta imtihon!"),(1.19,1.76,"Hit the books!")],None),
("u003","S",.40,(0,6.02),[(0,.37,"Hit..."),(.83,1.74,"bu ur degani."),(2.11,2.76,"Books..."),(2.84,3.45,"bu kitoblar."),(3.96,4.35,"Demak..."),(4.74,5.95,"kitoblarni ur?!")],None),
("r000","S",.25,(0,1.12),[(0,1.09,"Xo'p bo'ladi, ustoz!")],None),
("u005","S",.60,(0,1.76),[(0,.57,"Mana senga!"),(1.03,1.69,"Mana senga!")],None),
("u006","S",.55,(0,1.74),[(0,1.68,"Voy, barmog'im!")],None),
("r001","N",1.0,(0,1.98),[(0,.60,"Nokaut!"),(1.10,1.91,"Kitob yutdi!")],None),
("u008","B",.75,(0,3.60),[(0,1.51,"Voy, bolam!"),(1.84,3.54,"Kitob senga nima yomonlik qildi?")],None),
("u009","S",.20,(.05,2.96),[(.08,1.80,"Ustoz o'zi aytdi-ku,"),(1.88,2.90,"kitoblarni ur deb!")],None),
("u010","B",.25,(0,4.20),[(0,.86,"He-he-he!"),(.93,1.94,"Yo'q, bolam!"),(2.24,4.14,"Bu astoydil o'qi degani!")],None),
("r002","S",.30,(.40,2.70),[(.46,1.02,"Buvijon!"),(1.35,2.64,"Siz inglizchani qayerdan bilasiz?")],None),
("e001","B",.75,(.12,2.50),[(.16,1.95,"I hit the books,","Astoydil o'qiganman,"),(1.95,2.44,"darling.","bolajonim.")],None),
("e002","N",.60,(.05,.66),[(.08,.59,"Hit the books.")],None),
("u012","N",.30,(0,2.08),[(0,.46,"Ya'ni,"),(.69,2.01,"astoydil o'qishga kirishmoq.")],None),
("e003","T",.70,(.08,2.54),[(.12,.54,"Great job!","Barakalla!"),(1.14,1.64,"And tomorrow...","Ertaga esa..."),(2.08,2.47,"break a leg!")],None),
("u013","S",.35,(.15,2.08),[(.20,.79,"Nima?!"),(1.16,2.02,"Oyog'imni sindir?!")],None),
("u014","N",.35,(.05,2.86),[(.10,2.89,"Buning ma'nosini bilsangiz, izohda yozing!")],None),
]
GAIN={"N":1.0,"S":1.0,"B":1.0,"T":1.0}
t=0;LN=[];caps=[];parts=[]
import re
def w8(w): return max(2,len(re.sub(r"[^A-Za-z]","",w.replace("sh","s").replace("ng","n"))))+(.6)
for f,who,gap,(a,b),segs,tr in L:
    t+=gap; x=load(f"v/{f}.wav")[int(a*SR):int(b*SR)]; n=int(.012*SR); x[:n]*=np.linspace(0,1,n); m=int(.05*SR); x[-m:]*=np.linspace(1,0,m)
    rms=np.sqrt(np.mean(np.sort(x**2)[-int(len(x)*.5):])); parts.append([t,x,rms,f]); t0=t
    LN.append(dict(who=who,t0=round(t+segs[0][0]-a if segs[0][0]>a else t,3),t1=round(t+len(x)/SR,3),f=f))
    for s0,s1,txt,*tt in segs:
        tr=tt[0] if tt else None
        W=txt.split(); tot=sum(map(w8,W)); p=s0; ws=[]
        for w in W: d=(s1-s0)*w8(w)/tot; ws.append([round(t+p-a,3),round(t+p+d-a,3),w]); p+=d
        # groups of <=3 words
        k=0
        while k<len(ws):
            n=3 if len(ws)-k!=4 else 2
            g=ws[k:k+n]; caps.append(dict(t0=g[0][0],t1=g[-1][1],w=g,who=who,tr=tr)); k+=n
    t+=len(x)/SR
TOTAL=round(t+1.15,2)
for i,c in enumerate(caps):
    nx=caps[i+1]["t0"] if i+1<len(caps) else TOTAL-.3
    c["t1"]=round(min(nx-.04 if nx-c["t1"]<.6 else c["t1"]+.35, nx-.02),3)
v=np.zeros(int(TOTAL*SR)+SR,np.float32); env=np.zeros(int(TOTAL*15)+2)
for (t0,x,rms,f) in parts:
    tgt=.115 if f in("u006","u013","u005","r001","u000","r000") else .095
    g=min(4,tgt/rms); y=x*g; pk=np.abs(y).max()
    if pk>.9: y=np.tanh(y/.9*1.1)*.9/np.tanh(1.1*pk/.9)*min(1,1)  # soft peaks
    i=int(t0*SR); v[i:i+len(y)]+=y
    e=np.array([np.sqrt(np.mean(x[int(k*SR/15):int((k+1)*SR/15)]**2)) if int(k*SR/15)<len(x) else 0 for k in range(int(len(x)/SR*15)+1)]); e/=np.percentile(e,92)+1e-6
    for k,q in enumerate(e):
        j=int(round(t0*15))+k
        if j<len(env): env[j]=max(env[j],min(1,q))
    print(f"{t0:6.2f} {t0+len(x)/SR:6.2f} {f} gain {g:.2f} peak {np.abs(y).max():.2f}")
wf.write("voice.wav",SR,v[:int(TOTAL*SR)])
json.dump(dict(TOTAL=TOTAL,LN=LN,caps=caps,env=[round(float(q),2) for q in env]),open("tl.json","w"),ensure_ascii=False)
open("../out/hbdata.js","w").write("window.D="+json.dumps(dict(S=[],TOTAL=TOTAL,END_N=9999,subs=[]))+";window.HB="+json.dumps(dict(TOTAL=TOTAL,LN=LN,caps=caps,env=[round(float(q),2) for q in env]),ensure_ascii=False)+";")
print("TOTAL",TOTAL); 
for c in caps: print(c["t0"],c["t1"]," ".join(w[2] for w in c["w"]))
