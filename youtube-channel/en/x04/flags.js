// draws the square flags (flag-icons, MIT) as pictures, scripts switched off
const {chromium}=require('playwright'),fs=require('fs'); const [,,src,out,...codes]=process.argv;
(async()=>{const b=await chromium.launch(); const c=await b.newContext({viewport:{width:1024,height:1024},javaScriptEnabled:false,offline:true}); const p=await c.newPage();
for(const k of codes){const d=fs.readFileSync(`${src}/${k}.svg`).toString('base64'); await p.setContent(`<body style="margin:0;background:#fff"><img width=1024 height=1024 style="display:block" src="data:image/svg+xml;base64,${d}">`); await p.screenshot({path:`${out}/flag_${k}.png`});} await b.close(); console.log('ok',codes.length)})();
