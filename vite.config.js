import { sveltekit } from '@sveltejs/kit/vite'
import { defineConfig } from 'vite'
import { createReadStream, existsSync, statSync } from 'node:fs'
import { join } from 'node:path'

// In dev, serve the images that _src/build_site.py writes into site/img.
const siteImg = {
  name: 'site-img',
  configureServer(server) {
    server.middlewares.use((req, res, next) => {
      const m = /^\/img\/([^?]+)/.exec(req.url || '')
      const f = m && join('site/img', decodeURIComponent(m[1]))
      if (f && existsSync(f) && statSync(f).isFile()) createReadStream(f).pipe(res)
      else next()
    })
  },
}

export default defineConfig({ plugins: [sveltekit(), siteImg], server: { fs: { allow: ['site'] } } })
