// ===== nima.buladi classic engine =====
const FPS=30,W=540,H=960;
const FONT="Poppins,'Montserrat','Arial Black',sans-serif";
function cl(x,a=0,b=1){return Math.max(a,Math.min(b,x))}
function sm(x){x=cl(x);return x*x*(3-2*x)}
function eo(x){x=cl(x);return 1-Math.pow(1-x,3)}
function eb(x){x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)} // ease out back
function ramp(t,a,b){return sm((t-a)/(b-a))}
function lerp(a,b,k){return a+(b-a)*k}
function rnd(i){const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)}
function f1(x){return (+x).toFixed(1)}
function tx(x,y,s,fs,col,o={}){return `<text x="${f1(x)}" y="${f1(y)}" text-anchor="${o.a||'middle'}" font-family="${FONT}" font-weight="${o.w||800}" font-size="${fs}" fill="${col}" ${o.st?`stroke="${o.st}" stroke-width="${o.sw||4}" paint-order="stroke"`:''} ${o.ls?`letter-spacing="${o.ls}"`:''} ${o.op!=null?`opacity="${o.op}"`:''} ${o.f?`filter="url(#${o.f})"`:''}>${s}</text>`}
function G(tr,inner,op){return `<g transform="${tr}"${op!=null?` opacity="${(+op).toFixed(3)}"`:''}>${inner}</g>`}
const DEFS=`<defs>
<filter id="ts" x="-20%" y="-50%" width="140%" height="200%"><feDropShadow dx="0" dy="2" stdDeviation="2.5" flood-color="#000" flood-opacity=".85"/></filter>
<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#000" flood-opacity=".35"/></filter>
<filter id="bl4"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="bl10"><feGaussianBlur stdDeviation="10"/></filter>
<filter id="bl20"><feGaussianBlur stdDeviation="20"/></filter>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .45  0 0 0 0 .35  0 0 0 .18 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="sepia"><feColorMatrix type="matrix" values=".39 .77 .19 0 0 .35 .69 .17 0 0 .27 .53 .13 0 0 0 0 0 1 0"/></filter>
<radialGradient id="glowW" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<radialGradient id="glowB" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#7fc8ff" stop-opacity=".85"/><stop offset="1" stop-color="#3a7bd5" stop-opacity="0"/></radialGradient>
<radialGradient id="glowO" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ffb347" stop-opacity=".8"/><stop offset="1" stop-color="#ff7a1a" stop-opacity="0"/></radialGradient>
<radialGradient id="glowR" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#ff4d4d" stop-opacity=".8"/><stop offset="1" stop-color="#ff0000" stop-opacity="0"/></radialGradient>
<radialGradient id="sunG" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6c8"/><stop offset=".35" stop-color="#ffd76a" stop-opacity=".9"/><stop offset="1" stop-color="#ff9a3c" stop-opacity="0"/></radialGradient>
<radialGradient id="ocean" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#2f7fd0"/><stop offset=".7" stop-color="#174a8c"/><stop offset="1" stop-color="#0b2550"/></radialGradient>
<radialGradient id="atmo" cx=".5" cy=".5" r=".5"><stop offset=".86" stop-color="#7fd3ff" stop-opacity="0"/><stop offset=".93" stop-color="#7fd3ff" stop-opacity=".45"/><stop offset="1" stop-color="#7fd3ff" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3aa0d8"/><stop offset="1" stop-color="#0f5c94"/></linearGradient>
<linearGradient id="seaDeep" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d6fae"/><stop offset="1" stop-color="#08345e"/></linearGradient>
<linearGradient id="sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e6c48a"/><stop offset="1" stop-color="#b98c52"/></linearGradient>
<linearGradient id="salt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9e4d6"/><stop offset="1" stop-color="#c2b8a0"/></linearGradient>
<linearGradient id="rust" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a4a22"/><stop offset=".5" stop-color="#7a3416"/><stop offset="1" stop-color="#4a1e0c"/></linearGradient>
<linearGradient id="hull" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d5d8a"/><stop offset="1" stop-color="#173a5c"/></linearGradient>
<linearGradient id="screen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2140"/><stop offset="1" stop-color="#0d1226"/></linearGradient>
<linearGradient id="nightSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050816"/><stop offset=".6" stop-color="#121b3e"/><stop offset="1" stop-color="#2a2f5e"/></linearGradient>
<linearGradient id="daySky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4aa3e8"/><stop offset=".7" stop-color="#9fd3f5"/><stop offset="1" stop-color="#d9f0fb"/></linearGradient>
<linearGradient id="duskSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2350"/><stop offset=".45" stop-color="#b8546a"/><stop offset=".75" stop-color="#f29a5a"/><stop offset="1" stop-color="#ffd38a"/></linearGradient>
<linearGradient id="hazeSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a8a72"/><stop offset="1" stop-color="#d8c49c"/></linearGradient>
<linearGradient id="vign" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".5"/><stop offset=".2" stop-color="#000" stop-opacity="0"/><stop offset=".68" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></linearGradient>
<linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a5f6a"/><stop offset="1" stop-color="#34373e"/></linearGradient>
<linearGradient id="grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc25a"/><stop offset="1" stop-color="#4c9a3a"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d96a4"/><stop offset=".5" stop-color="#d7dde6"/><stop offset="1" stop-color="#7b8492"/></linearGradient>
</defs>`;
function vign(){return `<rect width="540" height="960" fill="url(#vign)"/><rect width="540" height="960" fill="url(#vig)"/>`}
function stars(n,seed,h,tw){let s='';for(let i=0;i<n;i++){const x=rnd(i+seed)*W,y=rnd(i*3+seed)*h,r=0.5+rnd(i*7+seed)*1.3;s+=`<circle cx="${f1(x)}" cy="${f1(y)}" r="${r.toFixed(2)}" fill="#fff" opacity="${(0.35+0.6*Math.abs(Math.sin(tw*1.3+i))).toFixed(2)}"/>`}return s}
function clouds(t,n,seed,y0,y1,col,op,spd=6){let s='';for(let i=0;i<n;i++){const w=90+rnd(i+seed)*90;const x=((rnd(i*5+seed)*800+t*spd*(0.6+rnd(i+seed*2)))%(W+2*w))-w,y=y0+rnd(i*7+seed)*(y1-y0);
  s+=`<g opacity="${op}" transform="translate(${f1(x)},${f1(y)})"><ellipse cx="0" cy="0" rx="${f1(w*.5)}" ry="${f1(w*.16)}" fill="${col}"/><circle cx="${f1(-w*.18)}" cy="${f1(-w*.1)}" r="${f1(w*.17)}" fill="${col}"/><circle cx="${f1(w*.1)}" cy="${f1(-w*.15)}" r="${f1(w*.22)}" fill="${col}"/><circle cx="${f1(w*.3)}" cy="${f1(-w*.05)}" r="${f1(w*.13)}" fill="${col}"/></g>`}return s}
function birdsFly(t,n,seed,x0,y0,spd,s=1,col='#2a2a2a'){let r='';for(let i=0;i<n;i++){const x=((x0+rnd(i+seed)*300+t*spd*(0.8+rnd(i*3)*0.4))%(W+80))-40,y=y0+rnd(i*7+seed)*80+Math.sin(t*2+i)*6;const fl=Math.sin(t*12+i*2)*5*s;
  r+=`<path d="M${f1(x-8*s)},${f1(y-fl)} Q${f1(x-4*s)},${f1(y-3*s)} ${f1(x)},${f1(y)} Q${f1(x+4*s)},${f1(y-3*s)} ${f1(x+8*s)},${f1(y-fl)}" stroke="${col}" stroke-width="${f1(1.8*s)}" fill="none" stroke-linecap="round"/>`}return r}

