import content from './web/content/pages.json' with { type: 'json' }

// Nuxt 3, static. _src/build_site.py reads the mod's own files and writes web/content/pages.json (the text of each page, every figure
// computed from the mod) and web/assets/css/khemet.css; Nuxt renders them. `npm run build` runs `nuxt generate` and copies the pages
// into the committed site/, which the deploy serves as static files (images live in site/img and are served as public assets).
export default defineNuxtConfig({
  srcDir: 'web/',
  compatibilityDate: '2025-07-15',
  devtools: { enabled: false },
  telemetry: false,
  ssr: true,
  css: ['~/assets/css/khemet.css'],
  app: {
    head: {
      htmlAttrs: { lang: 'en' },
      meta: [{ charset: 'utf-8' }, { name: 'viewport', content: 'width=device-width, initial-scale=1' }, { name: 'theme-color', content: content.ground }],
      link: [{ rel: 'icon', href: '/img/icon.svg', type: 'image/svg+xml' }],
    },
  },
  features: { inlineStyles: false },
  experimental: { payloadExtraction: false },
  nitro: {
    preset: 'static',
    publicAssets: [{ dir: '../../site/img', baseURL: '/img', maxAge: 3600 }],
    prerender: {
      crawlLinks: false,
      failOnError: true,
      autoSubfolderIndex: false, // blocks.html, not blocks/index.html: the URLs the site always had
      routes: Object.keys(content.pages).map((s) => '/' + s),
    },
  },
})
