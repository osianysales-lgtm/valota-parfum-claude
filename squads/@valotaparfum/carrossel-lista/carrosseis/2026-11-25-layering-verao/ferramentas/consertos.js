const s=require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/sharp');
const ler=async f=>{const {data,info}=await s(f).ensureAlpha().raw().toBuffer({resolveWithObject:true});return {d:Buffer.from(data),W:info.width,H:info.height};};
const salvar=(o,f)=>s(o.d,{raw:{width:o.W,height:o.H,channels:4}}).png().toFile(f);
(async()=>{
 // 9am: tampa (y<190) = preenche alfa entre o 1º e o último pixel opaco de cada linha
 let o; if(process.argv[2]!=='man'){ o=await ler('9am.png');for(let y=0;y<190;y++){let l=-1,r=-1;for(let x=0;x<o.W;x++)if(o.d[(y*o.W+x)*4+3]>160){if(l<0)l=x;r=x;}
   if(l>=0)for(let x=l;x<=r;x++){const i=(y*o.W+x)*4;if(o.d[i+3]<255){const a=o.d[i+3]/255;o.d[i]=Math.round(o.d[i]*a+235*(1-a));o.d[i+1]=Math.round(o.d[i+1]*a+238*(1-a));o.d[i+2]=Math.round(o.d[i+2]*a+240*(1-a));o.d[i+3]=255;}}}
 await salvar(o,'9am.png');
 // yt: vão do pescoço y 206..232 fora de x 72..352 = transparente
 o=await ler('yt.png');for(let y=206;y<=232;y++)for(let x=0;x<o.W;x++)if(x<72||x>352)o.d[(y*o.W+x)*4+3]=0;await salvar(o,'yt.png');}
 // man: alça (x>=430, y<260): pixel de borda claro/creme vira o laranja do miolo da alça
 o=await ler('man.png');const W=o.W;const A=i=>o.d[i*4+3];
 let sr=0,sg=0,sb=0,n=0;for(let y=40;y<240;y++)for(let x=430;x<W;x++){const i=y*W+x;const R=o.d[i*4],G=o.d[i*4+1],B=o.d[i*4+2];if(A(i)==255&&R>200&&G>90&&G<170&&B<90){sr+=R;sg+=G;sb+=B;n++;}}
 const lar=[245,163,68];console.log('laranja da alça',lar,n);
 for(let y=0;y<260;y++)for(let x=430;x<W;x++){const i=y*W+x;if(!A(i))continue;let perto=false;for(let dy=-4;dy<=4&&!perto;dy++)for(let dx=-4;dx<=4;dx++){const xx=x+dx,yy=y+dy;if(xx<0||yy<0||xx>=W||yy>=o.H||A(yy*W+xx)<20){perto=true;break;}}
   if(!perto)continue;const R=o.d[i*4],G=o.d[i*4+1],B=o.d[i*4+2];if(G>165||B>100){o.d[i*4]=lar[0];o.d[i*4+1]=lar[1];o.d[i*4+2]=lar[2];}}
 await salvar(o,'man.png');
})();
