// アーチ（扉）の内側だけを淡い色で塗り、光のすじと星をゴールドにする
import { chromium } from 'playwright'
import fs from 'fs'
const [,, src, out] = process.argv
const TINTS = { IN_A_pink:[246,226,236], IN_B_mid:[240,222,236], IN_C_lavender:[232,220,240] }
const GOLD = [198,160,82]
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' })
const p = await b.newPage(); await p.goto('about:blank')
const data = 'data:image/png;base64,' + fs.readFileSync(src).toString('base64')
for (const [name, tint] of Object.entries(TINTS)) {
  const d = await p.evaluate(async ([data, tint, GOLD]) => {
    const im = new Image(); im.src = data; await im.decode()
    const k = im.naturalWidth/1254, W = Math.round(627*k), H = Math.round(545*k)
    const c = document.createElement('canvas'); c.width = W; c.height = H
    const g = c.getContext('2d'); g.drawImage(im, 627*k, 60*k, W, H, 0, 0, W, H)
    const id = g.getImageData(0,0,W,H), a = id.data
    let br=0,bg=0,bb=0,n=0
    for (let y=5;y<25;y++) for (let x=5;x<25;x++){ const i=(y*W+x)*4; br+=a[i]; bg+=a[i+1]; bb+=a[i+2]; n++ }
    br/=n; bg/=n; bb/=n
    // アーチ内側の形（内側の線のすぐ内側）。下へ向かってやわらかく消える
    const cx=313.5*k, cy=196*k, r=123.5*k, L=190*k, R=437*k, f0=292*k, f1=338*k
    const mask = (x,y) => {
      let m
      if (y < cy) m = Math.max(0, Math.min(1, r - Math.hypot(x-cx, y-cy) + .5))
      else m = Math.max(0, Math.min(1, Math.min(x-L, R-x) + .5))
      if (y > f0) m *= Math.max(0, 1 - (y-f0)/(f1-f0))
      return m
    }
    const inBox = (x,y,x0,y0,x1,y1) => x>=x0*k && x<=x1*k && y>=y0*k && y<=y1*k
    for (let y=0;y<H;y++) for (let x=0;x<W;x++) {
      const i=(y*W+x)*4; let rr=a[i], gg=a[i+1], bl=a[i+2]
      const m = mask(x,y)
      const base = [br+(tint[0]-br)*m, bg+(tint[1]-bg)*m, bb+(tint[2]-bb)*m]
      const lum = .299*rr+.587*gg+.114*bl
      const swoosh = inBox(x,y,196,188,378,296), star = inBox(x,y,372,158,431,232)
      let gold = (star && (bb-bl) > 14) || (swoosh && lum > 150 && (rr-bl) > 42)
      if (gold) {
        const al = Math.max(0, Math.min(1, (bb - bl) / 105))
        rr = base[0]*(1-al)+GOLD[0]*al; gg = base[1]*(1-al)+GOLD[1]*al; bl = base[2]*(1-al)+GOLD[2]*al
      } else {
        rr = Math.min(255, rr*base[0]/br); gg = Math.min(255, gg*base[1]/bg); bl = Math.min(255, bl*base[2]/bb)
      }
      a[i]=rr; a[i+1]=gg; a[i+2]=bl
    }
    g.putImageData(id,0,0)
    const o = document.createElement('canvas'); o.width=W*2; o.height=H*2
    const og = o.getContext('2d'); og.imageSmoothingQuality='high'; og.drawImage(c,0,0,W*2,H*2)
    return o.toDataURL('image/png')
  }, [data, tint, GOLD])
  fs.writeFileSync(`${out}/${name}.png`, Buffer.from(d.split(',')[1],'base64')); console.log(name)
}
await b.close()
