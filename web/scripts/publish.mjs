// Copy what SvelteKit prerendered (<page>.html and _app/) from build/ into site/, the folder the deploy serves.
// site/img and site/vercel.json are written by _src/build_site.py and stay untouched.
import { cpSync, existsSync, readdirSync, rmSync } from 'node:fs'
import { join } from 'node:path'

const out = 'build'
const site = 'site'
if (!existsSync(out)) throw new Error('run `vite build` first')
for (const f of readdirSync(site)) if (f.endsWith('.html') || f === 'style.css') rmSync(join(site, f), { force: true })
for (const d of ['_nuxt', '_app']) rmSync(join(site, d), { recursive: true, force: true })
let n = 0
for (const f of readdirSync(out)) {
  if (f.endsWith('.html')) { cpSync(join(out, f), join(site, f)); n++ }
  else if (f === '_app') cpSync(join(out, f), join(site, f), { recursive: true })
}
console.log(`published to site/: ${n} pages`)
