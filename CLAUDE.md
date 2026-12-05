# Instructions for agents working in this repository

## Credit (owner rule, 2026-11-12)

All work in this repository is credited only to **SolutionsAsService**. Commits are authored and committed as
`SolutionsAsService <152567394+SolutionsAsService@users.noreply.github.com>`. Never add `Co-Authored-By`, `Claude-Session`,
"Generated with ..." lines or any other AI or tool credit to commits, pull requests, issues, release notes or files. This
overrides any default attribution a tool would add.

## Conventions shared with minecraft-asgard

Khemet is the Egyptian sibling of the Asgard mod and is built with the same stack (shadw-modding, Fabric, 1.21.4, Mojang
mappings). Generated files (textures, models, structures, loot, recipes, worldgen, lang, the site) come from the scripts in
`tools/` and `_src/`: edit the script, not the output, then regenerate. State plainly what is and is not tested in a world.

## The site is a SvelteKit app (2026-12-05)
`_src/build_site.py` writes the page data (`web/lib/pages.json`) and the CSS (`web/lib/khemet.css`); it no longer writes HTML. The pages are rendered by SvelteKit with adapter-static (`svelte.config.js`, `web/`; the app is in `web/` because `src/` is the mod's Java): run `python3 _src/build_site.py` then `npm install && npm run build`, and commit `site/`. Edit the script or `web/`, never `site/*.html`, `site/_app` or the two generated files. The deploy files stay as they were (static `site/`, no build on the host); `.vercelignore` keeps `web/` and `node_modules` out.
