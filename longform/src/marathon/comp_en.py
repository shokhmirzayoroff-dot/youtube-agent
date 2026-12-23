# comp.py F0 F1 OUT.mp4 | comp.py still OUT.jpg t1 t2 ...  : zoom, bubbles, subtitles, iris wipes, end card
import cv2,json,sys,os,glob,subprocess,numpy as np
from functools import lru_cache
SHD=json.load(open('en/shots.json')); SH=SHD['shots']; TT0,TT1=SHD['title']; OV=json.load(open('en/ov.json')); TOT=346.67; W,H=1920,1080; T={s['id']:s['t'] for s in SH}
for q in SH:
    if q['id']=='1e': q['z']=[1,1.012]
IDX={}
for p in glob.glob('eni/*.json'):
    for r in json.load(open(p)): IDX[r['f']]=r
@lru_cache(6)
def base(k): return cv2.imread(f'enf/{k}.jpg')
@lru_cache(12)
def png(p): 
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32); al=a[:,:,3:]/255; return a[:,:,:3],al     # colours straight, alpha separate
def over(im,p,x,y,sc=1.0,op=1.0,px=None,py=None):
    c,al=png(p)
    if abs(sc-1)>.003: h,w=c.shape[:2]; c2=cv2.resize(c*al,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR); a2=cv2.resize(al,None,fx=sc,fy=sc)[:,:,None]; ox=px if px is not None else x+w/2; oy=py if py is not None else y+h/2; x=int(ox+(x-ox)*sc); y=int(oy+(y-oy)*sc); c,al=c2,a2; pm=True
    else: pm=False
    x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+c.shape[1]),min(H,y+c.shape[0])
    if x1<=x0 or y1<=y0: return
    cc=c[y0-y:y1-y,x0-x:x1-x]; aa=al[y0-y:y1-y,x0-x:x1-x]*op; roi=im[y0:y1,x0:x1].astype(np.float32); im[y0:y1,x0:x1]=np.clip((cc*op if pm else cc*aa)+roi*(1-aa),0,255).astype(np.uint8)
