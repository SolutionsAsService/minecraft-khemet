<script>
  import '$lib/khemet.css'
  import { page } from '$app/state'
  import content from '$lib/pages.json'

  let { children } = $props()
  const slug = $derived(page.params.slug ?? '')
  const rec = $derived(content.pages[slug])
</script>
<div class="shell" style={rec && rec.hue ? `--hue:var(--${rec.hue})` : undefined}>
  <a class="skip" href="#main">Skip to content</a>
  <header class="top">
    <a class="brand" href="/">KHEMET</a>
    <nav aria-label="Primary">{#each content.nav as n}<a href={n.to} aria-current={rec && n.key === rec.active ? 'page' : undefined}>{n.label}</a>{/each}</nav>
  </header>
  <div class="frieze" aria-hidden="true"></div>
  {@render children()}
  <div class="frieze" aria-hidden="true"></div>
  <footer class="foot">
    <p>A Minecraft mod for Fabric 1.21.4, the Egyptian sibling of <a href="https://github.com/SolutionsAsService/minecraft-asgard">Asgard</a>. Source: <a href="https://github.com/SolutionsAsService/minecraft-khemet">minecraft-khemet</a>. Built with <a href="https://github.com/SolutionsAsService/shadw-modding">shadw-modding</a>. Credit: SolutionsAsService. Dark theme only. English only.</p>
  </footer>
</div>
