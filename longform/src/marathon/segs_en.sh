# waits for the 87 render chunks, then composites in 4 parts, joins, adds the sound and makes the small copy
cd /home/claude/nb
until [ "$(ls eni/*.json 2>/dev/null | wc -l)" -ge 87 ]; do sleep 10; pgrep -f "render_en.py" >/dev/null || { [ "$(ls eni/*.json | wc -l)" -ge 87 ] || { echo "WORKERS GONE"; ls eni; exit 1; }; }; done
echo "render done $(date -u +%T)"; mkdir -p seg
b=(0 2600 5200 7800 10400); for i in 0 1 2 3; do nice -n 3 python3 comp_en.py ${b[$i]} ${b[$((i+1))]} seg/en$i.mp4 > seg/le$i.txt 2>&1 & done; wait; tail -n 2 seg/le?.txt
for i in 0 1 2 3; do echo "file 'en$i.mp4'"; done > seg/en.txt
ffmpeg -v error -y -f concat -safe 0 -i seg/en.txt -i en/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart seg/marathon.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,nb_frames,duration -of compact seg/marathon.mp4; ls -la seg/marathon.mp4; echo "joined $(date -u +%T)"