// ===== HUMAN (front + side) =====
const BOY={kid:1,skin:'#f3c58f',hair:'boy',hairCol:'#3a2416',hood:1,top:'#ff7a1a',pants:'#2d4a7a',shoes:'#f4f4f4'};
function armSeg(sx,sy,a1,a2,l1,l2,col,w,skin,hold){
  const r1=a1*Math.PI/180,ex=sx+Math.sin(r1)*l1,ey=sy+Math.cos(r1)*l1;const r2=(a1+a2)*Math.PI/180,hx=ex+Math.sin(r2)*l2,hy=ey+Math.cos(r2)*l2;
  return {s:`<path d="M${f1(sx)},${f1(sy)} L${f1(ex)},${f1(ey)} L${f1(hx)},${f1(hy)}" stroke="${col}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${f1(hx)}" cy="${f1(hy)}" r="${f1(w*0.5)}" fill="${skin}"/>`,hx,hy};
}
function face(o,hx,hy,R){
  const lk=o.look||0,lu=o.lookUp||0;let s='';
  const ey=hy+R*0.02,ex=R*0.36,ew=R*0.2,eh=R*0.25;
  const shut=o.blink||o.eyes==='closed';
  for(const d of [-1,1]){const cx=hx+d*ex;
    if(shut){s+=`<path d="M${f1(cx-ew)},${f1(ey)} q${f1(ew)},${f1(eh*0.6)} ${f1(ew*2)},0" stroke="#2a1a10" stroke-width="2.4" fill="none" stroke-linecap="round"/>`}
    else if(o.eyes==='happy'){s+=`<path d="M${f1(cx-ew)},${f1(ey+2)} q${f1(ew)},${f1(-eh*1.1)} ${f1(ew*2)},0" stroke="#2a1a10" stroke-width="2.6" fill="none" stroke-linecap="round"/>`}
    else{const big=o.eyes==='wide'?1.25:1;s+=`<ellipse cx="${f1(cx)}" cy="${f1(ey)}" rx="${f1(ew*big)}" ry="${f1(eh*big)}" fill="#fff"/><circle cx="${f1(cx+lk*ew*0.45)}" cy="${f1(ey+eh*0.15-lu*eh*0.4)}" r="${f1(ew*0.62*(o.eyes==='wide'?0.85:1))}" fill="#2a1a10"/><circle cx="${f1(cx+lk*ew*0.45+ew*0.22)}" cy="${f1(ey-eh*0.15-lu*eh*0.4)}" r="${f1(ew*0.2)}" fill="#fff"/>`}
    const br=o.brow||0;// -1 sad, 1 angry, 2 raised
    const by=ey-eh*1.55-(o.eyes==='wide'?eh*0.35:0)-(br===2?eh*0.3:0);const tilt=br===-1?-d*3:br===1?d*3:0;
    s+=`<path d="M${f1(cx-ew*1.1)},${f1(by-tilt*0.5)} L${f1(cx+ew*1.1)},${f1(by+tilt*0.5)}" stroke="${o.hairCol||'#3a2416'}" stroke-width="${f1(R*0.09)}" stroke-linecap="round"/>`;
  }
  // nose + cheeks
  s+=`<path d="M${f1(hx)},${f1(hy+R*0.12)} q${f1(R*0.06)},${f1(R*0.12)} 0,${f1(R*0.16)}" stroke="#c98a5a" stroke-width="2" fill="none" stroke-linecap="round"/>`;
  if(o.kid)s+=`<ellipse cx="${f1(hx-R*0.55)}" cy="${f1(hy+R*0.3)}" rx="${f1(R*0.14)}" ry="${f1(R*0.08)}" fill="#ff8a7a" opacity=".45"/><ellipse cx="${f1(hx+R*0.55)}" cy="${f1(hy+R*0.3)}" rx="${f1(R*0.14)}" ry="${f1(R*0.08)}" fill="#ff8a7a" opacity=".45"/>`;
  const my=hy+R*0.5,mw=R*0.3,m=o.mouth||'smile',tk=o.talk||0;
  if(tk>0.08||m==='open'){const oh=R*0.08+R*0.22*Math.max(tk,m==='open'?0.7:0);s+=`<path d="M${f1(hx-mw*0.8)},${f1(my-2)} Q${f1(hx)},${f1(my-4)} ${f1(hx+mw*0.8)},${f1(my-2)} Q${f1(hx)},${f1(my+oh*1.4)} ${f1(hx-mw*0.8)},${f1(my-2)}z" fill="#5a1e1e"/><path d="M${f1(hx-mw*0.4)},${f1(my+oh*0.8)} Q${f1(hx)},${f1(my+oh*0.4)} ${f1(hx+mw*0.4)},${f1(my+oh*0.8)}" stroke="#e86a6a" stroke-width="${f1(R*0.08)}" fill="none" stroke-linecap="round"/>`}
  else if(m==='smile')s+=`<path d="M${f1(hx-mw)},${f1(my-3)} Q${f1(hx)},${f1(my+R*0.18)} ${f1(hx+mw)},${f1(my-3)}" stroke="#5a1e1e" stroke-width="2.6" fill="none" stroke-linecap="round"/>`;
  else if(m==='grin'||m==='laugh')s+=`<path d="M${f1(hx-mw*1.1)},${f1(my-4)} Q${f1(hx)},${f1(my-6)} ${f1(hx+mw*1.1)},${f1(my-4)} Q${f1(hx)},${f1(my+R*(m==='laugh'?0.42:0.3))} ${f1(hx-mw*1.1)},${f1(my-4)}z" fill="#5a1e1e"/><path d="M${f1(hx-mw*0.9)},${f1(my-3)} Q${f1(hx)},${f1(my-4)} ${f1(hx+mw*0.9)},${f1(my-3)} L${f1(hx+mw*0.7)},${f1(my+R*0.06)} Q${f1(hx)},${f1(my+R*0.08)} ${f1(hx-mw*0.7)},${f1(my+R*0.06)}z" fill="#fff"/>`;
  else if(m==='o')s+=`<ellipse cx="${f1(hx)}" cy="${f1(my+2)}" rx="${f1(R*0.12)}" ry="${f1(R*0.16)}" fill="#5a1e1e"/>`;
  else if(m==='sad')s+=`<path d="M${f1(hx-mw)},${f1(my+5)} Q${f1(hx)},${f1(my-R*0.1)} ${f1(hx+mw)},${f1(my+5)}" stroke="#5a1e1e" stroke-width="2.6" fill="none" stroke-linecap="round"/>`;
  else if(m==='wavy')s+=`<path d="M${f1(hx-mw)},${f1(my+2)} q${f1(mw/2)},-5 ${f1(mw)},0 q${f1(mw/2)},5 ${f1(mw)},0" stroke="#5a1e1e" stroke-width="2.6" fill="none" stroke-linecap="round"/>`;
  else s+=`<path d="M${f1(hx-mw*0.8)},${f1(my+1)} L${f1(hx+mw*0.8)},${f1(my+1)}" stroke="#5a1e1e" stroke-width="2.6" stroke-linecap="round"/>`;
  if(o.sweat)s+=`<path d="M${f1(hx+R*0.85)},${f1(hy-R*0.5)} q-5,9 0,12 q5,-3 0,-12z" fill="#8fd3ff"/>`;
  return s;
}
function hairBack(o,hx,hy,R){const c=o.hairCol;
  if(o.hair==='long')return `<path d="M${f1(hx-R*1.05)},${f1(hy-R*0.1)} Q${f1(hx-R*1.15)},${f1(hy+R*1.5)} ${f1(hx-R*0.6)},${f1(hy+R*1.7)} L${f1(hx+R*0.6)},${f1(hy+R*1.7)} Q${f1(hx+R*1.15)},${f1(hy+R*1.5)} ${f1(hx+R*1.05)},${f1(hy-R*0.1)}z" fill="${c}"/>`;
  if(o.hair==='scarf')return `<path d="M${f1(hx-R*1.15)},${f1(hy-R*0.2)} Q${f1(hx-R*1.25)},${f1(hy+R*1.4)} ${f1(hx-R*0.4)},${f1(hy+R*1.6)} L${f1(hx+R*0.4)},${f1(hy+R*1.6)} Q${f1(hx+R*1.25)},${f1(hy+R*1.4)} ${f1(hx+R*1.15)},${f1(hy-R*0.2)}z" fill="${o.scarf||'#c0392b'}"/>`;
  return '';}
