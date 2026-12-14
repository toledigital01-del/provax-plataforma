// Diagnóstico inicial: a tela. A regra (quais questões entram) fica em nucleo/diagnostico.js.
import { carregarMateria, carregarIndice, questoesDasAulas } from '../nucleo/conteudo.js'
import { progresso } from '../nucleo/armazenamento.js'
import { materiasProntasDoCurso } from '../nucleo/materia-atual.js'
import { COBRANCA } from '../nucleo/config.js'
import { temAcesso, aulaGratis } from '../nucleo/acesso.js'
import { montarDiagnostico, resultadoDiagnostico, diagnosticoFeito, marcarDiagnostico } from '../nucleo/diagnostico.js'
import { esc, largura } from '../nucleo/ui.js'
import { desenharQuestao } from './questao.js'

const pct = (x) => `${Math.round(x * 100)}%`

export async function telaDiagnostico(raiz) {
  const liberada = (aulaId) => !COBRANCA || temAcesso() || aulaGratis(aulaId)
  const materias = await Promise.all(materiasProntasDoCurso().map(async (m) => ({ materia: await carregarMateria(m.id), indice: await carregarIndice(m.id) })))
  const itens = montarDiagnostico({ materias, respostas: progresso().respostas, liberada })
  const feito = diagnosticoFeito()
  largura(raiz, false)

  if (!itens.length) {
    raiz.innerHTML = `<a class="voltar" href="#/">‹ Início</a><header class="tela-cab"><h2>Diagnóstico</h2></header>
      <div class="card vazio"><p><strong>Você já respondeu todas as questões liberadas que entrariam no diagnóstico.</strong></p>
      <p class="suave">Veja em Onde focar o que estudar primeiro.</p><a class="botao" href="#/foco">Abrir Onde focar</a></div>`
    return
  }
  const nomes = [...new Set(itens.map((i) => i.materiaNome))]
  raiz.innerHTML = `<a class="voltar" href="#/">‹ Início</a>
    <header class="tela-cab"><h2>Diagnóstico</h2><p class="suave">Um teste curto que passa por todas as matérias do curso e mostra o seu ponto de partida.</p></header>
    <section class="card dg-intro">
      <p class="dg-num"><strong>${itens.length}</strong> questões · cerca de ${Math.max(5, Math.round(itens.length * 0.8))} minutos</p>
      <ul class="dg-mats">${nomes.map((n) => `<li>${esc(n)}</li>`).join('')}</ul>
      <p class="suave">Responda sem consultar nada: o objetivo é saber o que você já domina. As questões vêm dos tópicos que mais caem e as respostas entram nas suas estatísticas e na revisão.</p>
      ${feito ? `<p class="mini">Você fez o diagnóstico antes e acertou ${feito.acertos} de ${feito.total}. Este usa questões novas.</p>` : ''}
      <button class="botao" type="button" id="dg-comecar">Começar diagnóstico</button>
    </section>`
  raiz.querySelector('#dg-comecar').addEventListener('click', () => sessao(raiz, itens))
}

async function sessao(raiz, itens) {
  raiz.innerHTML = '<p class="suave carregando">Separando as questões…</p>'
  const porId = new Map()
  const porMateria = new Map()
  for (const i of itens) porMateria.set(i.materiaId, [...(porMateria.get(i.materiaId) || []), i.aulaId])
  for (const [m, aulas] of porMateria) for (const q of await questoesDasAulas(m, [...new Set(aulas)])) porId.set(q.id, q)
  const fila = itens.filter((i) => porId.has(i.id))
  const acertou = {}
  let pos = 0

  const mostrar = () => {
    if (pos >= fila.length) return fim(raiz, fila, acertou)
    const item = fila[pos]
    raiz.innerHTML = `<header class="tela-cab"><h2>Diagnóstico</h2></header>
      <div class="rev-prog"><p class="rev-pos"><strong>${pos + 1}</strong> de ${fila.length}</p></div>
      <div class="barra"><span style="--p:${(pos + 1) / fila.length}"></span></div>
      <p class="mini rev-onde"><span class="tr-motivo">${esc(item.materiaNome)}</span> Aula ${item.aulaNumero}, ${esc(item.titulo)}</p>
      <div id="q"></div>
      <div id="proxima" class="navegar" hidden><span></span><button class="botao" type="button">${pos + 1 === fila.length ? 'Ver resultado' : 'Próxima'}</button></div>`
    desenharQuestao(raiz.querySelector('#q'), porId.get(item.id), {
      numero: pos + 1,
      aoResponder: (ok) => {
        acertou[item.id] = ok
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

function fim(raiz, fila, acertou) {
  const r = resultadoDiagnostico(fila, acertou)
  marcarDiagnostico({ acertos: r.acertos, total: r.total })
  largura(raiz, true)
  const c = r.comecePor
  raiz.innerHTML = `<a class="voltar" href="#/">‹ Início</a>
    <header class="tela-cab"><h2>Seu ponto de partida</h2><p class="suave">Você acertou ${r.acertos} de ${r.total}. É só um retrato de hoje: ele muda rápido conforme você estuda.</p></header>
    <div class="tr-grade">
      <section class="card" aria-labelledby="t-dg-1"><h3 class="secao" id="t-dg-1">Por matéria</h3>
        <ul class="dg-res">${r.materias
          .map((m) => `<li><span><strong>${esc(m.nome)}</strong><span class="mini">${m.acertos} de ${m.total} certas</span></span><span class="dg-barra"><span style="--p:${m.taxa}"></span></span><b>${pct(m.taxa)}</b></li>`)
          .join('')}</ul></section>
      <section class="card" aria-labelledby="t-dg-2"><h3 class="secao" id="t-dg-2">Comece por aqui</h3>
        ${
          c
            ? `<p>O tópico que você errou na matéria em que foi pior:</p>
               <a class="tr-fracos-unico" href="#/aula/${c.materiaId}/${c.aulaId}/${c.n}"><strong>${esc(c.titulo)}</strong><span class="mini">${esc(c.materiaNome)} · Aula ${c.aulaNumero}</span></a>`
            : '<p>Você acertou tudo. Siga a trilha das aulas e use o Treino inteligente para manter o ritmo.</p>'
        }
        <div class="rev-acoes"><a class="botao" href="#/foco">Ver Onde focar</a><a class="botao botao-sec" href="#/treino">Treino inteligente</a></div>
      </section>
    </div>`
}
