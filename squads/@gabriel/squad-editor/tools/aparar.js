// node aparar.js in.png out.png  → corta a área transparente em volta (alfa > 8), margem 4 px
const s=require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/sharp');
(async()=>{const [i,o]=process.argv.slice(2);const {data,info}=await s(i).ensureAlpha().raw().toBuffer({resolveWithObject:true});
const W=info.width,H=info.height;let x0=W,y0=H,x1=-1,y1=-1;
for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(data[(y*W+x)*4+3]>8){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;}
const m=4;x0=Math.max(0,x0-m);y0=Math.max(0,y0-m);x1=Math.min(W-1,x1+m);y1=Math.min(H-1,y1+m);
await s(i).extract({left:x0,top:y0,width:x1-x0+1,height:y1-y0+1}).png().toFile(o);console.log(o,x1-x0+1,y1-y0+1)})();