function hairFront(o,hx,hy,R){const c=o.hairCol;
  switch(o.hair){
   case 'boy':return `<path d="M${f1(hx-R*1.02)},${f1(hy-R*0.05)} Q${f1(hx-R*1.1)},${f1(hy-R*1.15)} ${f1(hx)},${f1(hy-R*1.1)} Q${f1(hx+R*1.1)},${f1(hy-R*1.15)} ${f1(hx+R*1.02)},${f1(hy-R*0.05)} Q${f1(hx+R*0.8)},${f1(hy-R*0.55)} ${f1(hx+R*0.35)},${f1(hy-R*0.5)} L${f1(hx+R*0.5)},${f1(hy-R*0.8)} L${f1(hx+R*0.05)},${f1(hy-R*0.5)} L${f1(hx-R*0.1)},${f1(hy-R*0.78)} L${f1(hx-R*0.3)},${f1(hy-R*0.48)} Q${f1(hx-R*0.8)},${f1(hy-R*0.55)} ${f1(hx-R*1.02)},${f1(hy-R*0.05)}z" fill="${c}"/><path d="M${f1(hx-R*0.1)},${f1(hy-R*1.08)} q${f1(R*0.2)},${f1(-R*0.3)} ${f1(R*0.35)},${f1(-R*0.15)}" stroke="${c}" stroke-width="${f1(R*0.14)}" fill="none" stroke-linecap="round"/>`;
   case 'short':return `<path d="M${f1(hx-R*1.0)},${f1(hy-R*0.15)} Q${f1(hx-R*1.0)},${f1(hy-R*1.1)} ${f1(hx)},${f1(hy-R*1.08)} Q${f1(hx+R*1.0)},${f1(hy-R*1.1)} ${f1(hx+R*1.0)},${f1(hy-R*0.15)} Q${f1(hx+R*0.7)},${f1(hy-R*0.65)} ${f1(hx)},${f1(hy-R*0.62)} Q${f1(hx-R*0.7)},${f1(hy-R*0.65)} ${f1(hx-R*1.0)},${f1(hy-R*0.15)}z" fill="${c}"/>`;
   case 'long':return `<path d="M${f1(hx-R*1.05)},${f1(hy+R*0.3)} Q${f1(hx-R*1.1)},${f1(hy-R*1.15)} ${f1(hx)},${f1(hy-R*1.1)} Q${f1(hx+R*1.1)},${f1(hy-R*1.15)} ${f1(hx+R*1.05)},${f1(hy+R*0.3)} Q${f1(hx+R*0.9)},${f1(hy-R*0.6)} ${f1(hx+R*0.1)},${f1(hy-R*0.62)} Q${f1(hx-R*0.7)},${f1(hy-R*0.5)} ${f1(hx-R*1.05)},${f1(hy+R*0.3)}z" fill="${c}"/>`;
   case 'scarf':return `<path d="M${f1(hx-R*1.12)},${f1(hy+R*0.2)} Q${f1(hx-R*1.2)},${f1(hy-R*1.25)} ${f1(hx)},${f1(hy-R*1.2)} Q${f1(hx+R*1.2)},${f1(hy-R*1.25)} ${f1(hx+R*1.12)},${f1(hy+R*0.2)} Q${f1(hx+R*0.95)},${f1(hy-R*0.75)} ${f1(hx)},${f1(hy-R*0.72)} Q${f1(hx-R*0.95)},${f1(hy-R*0.75)} ${f1(hx-R*1.12)},${f1(hy+R*0.2)}z" fill="${o.scarf||'#c0392b'}"/><path d="M${f1(hx-R*0.9)},${f1(hy-R*0.6)} Q${f1(hx)},${f1(hy-R*0.95)} ${f1(hx+R*0.9)},${f1(hy-R*0.6)}" stroke="#fff" stroke-opacity=".35" stroke-width="2" fill="none" stroke-dasharray="3 4"/>`;
   case 'doppi':return `<path d="M${f1(hx-R*0.95)},${f1(hy-R*0.45)} L${f1(hx-R*0.85)},${f1(hy-R*1.12)} Q${f1(hx)},${f1(hy-R*1.32)} ${f1(hx+R*0.85)},${f1(hy-R*1.12)} L${f1(hx+R*0.95)},${f1(hy-R*0.45)} Q${f1(hx)},${f1(hy-R*0.6)} ${f1(hx-R*0.95)},${f1(hy-R*0.45)}z" fill="#1a1a1a"/><path d="M${f1(hx-R*0.6)},${f1(hy-R*0.65)} q${f1(R*0.15)},${f1(-R*0.3)} ${f1(R*0.3)},0 M${f1(hx+R*0.3)},${f1(hy-R*0.65)} q${f1(R*0.15)},${f1(-R*0.3)} ${f1(R*0.3)},0 M${f1(hx-R*0.15)},${f1(hy-R*0.7)} q${f1(R*0.15)},${f1(-R*0.32)} ${f1(R*0.3)},0" stroke="#f4f4f4" stroke-width="2.2" fill="none"/>`;
   case 'bald':return `<path d="M${f1(hx-R*1.0)},${f1(hy-R*0.05)} Q${f1(hx-R*1.0)},${f1(hy-R*0.5)} ${f1(hx-R*0.85)},${f1(hy-R*0.55)} M${f1(hx+R*1.0)},${f1(hy-R*0.05)} Q${f1(hx+R*1.0)},${f1(hy-R*0.5)} ${f1(hx+R*0.85)},${f1(hy-R*0.55)}" stroke="${c}" stroke-width="${f1(R*0.2)}" fill="none"/>`;
   case 'cap':return `<path d="M${f1(hx-R*1.0)},${f1(hy-R*0.3)} Q${f1(hx-R*1.0)},${f1(hy-R*1.2)} ${f1(hx)},${f1(hy-R*1.15)} Q${f1(hx+R*1.0)},${f1(hy-R*1.2)} ${f1(hx+R*1.0)},${f1(hy-R*0.3)}z" fill="${o.capCol||'#c0392b'}"/><path d="M${f1(hx-R*0.2)},${f1(hy-R*0.35)} L${f1(hx+R*1.55)},${f1(hy-R*0.28)} L${f1(hx+R*1.0)},${f1(hy-R*0.48)}z" fill="${o.capCol||'#c0392b'}"/>`;
  }return '';}
