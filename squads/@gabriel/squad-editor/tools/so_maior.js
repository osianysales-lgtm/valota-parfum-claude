// node so_maior.js in.png out.png → apaga pedaços soltos (mantém só a maior peça do alfa)
const s=require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/sharp');
(async()=>{const [ip,op]=process.argv.slice(2);const {data:a,info}=await s(ip).ensureAlpha().raw().toBuffer({resolveWithObject:true});const W=info.width,H=info.height,N=W*H;
const lab=new Int32Array(N),q=new Int32Array(N);let n=0,best=0,bn=0;
for(let i=0;i<N;i++){if(a[i*4+3]<=8||lab[i])continue;n++;let h=0,t=0;q[t++]=i;lab[i]=n;
 while(h<t){const j=q[h++],x=j%W,y=(j/W)|0;for(const k of [x>0?j-1:-1,x<W-1?j+1:-1,y>0?j-W:-1,y<H-1?j+W:-1])if(k>=0&&!lab[k]&&a[k*4+3]>8){lab[k]=n;q[t++]=k;}}
 if(t>bn){bn=t;best=n;}}
let z=0;for(let i=0;i<N;i++)if(lab[i]&&lab[i]!==best){a[i*4+3]=0;z++;}
await s(a,{raw:{width:W,height:H,channels:4}}).png().toFile(op);console.log(ip,'peças',n,'apagados',z)})();
