"""Word check of a jobs file: v/bin/python check.py jobs.json -> what the ASR hears and the letter error rate per line."""
import sys,json,re,subprocess,glob,os,numpy as np,sherpa_onnx
D=glob.glob(os.path.dirname(os.path.abspath(__file__))+'/omni/*/')[0]; R=sherpa_onnx.OfflineRecognizer.from_omnilingual_asr_ctc(model=D+'model.int8.onnx',tokens=D+'tokens.txt',num_threads=2)
C=dict(zip("абвгдежзийклмнопрстуфхцчшщъыьэюяўқғҳёәөүңһіјґ",["a","b","v","g","d","e","j","z","i","y","k","l","m","n","o","p","r","s","t","u","f","x","ts","ch","sh","sh","","i","","e","yu","ya","o","q","g","h","yo","a","o","u","ng","h","i","y","g"]))
L=lambda s:"".join(C.get(c,c) for c in s.lower())
# letters this ASR mixes up in Uzbek count as the same sound
F=lambda s:s.replace("sh","S").replace("ch","S").replace("kh","x").replace("h","x").replace("q","k").replace("gg","g").replace("w","v").replace("y","i").replace("ii","i")
N=lambda s:re.sub(r"[^a-z ]","",re.sub(r"\bh[aeio](-h[aeio])+\b","",re.sub(r"\[[^\]]+\]","",L(s))))
def lev(a,b):
    p=list(range(len(b)+1))
    for i,c in enumerate(a,1):
        q=[i]
        for k,d in enumerate(b,1): q.append(min(p[k]+1,q[-1]+1,p[k-1]+(c!=d)))
        p=q
    return p[-1]
for j in json.load(open(sys.argv[1])):
    if not os.path.exists(j['out']): continue
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',j.get('raw',j['out']),'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s=R.create_stream(); s.accept_waveform(16000,np.pad(x,3200)); R.decode_stream(s); h=s.result.text; a,b=(F(N(t)).replace(' ','') for t in (j['text'],h))
    e=lev(a,b)/max(1,len(a)); print(('OK ' if e<.1 else '?? ')+f"{e*100:3.0f}% {j['out']} {len(x)/16000:.1f}s | {h}")
