"""Expressive English speech, free and offline: Chatterbox Turbo (MIT).
  vc/bin/python voice_en.py jobs.json     jobs = [{"out": "a.wav", "ref": "ref/am_puck.wav", "text": "[laugh] Nobody finished!", "seed": 7}]
Tags inside the text: [laugh] [chuckle] [gasp] [sigh] [groan] [cough] [sniff] [clear throat] [shush] [crying]
[happy] [angry] [fear] [surprised] [sarcastic] [whispering] [dramatic] [narration]. An existing file is kept."""
import sys,os,json,time
J=[j for j in json.load(open(sys.argv[1])) if not os.path.exists(j['out'])]
import torch,soundfile as sf,logging; logging.disable(logging.WARNING); torch.set_num_threads(int(os.environ.get('TH','4')))
from chatterbox.tts_turbo import ChatterboxTurboTTS
t0=time.time(); m=ChatterboxTurboTTS.from_local(os.path.dirname(os.path.abspath(__file__))+'/hf/cbx','cpu'); print('loaded',round(time.time()-t0,1),'s',flush=True); last=None
for j in J:
    t0=time.time()
    if j['ref']!=last: m.prepare_conditionals(j['ref']); last=j['ref']
    torch.manual_seed(j.get('seed',1)); a=m.generate(j['text'],temperature=j.get('temperature',0.8)).squeeze(0).numpy(); sf.write(j['out'],a,m.sr); print(j['out'],f"{len(a)/m.sr:.1f}s in {time.time()-t0:.0f}s",flush=True)
