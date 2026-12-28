// The town: an Uzbek mahalla made of blocks. One block of a building is 0.25 m.
import * as THREE from 'three';
import {Vox,rnd,tex,mat} from './vox';
export type HouseO={w:number,d:number,floors:number,wall:number,wt?:string,trim:number,roof:number,door:number,porch?:boolean,flat?:boolean,vine?:boolean,band?:boolean};
export function house(o:HouseO){const v=new Vox(),W=o.w/2,D=o.d,H=o.floors*12+1,wt=o.wt||'brick';
  v.box(-W-1,0,-D-1,W,1,0,0xa89f92,'cobble');v.box(-W,2,-D,W-1,H,-1,o.wall,wt);
  for(let f=1;f<=o.floors;f++){const y=f*12+1;v.box(-W-1,y,-D-1,W,y,0,o.trim,'plaster');if(o.band&&f<o.floors)v.box(-W-1,y-1,-D-1,W,y-1,0,0x3f8fb0,'tile')}
  for(const x of [-W-1,W-1]){v.box(x,2,-1,x+1,H,0,o.trim,'plaster')}
  const win=(x:number,y:number,w:number,h:number)=>{v.del(x,y,-1,x+w-1,y+h-1,-1);v.box(x,y,-2,x+w-1,y+h-1,-2,0x9ccbe0,'glass');v.box(x-1,y-1,0,x+w,y-1,1,o.trim);v.box(x-1,y+h,0,x+w,y+h,0,o.trim);v.box(x-1,y,0,x-1,y+h-1,0,o.trim);v.box(x+w,y,0,x+w,y+h-1,0,o.trim);
    const m=x+Math.floor(w/2);if(w>4)v.box(m,y,-1,m,y+h-1,-1,o.trim);v.box(x,y+h-3,-1,x+w-1,y+h-3,-1,o.trim)};
  const side=(z:number,y:number,sx:number)=>{const x=sx<0?-W:W-1;v.del(x,y,z,x,y+5,z+4);v.box(x-sx,y,z,x-sx,y+5,z+4,0x9ccbe0,'glass');v.box(x+sx,y-1,z-1,x+sx,y-1,z+5,o.trim);v.box(x+sx,y+6,z-1,x+sx,y+6,z+5,o.trim)};
  // door: carved wood with an arch
  const dw=o.w>=20?3:2;v.del(-dw,2,-1,dw-1,10,-1);v.box(-dw,2,-2,dw-1,9,-2,o.door,'wood');v.box(-dw+1,10,-2,dw-2,10,-2,o.door,'wood');v.box(-dw-1,2,0,-dw-1,10,0,o.trim);v.box(dw,2,0,dw,10,0,o.trim);v.box(-dw,11,0,dw-1,11,0,0x3f8fb0,'tile');v.set(-dw,10,0,o.trim);v.set(dw-1,10,0,o.trim);v.set(dw-2,5,-1,0xd9b45a);v.box(-dw-1,0,1,dw,0,3,0xb8afa2,'cobble');v.box(-dw-1,1,1,dw,1,1,0xb8afa2,'cobble');
  const n=o.w>=30?2:1;for(let f=0;f<o.floors;f++){const y=f*12+5;for(let i=0;i<n;i++){const x=dw+3+i*9;if(x+6<=W){win(x,y,5,7);win(-x-5,y,5,7)}}if(f>0){v.box(-3,f*12+3,-2,2,f*12+3,-1,o.trim);win(-2,y,4,7)}for(let z=-D+3;z<-7;z+=9){side(z,y,-1);side(z,y,1)}}
  if(o.flat){v.box(-W-1,H+1,-D-1,W,H+2,0,o.trim,'plaster');v.del(-W,H+2,-D,W-1,H+2,-1);for(let x=-W-1;x<=W;x+=3)v.set(x,H+3,0,o.trim)}
  else{const h=Math.ceil((D+4)/2);for(let i=0;i<h;i++){const y=H+1+Math.floor(i*.72);v.box(-W-2,y,-D-2+i,W+1,y,-D-2+i,o.roof,'roof');v.box(-W-2,y,1-i,W+1,y,1-i,o.roof,'roof');v.box(-W,H+1,-D-1+i,W-1,y,-i,o.wall,wt)}
    v.box(W-7,H+3,-D+4,W-5,H+11,-D+6,0x9b5a45,'brick');v.box(W-8,H+12,-D+3,W-4,H+12,-D+7,0x7d7268)}
  if(o.porch){for(const x of [-dw-4,dw+3]){v.box(x,1,6,x,11,6,0x8a5a34,'wood');v.box(x-1,0,5,x+1,1,7,0xa89f92,'cobble');v.box(x-1,11,5,x+1,11,7,0x8a5a34,'wood')}v.box(-dw-6,12,0,dw+5,12,8,0x8a5a34,'wood');v.box(-dw-6,13,8,dw+5,14,8,0xc98f4e,'wood');for(let x=-dw-6;x<=dw+5;x+=2)v.del(x,13,8);v.box(-dw-6,13,0,-dw-6,14,8,0xc98f4e,'wood');v.box(dw+5,13,0,dw+5,14,8,0xc98f4e,'wood')}
  if(o.vine)for(let i=0;i<150;i++){const x=Math.floor(-W-1+rnd(i*3+o.w)*7),y=Math.floor(2+rnd(i*7+1)*(H-4));if(rnd(i*5)<1-(x+W+1)/9)v.set(x,y,1,[0x5f8f3e,0x73a24a,0x4c7a35][i%3],'leaf')}
  return v.mesh(.25)}
