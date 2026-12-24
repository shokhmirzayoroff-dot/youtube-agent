# usage: python3 check_frames.py frames_dir cut_seconds(comma list)  -> flags flicker (frame-to-frame jumps that are not cuts) + contact sheet
import sys,glob,numpy as np
from PIL import Image
fs=sorted(glob.glob(sys.argv[1]+"/f*.jpg")); cuts=[float(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else []
prev=None; bad=[]
for i,f in enumerate(fs):
    im=np.asarray(Image.open(f).convert("L").resize((270,480)),dtype=np.float32)
    if prev is not None:
        d=np.abs(im-prev).mean(); t=i/30
        if d>5 and not any(abs(t-c)<0.3 for c in cuts): bad.append((i,round(t,2),round(float(d),1)))
    prev=im
print("FLICKER/JUMP frames (not at cuts):",bad if bad else "none")
n=60; W,H=135,240; sheet=Image.new("RGB",(12*W,5*H))
for k in range(n):
    f=fs[min(len(fs)-1,int(k*len(fs)/n))]; sheet.paste(Image.open(f).resize((W,H)),((k%12)*W,(k//12)*H))
sheet.save(sys.argv[1].rstrip("/")+"_sheet.jpg"); print("sheet:",sys.argv[1].rstrip("/")+"_sheet.jpg")
