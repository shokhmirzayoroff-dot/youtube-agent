import sys,glob,json,os
from PIL import Image,ImageDraw
pat=sys.argv[1]; out=sys.argv[2]; fs=[]
for q in pat.split(','): fs+=glob.glob(f'enp/{q}_[01].jpg')
fs=sorted(set(fs),key=lambda f:json.load(open(f[:-3]+'json'))['t']); W,H=640,360; c=int(sys.argv[3]) if len(sys.argv)>3 else 4; r=-(-len(fs)//c); S=Image.new('RGB',(W*c,H*r))
for i,f in enumerate(fs):
    im=Image.open(f).resize((W,H)); d=ImageDraw.Draw(im); m=json.load(open(f[:-3]+'json')); d.rectangle((0,0,120,16),fill=0); d.text((4,2),f"{m['id']} {m['t']:.1f}",fill=(255,255,0))
    for w,(x,y,*_) in m['a'].items(): x*=W/960;y*=H/540; d.ellipse((x-4,y-4,x+4,y+4),fill=(255,0,0)); d.text((x+6,y-6),w,fill=(255,0,0))
    S.paste(im,(W*(i%c),H*(i//c)))
S.save(out,quality=88); print(len(fs),S.size)
