import sys,json,re,subprocess,numpy as np,sherpa_onnx,glob
D=glob.glob('/home/claude/nb/tts/omni/*/')[0]; rec=sherpa_onnx.OfflineRecognizer.from_omnilingual_asr_ctc(model=D+'model.int8.onnx',tokens=D+'tokens.txt',num_threads=1)
for l in json.load(open('/home/claude/nb/en/time.json'))['lines']:
    a,b=max(0,l['t0']-.1),l['t1']+.25; out=[]; n=max(1,int(np.ceil((b-a)/14)))
    for q in range(n):
        s0=a+(b-a)*q/n; x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-ss',str(s0),'-t',str((b-a)/n),'-i',sys.argv[1],'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
        s=rec.create_stream(); s.accept_waveform(16000,x); rec.decode_stream(s); out.append(s.result.text)
    print(l['sc'],l['k'],l['who'],'|',' / '.join(out),flush=True)
