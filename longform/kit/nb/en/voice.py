import sys,os,re,json,hashlib,numpy as np,soundfile as sf,onnxruntime as ort; sys.path.insert(0,'/home/claude/nb/en'); from script import V,L; from kokoro_onnx import Kokoro
os.chdir('/home/claude/nb/en'); os.makedirs('clips',exist_ok=True); so=ort.SessionOptions(); so.intra_op_num_threads=int(os.environ.get('TH','1')); so.inter_op_num_threads=1
K=Kokoro.from_session(ort.InferenceSession('../tts/kokoro.onnx',so,providers=['CPUExecutionProvider']),'../tts/voices.bin')
FIX=[('kˈɑːvadʒəl','kˌɑːvəhˈɑːl'),('kˈɑːɹvædʒəl','kˌɑːɹvəhˈɑːl'),('tˈɔːnɪˌeɪn','taʊnjˈɑːneɪ'),('dʒˈan mˈaʃiəni','jˈan mˌaʃiˈɑːni'),('sˈeɪnt lˈuːi','sˌeɪnt lˈuːɪs')]
me,of=int(sys.argv[1]),int(sys.argv[2]); q=0; M={}
for li,(sc,who,S,g) in enumerate(L):
    v,lang,sp=V[who]
    for si,s in enumerate(S):
        q+=1; m=re.match(r'~([\d.]+) (.*)',s); t=m[2] if m else s; ph=K.tokenizer.phonemize(t,lang)
        for a,b in FIX: ph=ph.replace(a,b)
        h=hashlib.md5(f'{ph}|{v}|{sp}'.encode()).hexdigest()[:10]; p=f'clips/{li:02d}_{si}_{h}.wav'
        if q%of!=me or os.path.exists(p): continue
        a,sr,tm=K.create_timed(ph,v,sp,lang,is_phonemes=True); sf.write(p,a,sr); json.dump([list(vars(x).values()) if hasattr(x,'__dict__') else [getattr(x,f) for f in x.__dataclass_fields__] if hasattr(x,'__dataclass_fields__') else list(x) for x in tm],open(p[:-3]+'tm.json','w')); print(p,round(len(a)/sr,2),t[:50],len(tm),flush=True)
