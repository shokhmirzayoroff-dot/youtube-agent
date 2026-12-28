"""Acted speech with Google's Gemini voices (free tier, about 10 requests a day): a whole scene in one request, one voice per character.
  v/bin/python voice_google.py scene.json OUTDIR [take]
scene.json = {"cast":{"Afandi":"old_man","So'roqbek":"boy",...},"lines":[{"who":"Afandi","text":"[sobbing] Voy, eshagim..."},...]}
Writes OUTDIR/000.wav, 001.wav, ... (levels kept, so a shout stays loud and a whisper quiet), lines.json and scene.mp3.
Prints a word check of every line; raw/ holds the lines before the age of the voice is changed.
Requests are cached in cache/: a repeated run costs nothing; another [take] (2, 3, ...) records again. The network proxy adds the key."""
import sys,os,json,re,base64,hashlib,subprocess,glob,numpy as np,requests
MODEL=os.environ.get('GTTS','gemini-3.8-flash-tts'); U=f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"; SR=48000
# role: voice, pitch factor (formants move with it, so the speaker gets younger or older). Boys and men only male voices, girls and women only female ones.
# Never below 1: a lowered voice sounds strangely thick (user, 2026-12-24: the crying old man). Age comes from the voice and the acting tag.
ROLE={'narrator':('Charon',1),'old_man':('Algenib',1),'old_man2':('Schedar',1),'old_woman':('Gacrux',1.08),'old_woman2':('Vindemiatrix',1),
 'man':('Fenrir',1),'man2':('Alnilam',1),'man3':('Zubenelgenubi',1),'man4':('Orus',1),'young_man':('Achird',1.05),'young_man2':('Umbriel',1.05),
 'woman':('Sulafat',1),'woman2':('Kore',1),'woman3':('Despina',1),'young_woman':('Aoede',1.04),'boy':('Puck',1.28),'boy2':('Sadachbia',1.3),'girl':('Leda',1.16),'girl2':('Laomedeia',1.18)}
def request(lines,cast,out):
    names={w:f"S{i+1}" for i,w in enumerate(dict.fromkeys(l['who'] for l in lines))}
    b={"contents":[{"role":"user","parts":[{"text":l['text'],"speechMetadata":{"speaker":names[l['who']]}} for l in lines]}],"generationConfig":{"responseModalities":["AUDIO"],
       "speechConfig":{"multiSpeakerVoiceConfig":{"speakerVoiceConfigs":[{"speaker":s,"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":ROLE[cast[w]][0]}}} for w,s in names.items()]+([] if len(names)>1 else [{"speaker":"S2","voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Charon"}}}])}}}}  # Google wants at least two speakers
    r=requests.post(U,headers={"x-goog-api-key":"proxy-injected"},json=b,timeout=110)
    if r.status_code!=200: sys.exit(f"Google {r.status_code}: {r.text[:600]}")
    d=r.json(); a=[p['inlineData']['data'] for p in d['candidates'][0].get('content',{}).get('parts',[]) if 'inlineData' in p]
    if not a: sys.exit('no audio: '+json.dumps(d)[:400])
    w=base64.b64decode(a[0]); raw=w[:4]!=b'RIFF'; print('request ok',d.get('usageMetadata',{}).get('candidatesTokenCount'),'audio tokens')
    subprocess.run(['ffmpeg','-v','error','-y']+(['-f','s16le','-ar','24000','-ac','1'] if raw else [])+['-i','-',out],input=w,check=True)
