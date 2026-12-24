// Suroqbek — redrawn to match the first videos (Muzliklar / Asalarilar / 24 soat)
// units: feet at y=0, centre x=0, total height ~665
function suroq(o){o=o||{};
 const SK='#f6c9a0',OR='#fb8a35',ORD='#ee7726',ORH='#f37d29',NV='#2a3463',HR='#2b1a12',INKC='#1c1428';
 const X=v=>v-185,Y=v=>v-700;
 const A=o.arms||{L:[28,0],R:[28,0]}; // shoulder angle, elbow bend (deg, 0 = straight down, + = toward outside up)
 const arm=(side,a1,a2)=>{const sx=side<0?X(96):X(274),sy=Y(322);const L1=78,L2=74;
   const r1=a1*Math.PI/180,ex=sx+side*Math.sin(r1)*L1,ey=sy+Math.cos(r1)*L1;const r2=(a1+a2)*Math.PI/180,hx=ex+side*Math.sin(r2)*L2,hy=ey+Math.cos(r2)*L2;
   return `<path d="M${sx},${sy} L${ex.toFixed(1)},${ey.toFixed(1)} L${hx.toFixed(1)},${hy.toFixed(1)}" stroke="${OR}" stroke-width="56" stroke-linecap="round" stroke-linejoin="round" fill="none"/><circle cx="${hx.toFixed(1)}" cy="${hy.toFixed(1)}" r="27" fill="${SK}"/>`};
 const wk=o.walk!=null?o.walk:null;const lgL=wk!=null?Math.sin(wk)*14:0,lgR=-lgL,lift=wk!=null?Math.abs(Math.cos(wk))*-6:0;
 let s='';
 s+=`<ellipse cx="0" cy="4" rx="110" ry="16" fill="rgba(0,0,0,${o.shOp==null?0.22:o.shOp})"/>`;
 // legs + shoes
 if(o.sit){const S1=60;
  for(const [lx,d] of [[X(152),-1],[X(212),1]]){s+=`<rect x="${lx-28}" y="${Y(560)+S1}" width="56" height="${140-S1+10}" rx="18" fill="${NV}"/><ellipse cx="${lx}" cy="${Y(565)+S1}" rx="34" ry="30" fill="${NV}"/><ellipse cx="${lx}" cy="${Y(565)+S1}" rx="24" ry="12" fill="#3a4680" opacity=".6"/><ellipse cx="${lx+d*4}" cy="${Y(684)}" rx="44" ry="22" fill="#f2f4fa"/>`}
  s+=`<g transform="translate(0,${S1})">`;}
 else{
 s+=`<g transform="translate(${lgL},${lift})"><rect x="${X(125)}" y="${Y(505)}" width="54" height="170" rx="16" fill="${NV}"/><ellipse cx="${X(148)}" cy="${Y(680)}" rx="46" ry="23" fill="#f2f4fa"/></g>`;
 s+=`<g transform="translate(${lgR},${lift})"><rect x="${X(186)}" y="${Y(505)}" width="54" height="170" rx="16" fill="${NV}"/><ellipse cx="${X(218)}" cy="${Y(680)}" rx="46" ry="23" fill="#f2f4fa"/></g>`;
 }
 if(o.knee){s+=`<g transform="translate(${lgL},${lift})"><ellipse cx="${X(152)}" cy="${Y(590)}" rx="19" ry="13" fill="#ffd9c2"/><path d="M${X(142)},${Y(586)} l8,6 M${X(150)},${Y(583)} l7,8 M${X(158)},${Y(586)} l6,6" stroke="#e0302a" stroke-width="4" stroke-linecap="round"/></g>`}
 // arms behind body
 if(!o.cover)s+=arm(-1,A.L[0],A.L[1])+arm(1,A.R[0],A.R[1]);
 // hoodie body (rounded, sloping shoulders, soft round bottom)
 s+=`<path d="M${X(108)},${Y(300)} Q${X(76)},${Y(306)} ${X(74)},${Y(352)} Q${X(70)},${Y(430)} ${X(78)},${Y(482)} Q${X(84)},${Y(530)} ${X(136)},${Y(530)} L${X(234)},${Y(530)} Q${X(286)},${Y(530)} ${X(292)},${Y(482)} Q${X(300)},${Y(430)} ${X(296)},${Y(352)} Q${X(294)},${Y(306)} ${X(262)},${Y(300)} Q${X(185)},${Y(288)} ${X(108)},${Y(300)} Z" fill="${OR}"/>`;
 s+=`<path d="M${X(130)},${Y(458)} L${X(240)},${Y(458)} L${X(257)},${Y(512)} L${X(113)},${Y(512)} Z" fill="${ORD}" />`;
 // hood collar
 s+=`<rect x="${X(100)}" y="${Y(290)}" width="170" height="36" rx="18" fill="#ef7520"/>`;
 s+=`<path d="M${X(162)},${Y(312)} L${X(158)},${Y(362)} M${X(208)},${Y(312)} L${X(210)},${Y(362)}" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>`;
 s+=`<text x="${X(176)}" y="${Y(432)}" font-family="Poppins,Arial Black,sans-serif" font-weight="900" font-size="92" fill="#ffcc33" text-anchor="middle">?</text>`;
 // head
 const hx=X(184),hy=Y(192),tilt=o.tilt||0;
 s+=`<g transform="rotate(${tilt},${hx},${Y(300)}) translate(${hx},${Y(300)}) scale(1.13) translate(${-hx},${-Y(300)})">`;
 s+=`<circle cx="${X(62)}" cy="${Y(212)}" r="19" fill="${SK}"/><circle cx="${X(306)}" cy="${Y(212)}" r="19" fill="${SK}"/>`;
 s+=`<ellipse cx="${hx}" cy="${hy}" rx="121" ry="116" fill="${SK}"/>`;
 // hair cap + tuft
 s+=`<path d="M${X(63)},${Y(200)} Q${X(62)},${Y(58)} ${X(184)},${Y(56)} Q${X(306)},${Y(58)} ${X(306)},${Y(222)} Q${X(298)},${Y(170)} ${X(286)},${Y(150)} Q${X(184)},${Y(140)} ${X(82)},${Y(150)} Q${X(70)},${Y(170)} ${X(63)},${Y(222)} Z" fill="${HR}"/>`;
 s+=`<path d="M${X(176)},${Y(60)} Q${X(178)},${Y(20)} ${X(222)},${Y(16)} Q${X(196)},${Y(32)} ${X(206)},${Y(62)} Z" fill="${HR}"/>`;s+=`<path d="M${X(140)},${Y(66)} Q${X(128)},${Y(34)} ${X(146)},${Y(14)} Q${X(144)},${Y(40)} ${X(166)},${Y(62)} Z" fill="${HR}"/>`;
 // brows
 const bw=o.brow||0;
 if(o.bm==='sad')s+=`<rect x="${X(104)}" y="${Y(154)}" width="70" height="11" rx="5" fill="${HR}" transform="rotate(-14,${X(139)},${Y(157)})"/><rect x="${X(194)}" y="${Y(154)}" width="70" height="11" rx="5" fill="${HR}" transform="rotate(14,${X(229)},${Y(157)})"/>`;
 else if(o.bm==='angry')s+=`<rect x="${X(104)}" y="${Y(160)}" width="70" height="13" rx="5" fill="${HR}" transform="rotate(18,${X(139)},${Y(157)})"/><rect x="${X(194)}" y="${Y(160)}" width="70" height="13" rx="5" fill="${HR}" transform="rotate(-18,${X(229)},${Y(157)})"/>`;
 else s+=`<rect x="${X(104)}" y="${Y(158)-bw*4}" width="70" height="11" rx="5" fill="${HR}" transform="rotate(${-bw*4},${X(139)},${Y(157)})"/><rect x="${X(194)}" y="${Y(158)-bw*4}" width="70" height="11" rx="5" fill="${HR}" transform="rotate(${bw*4},${X(229)},${Y(157)})"/>`;
 // eyes
 const ey=Y(206),exL=X(138),exR=X(226),lk=(o.look||0)*6;
 if(o.blink||o.eyes==='happy'){s+=`<path d="M${exL-18},${ey+4} Q${exL},${ey-14} ${exL+18},${ey+4} M${exR-18},${ey+4} Q${exR},${ey-14} ${exR+18},${ey+4}" stroke="${INKC}" stroke-width="7" fill="none" stroke-linecap="round"/>`}
 else if(o.eyes==='down'){for(const ex of [exL,exR]){s+=`<path d="M${ex-24},${ey-2} A24,22 0 0 0 ${ex+24},${ey-2} Z" fill="#fff"/><circle cx="${ex+2}" cy="${ey+9}" r="10" fill="${INKC}"/><path d="M${ex-25},${ey-3} L${ex+25},${ey-3}" stroke="${INKC}" stroke-width="7" stroke-linecap="round"/>`}}
 else{const R=o.eyes==='wide'?28:25,pr=o.eyes==='wide'?10:11;
  s+=`<circle cx="${exL}" cy="${ey}" r="${R}" fill="#fff"/><circle cx="${exR}" cy="${ey}" r="${R}" fill="#fff"/><circle cx="${exL+3+lk}" cy="${ey+2}" r="${pr}" fill="${INKC}"/><circle cx="${exR+3+lk}" cy="${ey+2}" r="${pr}" fill="${INKC}"/><circle cx="${exL+7+lk}" cy="${ey-3}" r="3.5" fill="#fff"/><circle cx="${exR+7+lk}" cy="${ey-3}" r="3.5" fill="#fff"/>`}
 s+=`<circle cx="${X(102)}" cy="${Y(238)}" r="19" fill="#f2a196" opacity="0.75"/><circle cx="${X(266)}" cy="${Y(238)}" r="19" fill="#f2a196" opacity="0.75"/>`;
 // mouth
 const mx=X(182),my=Y(262),t=o.talk||0,m=o.mouth||'smile';
 const M='#3a1410';
 if(m==='o'||(t>0.35&&m!=='smile'&&m!=='grin')){const h=m==='o'?17:6+14*t;s+=`<ellipse cx="${mx}" cy="${my}" rx="${12+3*t}" ry="${h}" fill="${M}"/><ellipse cx="${mx}" cy="${my+h*0.5}" rx="${8}" ry="${h*0.35}" fill="#e2605a"/>`}
 else if(m==='grin'||m==='laugh'||(m==='smile'&&t>0.35)){const h=m==='laugh'?30:14+10*t;s+=`<path d="M${mx-30},${my-8} Q${mx},${my-4} ${mx+30},${my-8} Q${mx+24},${my+h} ${mx},${my+h} Q${mx-24},${my+h} ${mx-30},${my-8} Z" fill="${M}"/><path d="M${mx-14},${my+h*0.7} Q${mx},${my+h*0.35} ${mx+14},${my+h*0.7} Q${mx},${my+h} ${mx-14},${my+h*0.7}Z" fill="#e2605a"/>`}
 else if(m==='wavy'){s+=`<path d="M${mx-24},${my} q8,-10 16,0 t16,0 t16,0" stroke="${M}" stroke-width="6" fill="none" stroke-linecap="round"/>`}
 else if(m==='sad'){s+=`<path d="M${mx-20},${my+8} Q${mx},${my-8} ${mx+20},${my+8}" stroke="${M}" stroke-width="6" fill="none" stroke-linecap="round"/>`}
 else if(m==='shout'){s+=`<path d="M${mx-26},${my-6} Q${mx},${my-12} ${mx+26},${my-6} L${mx+20},${my+26} Q${mx},${my+34} ${mx-20},${my+26} Z" fill="${M}"/><rect x="${mx-18}" y="${my-8}" width="36" height="7" fill="#fff"/>`}
 else if(m==='fake'){s+=`<path d="M${mx-28},${my-6} Q${mx},${my+18} ${mx+28},${my-6} Q${mx},${my+6} ${mx-28},${my-6} Z" fill="${M}"/><path d="M${mx-22},${my-3} Q${mx},${my+5} ${mx+22},${my-3}" stroke="#fff" stroke-width="5" fill="none"/>`}
 else if(m==='flat'){s+=`<path d="M${mx-16},${my} L${mx+16},${my}" stroke="${M}" stroke-width="6" stroke-linecap="round"/>`}
 else {s+=`<path d="M${mx-20},${my-4} Q${mx},${my+14} ${mx+20},${my-4}" stroke="${M}" stroke-width="6" fill="none" stroke-linecap="round"/>`}
 if(o.tears){const k=o.tears,L=30+50*k;for(const ex of [exL,exR]){s+=`<path d="M${ex-4},${ey+20} Q${ex-10},${ey+20+L*0.5} ${ex-6},${ey+20+L}" stroke="#58c6ff" stroke-width="10" fill="none" stroke-linecap="round" opacity="0.95"/><ellipse cx="${ex-6}" cy="${ey+26+L}" rx="7" ry="10" fill="#58c6ff"/>`}}
 s+='</g>';
 if(o.cover){const k=o.cover;const hy2=Y(208)+(1-k)*170;
  for(const sd of [-1,1]){const sx=sd<0?X(104):X(266),sy=Y(330),elx=sd<0?X(70):X(300),ely=Y(430)-k*20,hx2=sd<0?X(150):X(220);
   s+=`<path d="M${sx},${sy} L${elx},${ely} L${hx2},${hy2+30}" stroke="${OR}" stroke-width="54" stroke-linecap="round" stroke-linejoin="round" fill="none"/>`;
   s+=`<path d="M${elx-sd*10},${ely+6} L${hx2},${hy2+38}" stroke="${ORD}" stroke-width="12" stroke-linecap="round" opacity=".45"/>`;
   s+=`<g transform="translate(${hx2},${hy2}) rotate(${sd*-12})"><ellipse cx="0" cy="0" rx="50" ry="62" fill="${SK}" stroke="#d8966f" stroke-width="6"/>`+[-30,-10,10,30].map((fx,i)=>`<path d="M${fx},${-56+Math.abs(fx)*0.5} L${fx},${-14}" stroke="#e8a985" stroke-width="5" stroke-linecap="round"/>`).join('')+`<path d="M${sd*30},${10} q${sd*14},-8 ${sd*18},-26" stroke="${SK}" stroke-width="18" stroke-linecap="round" fill="none"/></g>`;}
  if(o.tears){const L=20+50*o.tears;for(const ex of [X(118),X(252)]){s+=`<path d="M${ex},${hy2+46} q-4,${L*0.6} 2,${L}" stroke="#7fd0ff" stroke-width="8" fill="none" stroke-linecap="round" opacity=".95"/><ellipse cx="${ex+2}" cy="${hy2+52+L}" rx="7" ry="10" fill="#7fd0ff"/>`}}
 }
 if(o.sit)s+='</g>';
 return s;
}
