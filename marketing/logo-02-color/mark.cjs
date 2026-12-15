// ロゴ画像から「アーチ＋E」のマーク部分だけを切り出し、背景を透明にする
const {chromium}=require(process.argv[2]+'/node_modules/playwright'); const fs=require('fs');
const src=process.argv[3], out=process.argv[4];
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});
const p=await b.newPage(); await p.goto('about:blank');
const data='data:image/png;base64,'+fs.readFileSync(src).toString('base64');
const r=await p.evaluate(async(data)=>{
  const im=new Image(); im.src=data; await im.decode();
  const sx=326, sy=92, sw=602, sh=616, S=640;           // マークの範囲（2倍画像での座標）
  const c=document.createElement('canvas'); c.width=S; c.height=S;
  const g=c.getContext('2d');
  const t=document.createElement('canvas'); t.width=im.naturalWidth; t.height=im.naturalHeight;
  const tg=t.getContext('2d'); tg.drawImage(im,0,0);
  const bgp=tg.getImageData(10,10,20,20).data; let br=0,bgc=0,bb=0;
  for(let i=0;i<bgp.length;i+=4){br+=bgp[i];bgc+=bgp[i+1];bb+=bgp[i+2]} const n=bgp.length/4; br/=n;bgc/=n;bb/=n;
  const id=tg.getImageData(sx,sy,sw,sh), a=id.data;
  for(let i=0;i<a.length;i+=4){
    // 背景色を「抜く」：同じアイボリーの上に置けば元と同じ見た目になる
    const al=Math.max(0,Math.min(1,Math.max((br-a[i])/br,(bgc-a[i+1])/bgc,(bb-a[i+2])/bb)));
    if(al<0.012){a[i+3]=0;continue}
    a[i]=Math.max(0,Math.min(255,br-(br-a[i])/al)); a[i+1]=Math.max(0,Math.min(255,bgc-(bgc-a[i+1])/al)); a[i+2]=Math.max(0,Math.min(255,bb-(bb-a[i+2])/al)); a[i+3]=Math.round(al*255);
  }
  const m=document.createElement('canvas'); m.width=sw; m.height=sh; m.getContext('2d').putImageData(id,0,0);
  g.drawImage(m,(S-sw)/2,(S-sh)/2);
  // ファビコン用：アイボリーの丸い地に載せる
  const f=document.createElement('canvas'); f.width=512; f.height=512; const fg=f.getContext('2d');
  fg.fillStyle='#FDFAF5'; fg.beginPath(); fg.arc(256,256,256,0,Math.PI*2); fg.fill();
  fg.drawImage(c,56,52,400,400);
  return {webp:c.toDataURL('image/webp',.95), png:c.toDataURL('image/png'), fav:f.toDataURL('image/png')};
},data);
for(const [k,ext] of [['webp','logo-mark.webp'],['png','logo-mark.png'],['fav','favicon.png']]) fs.writeFileSync(out+'/'+ext,Buffer.from(r[k].split(',')[1],'base64'));
await b.close(); console.log('ok')})()
