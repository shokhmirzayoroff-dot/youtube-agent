import soundfile as sf,numpy as np,sherpa_onnx,glob
from scipy.signal import resample_poly
D=glob.glob('/home/claude/nb/tts/omni/*/')[0]; rec=sherpa_onnx.OfflineRecognizer.from_omnilingual_asr_ctc(model=D+'model.int8.onnx',tokens=D+'tokens.txt',num_threads=1)
m,sr=sf.read('en/mix.wav'); b,_=sf.read('en/bg.wav'); v=m-b; print(sr)
def asr(x):
    x=resample_poly(x.mean(1),160,441) if sr==44100 else resample_poly(x.mean(1),1,3); s=rec.create_stream(); s.accept_waveform(16000,x.astype(np.float32)); rec.decode_stream(s); return s.result.text
for a,e in((114.5,121),(321,329.5)):
    i=slice(int(a*sr),int(e*sr))
    for k in(0,.25,.5,.7,1): print(a,'bg x',k,'|',asr(v[i]+k*b[i]))
    r=np.random.RandomState(0).randn(*v[i].shape); r*=np.sqrt((b[i]**2).mean()/(r**2).mean()); print(a,'white noise same level |',asr(v[i]+r))
