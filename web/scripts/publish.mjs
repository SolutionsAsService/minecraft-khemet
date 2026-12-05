// Copy what Nuxt rendered (the pages, 404.html and _nuxt/) from .output/public into site/, the folder the deploy serves.
// site/img and site/vercel.json are written by _src/build_site.py and stay untouched.
import { cpSync, existsSync, readdirSync, rmSync } from 'node:fs'
import { join } from 'node:path'

const out = '.output/public'
const site = 'site'
if (!existsSync(out)) throw new Error('run `nuxt generate` first')
for (const f of readdirSync(site)) if (f.endsWith('.html') || f === '_nuxt' || f === 'style.css') rmSync(join(site, f), { recursive: true, force: true })
let n = 0
for (const f of readdirSync(out)) {
  if ((f.endsWith('.html') && f !== '200.html') || f === '_nuxt') { cpSync(join(out, f), join(site, f), { recursive: true }); if (f.endsWith('.html')) n++ }
}
console.log(`published to site/: ${n} html files`)
