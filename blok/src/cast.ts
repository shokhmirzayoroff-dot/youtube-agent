// The usual people of the block stories and the staging helpers that every story needs.
import type {Ctx,Shot} from './main';
export function cast(c:Ctx){const {T,R,L,W,mix,sm,cl,THREE,rnd}=c;const atlas=c.atlasTex();atlas.wrapS=atlas.wrapT=THREE.RepeatWrapping;const en=c.P.language==='en',tx=c.P.tx||{};
  const JO={h:1.3,style:en?'man':'boy',hair:en?0x6b3f22:undefined,top:0xf1ede2,stripe:0xc8553d,pants:0x35506f,shoe:0xd8553f},OY={h:1.7,style:'scarf',adult:true,topTex:atlas,sleeve:0xb3304a,skirt:true,lash:true,scarf:en?0x5a3320:0xf3e6cf,hair:en?0x5a3320:undefined,shoe:0x7a2f3c,iris:'#4a2c1c'},
    BO={h:1.34,style:'cap',top:0x3f7f73,stripe:0xf0c454,pants:0x4a4650,scarf:0xd9983a,skin:0xdfa67c,shoe:0x2d3036};
  const all:any[]=[],S=(o:any,id:number,w:'in'|'out'='out')=>{const f=c.S(o,id,w);all.push(f);return f};
  const J=S(JO,1),O=S(OY,2),B=S(BO,3),Ji=S(JO,1,'in'),Oi=S(OY,2,'in'),Bi=S(BO,3,'in'),A=S({h:1.76,style:'man',adult:true,top:0x3c4358,sleeve:0x3c4358,pants:0x3c4358,tie:0xd9a83b,mus:true,shoe:0x1f1d1d,skin:0xdca57a},4),U=S({h:1.55,style:'oldwoman',adult:true,top:0x5d7f6a,sleeve:0x5d7f6a,skirt:true,scarf:0xf7f3ea,hair:0xd9d5cf,shoe:0x4a3a34},5);
  const X=[S({h:1.72,style:'man',adult:true,top:0x6d8fa8,pants:0x3d3f46},6),S({h:1.68,style:'scarf',adult:true,top:0x3f8f86,sleeve:0x3f8f86,skirt:true,lash:true,scarf:0xe9c4a8},7),S({h:1.28,style:'cap',top:0xd9a03f,pants:0x3f5a48,scarf:0xa83c3c},8),S({h:1.7,style:'old',adult:true,top:0x8a7a62,sleeve:0x8a7a62,pants:0x4a4138},9),S({h:1.24,style:'man',top:0xb0523f,pants:0x3a3d46,stripe:0xf1ede2},10),S({h:1.3,style:'cap',top:0xb0523f,pants:0x3a3d46,stripe:0xf1ede2,scarf:0x35506f},11)];
  const G=S({h:1.74,style:'man',adult:true,top:0xa8483c,sleeve:0xa8483c,pants:0x2f3138,skin:0xe0aa80,hair:0x2a1c16},12);
  const cat=new c.Cat(),cati=new c.Cat();c.out.add(cat.root);c.inn.add(cati.root);all.push(cat,cati);(c as any).folk=all;
  /** props that are only visible in the shots that show them */
  const props:any[]=[],prop=(g:any,where:'in'|'out'='out')=>{(where==='in'?c.inn:c.out).add(g);g.visible=false;props.push(g);return g},show=(g:any,x:number,y:number,z:number,ry=0,s=1)=>{g.visible=true;g.position.set(x,y,z);g.rotation.set(0,ry,0);g.scale.setScalar(s);return g};
  const box=(p:any,w:number,h:number,d:number,k:any,x=0,y=0,z=0,r=.02)=>{const m=new THREE.Mesh(c.rbox(w,h,d,r),k.isMaterial?k:c.std(k));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p.add(m);return m};
  const still=(k:number,a:any,b:any=a,e=sm)=>({p:a.p.map((v:number,i:number)=>mix(v,b.p[i],e(k))) as any,l:a.l.map((v:number,i:number)=>mix(v,b.l[i],e(k))) as any,f:mix(a.f||42,b.f||a.f||42,e(k)),r:mix(a.r||0,b.r||0,e(k))});
  const sh=(q:any,t:number,ts:number[],amp=.1)=>{const [x,y]=c.shake(t,ts,amp);return {...q,l:[q.l[0]+x,q.l[1]+y,q.l[2]]}};
  const shots:Shot[]=[],cut=(i:number)=>L(i).t0-.14,at=(i:number,j:number)=>W(i,j)-.12;
  const add=(a:number,b:number,s:'in'|'out',cam:any,act:any)=>shots.push({a,b,s,cam,act:(t:number,k:number)=>{for(const p of props)p.visible=false;act(t,k)}});
  const say=(who:string)=>(t:number)=>c.talk(who,t);
  const pops=(t:number,e:number,x:number,y:number,z:number,r:number,w:'in'|'out'='out')=>c.puff(w,t,e,x,y,z,r,r*.7,w==='in'?26:40,[0xffffff,0xf4ecdc,0xffe6a8],.7);
  /** two people who walk along the cross street */
  const life=(t:number)=>{X[0].set(t,{x:-24+((t*1.1)%50),z:2.0,ry:Math.PI/2,walk:1});X[1].set(t,{x:26-((t*1.0+14)%52),z:-3.6,ry:-Math.PI/2,walk:1})};
  const bub=(t0:number,t1:number,s:string[],x:number,y:number,tx:number,ty:number)=>c.bubbles.push({t0,t1,s,x,y,tx,ty});
  T.hero.position.set(0,0,-6);T.van.position.set(9.6,0,3.6);
  const lot=(k:number,x:number,z:number,s:number,r=0)=>{const h=T.houses[k].clone();h.position.set(x,0,z);h.scale.setScalar(s);h.rotation.y=r;T.g.add(h);return h};
  return {en,tx,S,J,O,B,Ji,Oi,Bi,A,U,X,G,cat,cati,prop,show,box,still,sh,shots,cut,at,add,pops,life,bub,lot,rnd,JT:say('Jasur'),OT:say('Oyi'),BT:say('Bekzod'),UT:say('Buvi')}}
