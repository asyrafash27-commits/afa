// node lukis.js RANCANG.json OUTDIR [START STEP | senarai f1,f2]  -> f/NNNN.png, b/NNNN.png, k/NNNN.json
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const [,,rj,o,a,st]=process.argv;for(const d of 'fbk')fs.mkdirSync(`${o}/${d}`,{recursive:true});
const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('RALAT',e.message));await p.goto('file://'+path.join(__dirname,'grafik.html'));
const N=await p.evaluate(r=>mula(r),JSON.parse(fs.readFileSync(rj)));await p.evaluate(async()=>{for(const x of ['600 20px I','800 20px I','900 20px I','20px S','20px B'])await document.fonts.load(x);for(const n of ['adam','ali','abu','angkasa','roket']){const i=new Image();i.src=`aset/${n}.png`;await i.decode();(window.Z=window.Z||[]).push(i)}});
let L=[];if(a.includes(','))L=a.split(',').map(Number);else for(let i=+a;i<N;i+=+st)L.push(i);fs.writeFileSync(`${o}/n.txt`,''+N);fs.writeFileSync(`${o}/T.json`,JSON.stringify(await p.evaluate(()=>T)));
const tunggu=()=>p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>0))));
for(const f of L){const n=String(f).padStart(4,'0');if(fs.existsSync(`${o}/k/${n}.json`))continue;let s=await p.evaluate(t=>lukis(t,'b'),f/30);const ada=await p.evaluate(()=>document.getElementById('r').innerHTML.length>0);
if(ada&&!s.pc){await tunggu();await p.screenshot({path:`${o}/b/${n}.png`,omitBackground:true})}await p.evaluate(t=>lukis(t,'f'),f/30);await tunggu();await p.screenshot({path:`${o}/f/${n}.png`,omitBackground:true});fs.writeFileSync(`${o}/k/${n}.json`,JSON.stringify(s))}
await b.close()})()
