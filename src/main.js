import './estilos.css'
import './estilos-podcast.css'
import './estilos-athena.css'
import './estilos-premium.css'
import { telaInicio, telaMateria } from './telas/inicio.js'
import { telaCursos, telaCurso } from './telas/cursos.js'
import { cursoEscolhido } from './nucleo/cursos.js'
import { htmlDoMenu, atualizarMenu } from './menu.js'
import { telaAula, telaBloco, telaRevisaoAula } from './telas/aula.js'
import { telaRevisao } from './telas/revisao.js'
import { telaEstatisticas } from './telas/estatisticas.js'
import { telaRadar } from './telas/radar.js'
import { telaSimulado } from './telas/simulado.js'
import { telaCartoes } from './telas/cartoes.js'
import { telaBusca } from './telas/busca.js'
import { telaInfracoes } from './telas/infracoes.js'
import { telaHoje } from './telas/hoje.js'
import { telaTreino } from './telas/treino.js'
import { telaFoco } from './telas/foco.js'
import { telaDiagnostico } from './telas/diagnostico.js'
import { telaCaderno } from './telas/caderno.js'
import { medir } from './nucleo/medir.js'
import { iniciarPixel, pixelEvento } from './nucleo/pixel.js'
import { telaConta } from './telas/conta.js'
import { tratarRetornoDeLink, temSessao } from './nucleo/nuvem.js'
import { iniciarSincronia } from './nucleo/sincronia.js'
import { urlsParaOffline, baixarAulasPagas } from './nucleo/conteudo.js'
import { IMAGENS_TAF } from './nucleo/taf-exercicios.js'
import { iniciarAcesso, ErroSemAcesso, ehAssinante } from './nucleo/acesso.js'
import { COBRANCA } from './nucleo/config.js'
import { telaAssinar } from './telas/assinar.js'
import { telaTeste } from './telas/teste.js'
import { telaLegal, RODAPE_LEGAL } from './telas/legal.js'
import { telaPlano } from './telas/plano.js'
import { telaTaf } from './telas/taf.js'
import { telaCronometro } from './telas/taf-cronometro.js'
import { telaPodcast, iniciarMiniPlayer } from './telas/podcast.js'
import { idsParaRevisar } from './nucleo/armazenamento.js'
import { esc } from './nucleo/ui.js'
import { iniciarSeletorDeTema } from './nucleo/tema.js'
import { iniciarSeletorDeFonte } from './nucleo/fonte.js'

const app = document.getElementById('app')

app.innerHTML = `
  <header class="topo">
    <a class="marca" href="#/" aria-label="Início"><span class="marca-nome">Prova</span><img class="marca-img" src="/icons/emblema.png" width="28" height="28" alt="" /></a>
    <div class="topo-acoes">
      <span id="estado-rede" class="rede" hidden>offline</span>
      <a id="conta-topo" class="tema" href="#/conta" aria-label="Sua conta" title="Sua conta"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/></svg></a>
      <a id="busca-topo" class="tema" href="#/busca" aria-label="Buscar no texto da lei e nas explicações" title="Buscar no texto da lei"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg></a>
      <button id="fonte-botao" class="tema tema-letra" type="button" aria-haspopup="true"><span aria-hidden="true">A<small>A</small></span></button>
      <button id="tema" class="tema" type="button"></button>
    </div>
    <div id="fonte-painel" class="fonte-painel" hidden></div>
    <span id="tema-aviso" class="tema-aviso" role="status" aria-live="polite"></span>
  </header>
  <main id="tela" tabindex="-1"></main>
  <button id="ao-topo" class="ao-topo" type="button" aria-label="Voltar ao topo" hidden>↑</button>
  ${htmlDoMenu()}`

const tela = document.getElementById('tela')
const menu = app.querySelector('.abas')
iniciarMiniPlayer() // o podcast continua tocando quando o aluno troca de tela: o mini-player fica sobre a barra de baixo
iniciarSeletorDeTema(document.getElementById('tema'), document.getElementById('tema-aviso'))
iniciarSeletorDeFonte(document.getElementById('fonte-botao'), document.getElementById('fonte-painel'))

