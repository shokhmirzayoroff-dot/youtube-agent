# title card (time tunnel) frames at 30 fps -> aft/<n>.jpg ; end card -> af/end.png
import asyncio,json,os,sys
from playwright.async_api import async_playwright
T0,T1=json.load(open('af/shots.json'))['title']
JS=r'''
()=>{ const st=document.createElement('style'); st.textContent=`@font-face{font-family:F;font-weight:600;src:url(/fredoka-latin-600-normal.woff2)}@font-face{font-family:F;font-weight:700;src:url(/fredoka-latin-700-normal.woff2)}`; document.head.appendChild(st);
 const d=document.createElement('div'); d.id='TT'; d.style.cssText='position:fixed;left:0;top:0;width:1920px;height:1080px;z-index:99999;background:#101a3c'; document.body.appendChild(d);
 const P=window.PRETTY.afandi||Object.values(window.PRETTY)[0];
 window.ttAf=(o)=>window.prettyW(Object.assign({},window.AFPR||P,o)).replace(/<ellipse[^>]*(rgba\(0,0,0|#000|opacity)[^>]*\/>/,''); 
 window.TTF=(t,dur)=>{ const u=t/dur, cx=960, cy=560, col=['#16245a','#1f3a7c','#1b5a8e','#1f7f97','#c98a3a','#e9b758'];
  let s='<defs><radialGradient id="tg"><stop offset="0" stop-color="#fff3c8"/><stop offset=".16" stop-color="#f6cf7a"/><stop offset=".38" stop-color="#c77f3c"/><stop offset=".62" stop-color="#2a5f8c"/><stop offset="1" stop-color="#101a3c"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#tg)"/>';
  for(let i=0;i<14;i++){ const a=i/14*360+t*70; s+=`<path d="M0,0 Q260,-190 640,-60 Q980,40 1300,-160 L1300,60 Q980,190 640,70 Q260,-70 0,0 Z" transform="translate(${cx},${cy}) rotate(${a})" fill="${i%2?'#ffffff':'#0c1638'}" opacity="${i%2?.10:.22}"/>`; }
  const clocks=['XII','III','VI','IX']; for(let i=0;i<9;i++){ const v=((i/9)+t*.42)%1, r=60+v*v*1100, a=i*2.4+t*.5, sc=.12+v*v*1.5, x=cx+Math.cos(a)*r, y=cy+Math.sin(a)*r*.72; s+=`<g transform="translate(${x},${y}) scale(${sc}) rotate(${(t*60*(i%2?1:-1)+i*40)%360})" opacity="${Math.min(1,v*4)*.95}"><circle r="92" fill="#fff8e4" stroke="#4a2c12" stroke-width="16"/><circle r="74" fill="none" stroke="#c98a3a" stroke-width="5"/>${clocks.map((c,k)=>`<text x="${Math.sin(k*1.5708)*54}" y="${-Math.cos(k*1.5708)*54+9}" font-family="F" font-weight="700" font-size="27" text-anchor="middle" fill="#4a2c12">${c}</text>`).join('')}<path d="M0,0 L${Math.sin(t*9+i)*46},${-Math.cos(t*9+i)*46}" stroke="#4a2c12" stroke-width="9" stroke-linecap="round"/><path d="M0,0 L${Math.sin(t*1.4+i)*30},${-Math.cos(t*1.4+i)*30}" stroke="#b83a34" stroke-width="10" stroke-linecap="round"/></g>`; }
  const ys=['1250','1400','1600','1800','1900','2000','2026']; ys.forEach((y,i)=>{ const v=(t*.95-i*.17); if(v>0&&v<1.0){ const a=i*2.1+.6, r=80+v*v*980; s+=`<text x="${cx+Math.cos(a)*r}" y="${cy+Math.sin(a)*r*.62}" font-family="F" font-weight="700" font-size="${30+v*v*120}" text-anchor="middle" fill="#fff" stroke="#1c2450" stroke-width="${4+v*10}" paint-order="stroke" opacity="${Math.min(1,v*5)*(v>.8?(1-v)*5:1)}">${y}</text>`; }});
  const fl=(k)=>1-Math.pow(1-Math.min(1,Math.max(0,k)),3), z=.45+.55*fl(t/.7);
  s+=`<g transform="translate(${1575+14*Math.sin(t*2.6)},${735+18*Math.sin(t*3)}) rotate(${-14+10*Math.sin(t*2.3)}) scale(${z*1.45}) translate(0,115)">${window.donkey({look:-1,flat:0,ear:-14,nod:-6,step:.8})}</g>`;
  s+=`<g transform="translate(${335+14*Math.sin(t*2.2+1)},${735+18*Math.sin(t*2.7+2)}) rotate(${12+9*Math.sin(t*2.1+1)}) scale(${z*2.15}) translate(0,125)">${window.ttAf({expr:'worry',arms:{L:[-140+8*Math.sin(t*14),-16],R:[140+8*Math.sin(t*13),16]},look:.6,talk:.45,blink:false,tilt:0})}</g>`;
  const b=t-.42; if(b>0){ const k=Math.min(1,b/.32), sc=k<1?1.25*Math.sin(k*1.95)/Math.sin(1.95)*(.8+.2*k):1+.02*Math.sin((b-.3)*7)*Math.exp(-(b-.3)*3), w=Math.max(0,Math.min(1,(t-.72)/.22)), e=1-Math.pow(1-w,3);
   s+=`<g transform="translate(960,250) scale(${sc*(1+.012*t)}) rotate(-2)"><text text-anchor="middle" y="70" font-family="F" font-weight="700" font-size="250" letter-spacing="6" fill="#241e2e" stroke="#241e2e" stroke-width="46" stroke-linejoin="round" transform="translate(0,12)">AFANDI</text><text text-anchor="middle" y="70" font-family="F" font-weight="700" font-size="250" letter-spacing="6" fill="#ffcf3a" stroke="#fff8e4" stroke-width="16" stroke-linejoin="round" paint-order="stroke">AFANDI</text></g>`;
   if(e>0) s+=`<g transform="translate(960,412) rotate(-2) scale(${e},1)"><path d="M-430,-56 L430,-56 L392,0 L430,56 L-430,56 L-392,0 Z" fill="#c8362e" stroke="#241e2e" stroke-width="12" stroke-linejoin="round"/><text text-anchor="middle" y="33" font-family="F" font-weight="700" font-size="92" letter-spacing="8" fill="#fff">2026-YILDA</text></g>`; }
  d.innerHTML=`<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080">${s}</svg>`; };
 return Object.keys(window.PRETTY).join(); }'''
