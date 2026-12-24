#!/bin/bash
# usage: bash build.sh NAME "extra set files..."   e.g.  bash build.sh v8 "q6_pre.txt q6_set.txt v8_set.txt"
# concatenates base world + your set/timeline files (v8_tl.txt) and bundles out/NAME.js; makes out/NAME.html from the template
set -e; W=/home/claude/nb; N=$1; EXTRA=$2
cd $W/src; cat hzw_head.txt hz_world.txt q1_set.txt $EXTRA ${N}_tl.txt > $N.ts
cd $W && npx esbuild src/$N.ts --bundle --format=iife --outfile=out/$N.js --log-level=warning
UI=$(echo $N | tr a-z A-Z); sed "s/{NAME}/$N/g; s/{UI}/$UI/g" out/template_w.html > out/$N.html
curl -s -o /dev/null -w "%{http_code}" http://localhost:8766/$N.html | grep -q 200 || (cd out && setsid nohup python3 -m http.server 8766 </dev/null >/dev/null 2>&1 &)
echo built out/$N.html
