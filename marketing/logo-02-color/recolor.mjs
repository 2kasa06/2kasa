import { chromium } from 'playwright'
import fs from 'fs'
const [,, src, out] = process.argv
const TINTS = { A_pink:[247,234,240], B_mid:[243,230,240], C_lavender:[238,228,242] }
const GOLD = [198,160,82]
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' })
const p = await b.newPage(); await p.goto('about:blank')
const data = 'data:image/png;base64,' + fs.readFileSync(src).toString('base64')
for (const [name, tint] of Object.entries({ ORIGINAL:null, ...TINTS })) {
  const d = await p.evaluate(async ([data, tint, GOLD]) => {
    const im = new Image(); im.src = data; await im.decode()
    const k = im.naturalWidth/1254, W = Math.round(627*k), H = Math.round(545*k)
    const c = document.createElement('canvas'); c.width = W; c.height = H
    const g = c.getContext('2d'); g.drawImage(im, 627*k, 60*k, W, H, 0, 0, W, H)
    if (tint) {
      const id = g.getImageData(0,0,W,H), a = id.data
      // 背景色（左上付近の平均）
      let br=0,bg=0,bb=0,n=0
      for (let y=5;y<25;y++) for (let x=5;x<25;x++){ const i=(y*W+x)*4; br+=a[i]; bg+=a[i+1]; bb+=a[i+2]; n++ }
      br/=n; bg/=n; bb/=n
      const inBox = (x,y,x0,y0,x1,y1) => x>=x0*k && x<=x1*k && y>=y0*k && y<=y1*k
      for (let y=0;y<H;y++) for (let x=0;x<W;x++) {
        const i=(y*W+x)*4; let r=a[i], gg=a[i+1], bl=a[i+2]
        const lum = .299*r+.587*gg+.114*bl
        const swoosh = inBox(x,y,196,188,378,296), star = inBox(x,y,372,158,431,232)
        let gold = false
        if (star && (bb-bl) > 14) gold = true
        if (swoosh && lum > 150 && (r-bl) > 42) gold = true
        if (gold) {
          const al = Math.max(0, Math.min(1, (bb - bl) / 105))
          r = tint[0]*(1-al)+GOLD[0]*al; gg = tint[1]*(1-al)+GOLD[1]*al; bl = tint[2]*(1-al)+GOLD[2]*al
        } else {
          r = Math.min(255, r*tint[0]/br); gg = Math.min(255, gg*tint[1]/bg); bl = Math.min(255, bl*tint[2]/bb)
        }
        a[i]=r; a[i+1]=gg; a[i+2]=bl
      }
      g.putImageData(id,0,0)
    }
    const o = document.createElement('canvas'); o.width=W*2; o.height=H*2
    const og = o.getContext('2d'); og.imageSmoothingQuality='high'; og.drawImage(c,0,0,W*2,H*2)
    return o.toDataURL('image/png')
  }, [data, tint, GOLD])
  fs.writeFileSync(`${out}/${name}.png`, Buffer.from(d.split(',')[1],'base64')); console.log(name)
}
await b.close()
