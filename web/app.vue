<script setup>
import content from '~/content/pages.json'

const route = useRoute()
const slug = computed(() => route.path.replace(/^\/|\.html$|\/$/g, '').replace(/^index$/, ''))
const page = computed(() => content.pages[slug.value])
if (!page.value) throw createError({ statusCode: 404, statusMessage: 'Page not found', fatal: true })

useSeoMeta({ title: () => page.value.title, description: () => page.value.description, ogTitle: () => page.value.title, ogDescription: () => page.value.description,
  ogType: 'website', ogUrl: () => page.value.url, ogImage: () => content.site + page.value.image, twitterCard: 'summary_large_image' })
useHead({ link: [{ rel: 'canonical', href: () => page.value.url }] })

// Links inside the page text are plain <a href>; handle same-site ones with the router so moving between pages does not reload.
const router = useRouter()
function onLink(e) {
  const a = e.target.closest && e.target.closest('a[href]')
  if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target) return
  const href = a.getAttribute('href')
  if (!href.startsWith('/') || href.startsWith('//') || /\.(png|jpg|svg|json|zip|jar)$/.test(href)) return
  e.preventDefault()
  router.push(href)
}
</script>
<template>
  <div class="shell" :style="page.hue ? { '--hue': `var(--${page.hue})` } : null">
    <a class="skip" href="#main">Skip to content</a>
    <header class="top">
      <NuxtLink class="brand" to="/">KHEMET</NuxtLink>
      <nav aria-label="Primary"><NuxtLink v-for="n in content.nav" :key="n.to" :to="n.to" :aria-current="n.key === page.active ? 'page' : null">{{ n.label }}</NuxtLink></nav>
    </header>
    <div class="frieze" aria-hidden="true"></div>
    <NuxtPage />
    <main id="main" tabindex="-1" @click="onLink" v-html="page.body"></main>
    <div class="frieze" aria-hidden="true"></div>
    <footer class="foot">
      <p>A Minecraft mod for Fabric 1.21.4, the Egyptian sibling of <a href="https://github.com/SolutionsAsService/minecraft-asgard">Asgard</a>. Source: <a href="https://github.com/SolutionsAsService/minecraft-khemet">minecraft-khemet</a>. Built with <a href="https://github.com/SolutionsAsService/shadw-modding">shadw-modding</a>. Credit: SolutionsAsService. Dark theme only. English only.</p>
    </footer>
  </div>
</template>
