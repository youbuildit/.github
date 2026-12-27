// node stills.mjs <folder with playwright-core> <out folder>
import {createRequire} from 'module';import fs from 'fs';
const {chromium}=createRequire(process.argv[2]+'/')('playwright-core'),out=process.argv[3];fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();
for(const [z,name,scale] of [['wide','banner',1.41],['phone','banner-phone',1.5],['share','social-preview',1]]){
 const p=await b.newPage({viewport:{width:1240,height:680},deviceScaleFactor:scale});p.on('pageerror',e=>{console.error(z,e.message);process.exitCode=1});
 await p.goto(new URL('draw.html',import.meta.url).href);await p.evaluate(z=>setup(z),z);await p.locator('#bn').screenshot({path:`${out}/${name}.png`,omitBackground:true})}
await b.close();
