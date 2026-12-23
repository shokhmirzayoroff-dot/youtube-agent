# speech bubbles + subtitles: splits lines by word times, places bubbles next to the speaker, saves PNGs + ov.json
import asyncio,json,re,os,shutil
from playwright.async_api import async_playwright
D=json.load(open('af/time.json')); SHD=json.load(open('af/shots.json')); SH=SHD['shots']
def uz(s): s=re.sub(r"([oOgG])'",r"\1‘",s); s=s.replace("'","’"); return re.sub(r'"([^"]*)"',r'“\1”',s).replace('"','')
def split(words,mx,mn):
    n=len(words); best=[(0,None)]+[(1e9,None)]*n
    for j in range(1,n+1):
        for i in range(j):
            s=' '.join(w[0] for w in words[i:j]); L=len(s); last=words[j-1][0][-1]; last=last if last!='"' else words[j-1][0][-2]
            c=1+max(0,L-mx)*3+max(0,mn-L)*0.12+(0 if last in '.!?:' or j==n else 0.9 if last in ',;' else 3.2)+sum(1.1 for w in words[i:j-1] if w[0].rstrip('"')[-1] in '.!?')
            if best[i][0]+c<best[j][0]: best[j]=(best[i][0]+c,i)
    out=[]; j=n
    while j>0: i=best[j][1]; out.append((i,j)); j=i
    return out[::-1]
P=[]
for l in D['lines']:
    if l['who']=='T': continue
    w=l['w']; sc,k,who=l['sc'],l['k'],l['who']
    parts=[(who,w)]
    if (sc,k)==(7,1):
        c=lambda x,n=0:[i for i,q in enumerate(w) if re.sub("[^a-z']","",q[0].lower()).startswith(x)][n]
        a,b,d,e,f=c('bir'),c('afandi'),c('oltmish'),c('ahmoq'),c('ha',1); parts=[('A',w[:a]),('H',w[a:b]),('K',w[b:d]),('A2',w[d:d+2]),('K',w[e:f]),('A2',w[f:])]
    for q,(wh,ww) in enumerate(parts):
        end=parts[q+1][1][0][1]-0.05 if q+1<len(parts) else l['t1']+0.22
        sub=wh in('H','B')
        for (i,j) in split(ww,62 if sub else 50 if wh in('K','A2') else 44,30 if sub else 14 if wh not in('K','A2') else 5):
            t0=ww[i][1]-0.06; t1=(ww[j][1]-0.07) if j<len(ww) else end; P.append(dict(who=wh,sub=sub,text=(uz(' '.join(x[0] for x in ww[i:j])) if wh not in('K','A2') else uz(' '.join(x[0] for x in ww[i:j]).replace('"','')).rstrip(',')),t0=max(0,t0),t1=t1))
# cut at shot changes
Q=[]
for p in P:
    if p['sub']: Q.append(p); continue
    cuts=[s['t'] for s in SH if p['t0']+0.05<s['t']<p['t1']-0.05]; a=p['t0']; pts=[a]+cuts+[p['t1']]
    segs=[[pts[i],pts[i+1]] for i in range(len(pts)-1)]
    if len(segs)>1 and segs[0][1]-segs[0][0]<0.3: segs=segs[1:]
    if len(segs)>1 and segs[-1][1]-segs[-1][0]<0.35: segs=segs[:-1]
    for i,(u,v) in enumerate(segs): Q.append(dict(p,t0=u,t1=v,pop=i==0))
