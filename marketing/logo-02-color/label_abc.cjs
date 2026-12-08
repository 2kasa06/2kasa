const {chromium}=require(process.argv[2]+'/node_modules/playwright');
const D=process.argv[3];
const items=[['A_pink','A','ピンク寄り','#F7EAF0'],['B_mid','B','ラベンダーとピンクの中間','#F3E6F0'],['C_lavender','C','ラベンダー寄り','#EEE4F2']];
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});
for(const [f,l,n,h] of items){
 const p=await b.newPage({viewport:{width:1254,height:1300}});
 await p.setContent(`<style>*{margin:0;padding:0;box-sizing:border-box}body{font-family:"IPAPGothic",sans-serif;background:#fff}
 .w{width:1254px;background:#fff}.w img{display:block;width:1254px}
 .c{display:flex;align-items:center;gap:26px;padding:30px 44px;border-top:2px solid #E4DAD5;color:#463229}
 .l{font-size:44px;font-weight:bold;color:#fff;background:#A5645A;border-radius:12px;width:84px;height:84px;display:flex;align-items:center;justify-content:center}
 .chip{width:84px;height:84px;border-radius:50%;background:${h};border:2px solid #d5c8cf}
 .t{font-size:38px;font-weight:bold}.s{font-size:28px;color:#6E5D55;margin-top:6px}</style>
 <div class="w"><img src="data:image/png;base64,${require("fs").readFileSync(D+"/"+f+".png").toString("base64")}"><div class="c"><div class="l">${l}</div><div class="chip"></div>
 <div><div class="t">${n}　${h}</div><div class="s">背景 ${h} ／ 光と星 ゴールド #C6A052</div></div></div></div>`,{waitUntil:'load'});
 await p.waitForTimeout(500);
 await p.locator('.w').screenshot({path:`${D}/番号入り_${l}_${n}.png`});await p.close();console.log(l)}
await b.close()})()
