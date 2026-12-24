#!/bin/bash
# Rebuilds the long-film workspace from this repository alone:  bash longform/kit/setup.sh [folder]
# Existing files in the workspace are kept (cp --update=none). Free voices: Kokoro (English), edge-tts (Uzbek).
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
  [ -x tts/v/bin/python ] || { python3 -m venv tts/v; tts/v/bin/pip install -q kokoro-onnx soundfile scipy; }
  B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.1
  [ -s tts/kokoro.onnx ] || curl -fsSL -o tts/kokoro.onnx $B/kokoro-v1.0.onnx
  [ -s tts/voices.bin ] || curl -fsSL -o tts/voices.bin $B/voices-v1.0.bin
fi
echo "workspace ready: $W   (serve it with: cd $W/out && python3 -m http.server 8766)"
