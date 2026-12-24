"""Native Uzbek speech (edge-tts, uz-UZ-SardorNeural), acted phrase by phrase; characters differ by pitch and formants.
  python3 voice_sardor.py jobs.json   jobs = [{"out","who":"H|A|D|S","phrases":[["text",rate%,pitchHz,volume%,pause_after_s], ...]}]"""
import sys,os,json,asyncio,subprocess,hashlib,numpy as np,edge_tts
os.makedirs('cache',exist_ok=True); P=os.environ.get('HTTPS_PROXY'); SR=48000
# timbre per character: pitch factor, formants kept (True: only pitch changes) or moved with the pitch, equaliser
WHO={'H':(1.0,'preserved','equalizer=f=180:t=q:w=1:g=2'),'A':(.90,'shifted','equalizer=f=300:t=q:w=1:g=2,tremolo=f=5.5:d=0.06'),'D':(1.06,'preserved','equalizer=f=2600:t=q:w=1:g=3'),'S':(1.27,'shifted','equalizer=f=3500:t=q:w=1:g=2')}
async def one(t,r,p,v,f): await edge_tts.Communicate(t,'uz-UZ-SardorNeural',rate=f'{r:+d}%',pitch=f'{p:+d}Hz',volume=f'{v:+d}%',proxy=P).save(f)
def rd(f,af): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-af',af,'-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
async def main():
    J=json.load(open(sys.argv[1])); T={}
    for j in J:
        for x in j['phrases']: T['cache/'+hashlib.md5(json.dumps(x[:4]).encode()).hexdigest()[:12]+'.mp3']=x
    await asyncio.gather(*[one(x[0],x[1],x[2],x[3],f) for f,x in T.items() if not os.path.exists(f)])
    for j in J:
        k,fm,eq=WHO[j['who']]; out=[]
        for x in j['phrases']:
            a=rd('cache/'+hashlib.md5(json.dumps(x[:4]).encode()).hexdigest()[:12]+'.mp3',(f'rubberband=pitch={k}:formant={fm},' if k!=1 else '')+eq)
            e=np.where(np.abs(a)>.012)[0]; a=a[max(0,e[0]-900):e[-1]+2600]; a[:400]*=np.linspace(0,1,400); a[-1200:]*=np.linspace(1,0,1200); out+=[a,np.zeros(int(SR*(x[4] if len(x)>4 else .12)),np.float32)]
        subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-',j['out']],input=np.concatenate(out).tobytes())
asyncio.run(main())
