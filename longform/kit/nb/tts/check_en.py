"""English word check: v/bin/python check_en.py a.wav b.wav ...  -> what an English recogniser hears"""
import sys,os,subprocess,numpy as np,sherpa_onnx
D=os.path.dirname(os.path.abspath(__file__))+'/sherpa-onnx-whisper-base.en/base.en-'
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',language='en',num_threads=3)
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s=R.create_stream(); s.accept_waveform(16000,np.pad(x,4800)); R.decode_stream(s); print(os.path.basename(f),'|',s.result.text)