// o: x,y,s, kid, pose: arms {L:[a1,a2],R:[a1,a2]}, walk phase (front bob), jump, flip, side:true for profile walk
function hum(o){
  const kid=o.kid,s=o.s||1,skin=o.skin||'#f1c27d';o.hairCol=o.hairCol||'#2a1c14';
  const R=kid?27:21,leg=kid?66:92,torsoH=kid?58:70,hipY=-leg,shY=hipY-torsoH,hy=shY-R*1.05-(kid?2:6);
  const bob=o.walk!=null?Math.abs(Math.sin(o.walk))*-4:0;const br=(o.breath||0)*1.2;
  const tw=kid?22:21;let r='';
  // shadow
  r+=`<ellipse cx="0" cy="2" rx="${kid?30:34}" ry="6" fill="#000" opacity="${o.shOp!=null?o.shOp:0.22}"/>`;
  let body='';
  // legs
  const wp=o.walk;const sw=wp!=null?Math.sin(wp):0;const lift1=wp!=null?Math.max(0,Math.sin(wp))*9:0,lift2=wp!=null?Math.max(0,-Math.sin(wp))*9:0;
  const lw=kid?15:16;const pc=o.pants||'#33415c',sc=o.shoes||'#222';
  const legs=(o.sit)?
   `<path d="M-10,${hipY} L-12,${hipY+8} L-30,${hipY+10} L-30,-4 M10,${hipY} L12,${hipY+8} L30,${hipY+10} L30,-4" stroke="${pc}" stroke-width="${lw}" fill="none" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="-31" cy="0" rx="11" ry="6" fill="${sc}"/><ellipse cx="31" cy="0" rx="11" ry="6" fill="${sc}"/>`:
   `<path d="M-9,${hipY} L${f1(-10+sw*3)},${f1(-6-lift1)}" stroke="${pc}" stroke-width="${lw}" stroke-linecap="round"/><path d="M9,${hipY} L${f1(10-sw*3)},${f1(-6-lift2)}" stroke="${pc}" stroke-width="${lw}" stroke-linecap="round"/>`+
   `<ellipse cx="${f1(-12+sw*3)}" cy="${f1(-3-lift1)}" rx="${kid?11:12}" ry="6" fill="${sc}"/><ellipse cx="${f1(12-sw*3)}" cy="${f1(-3-lift2)}" rx="${kid?11:12}" ry="6" fill="${sc}"/>`+(o.shoes==='#f4f4f4'||!o.shoes?`<path d="M${f1(-20+sw*3)},${f1(-1-lift1)} h16 M${f1(4-sw*3)},${f1(-1-lift2)} h16" stroke="#c9c9c9" stroke-width="2"/>`:'');
  body+=legs;
  // torso
  const top=o.top||'#4a7bb7';
  const tor=`<path d="M${-tw},${shY+6} Q${-tw},${shY-2} ${-tw+10},${shY-3} L${tw-10},${shY-3} Q${tw},${shY-2} ${tw},${shY+6} L${tw+2},${hipY+4} Q0,${hipY+9} ${-tw-2},${hipY+4}z" fill="${top}"/>`;
  // arms behind? arms drawn after torso
  const A=o.arms||{L:[12,0],R:[-12,0]};const aw=kid?12:13;const sx=tw-3;
  const swingA=wp!=null?Math.sin(wp)*18:0;
  const aL=armSeg(-sx,shY+6,(A.L[0])+swingA,A.L[1],kid?28:34,kid?26:30,top,aw,skin);
  const aR=armSeg(sx,shY+6,(A.R[0])+swingA,A.R[1],kid?28:34,kid?26:30,top,aw,skin);
  if(o.armsBack)body+=aL.s+aR.s;
  body+=tor;
  if(o.hood){ // hoodie details
    body+=`<path d="M${-tw+4},${shY-2} Q0,${shY+16} ${tw-4},${shY-2} Q0,${shY+6} ${-tw+4},${shY-2}z" fill="#d95f0a"/>`+
    `<path d="M-4,${shY+6} l-2,16 M4,${shY+6} l2,16" stroke="#fff" stroke-width="2" stroke-linecap="round"/><circle cx="-6" cy="${shY+23}" r="2" fill="#fff"/><circle cx="6" cy="${shY+23}" r="2" fill="#fff"/>`+
    `<path d="M-15,${hipY-14} L15,${hipY-14} L12,${hipY+2} L-12,${hipY+2}z" fill="#e8690f"/>`+
    `<text x="0" y="${hipY-18}" text-anchor="middle" font-family="${FONT}" font-weight="900" font-size="${kid?22:20}" fill="#fff">?</text>`;
  } else if(o.collar){body+=`<path d="M-9,${shY-3} L0,${shY+9} L9,${shY-3}z" fill="${o.collar}"/>`+(o.tie?`<path d="M-3,${shY+5} L3,${shY+5} L5,${shY+28} L0,${shY+34} L-5,${shY+28}z" fill="${o.tie}"/>`:'')+(o.lapel?`<path d="M-9,${shY-3} L-2,${shY+30} L-14,${shY+6}z M9,${shY-3} L2,${shY+30} L14,${shY+6}z" fill="${shade(o.top,-0.25)}"/>`:'')}
  if(o.robe){const rc=o.robe;body+=`<path d="M${-tw-1},${shY+2} L${tw+1},${shY+2} L${tw+12},${-14} L${-tw-12},${-14}z" fill="${rc}"/>`+[...Array(6)].map((_,i)=>`<path d="M${-tw+4+i*((2*tw-8)/5)},${shY+4} L${-tw-8+i*((2*tw+16)/5)},${-16}" stroke="${o.stripe||'#c9a24a'}" stroke-width="2.2" opacity=".8"/>`).join('')+`<path d="M0,${shY+2} L0,${-14}" stroke="${shade(rc,-0.3)}" stroke-width="2"/><rect x="${-tw-1}" y="${hipY-4}" width="${2*tw+2}" height="7" fill="${o.belt||'#7a1a1a'}"/>`}
  if(o.vest)body+=`<path d="M${-tw},${shY+4} L-6,${shY+4} L-4,${hipY+6} L${-tw-2},${hipY+4}z M${tw},${shY+4} L6,${shY+4} L4,${hipY+6} L${tw+2},${hipY+4}z" fill="${o.vest}"/>`;
  if(o.bag)body+=`<path d="M${-tw+4},${shY} L${tw-2},${hipY-4}" stroke="#5a3a20" stroke-width="4"/><rect x="${tw-8}" y="${hipY-14}" width="18" height="16" rx="3" fill="#7a4a22"/>`;
  if(!o.armsBack)body+=aL.s+aR.s;
  // held items
  if(o.hold)body+=o.hold(aL,aR);
  // neck + head
  const head=`<rect x="-6" y="${hy+R*0.7}" width="12" height="${f1(shY-hy-R*0.6)}" fill="${skin}"/>`+hairBack(o,0,hy,R)+
   `<ellipse cx="${-R*0.98}" cy="${f1(hy+R*0.08)}" rx="${f1(R*0.18)}" ry="${f1(R*0.24)}" fill="${skin}"/><ellipse cx="${R*0.98}" cy="${f1(hy+R*0.08)}" rx="${f1(R*0.18)}" ry="${f1(R*0.24)}" fill="${skin}"/>`+
   `<ellipse cx="0" cy="${f1(hy)}" rx="${R}" ry="${f1(R*1.04)}" fill="${skin}"/>`+(o.beard?`<path d="M${f1(-R*0.85)},${f1(hy+R*0.1)} Q${f1(-R*0.8)},${f1(hy+R*1.25)} 0,${f1(hy+R*1.35)} Q${f1(R*0.8)},${f1(hy+R*1.25)} ${f1(R*0.85)},${f1(hy+R*0.1)} Q${f1(R*0.5)},${f1(hy+R*0.75)} 0,${f1(hy+R*0.72)} Q${f1(-R*0.5)},${f1(hy+R*0.75)} ${f1(-R*0.85)},${f1(hy+R*0.1)}z" fill="${o.beard}"/>`:'')+
   face(Object.assign({},o,{kid}),0,hy,R)+(o.mustache?`<path d="M${f1(-R*0.42)},${f1(hy+R*0.42)} Q${f1(-R*0.2)},${f1(hy+R*0.22)} 0,${f1(hy+R*0.34)} Q${f1(R*0.2)},${f1(hy+R*0.22)} ${f1(R*0.42)},${f1(hy+R*0.42)} Q${f1(R*0.2)},${f1(hy+R*0.36)} 0,${f1(hy+R*0.4)} Q${f1(-R*0.2)},${f1(hy+R*0.36)} ${f1(-R*0.42)},${f1(hy+R*0.42)}z" fill="${o.mustache}"/>`:'')+hairFront(o,0,hy,R)+hatFn(o,0,hy,R)+(o.glasses?`<g stroke="#222" stroke-width="2" fill="none"><circle cx="${f1(-R*0.36)}" cy="${f1(hy)}" r="${f1(R*0.27)}"/><circle cx="${f1(R*0.36)}" cy="${f1(hy)}" r="${f1(R*0.27)}"/><path d="M${f1(-R*0.1)},${f1(hy)} h${f1(R*0.2)}"/></g>`:'');
  const tilt=o.tilt||0;
  body+=`<g transform="rotate(${tilt} 0 ${shY})">${head}</g>`;
  r+=`<g transform="translate(0,${f1(bob+br-(o.jump||0))})">${body}</g>`;
  if(o.q){r+=`<g transform="translate(${R*1.3},${hy-R*1.3}) scale(${o.q})"><circle r="16" fill="#ffcc33" stroke="#fff" stroke-width="2"/>${tx(0,8,'?',22,'#1a1a2e',{w:900})}</g>`}
  return `<g transform="translate(${f1(o.x)},${f1(o.y)}) scale(${(o.flip?-s:s).toFixed(3)},${s.toFixed(3)})">${r}</g>`;
}
// profile walker (simple, for crowds / background walking)
function walker(o){
  const s=o.s||1,p=o.walk||0,skin=o.skin||'#e8b98a',top=o.top||'#4a7bb7',pc=o.pants||'#33415c',hc=o.hairCol||'#2a1c14';
  const kid=o.kid;const leg=kid?48:70,th=kid?44:58,R=kid?18:15;const hipY=-leg,shY=hipY-th,hy=shY-R-3;
  const b=-Math.abs(Math.sin(p))*3;const a1=Math.sin(p)*28,a2=-a1;
  const lg=(a,c)=>{const r=a*Math.PI/180;const kx=Math.sin(r)*leg*0.5,ky=hipY+Math.cos(r)*leg*0.5;const knee=Math.max(0,-a)*0.6;const r2=(a-knee)*Math.PI/180;const fx=kx+Math.sin(r2)*leg*0.5,fy=ky+Math.cos(r2)*leg*0.5;
    return `<path d="M0,${hipY} L${f1(kx)},${f1(ky)} L${f1(fx)},${f1(fy)}" stroke="${c}" stroke-width="${kid?10:12}" fill="none" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="${f1(fx+4)}" cy="${f1(fy)}" rx="9" ry="4.5" fill="${o.shoes||'#222'}"/>`};
  const am=(a,c)=>{const r=a*Math.PI/180;const ex=Math.sin(r)*th*0.45,ey=shY+6+Math.cos(r)*th*0.45;const r2=(a+25)*Math.PI/180;const hx=ex+Math.sin(r2)*th*0.42,hy2=ey+Math.cos(r2)*th*0.42;
    return `<path d="M0,${shY+6} L${f1(ex)},${f1(ey)} L${f1(hx)},${f1(hy2)}" stroke="${c}" stroke-width="${kid?9:10}" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="${f1(hx)}" cy="${f1(hy2)}" r="4.5" fill="${skin}"/>`};
  const dark=c=>shade(c,-0.25);
  let r=`<ellipse cx="0" cy="1" rx="22" ry="4" fill="#000" opacity=".2"/><g transform="translate(0,${f1(b)})">`;
  r+=lg(a2,dark(pc))+am(a1,dark(top));
  r+=`<path d="M-12,${shY+4} Q-12,${shY-3} 0,${shY-3} Q12,${shY-3} 12,${shY+4} L13,${hipY+3} L-12,${hipY+3}z" fill="${top}"/>`;
  if(o.backpack)r+=`<rect x="-22" y="${shY+4}" width="12" height="${th*0.6}" rx="4" fill="${o.backpack}"/>`;
  if(o.suitcase)r+=`<g transform="translate(${-28},${-2})"><rect x="-12" y="-34" width="24" height="32" rx="4" fill="${o.suitcase}"/><path d="M0,-34 L14,${-th-6}" stroke="#555" stroke-width="2"/><circle cx="-7" cy="-1" r="3" fill="#222"/><circle cx="7" cy="-1" r="3" fill="#222"/></g>`;
  r+=lg(a1,pc);
  r+=`<rect x="-4" y="${hy+R*0.6}" width="8" height="${shY-hy-R*0.5}" fill="${skin}"/><circle cx="0" cy="${hy}" r="${R}" fill="${skin}"/><path d="M${R-1},${hy+2} l4,3 l-4,2z" fill="${skin}"/><circle cx="${R*0.45}" cy="${hy-2}" r="2" fill="#222"/>`;
  if(o.hair==='scarf')r+=`<path d="M${-R-2},${hy+R*0.9} Q${-R-3},${hy-R-4} 0,${hy-R-3} Q${R+1},${hy-R-3} ${R*0.6},${hy-R*0.2} Q${R*0.2},${hy+R*0.2} ${R*0.3},${hy+R*0.9}z" fill="${o.scarf||'#b03a5a'}"/>`;
  else if(o.hair==='doppi')r+=`<path d="M${-R},${hy-R*0.3} L${-R*0.8},${hy-R*1.05} L${R*0.8},${hy-R*1.05} L${R},${hy-R*0.3}z" fill="#1a1a1a"/><path d="M${-R*0.4},${hy-R*0.55} q4,-6 8,0" stroke="#fff" stroke-width="1.6" fill="none"/>`;
  else r+=`<path d="M${-R-1},${hy+2} Q${-R-1},${hy-R-2} 0,${hy-R-1} Q${R},${hy-R-1} ${R*0.8},${hy-R*0.35} Q${R*0.2},${hy-R*0.6} ${-R*0.4},${hy-R*0.1} L${-R*0.6},${hy+R*0.4}z" fill="${hc}"/>`;
  if(o.skirt)r+=`<path d="M-11,${hipY-4} L11,${hipY-4} L${kid?16:22},-8 L${kid?-16:-22},-8z" fill="${o.skirt}"/>`;
  if(o.hat==='bowler')r+=`<ellipse cx="0" cy="${hy-R*0.55}" rx="${R*1.25}" ry="${R*0.2}" fill="#1a1a1a"/><path d="M${-R*0.8},${hy-R*0.55} Q${-R*0.85},${hy-R*1.5} 0,${hy-R*1.5} Q${R*0.85},${hy-R*1.5} ${R*0.8},${hy-R*0.55}z" fill="#1a1a1a"/>`;
  if(o.hat==='flat')r+=`<path d="M${-R-1},${hy-R*0.4} Q${-R},${hy-R*1.2} ${R*0.2},${hy-R*1.15} Q${R},${hy-R*1.0} ${R*1.4},${hy-R*0.45}z" fill="#555"/>`;
  if(o.hat==='lady')r+=`<ellipse cx="0" cy="${hy-R*0.6}" rx="${R*1.6}" ry="${R*0.25}" fill="${o.hatCol||'#6a3a5a'}"/><ellipse cx="0" cy="${hy-R*0.9}" rx="${R*0.8}" ry="${R*0.45}" fill="${o.hatCol||'#6a3a5a'}"/><circle cx="${R*0.5}" cy="${hy-R*1.1}" r="${R*0.3}" fill="#e8c8d8"/>`;
  r+=am(a2,top);
  if(o.phone)r+=`<rect x="${f1(Math.sin((a2+25)*Math.PI/180)*th*0.4)}" y="${f1(shY+th*0.6)}" width="6" height="10" fill="#111"/>`;
  r+='</g>';
  return `<g transform="translate(${f1(o.x)},${f1(o.y)}) scale(${(o.flip?-s:s).toFixed(3)},${s.toFixed(3)})">${r}</g>`;
}
function shade(hex,k){const n=parseInt(hex.slice(1),16);let r=n>>16,g=(n>>8)&255,b=n&255;const f=v=>Math.round(k<0?v*(1+k):v+(255-v)*k);return '#'+[f(r),f(g),f(b)].map(v=>cl(v,0,255).toString(16).padStart(2,'0')).join('')}

