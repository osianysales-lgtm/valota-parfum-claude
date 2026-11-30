// Baixa reel do Instagram pelo Chrome headless (yt-dlp falha por certificado). Uso: node tools/baixar_instagram.js <url> <saida.mp4>
const path='/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/';
const puppeteer=require(path+'node_modules/puppeteer');
const fs=require('fs');
const amb=JSON.parse(fs.readFileSync(path+'.ambiente.json'));
const [url,out]=process.argv.slice(2);
(async()=>{
 const b=await puppeteer.launch({executablePath:amb.navegador,headless:'new',args:['--ignore-certificate-errors']});
 const p=await b.newPage();
 await p.setViewport({width:430,height:900,isMobile:true});
 await p.setUserAgent('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1');
 const found=new Set(); let caption='';
 p.on('response',async r=>{try{const ct=r.headers()['content-type']||'';
  if(ct.includes('json')||ct.includes('html')||ct.includes('javascript')){const t=await r.text();
   for(const m of t.matchAll(/"video_url":"([^"]+)"/g))found.add(m[1]);
   for(const m of t.matchAll(/"video_versions":\[\{[^\]]*?"url":"([^"]+)"/g))found.add(m[1]);
   const c=t.match(/"caption":\{[^}]*?"text":"((?:[^"\\]|\\.)*)"/); if(c&&!caption)caption=c[1];
  }}catch(e){}});
 await p.goto(url,{waitUntil:'networkidle2',timeout:60000}).catch(e=>console.log('goto',e.message));
 await new Promise(r=>setTimeout(r,4000));
 const html=await p.content();
 for(const m of html.matchAll(/"video_url":"([^"]+)"/g))found.add(m[1]);
 for(const m of html.matchAll(/"video_versions":\[\{[^\]]*?"url":"([^"]+)"/g))found.add(m[1]);
 const og=await p.$eval('meta[property="og:video"]',e=>e.content).catch(()=>null); if(og)found.add(og);
 const desc=await p.$eval('meta[property="og:title"]',e=>e.content).catch(()=>'');
 console.log('desc:',desc); console.log('caption:',caption.slice(0,500));
 const urls=[...found].map(u=>JSON.parse('"'+u+'"'));
 console.log('urls',urls.length, urls.slice(0,3));
 if(!urls.length){fs.writeFileSync(out+'.html',html);await b.close();return;}
 const data=await p.evaluate(async u=>{const r=await fetch(u);const a=new Uint8Array(await r.arrayBuffer());let s='';for(let i=0;i<a.length;i+=0x8000)s+=String.fromCharCode.apply(null,a.subarray(i,i+0x8000));return btoa(s);},urls[0]);
 fs.writeFileSync(out,Buffer.from(data,'base64'));
 fs.writeFileSync(out.replace('.mp4','.info.txt'),'desc: '+desc+'\ncaption: '+caption+'\n');
 console.log('salvo',fs.statSync(out).size);
 await b.close();
})();
