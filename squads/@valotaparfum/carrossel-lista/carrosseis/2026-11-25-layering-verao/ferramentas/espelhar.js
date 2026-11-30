// alfa simétrico: alfa(x) = min(alfa(x), alfa(espelho)). Centro = meio da tampa (linhas y0..y1).
// node espelhar.js in.png out.png y0 y1
const s=require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/sharp');
(async()=>{const [i,o,y0,y1]=process.argv.slice(2);const {data,info}=await s(i).ensureAlpha().raw().toBuffer({resolveWithObject:true});
const W=info.width,H=info.height;let sum=0,n=0;
for(let y=+y0;y<+y1;y++){let l=-1,r=-1;for(let x=0;x<W;x++)if(data[(y*W+x)*4+3]>128){if(l<0)l=x;r=x;}if(l>=0){sum+=(l+r)/2;n++;}}
const c=sum/n;console.log('centro',c.toFixed(1),'de',W);const out=Buffer.from(data);
for(let y=0;y<H;y++)for(let x=0;x<W;x++){const m=Math.round(2*c-x);const a=data[(y*W+x)*4+3];const b=(m>=0&&m<W)?data[(y*W+m)*4+3]:0;out[(y*W+x)*4+3]=Math.min(a,b);}
await s(out,{raw:{width:W,height:H,channels:4}}).trim({threshold:1}).png().toFile(o);})();
