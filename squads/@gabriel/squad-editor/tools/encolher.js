// node encolher.js in.png out.png [px=2]  → encolhe o alfa (erosão) e suaviza 0.6 px: tira filete claro da borda
const s=require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/sharp');
(async()=>{const [i,o,r='2']=process.argv.slice(2);const R=+r;
const {data,info}=await s(i).ensureAlpha().raw().toBuffer({resolveWithObject:true});const W=info.width,H=info.height;
let A=new Uint8Array(W*H);for(let k=0;k<W*H;k++)A[k]=data[k*4+3];
for(let it=0;it<R;it++){const B=new Uint8Array(A);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const k=y*W+x;let m=A[k];
 if(x>0)m=Math.min(m,A[k-1]);if(x<W-1)m=Math.min(m,A[k+1]);if(y>0)m=Math.min(m,A[k-W]);if(y<H-1)m=Math.min(m,A[k+W]);B[k]=m;}A=B;}
const c=await s(Buffer.from(A),{raw:{width:W,height:H,channels:1}}).blur(0.6).extractChannel(0).raw().toBuffer();
for(let k=0;k<W*H;k++)data[k*4+3]=Math.min(c[k],A[k]>0?255:c[k]);
await s(data,{raw:{width:W,height:H,channels:4}}).png().toFile(o)})();
