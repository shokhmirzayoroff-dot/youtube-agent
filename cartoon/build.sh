#!/bin/bash
# Rebuild cartoon/page/dk.js after changing anything in cartoon/src (needs node). The page itself runs without this step.
set -e; cd "$(dirname "$0")"; [ -d node_modules ] || npm install --no-audit --no-fund --silent
cd src; python3 - <<'PY'
s = open("dk_tl0.txt").read().replace('//PLACES\n', open('dk_places.txt').read() + open('dk_decor2.txt').read())
parts = ['hz_head', 'hz_world', 'q1_set', 'q6_pre', 'q6_set', 'q7_set', 'q7_set2', 'af_set0', 'af_set', 'en_set', 'dk_set', 'dk_decor']
src = ''.join(open(p + '.txt').read() for p in parts) + s
open('../dk.ts', 'w').write(src.replace('"../bridge/', '"./bridge/'))
PY
cd .. && npx esbuild dk.ts --bundle --format=iife --outfile=page/dk.js --log-level=warning && rm dk.ts && ls -la page/dk.js
