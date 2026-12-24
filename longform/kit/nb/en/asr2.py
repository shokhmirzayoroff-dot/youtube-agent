import sys,subprocess,numpy as np,sherpa_onnx,glob
D=glob.glob('/home/claude/nb/tts/omni/*/')[0]; rec=sherpa_onnx.OfflineRecognizer.from_omnilingual_asr_ctc(model=D+'model.int8.onnx',tokens=D+'tokens.txt',num_threads=1)
for q in sys.argv[1:]:
    a,b=map(float,q.split('-'))
    for f in('en/voice.wav','en/mix.wav'):
        x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-ss',str(a),'-t',str(b-a),'-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
        s=rec.create_stream(); s.accept_waveform(16000,x); rec.decode_stream(s); print(q,f[3:],'|',s.result.text)
