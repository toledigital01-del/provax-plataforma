// Cloudflare Workers (com arquivos estáticos): este arquivo só roda para alguns tipos de endereço (ver "run_worker_first" em wrangler.jsonc).
// Todo o resto (app, página de vendas, imagens, aulas grátis) é entregue direto pela Cloudflare, sem passar por aqui.
//  /api/conteudo     -> entrega a aula paga só para quem tem assinatura ativa (regra em api/_conteudo-web.js)
//  /api/podcast      -> entrega o episódio pago do podcast só para quem tem assinatura ativa (mesma regra)
//  /conteudo-pago/*  -> a pasta onde ficam as aulas e os episódios pagos: ninguém abre direto, sempre 404
//  /                 -> no endereço www mostra a página principal da plataforma (public/vitrine); o app (app.) abre normal
//  /vendas, /vendas/* -> endereço antigo da página de vendas de trânsito: vai para /legislacao-transito/
//  /prf/              -> página do curso PRF completo (arquivo comum, não passa por aqui)
//  /ig               -> link da bio do Instagram: vai para /legislacao-transito/ com utm_source=instagram (a página repassa a origem ao checkout da Hotmart)
import { criarHandlerWeb } from '../api/_conteudo-web.js'
import { criarAthena } from '../api/_athena.js'

const handler = criarHandlerWeb()
const athena = criarAthena() // sem modelo: responde 503 até a ligação (ver api/_athena-modelo.js)
const naoEncontrado = () =>
  new Response(JSON.stringify({ erro: 'não encontrado' }), { status: 404, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } })

export default {
  async fetch(request, env) {
    const url = new URL(request.url)
    if (url.pathname.startsWith('/conteudo-pago')) return naoEncontrado()
    if (url.pathname === '/api/athena') return athena(request, env, (caminho) => env.ASSETS.fetch(new URL(caminho, request.url)))
    if (url.pathname === '/api/conteudo' || url.pathname === '/api/podcast') return handler(request, (caminho) => env.ASSETS.fetch(new URL(caminho, request.url)))
    if (url.pathname === '/vendas' || url.pathname.startsWith('/vendas/')) return Response.redirect(`${url.origin}/legislacao-transito/${url.search}`, 302)
    // Link da bio do Instagram: leva à página de vendas já marcada como "veio do Instagram" (utm_source), para a medição de visitas e vendas.
    if (url.pathname === '/ig' || url.pathname === '/ig/') return Response.redirect(`${url.origin}/legislacao-transito/?utm_source=instagram&utm_medium=bio&utm_campaign=link-na-bio`, 302)
    if (url.pathname === '/' && url.hostname.startsWith('www.')) return env.ASSETS.fetch(new Request(new URL('/vitrine/', url), request))
    return env.ASSETS.fetch(request)
  },
}
