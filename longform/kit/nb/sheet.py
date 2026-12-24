import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1])); n=int(sys.argv[3]); w,h=int(sys.argv[4]),int(int(sys.argv[4])*9/16)
W=Image.new('RGB',((w+6)*n,(h+6)*((len(f)+n-1)//n)))
for i,p in enumerate(f): W.paste(Image.open(p).resize((w,h),Image.LANCZOS),((i%n)*(w+6),(i//n)*(h+6)))
W.save(sys.argv[2],quality=88)
