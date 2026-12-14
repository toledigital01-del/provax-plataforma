// Treino inteligente: a tela. A regra (o que entra na sessão e por quê) fica em nucleo/treino.js.
import { carregarMateria, carregarIndice, questoesDasAulas } from '../nucleo/conteudo.js'
import { progresso, idsParaRevisar } from '../nucleo/armazenamento.js'
import { materiaAtual, seletorDeMateria } from '../nucleo/materia-atual.js'
import { COBRANCA } from '../nucleo/config.js'
import { temAcesso, aulaGratis } from '../nucleo/acesso.js'
import { montarTreino, desempenhoPorTopico, pontosFracos, MOTIVOS, TAMANHO_TREINO } from '../nucleo/treino.js'
import { esc, largura } from '../nucleo/ui.js'
import { desenharQuestao } from './questao.js'

const CABECALHO = `<header class="tela-cab"><h2>Treino inteligente</h2><p class="suave">O app monta ${TAMANHO_TREINO} questões pelo seu desempenho: o que venceu na revisão, os tópicos em que você mais erra, questões novas e um reforço do que você já sabe.</p></header>`

const pct = (x) => `${Math.round(x * 100)}%`
const liberadaPara = () => (aulaId) => !COBRANCA || temAcesso() || aulaGratis(aulaId)

/** Lista dos pontos fracos, com link para o tópico. */
function listaFracos(materiaId, fracos, vazio) {
  if (!fracos.length) return `<p class="suave">${vazio}</p>`
  return `<ol class="tr-fracos">${fracos
    .slice(0, 3)
    .map(
      (f) => `<li><a href="#/aula/${materiaId}/${f.aulaId}/${f.n}"><span class="tr-taxa" style="--p:${f.taxa}">${pct(f.taxa)} de erro</span><strong>${esc(f.titulo)}</strong><span class="mini">Aula ${f.aulaNumero} · ${f.erradas} de ${f.feitas} erradas na última tentativa</span></a></li>`,
    )
    .join('')}</ol>`
}

export async function telaTreino(raiz) {
  const materiaId = materiaAtual()
  const [materia, indice] = await Promise.all([carregarMateria(materiaId), carregarIndice(materiaId)])
  const p = progresso()
  const liberada = liberadaPara()
  const plano = montarTreino({ indice, respostas: p.respostas, lidos: p.lidos, revisar: idsParaRevisar(), liberada })
  const desenhar = () => telaTreino(raiz)

  largura(raiz, true)
  if (!plano.itens.length) {
    raiz.innerHTML = `<a class="voltar" href="#/">‹ Início</a>${CABECALHO}
      <div class="card vazio"><p><strong>Nada para treinar agora.</strong></p>
      <p class="suave">Você respondeu tudo o que está liberado nas últimas horas. Volte amanhã ou estude um tópico novo.</p>
      <a class="botao" href="#/materia/${materiaId}">Ir para as aulas</a></div>`
    seletorDeMateria(raiz, desenhar)
    return
  }

  const c = plano.contagem
  const partes = [
    c.revisao && `<li><strong>${c.revisao}</strong> ${MOTIVOS.revisao.toLowerCase()}</li>`,
    c.fraco && `<li><strong>${c.fraco}</strong> dos seus pontos fracos</li>`,
    c.novo && `<li><strong>${c.novo}</strong> ${c.novo === 1 ? 'nova' : 'novas'} para você</li>`,
    c.reforco && `<li><strong>${c.reforco}</strong> de reforço</li>`,
  ].filter(Boolean)

  raiz.innerHTML = `<a class="voltar" href="#/">‹ Início</a>${CABECALHO}
    <div class="tr-grade">
      <section class="card tr-hoje" aria-labelledby="t-tr-hoje">
        <h3 class="secao" id="t-tr-hoje">Seu treino agora: ${plano.itens.length} questões de ${esc(materia.nome)}</h3>
        <ul class="tr-mix">${partes.join('')}</ul>
        <button class="botao" type="button" id="tr-comecar">Começar treino</button>
        <p class="mini">As respostas entram na sua revisão e nas estatísticas, como em qualquer questão.</p>
      </section>
      <section class="card" aria-labelledby="t-tr-fracos">
        <h3 class="secao" id="t-tr-fracos">Onde você mais erra</h3>
        ${listaFracos(materiaId, plano.fracos, 'Ainda não há pontos fracos: responda questões de pelo menos dois tópicos e eles aparecem aqui.')}
        <a class="mini fo-link" href="#/foco">Ver todas as matérias em Onde focar ›</a>
      </section>
    </div>`
  seletorDeMateria(raiz, desenhar)
  raiz.querySelector('#tr-comecar').addEventListener('click', () => sessao(raiz, materiaId, plano))
}