export function tree(kind:number){const v=new Vox();
  if(kind===1){v.box(0,0,0,0,5,0,0x8a6a48,'wood');for(let y=4;y<30;y++){const r=y<7?1.2:y>26?1:2.1-(y%5===0?.6:0);for(let x=-3;x<=3;x++)for(let z=-3;z<=3;z++)if(x*x+z*z<=r*r+.4&&rnd(x*9+y*5+z*31)>.12)v.set(x,y,z,[0x5c8a3f,0x6b9a48,0x4f7c39][Math.floor(rnd(x+y*3+z*7)*3)],'leaf')}return v.mesh(.25)}
  const C=kind===2?[0xf2c4cf,0xf7dbe1,0xe9aebd]:kind===3?[0xd9923c,0xe2a94b,0xc97a30]:[0x5f9441,0x74a84e,0x528338];v.box(-1,0,-1,0,9,0,0x7d5b3d,'wood');v.box(1,6,-1,3,7,0,0x7d5b3d,'wood');
  for(const [cx,cy,cz,r] of [[0,13,0,5.4],[-4,11,2,3.6],[4,11,-1,3.9],[1,17,-1,3.7]])for(let x=-9;x<=9;x++)for(let y=6;y<=22;y++)for(let z=-9;z<=9;z++){const d=Math.hypot(x-cx,(y-cy)*1.15,z-cz);if(d<r-rnd(x*13+y*7+z*3)*1.1)v.set(x,y,z,C[Math.floor(rnd(x*5+y*11+z*17)*3)],'leaf')}
  return v.mesh(.25)}
export function van(c:number){const v=new Vox();v.box(-3,2,-8,2,5,7,c);v.box(-3,6,-8,2,10,5,c);v.box(-3,6,6,2,7,6,c);v.box(-3,8,5,2,8,6,c);v.box(-3,11,-8,2,11,4,0xf3f3ee);v.box(-2,8,6,1,10,6,0x8fbccf,'glass');for(const x of [-4,3]){v.box(x,8,-6,x,10,-2,0x8fbccf,'glass');v.box(x,8,0,x,10,3,0x8fbccf,'glass');for(const z of [-6,4]){v.box(x,0,z-1,x,3,z+1,0x2b2b2e);v.set(x,1,z,0xb9bcc0);v.set(x,2,z,0xb9bcc0)}}
  v.box(-3,4,8,-2,5,8,0xfff2c4);v.box(1,4,8,2,5,8,0xfff2c4);v.box(-3,2,8,2,2,8,0x55585c);v.box(-1,3,8,0,3,8,0xffffff);v.box(-3,4,-9,-3,6,-9,0xc23b31);v.box(2,4,-9,2,6,-9,0xc23b31);return v.mesh(.16)}
