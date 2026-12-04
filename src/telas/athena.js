// Painel da Athena na tela do assunto. Com a IA desligada (config.js), é uma demonstração: as respostas são trechos do próprio bloco.
// Com a IA ligada, a pergunta livre vai para o servidor, que confere acesso, limite e gasto.
import { esc } from '../nucleo/ui.js'
import { iaLigada, perguntarAoServidor } from '../nucleo/athena.js'

const LIMITE = 10
const CH = 'pxplat:athena:v1'
const hoje = () => new Date().toLocaleDateString('en-CA')

function usadas() {
  try {
    const v = JSON.parse(localStorage.getItem(CH) || 'null')
    return v?.dia === hoje() ? v.n : 0
  } catch {
    return 0
  }
}
function contar() {
  try {
    localStorage.setItem(CH, JSON.stringify({ dia: hoje(), n: usadas() + 1 }))
  } catch {
    /* sem armazenamento: não conta */
  }
}

const semMarcas = (s) => String(s ?? '').replace(/\*\*/g, '')

/** Desenha o painel dentro de `raiz` e devolve { perguntarSobre(questao, numero) }. */
export function montarAthena(raiz, bloco, onde) {
  const ligada = iaLigada()
  const prontas = [
    ['Resuma este assunto', () => bloco.resumo.map((r) => `• ${r}`).join('\n')],
    ['Tem algum macete?', () => bloco.macete],
    ['Onde a banca pega?', () => bloco.pegadinhas.map((r) => `• ${r}`).join('\n')],
  ]
  raiz.insertAdjacentHTML(
    'beforeend',
    `<aside class="athena" aria-label="Athena">
      <header><div><strong>Athena</strong><small class="athena-saldo"></small></div><button type="button" class="athena-fechar" aria-label="Fechar">×</button></header>
      ${ligada ? '' : '<p class="athena-modo">Demonstração: a IA ainda não está ligada.</p>'}
      <div class="athena-conversa" aria-live="polite"></div>
      <div class="athena-prontas">${prontas.map((p, i) => `<button type="button" data-i="${i}">${esc(p[0])}</button>`).join('')}</div>
      <form class="athena-entrada"><input placeholder="Pergunte sobre este assunto" aria-label="Sua pergunta" maxlength="500" /><button class="botao">Enviar</button></form>
    </aside>
    <button type="button" class="athena-chamar">Perguntar à Athena</button>`,
  )
  const painel = raiz.querySelector('.athena')
  const chamar = raiz.querySelector('.athena-chamar')
  const conversa = painel.querySelector('.athena-conversa')
  const saldo = painel.querySelector('.athena-saldo')
  // com a IA ligada quem conta é o servidor: o número aparece depois da primeira resposta
  const pintar = (n = ligada ? null : Math.max(0, LIMITE - usadas())) => (saldo.textContent = n === null ? `Até ${LIMITE} perguntas por dia` : `Restam ${n} perguntas hoje`)
  const abrir = (sim) => painel.classList.toggle('aberta', sim)

  function fala(quem, msg, fonte) {
    conversa.insertAdjacentHTML('beforeend', `<div class="athena-msg ${quem}">${esc(semMarcas(msg))}${fonte ? `<span>Fonte: ${esc(fonte)}</span>` : ''}</div>`)
    conversa.scrollTop = conversa.scrollHeight
  }
  // respostas prontas: trechos do bloco, sem gastar IA e sem descontar do limite quando ela estiver ligada
  function responder(pergunta, resposta, fonte) {
    fala('eu', pergunta)
    if (!ligada) {
      if (usadas() >= LIMITE) return fala('ela', 'Você usou as perguntas de hoje. O restante do material continua liberado.')
      contar()
      pintar()
    }
    fala('ela', resposta, fonte)
  }
  let esperando = false
  async function livre(pergunta) {
    fala('eu', pergunta)
    if (!ligada) return fala('ela', 'Ainda não estou ligada à IA, então não respondo pergunta livre. Use um dos botões acima.')
    esperando = true
    fala('ela', 'Lendo o material…')
    const aviso = conversa.lastElementChild
    try {
      const r = await perguntarAoServidor({ ...onde, bloco: bloco.id, pergunta })
      aviso.remove()
      fala('ela', r.texto, r.fonte)
      pintar(r.restantes)
    } catch (e) {
      aviso.remove()
      fala('ela', e.message)
    } finally {
      esperando = false
    }
  }

  painel.querySelector('.athena-prontas').addEventListener('click', (e) => {
    const bt = e.target.closest('[data-i]')
    if (bt) responder(prontas[bt.dataset.i][0], prontas[bt.dataset.i][1](), bloco.lei.artigo)
  })
  painel.querySelector('form').addEventListener('submit', (e) => {
    e.preventDefault()
    const campo = e.target.querySelector('input')
    const t = campo.value.trim()
    if (!t || esperando) return
    campo.value = ''
    livre(t)
  })
  chamar.addEventListener('click', () => abrir(true))
  painel.querySelector('.athena-fechar').addEventListener('click', () => abrir(false))
  fala('ela', 'Estou com você neste assunto. O que ficou em dúvida?')
  pintar()

  return {
    perguntarSobre(q, numero) {
      abrir(true)
      responder(`Não entendi a questão ${numero}.`, q.comentario, q.dispositivo || bloco.lei.artigo)
    },
  }
}