// ===== PROPS =====
function phone(x,y,s,rot,content,o={}){ // phone 64x128 centered
  return `<g transform="translate(${f1(x)},${f1(y)}) rotate(${rot||0}) scale(${s})"><rect x="-34" y="-66" width="68" height="132" rx="11" fill="${o.case||'#1b1b22'}"/><rect x="-30" y="-60" width="60" height="120" rx="7" fill="url(#screen)"/><g clip-path="url(#phClip)">${content||''}</g><rect x="-8" y="-58" width="16" height="4" rx="2" fill="#0a0a0f"/></g>`;
}
function wifiIcon(x,y,s,col,lvl=3,cross){let r=`<g transform="translate(${x},${y}) scale(${s})">`;
  for(let i=0;i<3;i++){const rr=8+i*8;r+=`<path d="M${-rr*0.75},${-rr*0.62} A${rr},${rr} 0 0 1 ${rr*0.75},${-rr*0.62}" stroke="${col}" stroke-width="4.5" fill="none" stroke-linecap="round" opacity="${i<lvl?1:0.2}"/>`}
  r+=`<circle cx="0" cy="0" r="3.5" fill="${col}"/>`;if(cross)r+=`<path d="M-20,-28 L20,4" stroke="#ff3b3b" stroke-width="5" stroke-linecap="round" opacity="${cross}"/>`;return r+'</g>'}