function madrasa(){const v=new Vox(),S=0xd8bd8c;v.box(-22,0,-10,22,11,0,S,'brick');v.box(-9,0,-8,9,24,3,S,'brick');for(let y=0;y<20;y++){const w=y<12?5:Math.max(0,5-Math.floor((y-11)*.62));if(w)v.del(-w,y,0,w,y,3)}v.box(-5,0,-1,5,20,-1,0x3a86a8,'tile');v.box(-9,20,4,9,23,4,0x3a86a8,'tile');v.box(-9,2,4,-7,19,4,0x4a9bb5,'tile');v.box(7,2,4,9,19,4,0x4a9bb5,'tile');
  for(const c of [-16,16]){v.del(c-2,2,0,c+2,8,0);v.box(c-2,2,-1,c+2,8,-1,0x3a86a8,'tile')}v.box(-22,11,1,22,11,1,0x4a9bb5,'tile');
  for(const x of [-25,25])for(let y=0;y<34;y++){const r=y>29?3.4:2.6-(y/34)*.7;for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++)if(a*a+b*b<=r*r)v.set(x+a,y,b,y%8<2?0x3a86a8:S,y%8<2?'tile':'brick')}
  const dome=(cx:number,cy:number,cz:number,R:number)=>{for(let y=0;y<5;y++)for(let a=-R;a<=R;a++)for(let b=-R;b<=R;b++)if(a*a+b*b<=(R-1)*(R-1))v.set(cx+a,cy+y,cz+b,0xe0c795,'brick');for(let y=0;y<=R*1.35;y++){const r=R*Math.sqrt(Math.max(0,1-(y/(R*1.4))**2))*(y<2?1:1);for(let a=-R-1;a<=R+1;a++)for(let b=-R-1;b<=R+1;b++)if(a*a+b*b<=r*r)v.set(cx+a,cy+5+y,cz+b,(Math.round(Math.atan2(b,a)*5)%2)?0x3f9fae:0x57b4be,'plaster')}v.box(cx,cy+5+Math.floor(R*1.35),cz,cx,cy+9+Math.floor(R*1.35),cz,0xd9b45a)};
  dome(-15,12,-6,7);dome(15,12,-6,7);return v.mesh(.6,{shadow:false})}
