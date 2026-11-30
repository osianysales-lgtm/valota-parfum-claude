// node espelhar_base.js in.png out.png y0 → abaixo de y0, alfa = max(alfa, alfa espelhado) e cor do lado espelhado onde faltava (tapa mordida de frasco simétrico)
const s=require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/sharp');
(async()=>{const [ip,op,y0s]=process.argv.slice(2);const y0=+y0s;const {data:a,info}=await s(ip).ensureAlpha().raw().toBuffer({resolveWithObject:true});const W=info.width,H=info.height;
let n=0;for(let y=y0;y<H;y++)for(let x=0;x<W;x++){const i=(y*W+x)*4,m=(y*W+(W-1-x))*4;if(a[m+3]>a[i+3]+60){a[i]=a[m];a[i+1]=a[m+1];a[i+2]=a[m+2];a[i+3]=a[m+3];n++;}}
await s(a,{raw:{width:W,height:H,channels:4}}).png().toFile(op);console.log('preenchidos',n)})();