END='''<meta charset="utf-8"><style>@font-face{font-family:F;font-weight:700;src:url(/fredoka-latin-700-normal.woff2)}body{margin:0}</style><svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080"><g transform="translate(960,150)"><rect x="-690" y="-92" width="1380" height="236" rx="52" fill="#fffdf7" stroke="#241e2e" stroke-width="10"/><text text-anchor="middle" y="-8" font-family="F" font-weight="700" font-size="62" fill="#241e2e">Yana kulgili multfilmlar uchun</text><g transform="translate(0,70)"><rect x="-250" y="-46" width="500" height="96" rx="48" fill="#d8322a" stroke="#241e2e" stroke-width="8"/><text text-anchor="middle" x="0" y="22" font-family="F" font-weight="700" font-size="58" fill="#fff" letter-spacing="2">obuna bo‘ling!</text></g></g></svg>'''
async def main():
    only=[float(x) for x in sys.argv[1:]]
    async with async_playwright() as p:
        br=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"],executable_path="/opt/pw-browsers/chromium"); pg=await br.new_page(viewport={"width":1920,"height":1080})
        await pg.goto("http://localhost:8766/af.html"); await pg.wait_for_function("window.ready===true",timeout=30000); print(await pg.evaluate(JS)); await pg.evaluate("window.AFPR=window.PRETTY[Object.keys(window.PRETTY).find(k=>/afan/i.test(k))]"); await pg.evaluate("Promise.all([document.fonts.load('700 50px F')])")
        os.makedirs('aft',exist_ok=True); f0=int(T0*30); n=int(T1*30)+2-f0
        for i in range(n):
            t=i/30
            if only and not any(abs(t-x)<.017 for x in only): continue
            await pg.evaluate(f"TTF({t},{T1-T0})"); await pg.screenshot(path=f'aft/{f0+i}.jpg',type='jpeg',quality=95)
        open('out/end.html','w').write(END); pg2=await br.new_page(viewport={"width":1920,"height":1080}); await pg2.goto("http://localhost:8766/end.html"); await pg2.evaluate("document.fonts.load('700 50px F')"); await pg2.wait_for_timeout(150); await pg2.screenshot(path='af/end.png',omit_background=True); await br.close(); print(n,'title frames')
asyncio.run(main())
