// v121 · node gerar.js [previa T] → final/REELS v121 CALOR X FRIO HYPADOS sem som.mp4 (música no Instagram: Call Out My Name, igual ao viral)
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const puppeteer=require(path.join(__dirname,'../../node_modules/puppeteer'));
const D=__dirname,FPS=30,DUR=9.0,N=Math.round(DUR*FPS);
(async()=>{
 const b=await puppeteer.launch({args:['--allow-file-access-from-files']});const pg=await b.newPage();
 await pg.setViewport({width:1080,height:1920});
 await pg.goto('file://'+path.join(D,'template.html'),{waitUntil:'networkidle0'});await pg.evaluate(()=>document.fonts.ready);
 if(process.argv[2]==='previa'){for(const t of (process.argv[3]||'1.2').split(',')){await pg.evaluate(t=>seek(t),+t);await pg.screenshot({path:path.join(D,'tmp',`previa-${t}.png`)});}await b.close();return;}
 const Q=path.join(D,'tmp','q');fs.mkdirSync(Q,{recursive:true});
 for(let i=0;i<N;i++){await pg.evaluate(t=>seek(t),i/FPS);await pg.screenshot({path:path.join(Q,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:95});}
 await b.close();
 execFileSync('ffmpeg',['-v','error','-y','-framerate',FPS,'-i',path.join(Q,'%04d.jpg'),'-c:v','libx264','-crf','15','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',path.join(D,'final','REELS v121 CALOR X FRIO HYPADOS sem som.mp4')],{stdio:'inherit'});
 console.log('ok',N,'quadros');
})();
