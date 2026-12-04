// máscara geométrica: por linha, do 1º ao último pixel opaco do recorte; laterais suavizadas (mediana) e borda com 1 px de suavização
const sharp=require(process.cwd()+'/node_modules/sharp');
const [,,jpg,cut,out,WIN='15']=process.argv;const win=+WIN;
(async()=>{const a=await sharp(cut).ensureAlpha().raw().toBuffer({resolveWithObject:true});const {width:W,height:H}=a.info;
const rgb=await sharp(jpg).resize(W,H,{fit:'fill'}).removeAlpha().raw().toBuffer();
const L=new Array(H).fill(-1),R=new Array(H).fill(-1);
for(let y=0;y<H;y++){for(let x=0;x<W;x++)if(a.data[4*(y*W+x)+3]>128){L[y]=x;break}for(let x=W-1;x>=0;x--)if(a.data[4*(y*W+x)+3]>128){R[y]=x;break}}
const med=(arr,y)=>{const v=[];for(let k=-win;k<=win;k++){const yy=y+k;if(yy>=0&&yy<H&&arr[yy]>=0)v.push(arr[yy])}if(v.length<win)return -1;v.sort((p,q)=>p-q);return v[v.length>>1]};
const Lm=L.map((_,y)=>L[y]<0?-1:med(L,y)),Rm=R.map((_,y)=>R[y]<0?-1:med(R,y));
const o=Buffer.alloc(W*H*4);
for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x;o[4*i]=rgb[3*i];o[4*i+1]=rgb[3*i+1];o[4*i+2]=rgb[3*i+2];
 let al=0;if(Lm[y]>=0&&Rm[y]>Lm[y]){const d=Math.min(x-Lm[y],Rm[y]-x);al=Math.max(0,Math.min(1,(d+1)/2))}o[4*i+3]=Math.round(al*255)}
await sharp(o,{raw:{width:W,height:H,channels:4}}).blur(0.6).trim({threshold:0}).png().toFile(out)})();