function bars(x,y,s,lvl,col){let r=`<g transform="translate(${x},${y}) scale(${s})">`;for(let i=0;i<4;i++)r+=`<rect x="${i*7}" y="${-(i+1)*5}" width="5" height="${(i+1)*5}" rx="1" fill="${col}" opacity="${i<lvl?1:0.25}"/>`;return r+'</g>'}
function appTile(x,y,s,c1,c2,glyph,cross){return `<g transform="translate(${f1(x)},${f1(y)}) scale(${s})"><rect x="-30" y="-30" width="60" height="60" rx="16" fill="${c1}"/><rect x="-30" y="-30" width="60" height="30" rx="16" fill="${c2}" opacity=".35"/>${glyph}${cross?`<g opacity="${cross}"><circle r="34" fill="none" stroke="#ff3b3b" stroke-width="6"/><path d="M-24,24 L24,-24" stroke="#ff3b3b" stroke-width="6"/></g>`:''}</g>`}
const GLY={cam:`<rect x="-15" y="-15" width="30" height="30" rx="9" fill="none" stroke="#fff" stroke-width="4"/><circle r="7" fill="none" stroke="#fff" stroke-width="4"/><circle cx="9" cy="-9" r="2.5" fill="#fff"/>`,
 plane:`<path d="M-15,0 L16,-13 L8,15 L2,5z" fill="#fff"/><path d="M2,5 L16,-13 L-3,3" fill="#cfe9ff"/>`,
 card:`<rect x="-17" y="-11" width="34" height="22" rx="4" fill="#fff"/><rect x="-17" y="-6" width="34" height="5" fill="#0d8f5a"/>`,
 wallet:`<rect x="-16" y="-11" width="32" height="22" rx="5" fill="#fff"/><circle cx="9" cy="0" r="3.5" fill="#1a73e8"/>`,
 car:`<path d="M-16,4 L-12,-6 L12,-6 L16,4 L16,10 L-16,10z" fill="#fff"/><circle cx="-9" cy="10" r="4" fill="#222"/><circle cx="9" cy="10" r="4" fill="#222"/>`,
 box:`<path d="M-14,-8 L0,-15 L14,-8 L14,10 L0,16 L-14,10z" fill="#fff"/><path d="M-14,-8 L0,-1 L14,-8 M0,-1 L0,16" stroke="#e07a1a" stroke-width="2" fill="none"/>`,
 map:`<path d="M0,15 C-12,0 -12,-6 -12,-6 A12,12 0 1 1 12,-6 C12,-6 12,0 0,15z" fill="#fff"/><circle cx="0" cy="-6" r="5" fill="#e53935"/>`,
 play:`<path d="M-8,-12 L14,0 L-8,12z" fill="#fff"/>`,
 book:`<path d="M-16,-12 L0,-8 L16,-12 L16,12 L0,16 L-16,12z" fill="#fff"/><path d="M0,-8 L0,16" stroke="#3a6" stroke-width="2"/>`};
function phClipDef(){return `<clipPath id="phClip"><rect x="-30" y="-60" width="60" height="120" rx="7"/></clipPath>`}
function speech(x,y,w,h,txt,fs,o={}){const tail=o.tail||'left';return `<g transform="translate(${f1(x)},${f1(y)}) scale(${o.s||1})" opacity="${o.op==null?1:o.op}" filter="url(#sh)"><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="${Math.min(18,h/2)}" fill="${o.bg||'#fff'}"/><path d="M${tail==='left'?-w/2+20:w/2-34},${h/2-2} l${tail==='left'?-6:20},14 l14,-14z" fill="${o.bg||'#fff'}"/>${tx(0,fs*0.36,txt,fs,o.col||'#1a1a2e',{w:800})}</g>`}
function pill(x,y,txt,fs,bg,col,o={}){const w=txt.replace(/<[^>]+>/g,'').length*fs*0.62+fs*1.6;return `<g transform="translate(${f1(x)},${f1(y)}) scale(${o.s||1})" opacity="${o.op==null?1:o.op}"><rect x="${f1(-w/2)}" y="${f1(-fs*0.95)}" width="${f1(w)}" height="${f1(fs*1.9)}" rx="${f1(fs*0.95)}" fill="${bg}" ${o.st?`stroke="${o.st}" stroke-width="2.5"`:''}/>${tx(0,fs*0.36,txt,fs,col,{w:900,ls:o.ls})}</g>`}
function factCard(x,y,w,h,big,small,col,k,o={}){const sc=0.6+0.4*eb(k);return `<g transform="translate(${f1(x)},${f1(y)}) scale(${sc.toFixed(3)}) rotate(${o.rot||0})" opacity="${cl(k*2).toFixed(2)}" filter="url(#sh)"><rect x="${-w/2}" y="${-h/2}" width="${w}" height="${h}" rx="18" fill="${o.bg||'#141a2e'}" stroke="${col}" stroke-width="3"/>${tx(0,-h/2+h*0.48,big,o.fs||40,col,{w:900})}${tx(0,h/2-16,small,o.fs2||14,'#e8ecf5',{w:700})}</g>`}
function curvePts(P,closed){ // catmull-rom -> bezier path
  const n=P.length;if(n<2)return '';let d=`M${f1(P[0][0])},${f1(P[0][1])}`;const g=i=>closed?P[(i+n)%n]:P[cl(i,0,n-1)];
  const m=closed?n:n-1;for(let i=0;i<m;i++){const p0=g(i-1),p1=g(i),p2=g(i+1),p3=g(i+2);const c1=[p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6],c2=[p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6];d+=` C${f1(c1[0])},${f1(c1[1])} ${f1(c2[0])},${f1(c2[1])} ${f1(p2[0])},${f1(p2[1])}`}
  return d+(closed?'z':'')}

