// Club de Nuit Woman: tampa = alfa do BiRefNet; corpo = retângulo de cantos arredondados (x0..x1, y0..y1) medido na foto.
// Dentro do corpo: onde o BiRefNet apagou (vidro claro), alfa de vidro ~0,6 com cor da foto escurecida de leve.
const s=require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/sharp');
(async()=>{const [src,cut,out,x0,x1,y0,y1,rad]=process.argv.slice(2).map((v,i)=>i<3?v:+v);
const S=await s(src).ensureAlpha().raw().toBuffer({resolveWithObject:true});const C=await s(cut).ensureAlpha().raw().toBuffer();
const W=S.info.width,H=S.info.height;const o=Buffer.alloc(W*H*4);
const dentro=(x,y)=>{if(x<x0||x>x1||y<y0||y>y1)return 0;const cx=Math.min(Math.max(x,x0+rad),x1-rad),cy=Math.min(Math.max(y,y0+rad),y1-rad);const d=Math.hypot(x-cx,y-cy);return d<=rad-0.5?1:d>=rad+0.5?0:rad+0.5-d;};
for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=(y*W+x)*4;const ab=C[i+3]/255;let a;
 if(y<y0){a=x>=x0-4&&x<=x1+4?ab:0;} else {const g=dentro(x,y);const R=S.data[i],G=S.data[i+1],B=S.data[i+2];const mx=Math.max(R,G,B),mn=Math.min(R,G,B);const sat=mx?(mx-mn)/mx:0;const vidro=mx>170?Math.min(1,Math.max(0.96,0.96+(sat-0.04)*5)):1;a=g*vidro;}
 const mx2=Math.max(S.data[i],S.data[i+1],S.data[i+2]),mn2=Math.min(S.data[i],S.data[i+1],S.data[i+2]);const esc=1;o[i]=S.data[i]*esc;o[i+1]=S.data[i+1]*esc;o[i+2]=S.data[i+2]*esc;o[i+3]=Math.round(a*255);}
await s(o,{raw:{width:W,height:H,channels:4}}).trim({threshold:1}).png().toFile(out);})();
