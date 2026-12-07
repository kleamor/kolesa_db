const fs=require('fs');
const path=require('path');
const { chromium }=require('C:/Users/ching/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const root=__dirname;
const source=fs.readFileSync(path.join(root,'er_diagram.mmd'),'utf8');
(async()=>{
  const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'});
  const page=await browser.newPage({viewport:{width:2300,height:1800},deviceScaleFactor:2});
  await page.setContent(`<html><head><meta charset="utf-8"><style>body{margin:0;padding:24px;background:white}.mermaid{width:max-content}</style></head><body><div class="mermaid"></div></body></html>`);
  await page.addScriptTag({url:'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js'});
  await page.evaluate(async diagram=>{
    mermaid.initialize({startOnLoad:false,theme:'neutral',er:{useMaxWidth:false,diagramPadding:10,entityPadding:10,fontSize:20}});
    document.querySelector('.mermaid').textContent=diagram;
    await mermaid.run({querySelector:'.mermaid'});
  },source);
  await page.locator('.mermaid').screenshot({path:path.join(root,'evidence','p0_er_diagram.png')});
  await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