IRIS=[(TT0,.26,.0,(960,600)),(T['1a'],.24,.36,None)]+[(T[i],.3,.32,None) for i in ('Ic','3a','4a','5a','6a','7a','8a','9a','Aa')]
SOFT=[(T['7h'],.14,.2),(T['7i'],.14,.18),(T['5g']+3.9,0,0)][:2]
def old(im,t,t0,t1):                       # sepia photograph with a white border
    k=sm((t-t0-.25)/.3); 
    if k<=0: return im
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; g=np.clip((g-.5)*1.08+.5,0,1)[:,:,None]; sp=np.concatenate([g*150+38,g*196+30,g*224+28],2); rs=np.random.RandomState(int(t*12)); sp+=rs.randn(H//2,W//2,1).repeat(2,0).repeat(2,1)*5
    yy,xx=np.mgrid[0:H,0:W]; v=1-.42*np.clip(((xx-W/2)/(W/2))**2*.6+((yy-H/2)/(H/2))**2*.6,0,1); sp*=v[:,:,None].astype(np.float32); out=cv2.addWeighted(im,1-k,np.clip(sp,0,255).astype(np.uint8),k,0)
    if t-t0<.25+.12: out=cv2.addWeighted(out,1-.0,np.full_like(out,255),.75*(1-(t-t0-.25)/.12),0)
    b=int(26*k); out[:b]=out[H-b:]=(224,238,244); out[:,:b]=out[:,W-b:]=(224,238,244); return out
sm=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def shot(t): return [s for s in SH if t>=s['t']-1e-4][-1]
def frame(f):
    t=f/30; s=shot(t); A={}
    if s['id']=='TT' or s['id'][0]=='I': im=cv2.imread(f'ent/{f}.jpg'); z=1; fx=fy=0
    else:
        r=IDX[f]; im=base(r['k']); u=min(1,max(0,(t-s['t'])/(s['e']-s['t']))); z=s['z'][0]+(s['z'][1]-s['z'][0])*u; fx,fy=s['f'][0]*W,s['f'][1]*H; A=r['a']
        im=cv2.warpAffine(im,np.float32([[z,0,fx*(1-z)],[0,z,fy*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC if z>1.002 else cv2.INTER_LINEAR) if z>1.0005 else im.copy()
    if s['id'] in('Ip','In'): z=1+(.035 if s['id']=='Ip' else .022)*min(1,max(0,(t-s['t'])/(s['e']-s['t']))); fx,fy=.5*W,(.5 if s['id']=='Ip' else .25)*H; im=cv2.warpAffine(im,np.float32([[z,0,fx*(1-z)],[0,z,fy*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC)
    for t0,a,b in SOFT:                      # storybook dissolve: warm white
        k=1-(t0-t)/a if t0-a<=t<t0 else 1-(t-t0)/b if t0<=t<t0+b else 0
        if k>0: im=cv2.addWeighted(im,1-sm(k),np.full_like(im,(214,240,253)),sm(k),0)
    if s['id']=='0f': im=old(im,t,s['t'],s['e'])
    for q in OV:
        if q['t0']<=t<q['t1']:
            a=t-q['t0']; e=q['t1']-t; p=f"eno/{q['i']}.png"
            if q['sub']: over(im,p,q['x'],q['y'],1,min(1,a/.08+.25,e/.07+.2))
            else: k=a/.17; sc=1 if not q.get('pop') or k>=1 else .55+.52*np.sin(k*1.9)/np.sin(1.9)*(1-.135*max(0,k-.6)/.4); over(im,p,q['x'],q['y'],sc,min(1,a/.05+.3 if q.get('pop') else 1,e/.06+.25),q['px'],q['py'])
    te=t-338.35
    if te>0: k=min(1,te/.32); over(im,'en/end.png',0,int(-300*(1-sm(k))-14*np.sin(k*np.pi)*(1 if k<1 else 0)),1,1)
    for t0,a,b,c in IRIS:
        k=(t0-t)/a if a and t0-a<=t<t0 else (t-t0)/b if b and t0<=t<t0+b else None
        if k is None: continue
        v=None; cx,cy=c if (c and t<t0) else (((v[0]*2-fx)*z+fx,(v[1]*2-fy)*z+fy+.35*v[2]*2) if v and 0<v[0]<960 and 0<v[1]<540 else (960,560)); R=int(sm(k)*1.05*max(np.hypot(max(cx,W-cx),max(cy,H-cy)),1)); m=np.zeros((H,W),np.uint8); cv2.circle(m,(int(cx),int(cy)),R,255,-1,cv2.LINE_AA); m=m[:,:,None].astype(np.float32)/255; im=(im*m+np.array([46,30,36],np.float32)*(1-m)).astype(np.uint8)
    if t<.35: im=(im*(t/.35)).astype(np.uint8)
    if t>TOT-.4: im=(im*max(0,(TOT-t)/.4)).astype(np.uint8)
    return im
if sys.argv[1]=='still':
    L=[]
    for x in sys.argv[3:]:
        f=int(float(x)*30)
        if shot(f/30)['id']!='TT' and shot(f/30)['id'][0]!='I' and f not in IDX: continue
        i=cv2.resize(frame(f),(960,540),interpolation=cv2.INTER_AREA); cv2.putText(i,f"{shot(f/30)['id']} {f/30:.1f}",(6,20),0,.55,(0,255,255),2); L.append(i)
    n=4; L+=[np.zeros_like(L[0])]*(-len(L)%n); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]),[1,88]); print(len(L))
else:
    a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; cv2.setNumThreads(1)
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-threads','2','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',o],stdin=subprocess.PIPE)
    for f in range(a,b): ff.stdin.write(frame(f).tobytes())
    ff.stdin.close(); ff.wait(); print(o,b-a)
