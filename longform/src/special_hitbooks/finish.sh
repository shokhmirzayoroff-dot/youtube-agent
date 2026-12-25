cd /home/claude/nb
until [ "$(ls hbf | wc -l)" -ge 1760 ] || ! pgrep -f "render.py hb.html" >/dev/null; do sleep 5; done
sleep 3; echo "frames $(ls hbf | wc -l)"; cat hb/r0.log hb/r1.log hb/r2.log | tail -5
bash hb/enc.sh /home/claude/nb/hb/special.mp4 &
python3 - <<'PY' &
import glob,numpy as np
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as P
fs=sorted(glob.glob('hbf/f*.jpg')); print('first/last',fs[0],fs[-1],'gaps',[i for i,f in enumerate(fs) if int(f[-9:-4])!=i][:3])
def g(f):
    im=Image.open(f); im.draft('RGB',(270,480)); return np.asarray(im.convert('L').resize((135,240)),np.float32)
with P(2) as p: A=list(p.map(g,fs))
d=[0]+[float(np.abs(A[i]-A[i-1]).mean()) for i in range(1,len(A))]
print('cuts/jumps:',[(round(i/30,2),round(x)) for i,x in enumerate(d) if x>9])
print('single-frame flicker:',[round(i/30,2) for i in range(1,len(A)-1) if d[i]>5 and d[i+1]>5 and np.abs(A[i+1]-A[i-1]).mean()<.6*min(d[i],d[i+1])])
print('dark/blank frames:',[round(i/30,2) for i,a in enumerate(A) if a.std()<18 or a.mean()<35])
run=0
for i,x in enumerate(d[1:],1):
    run=run+1 if x<.05 else 0
    if run==12: print('frozen from',round((i-12)/30,2))
n=72; W,H=150,267; s=Image.new('RGB',(12*W,6*H))
for k in range(n):
    s.paste(Image.open(fs[int(k*len(fs)/n)]).convert('RGB').resize((W,H)),(k%12*W,k//12*H))
s.save('hb/final_sheet.jpg',quality=86)
PY
wait; ffmpeg -hide_banner -i hb/special.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:|LRA:" | tail -3; echo finished
