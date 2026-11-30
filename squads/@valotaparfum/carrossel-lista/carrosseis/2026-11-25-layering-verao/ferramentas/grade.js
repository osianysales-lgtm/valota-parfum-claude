// folha de conferência: node grade.js saida.png largura corDeFundo arquivos...
const p=require('/Users/osianysales/Downloads/ClaudCode/squads/@gabriel/squad-editor/node_modules/puppeteer');const fs=require('fs'),path=require('path');
const [out,S,bg,...fsx]=process.argv.slice(2);
(async()=>{const b=await p.launch({headless:'new'});const pg=await b.newPage();const W=Math.min(7,fsx.length);
await pg.setViewport({width:W*+S,height:Math.ceil(fsx.length/W)*(+S+24)});
const h=fsx.map(f=>`<div style="width:${S}px;height:${+S+24}px;display:inline-block;vertical-align:top;font:14px sans-serif;color:red"><img src="data:image/png;base64,${fs.readFileSync(f).toString('base64')}" style="width:${S}px;height:${S}px;object-fit:contain"><br>${path.basename(f)}</div>`).join('');
await pg.setContent(`<body style="margin:0;background:${bg};line-height:0">${h}</body>`);await pg.screenshot({path:out,fullPage:true});await b.close()})();
