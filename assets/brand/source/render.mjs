// node render.mjs <folder with playwright-core> <scratch folder> <out folder>
// Draws each moving banner frame by frame and joins the frames with img2webp (from libwebp).
import {createRequire} from 'module';import fs from 'fs';import {execFileSync} from 'child_process';
const {chromium}=createRequire(process.argv[2]+'/')('playwright-core'),[,,,tmp,out]=process.argv;fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();
for(const [z,name,scale] of [['wide','banner',1.41],['phone','banner-phone',1.4]]){
 const dir=`${tmp}/${name}`;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir,{recursive:true});
 const p=await b.newPage({viewport:{width:1240,height:720},deviceScaleFactor:scale});p.on('pageerror',e=>{console.error(z,e.message);process.exitCode=1});
 await p.goto(new URL('draw.html',import.meta.url).href);await p.evaluate(z=>setup(z),z);
 const args=['-loop','0','-lossy','-q','82','-m','4'];
 for(const [k,[state,ms]] of (await p.evaluate(()=>frames())).entries()){await p.evaluate(s=>draw(s),state);const f=`${dir}/${String(k).padStart(3,'0')}.png`;await p.locator('#bn').screenshot({path:f,omitBackground:true});args.push('-d',String(Math.round(ms)),f)}
 execFileSync('img2webp',[...args,'-o',`${out}/${name}.webp`])}
await b.close();
