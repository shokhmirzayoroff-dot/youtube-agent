# usage: bash hbs.sh NEWFOLDER "times1" "times2" "times3"  -> stills + contact sheets in a new folder
N=/home/claude/nb; O=$N/hb/st_$1; shift; mkdir -p $O; n=0
for s in "$@"; do n=$((n+1)); (cd $N && timeout 105 python3 stills.py hb.html $s $O/a > $O/log$n 2>&1) & done; wait; cat $O/log* | tail -6
python3 - $O <<'PY'
import glob,sys
from PIL import Image
O=sys.argv[1]; fs=sorted(glob.glob(O+'/a_*.jpg')); W,H=324,576
for s in range(0,len(fs),10):
    q=fs[s:s+10]; im=Image.new('RGB',(5*W,((len(q)+4)//5)*H))
    for i,f in enumerate(q): im.paste(Image.open(f).resize((W,H),Image.LANCZOS),((i%5)*W,(i//5)*H))
    im.save(f'{O}/sheet{s//10}.jpg',quality=88); print(f'{O}/sheet{s//10}.jpg',[x[-9:-4] for x in q])
PY
