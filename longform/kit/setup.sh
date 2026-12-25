#!/bin/bash
# Rebuilds the long-film workspace from this repository alone:  bash longform/kit/setup.sh [folder]
# Existing files in the workspace are kept (cp --update=none). Voices: Google Gemini, one per character (tts/voice_google.py). Free fallbacks: Uzbek = the
# native edge-tts voice acted phrase by phrase (tts/voice_sardor.py), English = Chatterbox Turbo (tts/voice_en.py), Kokoro. NOVOICE=1 skips them.
# About 10 GB of disk. huggingface.co and us.aws.cdn.hf.co must be allowed in the environment's network settings.
set -e
R=$(cd "$(dirname "$0")/../.." && pwd); W=${1:-/home/claude/nb}; L=$R/longform
c() { cp -r --update=none "$@"; }
mkdir -p $W/{src,out,af,en,tts,seg}
c $L/kit/nb/. $W/
c $R/cartoon/src/{hz_head,hz_world,q1_set,q6_pre,q6_set,q7_set,q7_set2,af_set0,af_set,en_set}.txt $W/src/
mkdir -p $W/bridge; c $R/cartoon/bridge/. $W/bridge/
c $R/cartoon/page/{d3.min,geo,lib2d,suroq,pretty,ui}.js $W/out/
c $L/src/afandi/af_*.txt $L/src/marathon/en_*.txt $W/src/
c $L/src/afandi/{comp,overlay,render_af,shots,title,vcheck}.py $L/src/afandi/segs.sh $L/src/{sfxlib,thumb}.py $W/
c $L/src/marathon/{comp_en,ins_en,overlay_en,render_en,shots_en}.py $L/src/marathon/{fix3,mk_en,segs_en}.sh $L/src/marathon/ins_en.js $W/
c $L/src/afandi/{audio_mix,audio_music}.py $L/src/afandi/{shots,time}.json $W/af/
c $L/src/marathon/{audio_mix,audio_music,build,script}.py $L/src/marathon/{shots,time}.json $W/en/
cd $W; [ -d node_modules/three ] || npm i three@0.170.0 postprocessing@6.39.6 esbuild@0.28.2 --silent
python3 -c "import cv2,scipy,numpy,PIL,edge_tts" 2>/dev/null || pip install --break-system-packages -q opencv-python-headless scipy numpy pillow edge-tts
if [ -z "$NOVOICE" ]; then
  [ -x tts/v/bin/python ] || { python3 -m venv tts/v; tts/v/bin/pip install -q kokoro-onnx soundfile scipy sherpa-onnx requests; }
  B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1
  [ -s tts/kokoro.onnx ] || curl -fsSL -o tts/kokoro.onnx $B/kokoro-v1.0.onnx
  [ -s tts/voices.bin ] || curl -fsSL -o tts/voices.bin $B/voices-v1.0.bin
  # speech recognition for the word check (tts/check.py)
  if [ ! -d tts/omni ]; then mkdir -p tts/omni; N=sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12
    curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$N.tar.bz2 | tar xj -C tts/omni; fi
  # English word check, better than check.py under music (tts/check_en.py)
  E=sherpa-onnx-whisper-base.en; [ -d tts/$E ] || curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$E.tar.bz2 | tar xj -C tts
  # English with emotion
  command -v uv >/dev/null || pip install --break-system-packages -q uv
  [ -x tts/vc/bin/python ] || { uv venv -q --python 3.11 tts/vc; uv pip install -q --python tts/vc/bin/python -r tts/req_en.txt; }
  bash tts/get_models.sh $W/tts/hf
fi
echo "workspace ready: $W   (serve it with: cd $W/out && python3 -m http.server 8766)"
