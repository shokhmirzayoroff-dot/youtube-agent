# encode, two-pass loudness; usage: enc.sh OUT.mp4 [crf]
cd /home/claude/nb/hb; O=$1
# sound first: level, soften the sharpest hits, then limit (AAC adds about 1.5 dB to sharp peaks)
ffmpeg -y -v error -i mix.wav -af "lowpass=f=15500,volume=${3:-8}dB,alimiter=limit=0.66:attack=2:release=60:level=false,aresample=48000" -c:a aac -b:a 256k snd.m4a
[ -n "$SOUND_ONLY" ] || ffmpeg -y -v error -framerate 30 -i ../hbf/f%05d.jpg -c:v libx264 -preset slow -crf ${2:-21} -maxrate 9M -bufsize 14M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" pic.mp4
ffmpeg -y -v error -i pic.mp4 -i snd.m4a -map 0:v -map 1:a -c copy -movflags +faststart $O
ls -la $O; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 $O
ffmpeg -hide_banner -i $O -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