def load(f,sr,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f]+(['-af',af] if af else [])+['-ar',str(sr),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
def thick(y):
    """share of the loud moments' energy below 350 Hz: about .5 is a natural voice, .7 sounds muffled and thick"""
    n=2048; f=np.fft.rfftfreq(n,1/SR); W=[y[i:i+n]*np.hanning(n) for i in range(0,len(y)-n,960)]; g=np.sqrt(np.mean(y**2))
    S=[np.abs(np.fft.rfft(w))**2 for w in W if np.sqrt(np.mean(w**2))>g*.25]
    return float(np.mean([s[(f>60)&(f<350)].sum()/s[(f>60)&(f<7000)].sum() for s in S])) if S else 0
def clear(y,goal=.52):
    """take the thickness out of a line (crying and whispering close the voice): less bass, more presence, same loudness"""
    a=b=thick(y); z=y; g=0
    while b>goal and g<10:
        g+=1; z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'highpass=f=80,bass=f=280:t=q:w=0.6:g={-g},equalizer=f=2800:t=q:w=0.8:g={g*.6:.1f}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32); b=thick(z)
    z=z*np.sqrt(np.mean(y**2)/np.mean(z**2)); return z*min(1,.97/np.abs(z).max()),a,b
def hear(x):
    """letters and the moment each one is heard; long audio is cut in pauses"""
    import sherpa_onnx
    D=glob.glob(os.path.dirname(os.path.abspath(__file__))+'/omni/*/')[0]; R=sherpa_onnx.OfflineRecognizer.from_omnilingual_asr_ctc(model=D+'model.int8.onnx',tokens=D+'tokens.txt',num_threads=3)
    e=np.convolve(np.abs(x),np.ones(1600)/1600,'same'); H=[];a=0
    while a<len(x):
        b=len(x) if len(x)-a<16000*20 else a+16000*8+int(np.argmin(e[a+16000*8:a+16000*18]))
        s=R.create_stream(); s.accept_waveform(16000,x[a:b]); R.decode_stream(s); H+=[(c,a/16000+t) for k,t in zip(s.result.tokens,s.result.timestamps) for c in F(N(k))]; a=b
    return [h for h in H if h[0]!=' ']
def split(x,lines):
    """start and end of every line: align the heard letters with the script, then cut in the first pause after a line's last word, so a laugh
    or sob before the next words stays with the next speaker (last pause if the line itself ends with a laugh or a tag)"""
    H=hear(x); T=[(c,i) for i,l in enumerate(lines) for c in F(N(l['text'])).replace(' ','')]; n,m=len(T),len(H)
    D=np.zeros((n+1,m+1),np.int32); D[:,0]=range(n+1); D[0]=range(m+1)
    for i in range(1,n+1):
        for j in range(1,m+1): D[i,j]=min(D[i-1,j]+1,D[i,j-1]+1,D[i-1,j-1]+(T[i-1][0]!=H[j-1][0]))
    i,j=n,m; A={}
    while i and j:
        if D[i,j]==D[i-1,j-1]+(T[i-1][0]!=H[j-1][0]):
            if T[i-1][0]==H[j-1][0]: A.setdefault(T[i-1][1],[]).append(H[j-1][1])
            i-=1;j-=1
        elif D[i,j]==D[i-1,j]+1: i-=1
        else: j-=1
    e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same'))[::160]; q=e<max(.003,np.percentile(e,95)*.04); C=[0.0]
    for k in range(len(lines)-1):
        if k not in A or k+1 not in A: sys.exit(f"line {k if k not in A else k+1} was not heard: record another take")
        a,z=max(A[k]),min(A[k+1])
        for c,t in H:  # letters heard differently still belong to the line until there is a pause
            if a<t<z and t-a<.35: a=t
        a,b=int(a*100),int(z*100)+1; P=[]; s=None
        for t in range(a,b+1):
            if t<b and t<len(q) and q[t]: s=t if s is None else s
            elif s is not None: P.append((s,t)); s=None
        P=[p for p in P if p[1]-p[0]>=12] or sorted(P,key=lambda p:p[0]-p[1])[:1] or [(a,b)]
        s,t=P[-1 if re.search(r"(\]|h[aeio]-h[aeio])[\s!.?]*$",lines[k]['text'].lower()) else 0]; C.append((s+t)/200)
    Z=list(zip(C,C[1:]+[len(x)/16000]))
    for l,(a,b) in zip(lines,Z):  # word check, heard in the whole scene (more reliable than single short lines)
        h=''.join(c for c,t in H if a<=t<b); w=re.sub(r"\bx[aeio](x[aeio])+\b","",F(N(l['text']))).replace(' ',''); r=list(range(len(w)+1))
        for i,c in enumerate(h,1):
            v=[i]
            for k,d in enumerate(w,1): v.append(min(r[k]+1,v[-1]+1,r[k-1]+(c!=d)))
            r=v
        e=100*r[-1]/max(1,len(w)); print('OK ' if e<15 else '?? ',f"{e:3.0f}%",l['who'].ljust(11),f"{b-a:4.1f}s",h)
    return Z
def main():
    J=json.load(open(sys.argv[1])); O=sys.argv[2]; take=sys.argv[3] if len(sys.argv)>3 else '1'; cast=J['cast']; L=J['lines']; os.makedirs(O+'/raw',exist_ok=True); os.makedirs('cache',exist_ok=True)
    r=[cast[w] for w in dict.fromkeys(l['who'] for l in L)]; assert len(set(r))==len(r),'two characters share one voice: give each its own role'
    G=[[]]
    for l in L:  # about two minutes of speech per request
        if sum(len(k['text']) for k in G[-1])>int(os.environ.get('GMAX',1700)): G.append([])
        G[-1].append(l)
    out=[]; X=[]
    for g in G:
        f='cache/g'+hashlib.md5(json.dumps([MODEL,take,[[l['text'],ROLE[cast[l['who']]][0]] for l in g]]).encode()).hexdigest()[:12]+'.wav'
        if not os.path.exists(f): request(g,cast,f)
        for l,(a,b) in zip(g,split(load(f,16000),g)):
            p=ROLE[cast[l['who']]][1]; y=load(f,SR,f'atrim={a}:{b},asetpts=N/SR/TB'+(f',rubberband=pitch={p}:formant=shifted' if p!=1 else ''))
            k=np.where(np.abs(y)>.008)[0]; y=y[max(0,k[0]-2400):k[-1]+6000]; y,ta,tb=clear(y); print(f"   {len(out):03d} thickness {ta:.2f} -> {tb:.2f}"+('  still thick: record another take' if tb>.6 else '')); y[:300]*=np.linspace(0,1,300); y[-2400:]*=np.linspace(1,0,2400)
            o=f"{O}/{len(out):03d}.wav"; w=f"{O}/raw/{len(out):03d}.wav"; subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-to',str(b),'-i',f,w])
            subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',o],input=y.tobytes()); out.append(dict(out=o,raw=w,who=l['who'],text=l['text'])); X+=[y,np.zeros(int(.28*SR),np.float32)]
    json.dump(out,open(O+'/lines.json','w'),ensure_ascii=False,indent=1)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-16:TP=-1.5:LRA=16','-ar','48000','-b:a','160k',O+'/scene.mp3'],input=np.concatenate(X).tobytes()); print(len(out),'lines',O)
C=dict(zip("абвгдежзийклмнопрстуфхцчшщъыьэюяўқғҳёәөүңһіјґ",["a","b","v","g","d","e","j","z","i","y","k","l","m","n","o","p","r","s","t","u","f","x","ts","ch","sh","sh","","i","","e","yu","ya","o","q","g","h","yo","a","o","u","ng","h","i","y","g"]))
F=lambda s:s.translate(str.maketrans("hqwy","xkvi"))
N=lambda s:re.sub(r"[^a-z ]","",re.sub(r"\[[^\]]+\]","","".join(C.get(c,c) for c in s.lower())))
if __name__=='__main__': main()
