// Voxel builder: solid shapes from small blocks, soft corner shading baked into the colours, own pixel textures.
import * as THREE from 'three';
export const rnd=(i:number)=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
export const col=(h:number|string)=>new THREE.Color(h as any);
const TEX:Record<string,THREE.Texture>={};
/** 16x16 grey pixel patterns; the block colour comes from the vertices */
export function tex(k:string):THREE.Texture{ if(TEX[k])return TEX[k];const c=document.createElement('canvas');c.width=c.height=16;const g=c.getContext('2d')!;const p=(x:number,y:number,v:number)=>{v=Math.max(0,Math.min(255,Math.round(v)));g.fillStyle=`rgb(${v},${v},${v})`;g.fillRect(x,y,1,1)};
  for(let y=0;y<16;y++)for(let x=0;x<16;x++){const n=rnd(x*17+y*131+k.length*977);let v=232+n*20;
    if(k==='brick'){const r=Math.floor(y/4),m=y%4===3||(x+(r%2)*4)%8===7;v=m?205:228+rnd(r*9+Math.floor((x+(r%2)*4)/8)*5)*22+n*8}
    else if(k==='wood'){v=(x%8===0?186:222)+rnd(Math.floor(x/8)*7+1)*10+(rnd(x*3+Math.floor(y/5)*7)*18)}
    else if(k==='grass'){v=200+n*52}
    else if(k==='leaf'){v=n<.16?168:200+n*52}
    else if(k==='roof'){v=[250,238,214,190,200,224,244,252][x%8]+n*4}
    else if(k==='cobble'){const u=Math.floor(x/5),w=Math.floor((y+(u%2)*2)/5);v=(x%5===4||(y+(u%2)*2)%5===4)?176:218+rnd(u*7+w*13)*30+n*6}
    else if(k==='road'){v=226+n*24}
    else if(k==='plaster'){v=238+n*12}
    else if(k==='glass'){v=(x+y)%16<4||(x+y)%16===6?255:226}
    p(x,y,v)}
  const t=new THREE.CanvasTexture(c);t.magFilter=THREE.NearestFilter;t.minFilter=THREE.LinearMipmapLinearFilter;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return TEX[k]=t}
const MAT:Record<string,THREE.Material>={};
export function mat(k:string):THREE.Material{ if(MAT[k])return MAT[k];const o:any={map:k==='tile'?tileTex():tex(k),vertexColors:true};
  if(k==='glass'||k==='tile')return MAT[k]=new THREE.MeshStandardMaterial({...o,roughness:k==='glass'?.18:.38,metalness:0});
  return MAT[k]=new THREE.MeshLambertMaterial(o)}
function tileTex(){const c=document.createElement('canvas');c.width=c.height=32;const g=c.getContext('2d')!;g.fillStyle='#fff';g.fillRect(0,0,32,32);g.fillStyle='#9fc6d6';g.fillRect(0,0,32,2);g.fillRect(0,0,2,32);g.fillStyle='#2f6f9c';for(const [x,y] of [[16,4],[16,26],[5,15],[27,15]]){g.beginPath();g.moveTo(x,y-4);g.lineTo(x+4,y+1);g.lineTo(x,y+6);g.lineTo(x-4,y+1);g.fill()}g.fillStyle='#e9d39a';g.fillRect(14,13,5,5);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.anisotropy=4;return t}
const DIR=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]];
const U=[[0,0,-1],[0,0,1],[1,0,0],[1,0,0],[1,0,0],[-1,0,0]],V=[[0,1,0],[0,1,0],[0,0,-1],[0,0,1],[0,1,0],[0,1,0]];
export class Vox{ m=new Map<number,[number,string]>();
  k(x:number,y:number,z:number){return (x+512)*1048576+(y+512)*1024+(z+512)}
  has(x:number,y:number,z:number){return this.m.has(this.k(x,y,z))}
  set(x:number,y:number,z:number,c:number,t='plaster'){this.m.set(this.k(x,y,z),[c,t]);return this}
  del(x0:number,y0:number,z0:number,x1=x0,y1=y0,z1=z0){for(let x=x0;x<=x1;x++)for(let y=y0;y<=y1;y++)for(let z=z0;z<=z1;z++)this.m.delete(this.k(x,y,z));return this}
  box(x0:number,y0:number,z0:number,x1:number,y1:number,z1:number,c:number,t='plaster'){for(let x=x0;x<=x1;x++)for(let y=y0;y<=y1;y++)for(let z=z0;z<=z1;z++)this.set(x,y,z,c,t);return this}
  mesh(s:number,o:{noise?:number,bottom?:boolean,shadow?:boolean}={}){const G:Record<string,{p:number[],n:number[],c:number[],u:number[],i:number[]}>={};const nz=o.noise??.07,C=new THREE.Color();
    for(const [key,[c,t]] of this.m){const x=Math.floor(key/1048576)-512,y=Math.floor(key/1024)%1024-512,z=key%1024-512;const g=G[t]||(G[t]={p:[],n:[],c:[],u:[],i:[]});const j=1+(rnd(x*3.7+y*17.3+z*41.9)-.5)*2*nz;C.set(c);
      for(let f=0;f<6;f++){const d=DIR[f];if(f===3&&y<=0&&!o.bottom)continue;if(this.has(x+d[0],y+d[1],z+d[2]))continue;const a=U[f],b=V[f],q=g.p.length/3,ao:number[]=[];
        for(const [su,sv] of [[-1,-1],[1,-1],[1,1],[-1,1]]){const s1=this.has(x+d[0]+a[0]*su,y+d[1]+a[1]*su,z+d[2]+a[2]*su)?1:0,s2=this.has(x+d[0]+b[0]*sv,y+d[1]+b[1]*sv,z+d[2]+b[2]*sv)?1:0,s3=this.has(x+d[0]+a[0]*su+b[0]*sv,y+d[1]+a[1]*su+b[1]*sv,z+d[2]+a[2]*su+b[2]*sv)?1:0;
          const k=s1&&s2?3:s1+s2+s3,h=1-k*.15;ao.push(k);g.p.push((x+.5+d[0]*.5+a[0]*su*.5+b[0]*sv*.5)*s,(y+.5+d[1]*.5+a[1]*su*.5+b[1]*sv*.5)*s,(z+.5+d[2]*.5+a[2]*su*.5+b[2]*sv*.5)*s);g.n.push(d[0],d[1],d[2]);g.c.push(C.r*j*h,C.g*j*h,C.b*j*h);g.u.push(su<0?0:1,sv<0?0:1)}
        if(ao[0]+ao[2]<ao[1]+ao[3])g.i.push(q,q+1,q+2,q,q+2,q+3);else g.i.push(q+1,q+2,q+3,q+1,q+3,q)}}
    const out=new THREE.Group();for(const t in G){const g=G[t],b=new THREE.BufferGeometry();b.setAttribute('position',new THREE.Float32BufferAttribute(g.p,3));b.setAttribute('normal',new THREE.Float32BufferAttribute(g.n,3));b.setAttribute('color',new THREE.Float32BufferAttribute(g.c,3));b.setAttribute('uv',new THREE.Float32BufferAttribute(g.u,2));b.setIndex(g.i);
      const m=new THREE.Mesh(b,mat(t));m.castShadow=o.shadow!==false;m.receiveShadow=true;out.add(m)}return out}
}
