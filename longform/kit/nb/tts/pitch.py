"""Voice pitch per file: v/bin/python pitch.py a.wav b.wav -> median Hz (men about 85-180, women/children above), spread in semitones, loudness range."""
import sys,subprocess,numpy as np
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32); P=[];E=[]
    for i in range(0,len(x)-1024,240):
        w=x[i:i+1024]; e=np.sqrt((w**2).mean()); 
        if e<.012: continue
        E.append(20*np.log10(e)); w=(w-w.mean())*np.hanning(1024); a=np.fft.irfft(np.abs(np.fft.rfft(w,4096))**2)[:512]; a=a/(a[0]+1e-9); lo,hi=36,230; k=lo+a[lo:hi].argmax()
        if a[k]>.45: P.append(16000/k)
    P=np.array(P); s=12*np.log2(P/np.median(P)); print(f"{f:22s} {np.median(P):4.0f} Hz  spread {np.percentile(s,90)-np.percentile(s,10):4.1f} st  loudness range {np.percentile(E,95)-np.percentile(E,10):4.1f} dB")