HTML='''<meta charset="utf-8"><style>@font-face{font-family:F;font-weight:600;src:url(/fredoka-latin-600-normal.woff2)}@font-face{font-family:F;font-weight:700;src:url(/fredoka-latin-700-normal.woff2)}body{margin:0;background:transparent}</style><svg id=s xmlns="http://www.w3.org/2000/svg" width=1920 height=1080></svg><canvas id=c></canvas>
<script>const g=document.getElementById('c').getContext('2d');
function wrap(t,max,font,pen=140){g.font=font;const W=t.split(' ');const full=g.measureText(t).width;const n=Math.max(1,Math.ceil(full/max));let best=null;function rec(i,ls){if(ls.length>n+1)return;if(i==W.length){const m=Math.max(...ls.map(x=>x[1]));const c=m+(ls.length-n)*pen;if(m<=max*1.04&&(!best||c<best.c))best={c,ls:ls.map(x=>x[0]),m};return}for(let j=i+1;j<=W.length;j++){const s=W.slice(i,j).join(' '),w=g.measureText(s).width;if(w>max*1.04)break;rec(j,[...ls,[s,w]])}}rec(0,[]);return best}
const esc=s=>s.replace(/&/g,'&amp;');
function sub(t){const b=wrap(t,1380,'600 52px F',3000),lh=62,H=b.ls.length*lh;const y0=1080-62-H+lh;const e=b.ls.map((l,i)=>`<text x="960" y="${y0+i*lh}" text-anchor="middle" font-family="F" font-weight="600" font-size="52" fill="#fff" stroke="#1c1830" stroke-width="13" stroke-linejoin="round" paint-order="stroke">${esc(l)}</text>`).join('');document.getElementById('s').innerHTML=e;return {x:Math.floor(960-b.m/2-24),y:Math.floor(y0-62),w:Math.ceil(b.m+48),h:H+30}}
function bub(t,hd,all){const F=50,b=wrap(t,560,`600 ${F}px F`),lh=58,w=b.m+76,h=b.ls.length*lh+44;const [hx,hy,pm]=hd,hh=0.52*pm,hw=0.44*pm;const heads=all.map(([x,y,p])=>[x-0.24*p,y+0.02*p,0.48*p,0.5*p]);const C=[];const gap=Math.max(26,0.1*pm);
 for(const dx of [0,-.2,.2,-.38,.38,-.55,.55]) for(const up of [0,.35,.8]) C.push([hx+dx*w-w/2,hy-gap-h-up*60,Math.abs(dx)*60+up*22]);
 for(const d of [-1,1]) for(const v of [-.6,-.3,0,.3]) C.push([d<0?hx-hw/2-gap*1.3-w:hx+hw/2+gap*1.3,hy+hh*.45-h/2+v*h,70+Math.abs(v)*20]);
 let B=null;for(const [x0,y0,c0] of C){const x=Math.min(Math.max(x0,36),1920-36-w),y=Math.min(Math.max(y0,30),1080-120-h);let c=c0+(Math.abs(x-x0)+Math.abs(y-y0))*.35;for(const [a,b2,cw,ch] of heads){const ox=Math.max(0,Math.min(x+w+10,a+cw)-Math.max(x-10,a)),oy=Math.max(0,Math.min(y+h+10,b2+ch)-Math.max(y-10,b2));c+=ox*oy*.05+(ox*oy>0?120:0)}if(!B||c<B.c)B={c,x,y}}
 const {x,y}=B;const cx=x+w/2,cy=y+h/2;const mx=hx,my=hy+hh*.35;const above=y+h<=hy+8;let bx=above?Math.min(Math.max(hx,x+60),x+w-60):(hx<x?x+4:x+w-4),by=above?y+h-4:Math.min(Math.max(hy+hh*.5,y+40),y+h-40);let tx,ty;if(above){tx=bx+(hx-bx)*.5+(cx<hx?6:-6);ty=Math.min(hy-6,y+h+Math.max(30,Math.min(64,hy-y-h)));}else{tx=hx<x?Math.max(hx+hw/2+4,x-58):Math.min(hx-hw/2-4,x+w+58);ty=by+8}
 const tail=above?`M${bx-22},${by} L${tx},${ty} L${bx+22},${by} Z`:`M${bx},${by-20} L${tx},${ty} L${bx},${by+20} Z`;const R=Math.min(36,h/2);const body=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${R}"`;
 document.getElementById('s').innerHTML=`<g stroke="#241e2e" stroke-width="11" stroke-linejoin="round" fill="#241e2e">${body}/><path d="${tail}"/></g><g fill="#fffdf7">${body}/><path d="${tail}"/></g>`+b.ls.map((l,i)=>`<text x="${cx}" y="${y+22+lh*.76+i*lh}" text-anchor="middle" font-family="F" font-weight="600" font-size="${F}" fill="#241e2e">${esc(l)}</text>`).join('');
 const X=Math.floor(Math.min(x,tx)-9),Y=Math.floor(Math.min(y,ty)-9);return {x:X,y:Y,w:Math.ceil(Math.max(x+w,tx)+9-X),h:Math.ceil(Math.max(y+h,ty)+9-Y),px:tx,py:ty,c:B.c}}
</script>'''
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"],executable_path="/opt/pw-browsers/chromium"); pg=await br.new_page(viewport={"width":960,"height":540})
        await pg.goto("http://localhost:8766/af.html"); await pg.wait_for_function("window.ready===true",timeout=30000); await pg.evaluate("window.NORENDER=true")
        for q in Q:
            if q['sub']: continue
            tm=q['t0']+min(0.5,(q['t1']-q['t0'])/2); m=json.loads(await pg.evaluate(f"R3({tm:.4f})")); s=SH[m['s']]; u=min(1,max(0,((q['t0']+q['t1'])/2-s['t'])/(s['e']-s['t']))); z=s['z'][0]+(s['z'][1]-s['z'][0])*u; fx,fy=s['f'][0]*1920,s['f'][1]*1080
            A={k:[(v[0]*2-fx)*z+fx,(v[1]*2-fy)*z+fy,v[2]*2*z] for k,v in m['a'].items()}; q['id']=m['id']; hd=A.get(q['who'])
            if not hd or not(0<hd[0]<1920) or not(-60<hd[1]<900): q['sub']=True; print('-> subtitle',q['id'],q['who'],q['text']); continue
            q['hd']=hd; q['all']=[v for k,v in A.items() if k!='B' and -100<v[0]<2020]
        await pg.close(); open('out/ov.html','w').write(HTML); pg=await br.new_page(viewport={"width":1920,"height":1080}); await pg.goto("http://localhost:8766/ov.html"); await pg.evaluate("Promise.all([document.fonts.load('600 50px F'),document.fonts.load('700 50px F')])"); await pg.wait_for_timeout(200)
        shutil.rmtree('afo',ignore_errors=True); os.makedirs('afo'); O=[]
        for i,q in enumerate(Q):
            r=await pg.evaluate("q=>q.sub?sub(q.text):bub(q.text,q.hd,q.all)",q); c={k:r[k] for k in 'xy'}; c['width']=min(r['w'],1920-r['x']); c['height']=min(r['h'],1080-r['y']); await pg.screenshot(path=f'afo/{i}.png',clip=dict(x=max(0,r['x']),y=max(0,r['y']),width=c['width'],height=c['height']),omit_background=True)
            O.append(dict(q,i=i,x=max(0,r['x']),y=max(0,r['y']),px=r.get('px'),py=r.get('py'),c=r.get('c')))
        json.dump(O,open('af/ov.json','w'),ensure_ascii=False); await br.close(); print(len(O),'overlays; crowded:',[(o['id'],o['text'][:30],round(o['c'])) for o in O if o.get('c') and o['c']>200])
asyncio.run(main())