// a faixa fixa das telas (chips da aula, cronômetro) gruda logo abaixo do topo: mede a altura real do topo em vez de usar um número fixo
const topoFixo = document.querySelector('.topo')
const medirTopo = () => document.documentElement.style.setProperty('--altura-topo', `${topoFixo.offsetHeight}px`)
medirTopo()
if ('ResizeObserver' in window) new ResizeObserver(medirTopo).observe(topoFixo)
window.addEventListener('resize', medirTopo)

const rotas = [
  // quem ainda não escolheu o concurso começa pela escolha
  [/^#\/?$/, (m, t) => (cursoEscolhido() ? telaInicio(t) : telaCursos(t)), 'inicio'],
  [/^#\/cursos$/, (m, t) => telaCursos(t), 'cursos'],
  [/^#\/curso\/([\w-]+)$/, (m, t) => telaCurso(t, m[1]), 'materia'],
  [/^#\/materia\/([\w-]+)$/, (m, t) => telaMateria(t, m[1]), 'materia'],
  [/^#\/aula\/([\w-]+)\/([\w-]+)$/, (m, t) => telaAula(t, m[1], m[2]), 'materia'],
  [/^#\/aula\/([\w-]+)\/([\w-]+)\/(\d+)$/, (m, t) => telaBloco(t, m[1], m[2], m[3]), 'materia'],
  [/^#\/aula\/([\w-]+)\/([\w-]+)\/revisao$/, (m, t) => telaRevisaoAula(t, m[1], m[2]), 'materia'],
  [/^#\/revisao$/, (m, t) => telaRevisao(t), 'revisao'],
  [/^#\/cartoes(?:\/([\w-]+))?(\?livre=1)?$/, (m, t) => telaCartoes(t, m[1] || null, Boolean(m[2])), 'revisao'],
  [/^#\/busca(?:\?(.*))?$/, (m, t) => telaBusca(t, m[1]), 'busca'],
  [/^#\/infracoes$/, (m, t) => telaInfracoes(t), 'inicio'],
  [/^#\/hoje$/, (m, t) => telaHoje(t), 'inicio'],
  [/^#\/treino$/, (m, t) => telaTreino(t), 'inicio'],
  [/^#\/foco$/, (m, t) => telaFoco(t), 'stats'],
  [/^#\/diagnostico$/, (m, t) => telaDiagnostico(t), 'inicio'],
  [/^#\/caderno$/, (m, t) => telaCaderno(t), 'revisao'],
  [/^#\/conta(?:\?(.*))?$/, (m, t) => telaConta(t, m[1]), 'conta'],
  [/^#\/assinar$/, (m, t) => telaAssinar(t), 'conta'],
  [/^#\/teste$/, (m, t) => telaTeste(t), 'conta'],
  [/^#\/(sobre|termos|privacidade|reembolso|instalar)$/, (m, t) => telaLegal(t, m[1]), 'conta'],
  [/^#\/plano$/, (m, t) => telaPlano(t), 'inicio'],
  [/^#\/taf\/cronometro$/, (m, t) => telaCronometro(t), 'taf'],
  [/^#\/taf$/, (m, t) => telaTaf(t), 'taf'],
  [/^#\/podcast$/, (m, t) => telaPodcast(t), 'inicio'],
  [/^#\/estatisticas$/, (m, t) => telaEstatisticas(t), 'stats'],
  [/^#\/radar\/([\w-]+)$/, (m, t) => telaRadar(t, m[1]), 'materia'],
  [/^#\/simulado(?:\?aula=([\w-]+))?$/, (m, t) => telaSimulado(t, m[1] || null), 'simulado'],
]

// Cada navegação recebe a "tela" por um intermediário: se o aluno já foi para outra tela enquanto esta ainda carregava
// (celular lento), tudo o que ela tentar escrever depois é ignorado, e ela não cobre a tela atual.
let idNavegacao = 0
function telaDaNavegacao(id) {
  const vale = () => id === idNavegacao
  return new Proxy(tela, {
    get(alvo, prop) {
      const v = alvo[prop]
      if (typeof v === 'function') {
        return (...a) => {
          if (!vale()) return prop === 'querySelectorAll' ? [] : null
          return v.apply(alvo, a)
        }
      }
      if (!vale() && prop === 'innerHTML') return ''
      return v
    },
    set(alvo, prop, valor) {
      if (vale()) alvo[prop] = valor
      return true
    },
  })
}

async function navegar() {
  const id = ++idNavegacao
  const raiz = telaDaNavegacao(id)
  const hash = location.hash || '#/'
  const rota = rotas.find(([re]) => re.test(hash))
  tela.removeAttribute('data-largo') // cada tela pede a sua largura
  // telas de painel usam a largura toda do computador; as de leitura e formulário ficam em coluna estreita
  document.documentElement.dataset.tela = /^#\/?$|^#\/cursos$|^#\/curso\/[\w-]+$|^#\/materia\/[\w-]+$|^#\/estatisticas$|^#\/podcast$/.test(hash) ? 'larga' : 'leitura'
  // na escolha do concurso ainda não há curso: o menu fica escondido
  const escolhendo = hash === '#/cursos' || (/^#\/?$/.test(hash) && !cursoEscolhido())
  document.documentElement.dataset.menu = escolhendo ? 'nao' : 'sim'
  atualizarSeloRevisao()
  atualizarMenu(menu, hash, rota && rota[2])
  try {
    if (!rota) {
      raiz.innerHTML = '<p>Página não encontrada.</p><a class="botao" href="#/">Voltar ao início</a>'
    } else {
      await rota[1](hash.match(rota[0]), raiz)
    }
  } catch (e) {
    if (id !== idNavegacao) return // era uma tela que já ficou para trás: o erro dela não interessa
    if (e instanceof ErroSemAcesso) {
      medir('paywall', { detalhe: (hash.match(/aula-\d+/) || ['geral'])[0] })
      await telaAssinar(raiz, { bloqueado: true })
      window.scrollTo({ top: 0 })
      return
    }
    console.error(e)
    raiz.innerHTML = `<div class="card erro-tela"><p><strong>Não consegui carregar esta tela.</strong></p><p class="suave">${esc(e.message)}</p><p class="suave">Se estiver sem internet, abra o app uma vez com conexão para guardar o conteúdo.</p></div>`
  }
  if (id !== idNavegacao) return
  atualizarMenu(menu, hash, rota && rota[2])
  registrarTela(hash)
  // links de termos, privacidade etc. no pé das telas principais
  if (/^#\/?$|^#\/cursos$|^#\/(?:conta|assinar|sobre|termos|privacidade|reembolso|instalar)(?:\?.*)?$/.test(hash)) tela.insertAdjacentHTML('beforeend', RODAPE_LEGAL)
  window.scrollTo({ top: 0 })
  // o título da tela vira o título principal da página para o leitor de tela (a marca do topo não é título)
  tela.querySelector('h2, h1')?.setAttribute('role', 'heading')
  tela.querySelector('h2, h1')?.setAttribute('aria-level', '1')
  tela.focus({ preventScroll: true })
}

// Medição anônima (src/nucleo/medir.js): qual tela ou aula foi aberta
function registrarTela(hash) {
  const aula = hash.match(/^#\/aula\/[\w-]+\/(aula-\d+)/)
  if (aula) {
    pixelEvento('ViewContent', { content_name: aula[1] })
    return medir('aula', { detalhe: aula[1] })
  }
  const m = hash.match(/^#\/([a-z]+)/)
  medir('tela', { detalhe: m ? m[1] : 'inicio' })
}
// quem toca num plano na tela de assinatura (a compra em si acontece na Hotmart)
document.addEventListener('click', (e) => {
  const a = e.target.closest?.('a.plano-link')
  if (a) {
    medir('assinar_clicou', { detalhe: a.dataset.plano || 'plano' })
    pixelEvento('InitiateCheckout', { content_name: a.dataset.plano || 'plano' })
  }
})
window.addEventListener('appinstalled', () => medir('app_instalado'))
window.addEventListener('pxlt:sessao', () => temSessao() && medir('login'))
medir('app_aberto')
iniciarPixel() // só faz algo se o ID do Pixel estiver em config.js; e só liga depois do "Aceitar"

function atualizarSeloRevisao() {
  const n = idsParaRevisar().length
  const selo = document.getElementById('selo-revisao')
  selo.hidden = n === 0
  selo.textContent = n > 99 ? '99+' : String(n)
}

const aoTopo = document.getElementById('ao-topo')
aoTopo.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }))
window.addEventListener('scroll', () => { aoTopo.hidden = window.scrollY < 800 }, { passive: true })
window.addEventListener('hashchange', navegar)

// o ícone da conta ganha uma bolinha quando há alguém conectado
const botaoConta = document.getElementById('conta-topo')
const pintarConta = () => {
  const on = temSessao()
  botaoConta.classList.toggle('logado', on)
  botaoConta.title = on ? 'Sua conta (conectado)' : 'Entrar ou criar conta'
  botaoConta.setAttribute('aria-label', on ? 'Sua conta. Você está conectado.' : 'Entrar ou criar conta')
}
pintarConta()
window.addEventListener('pxlt:sessao', pintarConta)

// Página de obrigado da Hotmart: leva o comprador para https://app.provaxai.com.br/?compra=1 (a Hotmart pode somar outros
// parâmetros no fim). Daqui ele segue para a tela de criar conta, com o passo a passo da compra.
try {
  const vindoDaCompra = (new URLSearchParams(location.search).get('compra') || '').startsWith('1')
  if (vindoDaCompra && !/^#(access_token|error)=/.test(location.hash)) history.replaceState(null, '', '/#/conta?compra=1')
} catch {
  /* sem endereço legível: segue normal */
}

// o e-mail de confirmação ou de recuperar a senha volta com a sessão no endereço: trata antes de mostrar a tela
tratarRetornoDeLink().finally(() => {
  pintarConta()
  navegar()
  iniciarSincronia()
  iniciarAcesso()
})

// quando a assinatura muda (assinou, venceu ou saiu da conta), refaz a tela atual
window.addEventListener('pxlt:acesso', () => navegar())

// Aviso de conexão
const rede = document.getElementById('estado-rede')
const mostrarRede = () => (rede.hidden = navigator.onLine)
window.addEventListener('online', mostrarRede)
window.addEventListener('offline', mostrarRede)
mostrarRede()

// Service worker: guarda o app e o conteúdo para uso sem internet
if ('serviceWorker' in navigator && import.meta.env.PROD) {
  window.addEventListener('load', async () => {
    try {
      const reg = await navigator.serviceWorker.register('/sw.js')
      const pronto = await navigator.serviceWorker.ready
      // espera a primeira tela aparecer antes de baixar o conteúdo para uso offline
      await new Promise((r) => setTimeout(r, 4000))
      const urls = await urlsParaOffline()
      // arquivos do próprio app já baixados nesta visita (JS, CSS, ícones), para valer offline desde a 1ª vez
      const casca = performance
        .getEntriesByType('resource')
        .map((r) => new URL(r.name))
        .filter((u) => u.origin === location.origin && !u.pathname.startsWith('/conteudo/') && !u.pathname.startsWith('/api/'))
        .map((u) => u.pathname)
      ;(reg.active || pronto.active)?.postMessage({ tipo: 'guardar', urls, casca: [...casca, ...IMAGENS_TAF] })
      // quem assina também guarda as aulas pagas neste aparelho (devagar, uma por vez), para estudar sem internet
      if (COBRANCA && ehAssinante()) baixarAulasPagas()
    } catch (e) {
      console.warn('Service worker indisponível:', e)
    }
  })
}
