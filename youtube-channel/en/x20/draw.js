// draws SVG flags in their own proportions (height 1200 or width 1800, whichever comes first); scripts off, offline
const {chromium}=require('playwright'),fs=require('fs'); const [,,src,out,...codes]=process.argv;
(async()=>{const b=await chromium.launch(); const c=await b.newContext({viewport:{width:1800,height:1200},javaScriptEnabled:false,offline:true}); const p=await c.newPage(); const R={};
for(const k of codes){let s=fs.readFileSync(`${src}/${k}.svg`,'utf8'); const h=s.match(/<svg[^>]*>/s)[0]; let vb=h.match(/viewBox="([^"]+)"/); let w,q; if(vb){const v=vb[1].trim().split(/[\s,]+/).map(Number); w=v[2]; q=v[3];} else {w=+h.match(/\swidth="([\d.]+)/)[1]; q=+h.match(/\sheight="([\d.]+)/)[1];}
 const f=Math.min(1800/w,1200/q), W=Math.round(w*f), H=Math.round(q*f); R[k]=[W,H]; await p.setViewportSize({width:W,height:H}); const d=Buffer.from(s).toString('base64');
 await p.setContent(`<body style="margin:0;background:transparent"><img style="display:block;width:${W}px;height:${H}px" src="data:image/svg+xml;base64,${d}">`); await p.screenshot({path:`${out}/${k}.png`,omitBackground:true});}
await b.close(); console.log(JSON.stringify(R));})();
