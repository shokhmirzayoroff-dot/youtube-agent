"""Join a jobs file into one sample: v/bin/python join.py jobs.json out.mp3 [gap]"""
import sys,json,subprocess,numpy as np
J=json.load(open(sys.argv[1])); g=float(sys.argv[3]) if len(sys.argv)>3 else .45; X=[]
for j in J:
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',j['out'],'-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    e=np.abs(x)>.01; a=np.argmax(e); b=len(x)-np.argmax(e[::-1]); x=x[max(0,a-1500):b+4000]; n=min(700,len(x)//4); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n)
    l=np.sqrt((x[np.abs(x)>.01]**2).mean()); X+=[x*(.11/l),np.zeros(int(g*48000),np.float32)]
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-b:a','160k',sys.argv[2]],input=np.concatenate(X).astype(np.float32).tobytes())
