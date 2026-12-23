# vcheck.py VIDEO SHOTS.json : black / white / frozen / pop frames, 4 parallel parts
import cv2,sys,json,numpy as np
from concurrent.futures import ProcessPoolExecutor as E
v=sys.argv[1]; SH=json.load(open(sys.argv[2]))['shots']; cuts=[s['t'] for s in SH]
def part(a):
    c=cv2.VideoCapture(v); c.set(cv2.CAP_PROP_POS_FRAMES,a[0]); o=[]
    for f in range(*a):
        ok,i=c.read()
        if not ok: o.append((f,None,0,None)); break
        g=cv2.resize(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(160,90),interpolation=cv2.INTER_AREA); o.append((f,float(g.mean()),float(g.std()),g))
    return o
n=int(cv2.VideoCapture(v).get(7)); b=np.linspace(0,n,5).astype(int); R=sum(E(4).map(part,[(int(b[i]),int(b[i+1])) for i in range(4)]),[])
print('frames',n,'read',len(R),'unreadable',[r[0] for r in R if r[1] is None])
print('black',[r[0] for r in R if r[1] is not None and r[1]<12],'white',[r[0] for r in R if r[1] and r[1]>240 and r[2]<8])
d=[0]+[float(np.abs(R[i][3].astype(int)-R[i-1][3]).mean()) for i in range(1,len(R))]
run=0; fz=[]
for i,x in enumerate(d):
    if x<.02: run+=1
    else:
        if run>=20: fz.append((round((i-run)/30,1),run))
        run=0
print('frozen>=20f',fz); near=lambda t:min(abs(t-c) for c in cuts)
print('pops',[(i,round(d[i],1)) for i in range(2,len(d)-1) if d[i]>14 and d[i+1]>14 and near(i/30)>.12 and float(np.abs(R[i+1][3].astype(int)-R[i-1][3]).mean())<d[i]*.45])
