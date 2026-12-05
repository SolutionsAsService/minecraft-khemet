import adapter from '@sveltejs/adapter-static'

// SvelteKit, static. _src/build_site.py reads the mod's own files and writes web/lib/pages.json (the text of each page, every figure
// computed from the mod) and web/lib/khemet.css; the app renders them. (The mod's Java lives in src/, so the app lives in web/.)
// `npm run build` prerenders every page (blocks.html, not blocks/: the URLs the site always had) and copies them into site/.
export default {
  kit: {
    adapter: adapter({ pages: 'build', assets: 'build', fallback: undefined, strict: true }),
    files: { src: 'web', lib: 'web/lib', routes: 'web/routes', appTemplate: 'web/app.html', params: 'web/params', hooks: { client: 'web/hooks.client', server: 'web/hooks.server', universal: 'web/hooks' }, assets: 'static' },
    alias: { $site: 'site' },
    prerender: {
      handleHttpError: ({ path, message }) => {
        if (/^\/img\//.test(path)) return // photographs and textures in site/img, written by _src/build_site.py
        throw new Error(message)
      },
      handleMissingId: 'fail',
    },
  },
}
