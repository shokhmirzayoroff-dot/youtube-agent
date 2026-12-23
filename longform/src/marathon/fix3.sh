cd /home/claude/nb
(for k in 0 1 2; do nice python3 render_en.py $k > enp/f$k.txt 2>&1 & done; nice python3 ins_en.py $(python3 -c "print(' '.join(f'{f/30:.4f}' for f in range(1980,2095)))") & wait)
cat enp/f?.txt; [ "$(ls eni/*.json | wc -l)" -ge 87 ] || { echo MISSING; exit 1; }
(nice python3 comp_en.py 0 1300 seg/y0.mp4 & nice python3 comp_en.py 1300 2600 seg/y1.mp4 & nice python3 comp_en.py 7800 9100 seg/x2.mp4 & nice python3 comp_en.py 9100 10400 seg/x3.mp4 & wait)
for f in y0 y1 en1 x0 x1 x2 x3; do echo "file '$f.mp4'"; done > seg/en.txt
ffmpeg -v error -y -f concat -safe 0 -i seg/en.txt -i en/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart seg/marathon.mp4
nice python3 vcheck.py seg/marathon.mp4 en/shots.json
O=/tmp/claude-0/s/596848604150/scratchpad/marathon/the_worst_race_ever_run.mp4
ffmpeg -v error -y -i seg/marathon.mp4 -c:v libx264 -preset slow -crf 26 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $O
ls -la $O; ffmpeg -hide_banner -i $O -af ebur128=peak=true -f null - 2>&1 | grep -E "Duration|^\s+(I|LRA|Peak):"; echo ALLDONE $(date -u +%T)
