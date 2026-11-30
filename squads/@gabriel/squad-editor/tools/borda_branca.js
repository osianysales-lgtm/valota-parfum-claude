// node borda_branca.js arquivos.png → % de pixels claros e sem cor no anel de 2 px da borda do alfa (linha branca)
const s=require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/sharp');
(async()=>{for(const f of process.argv.slice(2)){const {data,info}=await s(f).ensureAlpha().raw().toBuffer({resolveWithObject:true});const W=info.width,H=info.height;
let n=0,b=0;for(let y=1;y<H-1;y++)for(let x=1;x<W-1;x++){const i=y*W+x;if(data[i*4+3]<40)continue;
let borda=false;for(let dy=-2;dy<=2&&!borda;dy++)for(let dx=-2;dx<=2;dx++){const yy=y+dy,xx=x+dx;if(yy<0||xx<0||yy>=H||xx>=W||data[(yy*W+xx)*4+3]<40){borda=true;break}}
if(!borda)continue;n++;const r=data[i*4],g=data[i*4+1],bl=data[i*4+2];const mx=Math.max(r,g,bl),mn=Math.min(r,g,bl);if(mx>200&&mx-mn<35)b++;}
console.log(f.split('/').pop().padEnd(22),(100*b/n).toFixed(1)+'%',W+'x'+H)}})();