// ===== HUD / TEXT =====
function subs(t,yBase,KEY){
  let cur=null;for(const s of D.subs){if(t>=s[0]-0.02&&t<s[1]+0.12)cur=s}
  if(!cur)return '';const k=cl((t-cur[0])/0.12);
  let lines=[cur[2]];
  if(cur[2].length>20){const w=cur[2].split(' ');let a=[],b=[];const half=cur[2].length/2;let acc=0;for(const x of w){(acc<half?a:b).push(x);acc+=x.length+1}lines=[a.join(' '),b.join(' ')].filter(x=>x)}
  const ml=Math.max(...lines.map(l=>l.length));const fs=Math.min(34,Math.floor(470/(ml*0.6)));const y0=(yBase||720)-(lines.length>1?20:0);
  const hl=w=>{const b=w.replace(/[“”,.!?:]/g,'').toLowerCase();return KEY.some(k=>b.startsWith(k))?`<tspan fill="#ffcc33">${w}</tspan>`:w};
  let r=`<g transform="translate(270,${f1(y0+(1-k)*8)}) scale(${(0.92+0.08*k).toFixed(3)})" opacity="${k.toFixed(2)}" filter="url(#ts)">`;
  lines.forEach((l,i)=>{r+=`<text x="0" y="${i*(fs+6)}" text-anchor="middle" font-family="${FONT}" font-weight="900" font-size="${fs}" fill="#fff" stroke="#000" stroke-width="5" paint-order="stroke">${l.split(' ').map(hl).join(' ')}</text>`});
  return r+'</g>';
}
function titleCard(t,t0,dur,topic,bgFn){
  const k=(t-t0)/dur;const a=eb(cl(k*3));const out=ramp(t,t0+dur-0.25,t0+dur);
  let r=bgFn?bgFn(t):'';
  r+=`<rect width="540" height="960" fill="#0b1024" opacity="${(0.55*(1-out)).toFixed(2)}"/>`;
  // rays
  let rays='';for(let i=0;i<16;i++){const ang=i*22.5+t*12;rays+=`<path d="M0,0 L${f1(Math.cos(ang*Math.PI/180)*700)},${f1(Math.sin(ang*Math.PI/180)*700)} L${f1(Math.cos((ang+9)*Math.PI/180)*700)},${f1(Math.sin((ang+9)*Math.PI/180)*700)}z" fill="#ffcc33" opacity=".07"/>`}
  r+=G(`translate(270,420)`,rays,1-out);
  r+=G(`translate(270,${f1(330-20*(1-eo(cl(k*3))))})`,tx(0,0,topic,26,'#fff',{w:900,st:'#000',sw:6}),cl(k*4)*(1-out));
  r+=G(`translate(270,440) scale(${(0.3+0.7*a).toFixed(3)}) rotate(${(-6*(1-a)).toFixed(2)})`,tx(0,0,"NIMA",92,'#ffcc33',{w:900,st:'#1a1a2e',sw:10})+tx(0,92,"BO'LADI?",80,'#fff',{w:900,st:'#1a1a2e',sw:10}),1-out);
  r+=hum(Object.assign({},BOY,{x:270+Math.sin(t*3)*4,y:760+30*(1-eo(cl(k*3))),s:1.05,arms:{L:[150,20],R:[-150,-20]},mouth:'open',eyes:'wide',brow:2,jump:Math.abs(Math.sin(t*6))*6,blink:0,q:eb(cl(k*3-0.5))*1.2}))
  return `<g opacity="${(1-out*0.0).toFixed(2)}">${r}</g>`;
}
function flashIn(t,t0,col='#fff'){const k=cl((t-t0)/0.22);return k<1?`<rect width="540" height="960" fill="${col}" opacity="${(0.55*(1-k)).toFixed(3)}"/>`:''}
function camWrap(inner,t,t0,t1,z0=1,z1=1.06,cx=270,cy=480){const k=sm((t-t0)/(t1-t0));const z=lerp(z0,z1,k);const kin=cl((t-t0)/0.3);const pop=1+0.05*(1-eo(kin));
  return `<g transform="translate(${cx},${cy}) scale(${(z*pop).toFixed(4)}) translate(${-cx},${-cy})">${inner}</g>`}
function shake(t,t0,amp=8,d=0.4){const k=(t-t0)/d;if(k<0||k>1)return '';const a=amp*(1-k);return `translate(${f1(Math.sin(t*90)*a)},${f1(Math.cos(t*77)*a)})`}

function hatFn(o,hx,hy,R){switch(o.hat){
 case 'flat':return `<path d="M${f1(hx-R*1.05)},${f1(hy-R*0.45)} Q${f1(hx-R*1.0)},${f1(hy-R*1.25)} ${f1(hx+R*0.1)},${f1(hy-R*1.2)} Q${f1(hx+R*1.1)},${f1(hy-R*1.1)} ${f1(hx+R*1.05)},${f1(hy-R*0.5)} L${f1(hx+R*1.35)},${f1(hy-R*0.42)} Q${f1(hx+R*0.9)},${f1(hy-R*0.3)} ${f1(hx-R*1.05)},${f1(hy-R*0.45)}z" fill="${o.hatCol||'#4a4a4a'}"/><path d="M${f1(hx-R*0.9)},${f1(hy-R*0.7)} Q${f1(hx)},${f1(hy-R*0.95)} ${f1(hx+R*0.9)},${f1(hy-R*0.7)}" stroke="#000" stroke-opacity=".2" stroke-width="2" fill="none"/>`;
 case 'bowler':return `<ellipse cx="${hx}" cy="${f1(hy-R*0.62)}" rx="${f1(R*1.3)}" ry="${f1(R*0.18)}" fill="${o.hatCol||'#1a1a1a'}"/><path d="M${f1(hx-R*0.85)},${f1(hy-R*0.62)} Q${f1(hx-R*0.9)},${f1(hy-R*1.55)} ${hx},${f1(hy-R*1.55)} Q${f1(hx+R*0.9)},${f1(hy-R*1.55)} ${f1(hx+R*0.85)},${f1(hy-R*0.62)}z" fill="${o.hatCol||'#1a1a1a'}"/>`;
 case 'top':return `<ellipse cx="${hx}" cy="${f1(hy-R*0.65)}" rx="${f1(R*1.3)}" ry="${f1(R*0.16)}" fill="#151515"/><rect x="${f1(hx-R*0.78)}" y="${f1(hy-R*2.1)}" width="${f1(R*1.56)}" height="${f1(R*1.45)}" fill="#151515"/><rect x="${f1(hx-R*0.78)}" y="${f1(hy-R*0.95)}" width="${f1(R*1.56)}" height="${f1(R*0.2)}" fill="#7a1a1a"/>`;
 case 'beret':return `<path d="M${f1(hx-R*1.1)},${f1(hy-R*0.55)} Q${f1(hx-R*1.2)},${f1(hy-R*1.45)} ${f1(hx+R*0.2)},${f1(hy-R*1.4)} Q${f1(hx+R*1.4)},${f1(hy-R*1.3)} ${f1(hx+R*1.05)},${f1(hy-R*0.55)}z" fill="${o.hatCol||'#a02a2a'}"/>`;
 case 'turban':return `<path d="M${f1(hx-R*1.1)},${f1(hy-R*0.3)} Q${f1(hx-R*1.3)},${f1(hy-R*1.5)} ${hx},${f1(hy-R*1.6)} Q${f1(hx+R*1.3)},${f1(hy-R*1.5)} ${f1(hx+R*1.1)},${f1(hy-R*0.3)} Q${hx},${f1(hy-R*0.6)} ${f1(hx-R*1.1)},${f1(hy-R*0.3)}z" fill="${o.hatCol||'#f2ecdc'}"/><path d="M${f1(hx-R*1.0)},${f1(hy-R*0.7)} Q${hx},${f1(hy-R*1.2)} ${f1(hx+R*1.0)},${f1(hy-R*0.8)} M${f1(hx-R*0.9)},${f1(hy-R*1.05)} Q${hx},${f1(hy-R*1.5)} ${f1(hx+R*0.9)},${f1(hy-R*1.1)}" stroke="#d8cfb6" stroke-width="3" fill="none"/>`;
 case 'helmet':return '';
 }return ''}