export const HERO:HouseO={w:32,d:26,floors:2,wall:0xe3c99c,trim:0xf4efe4,roof:0x9c4a36,door:0x7a4a28,porch:true,band:true,vine:true};
export const KIND:HouseO[]=[{w:24,d:20,floors:1,wall:0xe9dcc3,wt:'plaster',trim:0x5d93ad,roof:0x4d7f8e,door:0x5d93ad},{w:26,d:20,floors:2,wall:0xc98a62,trim:0xf1e8d8,roof:0x6f7f5a,door:0x6b4427,band:true},{w:22,d:18,floors:1,wall:0xd9b98a,trim:0xf6f0e4,roof:0xb05a3c,door:0x3f7a68,vine:true},{w:28,d:22,floors:2,wall:0xf0e6d2,wt:'plaster',trim:0xc58d4b,roof:0x7b4a3a,door:0x7a4a28,porch:true},{w:20,d:18,floors:2,wall:0xb9c7bd,wt:'plaster',trim:0xf6f3ea,roof:0x54606e,door:0x8a4b34,flat:true}];
/** the whole outdoor set; the hero house stands at (0,0,-7) and faces the camera */
export function town(scene:THREE.Object3D){const T:any={};const g=new THREE.Group();scene.add(g);T.g=g;
  const plane=(w:number,d:number,c:number,t:string,rep:number)=>{const m=new THREE.Mesh(new THREE.PlaneGeometry(w,d),new THREE.MeshLambertMaterial({color:c,map:(()=>{const q=tex(t).clone();q.repeat.set(w/rep,d/rep);q.needsUpdate=true;return q})()}));m.rotation.x=-Math.PI/2;m.receiveShadow=true;return m};
  const gr=plane(420,420,0x86a857,'grass',2);gr.position.y=-.06;g.add(gr);
  const road=plane(9,150,0x8f8c88,'road',1.6);road.position.set(0,0,69);g.add(road);const r2=plane(150,8,0x8f8c88,'road',1.6);r2.position.set(0,.004,-1);g.add(r2);
  const v=new Vox();for(const s of [-1,1]){for(let z=8;z<130;z++){const x=s*10;v.box(s>0?9:-13,0,z,s>0?12:-10,0,z,0xc4b9a8,'cobble')}}for(let x=-60;x<60;x++){v.box(x,0,-11,x,0,-10,0xc4b9a8,'cobble');if(Math.abs(x)>9)v.box(x,0,6,x,0,7,0xc4b9a8,'cobble')}g.add(v.mesh(.5));
  // white dashes
  for(let i=0;i<22;i++){const d=new THREE.Mesh(new THREE.PlaneGeometry(.22,1.7),new THREE.MeshLambertMaterial({color:0xf1eee6}));d.rotation.x=-Math.PI/2;d.position.set(0,.012,8+i*4);d.receiveShadow=true;g.add(d)}
  T.houses=KIND.map(house);const put=(k:number,x:number,z:number,ry:number,s:number)=>{const h=T.houses[k].clone();h.position.set(x,0,z);h.rotation.y=ry;h.scale.setScalar(s);g.add(h);return h};
  const L=Math.PI/2;T.side=[];
  // the street towards the camera: big and tiny houses next to each other
  const row:[number,number,number][]=[[3,9,1.12],[2,17.5,.3],[1,25,1],[4,34,.42],[0,40,1.15],[3,50,.26],[1,57,1.2],[2,67,.9]];for(const [k,z,s] of row)T.side.push(put(k,-9.2,z,L,s));
  const row2:[number,number,number][]=[[1,9.5,.34],[0,15.5,1.05],[4,25,1.1],[3,34,.3],[2,41,1.1],[1,50,1.05],[0,60,.4],[4,67,1]];for(const [k,z,s] of row2)T.side.push(put(k,9.2,z,-L,s));
  put(1,-13.5,-7.5,0,1.02);put(4,-22,-7.5,0,.34);put(3,-30,-7.5,0,1.1);put(2,12.6,-7.5,0,.36);put(0,18.5,-7.5,0,1.08);put(1,28,-7.5,0,.5);put(3,36,-7.5,0,1.05);
  put(0,-9,-22,0,.95);put(4,8,-24,0,1.0);put(2,22,-26,0,1.1);put(3,-24,-26,0,.9);
  const TR=[0,1,2,3].map(tree);const tr=(k:number,x:number,z:number,s:number,r=0)=>{const t=TR[k].clone();t.position.set(x,0,z);t.scale.setScalar(s);t.rotation.y=r;g.add(t)};
  for(const [k,x,z,s] of [[0,-7.4,-5.2,.95],[2,7.6,-5.4,.8],[1,-19,-9,1],[1,-17.6,-10,.9],[1,15,-12,1.1],[1,16.6,-12.6,1],[0,23.6,-6,1],[2,-26,-5,1],[1,-6.5,-19,1.2],[1,-4.8,-20,1.05],[1,5.2,-19,1.15],[0,-7.6,13.8,.72],[2,7.7,20.6,.72],[0,7.8,30,.8],[2,-7.7,30,.78],[0,-7.8,45.5,.8],[0,7.6,46,.75],[2,7.8,56,.8],[1,-15,16,1.1],[1,-15,34,1.2],[1,15,34,1.1],[1,15.5,9,1.2],[3,13,-20,1],[0,-16,-20,1.2]] as number[][])tr(k,x,z,s,rnd(x*3+z)*6);
  const md=madrasa();md.position.set(0,0,-62);g.add(md);T.madrasa=md;
  // mountains with snow
  const mo=new Vox();for(let x=-60;x<60;x++)for(let z=0;z<5;z++){const h=Math.floor(4+7*Math.abs(Math.sin(x*.13+z*.4))+5*Math.abs(Math.sin(x*.31+1.3))+3*rnd(x*7+z)-z*2.2+ (Math.abs(x)<9?-3:0));for(let y=Math.max(0,h-3);y<h;y++)mo.set(x,y,z,y>9+rnd(x+z)*2?0xf3f6fa:y>7?0xa9bccb:0x8fa9b4)}
  for(let x=-60;x<60;x++)for(let y=0;y<14;y++)for(let z=0;z<4;z++)if(!mo.has(x,y,z)&&mo.has(x,y+1,z))for(let q=y;q>=0&&!mo.has(x,q,z);q--)mo.set(x,q,z,0x8fa9b4);
  const mm=mo.mesh(4.2,{shadow:false,noise:.04});mm.position.set(0,-1,-150);g.add(mm);
  // clouds
  T.clouds=[];for(let i=0;i<9;i++){const c=new Vox();for(const [a,b,w,h] of [[-6,0,12,2],[-4,2,7,1],[-1,3,4,1]])c.box(a,b,-2,a+w,b+h,2,0xffffff);const m=c.mesh(1.5,{shadow:false,noise:.01,bottom:true});m.traverse((q:any)=>{if(q.isMesh){q.material=new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.92,fog:false});q.receiveShadow=false}});m.position.set((i-4)*30+rnd(i)*14,34+rnd(i*3)*22,-125-rnd(i*7)*10);m.scale.setScalar(.7+rnd(i*5)*.6);g.add(m);T.clouds.push(m)}
  // street furniture
  const lamp=()=>{const l=new Vox();l.box(0,0,0,0,18,0,0x3e4a50);l.box(-1,0,-1,1,1,1,0x3e4a50);l.box(1,18,0,4,18,0,0x3e4a50);l.box(3,16,-1,5,17,1,0xfff0c0);return l.mesh(.2)};for(const [x,z,r] of [[-6.3,5,0],[6.3,13,Math.PI],[-6.3,22,0],[6.3,37,Math.PI],[-6.3,54,0]]){const l=lamp();l.position.set(x,0,z);l.rotation.y=r;g.add(l)}
  T.van=van(0xf4f3ee);T.van.position.set(5.2,0,6.2);T.van.rotation.y=Math.PI*.5;g.add(T.van);const v2=van(0xd9a441);v2.position.set(-2.7,0,30);v2.rotation.y=Math.PI;g.add(v2);T.v2=v2;
  const bench=new Vox();bench.box(-5,2,0,5,2,2,0xb27a45,'wood');bench.box(-5,4,-1,5,6,-1,0xb27a45,'wood');for(const x of [-4,4]){bench.box(x,0,0,x,1,2,0x3e4a50);bench.box(x,0,-1,x,3,-1,0x3e4a50)}const bm=bench.mesh(.17);bm.position.set(-5.9,0,2.6);bm.rotation.y=.5;g.add(bm);
  // flowers and grass tufts
  const im=new THREE.InstancedMesh(new THREE.BoxGeometry(.12,.3,.12),new THREE.MeshLambertMaterial({color:0xffffff}),900),M=new THREE.Matrix4(),cc=new THREE.Color();for(let i=0;i<900;i++){const s=rnd(i)<.5?-1:1;let x=s*(6.6+rnd(i*3)*13),z=-6+rnd(i*7)*70;if(z<2.2&&z>-5.4){z=-5.6}const f=i%6===0;M.makeTranslation(x,f?.16:.09,z);im.setMatrixAt(i,M);im.setColorAt(i,cc.set(f?[0xe9c34d,0xd9604f,0xf4f1ea,0xb87fc0][i%4]:[0x7fa24e,0x6f9444,0x93b565][i%3]))}im.receiveShadow=true;g.add(im);
  T.hero=new THREE.Group();T.hero.position.set(0,0,-6);T.heroHouse=house(HERO);T.hero.add(T.heroHouse);g.add(T.hero);return T}
