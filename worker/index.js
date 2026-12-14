// Cloudflare Workers (com arquivos estáticos): este arquivo só roda para alguns tipos de endereço (ver "run_worker_first" em wrangler.jsonc).
// Todo o resto (app, página de vendas, imagens, aulas grátis) é entregue direto pela Cloudflare, sem passar por aqui.
//  /api/conteudo     -> entrega a aula paga só para quem tem assinatura ativa (regra em api/_conteudo-web.js)
//  /api/podcast      -> entrega o episódio pago do podcast só para quem tem assinatura ativa (mesma regra)
//  /conteudo-pago/*  -> a pasta onde ficam as aulas e os episódios pagos: ninguém abre direto, sempre 404
//  /                 -> no endereço www mostra a página principal da plataforma (public/vitrine); o app (app.) abre normal
//  /vendas, /vendas/* -> endereço antigo da página de vendas de trânsito: vai para /transito/
//  /prf/              -> página do curso PRF completo; passa por aqui só para desviar os links antigos (anúncios, Instagram, app antigo) para /transito/
//  /ig               -> link da bio do Instagram: vai para /transito/ com utm_source=instagram (a página repassa a origem ao checkout da Hotmart)
import { criarHandlerWeb } from '../api/_conteudo-web.js'
import { criarAthena } from '../api/_athena.js'

const handler = criarHandlerWeb()
const athena = criarAthena() // sem modelo: responde 503 até a ligação (ver api/_athena-modelo.js)
const ORIGENS_ANTIGAS = ['meta', 'facebook', 'fb', 'instagram', 'ig', 'app-resultado']
function vemDeLinkAntigo(q) {
  const origem = (q.get('utm_source') || '').toLowerCase()
  const campanha = (q.get('utm_campaign') || '').toLowerCase()
  return ORIGENS_ANTIGAS.includes(origem) && !campanha.startsWith('prf')
}
const hostDe = (endereco) => {
  try {
    return new URL(endereco).hostname
  } catch {
    return ''
  }
}
const naoEncontrado = () =>
  new Response(JSON.stringify({ erro: 'não encontrado' }), { status: 404, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } })

export default {
  async fetch(request, env) {
    const url = new URL(request.url)
    if (url.pathname.startsWith('/conteudo-pago')) return naoEncontrado()
    if (url.pathname === '/api/athena') return athena(request, env, (caminho) => env.ASSETS.fetch(new URL(caminho, request.url)))
    if (url.pathname === '/api/conteudo' || url.pathname === '/api/podcast') return handler(request, (caminho) => env.ASSETS.fetch(new URL(caminho, request.url)))
    // Bio do Instagram com o mesmo endereço divulgado (/transito): quem chega pelo Instagram sem origem no link é marcado aqui,
    // para continuar aparecendo na medição de visitas e vendas. O próprio Instagram às vezes manda "ig": vira "instagram".
    if (url.pathname === '/transito' || url.pathname === '/transito/') {
      const origem = url.searchParams.get('utm_source')
      const veioDoInstagram = /(^|\.)instagram\.com/.test(hostDe(request.headers.get('Referer'))) || /\bInstagram\b/.test(request.headers.get('User-Agent') || '')
      if (origem === 'ig' || (!origem && veioDoInstagram)) {
        url.pathname = '/transito/'
        url.searchParams.set('utm_source', 'instagram')
        if (!url.searchParams.has('utm_medium')) url.searchParams.set('utm_medium', 'social')
        return Response.redirect(url.toString(), 302)
      }
    }
    // Endereço antigo da página de Legislação (até 14/12/2026): vai para /transito/, mantendo a origem do link.
    if (url.pathname === '/legislacao-transito' || url.pathname === '/legislacao-transito/') return Response.redirect(`${url.origin}/transito/${url.search}`, 301)
    if (url.pathname === '/vendas' || url.pathname.startsWith('/vendas/')) return Response.redirect(`${url.origin}/transito/${url.search}`, 302)
    // Link da bio do Instagram: leva à página de vendas já marcada como "veio do Instagram" (utm_source), para a medição de visitas e vendas.
    if (url.pathname === '/ig' || url.pathname === '/ig/') return Response.redirect(`${url.origin}/transito/?utm_source=instagram&utm_medium=bio&utm_campaign=link-na-bio`, 302)
    // Até 10/12/2026, /prf/ era a página de Legislação de Trânsito. Os anúncios da Meta, os posts do Instagram e o botão
    // "compartilhar resultado" do app antigo ainda levam para lá: quem chega por eles vai para a página de Legislação.
    // Anúncio novo do PRF completo: use utm_campaign começando com "prf" (ex.: prf-lancamento) para ficar em /prf/.
    if ((url.pathname === '/prf' || url.pathname === '/prf/') && vemDeLinkAntigo(url.searchParams)) return Response.redirect(`${url.origin}/transito/${url.search}`, 302)
    if (url.pathname === '/' && url.hostname.startsWith('www.')) return env.ASSETS.fetch(new Request(new URL('/vitrine/', url), request))
    return env.ASSETS.fetch(request)
  },
}
