import { error } from '@sveltejs/kit'
import content from '$lib/pages.json'

export const entries = () => Object.keys(content.pages).map((slug) => ({ slug }))
export const load = ({ params }) => {
  const slug = params.slug ?? ''
  const rec = content.pages[slug]
  if (!rec) error(404, 'Page not found')
  return { rec }
}
