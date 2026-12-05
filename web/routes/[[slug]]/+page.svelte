<script>
  import content from '$lib/pages.json'

  let { data } = $props()
  const rec = $derived(data.rec)
</script>
<svelte:head>
  <title>{rec.title}</title>
  <meta name="description" content={rec.description} />
  <meta property="og:title" content={rec.title} />
  <meta property="og:description" content={rec.description} />
  <meta property="og:type" content="website" />
  <meta property="og:url" content={rec.url} />
  <meta property="og:image" content={content.site + rec.image} />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="canonical" href={rec.url} />
</svelte:head>
<!-- The page text is computed by _src/build_site.py from the mod's own files and passed as data; every figure keeps its single source. -->
<main id="main" tabindex="-1">{@html rec.body}</main>