async function sessao(raiz, materiaId, plano) {
  raiz.innerHTML = '<p class="suave carregando">Separando as questões…</p>'
  const aulas = [...new Set(plano.itens.map((i) => i.topico.aulaId))]
  const porId = new Map((await questoesDasAulas(materiaId, aulas)).map((q) => [q.id, q]))
  const fila = plano.itens.filter((i) => porId.has(i.id))
  const total = fila.length
  let pos = 0
  let acertos = 0

  const mostrar = () => {
    largura(raiz, false)
    if (pos >= total) return fim(raiz, materiaId, acertos, total)
    const item = fila[pos]
    const q = porId.get(item.id)
    raiz.innerHTML = `<a class="voltar" href="#/treino">‹ Treino</a>
      <header class="tela-cab"><h2>Treino inteligente</h2></header>
      <div class="rev-prog"><p class="rev-pos"><strong>${pos + 1}</strong> de ${total}</p></div>
      <div class="barra"><span style="--p:${(pos + 1) / total}"></span></div>
      <p class="mini rev-onde"><span class="tr-motivo tr-${item.motivo}">${MOTIVOS[item.motivo]}</span> Aula ${q.aulaNumero}, ${esc(q.blocoTitulo)}</p>
      <div id="q"></div>
      <div id="proxima" class="navegar" hidden><span></span><button class="botao" type="button">${pos + 1 === total ? 'Ver resultado' : 'Próxima'}</button></div>`
    desenharQuestao(raiz.querySelector('#q'), q, {
      numero: pos + 1,
      aoResponder: (ok) => {
        if (ok) acertos += 1
        const barra = raiz.querySelector('#proxima')
        barra.hidden = false
        barra.querySelector('button').addEventListener('click', () => {
          pos += 1
          mostrar()
          window.scrollTo({ top: 0 })
        })
      },
    })
  }
  mostrar()
}

async function fim(raiz, materiaId, acertos, total) {
  const p = progresso()
  const fracos = pontosFracos(desempenhoPorTopico({ indice: await carregarIndice(materiaId), respostas: p.respostas, lidos: p.lidos, liberada: liberadaPara() }))
  largura(raiz, true)
  raiz.innerHTML = `<a class="voltar" href="#/">‹ Início</a>
    <header class="tela-cab"><h2>Treino concluído</h2></header>
    <div class="tr-grade">
      <div class="card res-fim"><p>Você acertou <strong>${acertos}</strong> de <strong>${total}</strong>.</p>
        <p class="suave">${acertos < total ? 'O que você errou entrou na revisão e volta amanhã. Os tópicos fracos ganham mais espaço no próximo treino.' : 'Tudo certo. No próximo treino, o app puxa mais questões novas e de reforço.'}</p>
        <div class="rev-acoes"><a class="botao" href="#/treino">Treinar de novo</a><a class="botao botao-sec" href="#/">Voltar ao início</a></div>
      </div>
      <section class="card" aria-labelledby="t-tr-fim"><h3 class="secao" id="t-tr-fim">Para estudar agora</h3>
        ${listaFracos(materiaId, fracos, 'Nenhum tópico fraco por enquanto.')}
        ${fracos.length ? '<p class="mini">Abra o tópico, releia o resumo e as pegadinhas e treine de novo.</p>' : ''}
      </section>
    </div>`
}