// ===== mini 3D =====
function P3(cam){const cy=Math.cos(cam.yaw),sy=Math.sin(cam.yaw),cp=Math.cos(cam.pitch),sp=Math.sin(cam.pitch),cr=Math.cos(cam.roll||0),sr=Math.sin(cam.roll||0);
  return p=>{let [x,y,z]=p; // x fwd, y right(span), z up
    // roll around x (bank)
    let y1=y*cr-z*sr,z1=y*sr+z*cr;y=y1;z=z1;
    // pitch around y (nose up)
    let x1=x*Math.cos(cam.np||0)-z*Math.sin(cam.np||0);z1=x*Math.sin(cam.np||0)+z*Math.cos(cam.np||0);x=x1;z=z1;
    const X=x*cy-y*sy,Yd=x*sy+y*cy; // horizontal rotate
    const sx=X,dep=Yd,syy=-z*cp+dep*sp*0.55;
    return [cam.x+sx*cam.s,cam.y+syy*cam.s,dep];}}
function flyer(cam,t,o={}){ // Wright Flyer 1903; meters
  const pr=P3(cam);const F=[];
  const quad=(pts,fill,stroke,sw=1,op=1)=>{const q=pts.map(pr);F.push({d:q.reduce((a,b)=>a+b[2],0)/q.length,s:`<path d="M${q.map(p=>f1(p[0])+','+f1(p[1])).join(' L')}z" fill="${fill}" stroke="${stroke}" stroke-width="${sw}" opacity="${op}"/>`})};
  const line=(a,b,c='#5a4228',w=1.6)=>{const p=pr(a),q=pr(b);F.push({d:(p[2]+q[2])/2,s:`<path d="M${f1(p[0])},${f1(p[1])} L${f1(q[0])},${f1(q[1])}" stroke="${c}" stroke-width="${f1(w*cam.s/40)}" stroke-linecap="round"/>`})};
  const sp=6.15,ch=1.98,zl=0.55,zu=2.4;const wingC='#eee3c4',ribC='#c9b98f';
  // wings (slightly cambered via 2 strips)
  for(const z of [zl,zu]){quad([[0.2,-sp,z],[0.2,sp,z],[-ch+0.2,sp,z+0.05],[-ch+0.2,-sp,z+0.05]],wingC,'#8a7a58',0.8);
    for(let i=-6;i<=6;i++){line([0.2,i,z+0.01],[-ch+0.2,i,z+0.06],ribC,0.6)}}
  // struts
  for(let i=-5;i<=5;i+=(i===-1?2:1.25)){for(const x of [0.15,-ch+0.3]){line([x,i,zl],[x,i,zu],'#6a5030',1.4)}}
  for(let i=-5;i<5;i+=2.5){line([0.15,i,zl],[0.15,i+2.5,zu],'#999',0.5);line([0.15,i+2.5,zl],[0.15,i,zu],'#999',0.5)}
  // elevator (front canard biplane)
  const ex=3.4,es=2.3;for(const z of [0.9,1.55]){quad([[ex,-es,z],[ex,es,z],[ex-0.75,es,z],[ex-0.75,-es,z]],wingC,'#8a7a58',0.6)}
  for(const y of [-0.5,0.5]){line([ex-0.4,y,0.9],[ex-0.4,y,1.55]);line([0.2,y,zl],[ex-0.4,y,0.9]);line([0.2,y,zu],[ex-0.4,y,1.55])}
  // rudders twin rear
  const rx=-ch-2.4;for(const y of [-0.3,0.3]){quad([[rx,y,0.75],[rx-0.5,y,0.75],[rx-0.5,y,2.1],[rx,y,2.1]],wingC,'#8a7a58',0.6)}
  for(const y of [-0.6,0.6]){line([-ch+0.2,y,zl],[rx,y*0.5,0.8]);line([-ch+0.2,y,zu],[rx,y*0.5,2.05])}
  // skids
  for(const y of [-0.45,0.45]){line([ex,y,0.2],[-ch,y,0.0],'#6a5030',1.8);line([0.2,y,zl],[0.6,y,0.05],'#6a5030',1.2)}
  // engine (right of center), pilot (left)
  {const e=pr([-0.6,0.5,zl+0.25]);F.push({d:e[2],s:`<g transform="translate(${f1(e[0])},${f1(e[1])}) scale(${f1(cam.s/45)})"><rect x="-14" y="-12" width="28" height="18" rx="3" fill="#3a3a3a"/><rect x="-12" y="-20" width="5" height="10" fill="#555"/><rect x="-5" y="-20" width="5" height="10" fill="#555"/><rect x="2" y="-20" width="5" height="10" fill="#555"/><rect x="9" y="-20" width="4" height="10" fill="#555"/><circle cx="16" cy="-3" r="6" fill="#777"/></g>`})}
  if(o.pilot!==false){const p=pr([-0.5,-0.45,zl+0.12]);F.push({d:p[2]+0.01,s:`<g transform="translate(${f1(p[0])},${f1(p[1])}) scale(${f1(cam.s/45)})"><ellipse cx="0" cy="-4" rx="20" ry="6" fill="#2a2a32"/><circle cx="20" cy="-9" r="6" fill="#e8b98a"/><path d="M14,-14 Q20,-19 27,-13z" fill="#3a3a3a"/></g>`})}
  // chains to props
  for(const y of [-2.4,2.4]){line([-0.7,0.5,zl+0.3],[-ch-0.2,y,1.45],'#333',0.6)}
  // propellers (pusher, behind wings)
  for(const y of [-2.4,2.4]){const c=pr([-ch-0.25,y,1.45]);const R=1.3*cam.s;const spin=o.spin!=null?o.spin:0;
    if(spin>0.5){F.push({d:c[2]-0.01,s:`<ellipse cx="${f1(c[0])}" cy="${f1(c[1])}" rx="${f1(R*0.22*Math.abs(Math.cos(cam.yaw))+2)}" ry="${f1(R)}" fill="#bbb" opacity=".25"/>`})}
    else{const a=t*spin*20;const p1=pr([-ch-0.25,y+Math.cos(a)*1.3,1.45+Math.sin(a)*1.3]),p2=pr([-ch-0.25,y-Math.cos(a)*1.3,1.45-Math.sin(a)*1.3]);F.push({d:c[2]-0.01,s:`<path d="M${f1(p1[0])},${f1(p1[1])} L${f1(p2[0])},${f1(p2[1])}" stroke="#7a5a32" stroke-width="${f1(cam.s/12)}" stroke-linecap="round"/>`})}}
  F.sort((a,b)=>a.d-b.d);
  return F.map(f=>f.s).join('');
}
