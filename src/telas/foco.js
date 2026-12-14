// Onde focar: a tela. A regra (prioridade = erro × peso no edital) fica em nucleo/foco.js.
import { carregarMateria, carregarIndice } from '../nucleo/conteudo.js'
import { progresso } from '../nucleo/armazenamento.js'
import { materiasProntasDoCurso, lembrarMateria } from '../nucleo/materia-atual.js'
import { COBRANCA } from '../nucleo/config.js'
import { temAcesso, aulaGratis } from '../nucleo/acesso.js'
import { ondeFocar, ROTULO_INC } from '../nucleo/foco.js'
import { esc, largura } from '../nucleo/ui.js'

const pct = (x) => `${Math.round(x * 100)}%`
const selo = (t) => (t.inc && ROTULO_INC[t.inc] ? `<span class="fo-inc fo-${t.inc}">${ROTULO_INC[t.inc]}</span>` : '')

const CABECALHO = `<header class="tela-cab"><h2>Onde focar</h2><p class="suave">O app cruza onde você erra com o que mais cai na prova e mostra o que estudar primeiro, em todas as matérias do curso.</p></header>`

export async function telaFoco(raiz) {
  const liberada = (aulaId) => !COBRANCA || temAcesso() || aulaGratis(aulaId)
  const materias = await Promise.all(materiasProntasDoCurso().map(async (m) => ({ materia: await carregarMateria(m.id), indice: await carregarIndice(m.id) })))
  const p = progresso()
  const { prioridades, naoEstudados, porMateria } = ondeFocar({ materias, respostas: p.respostas, lidos: p.lidos, liberada })
  largura(raiz, true)

  const linhaTopico = (t, extra) => `<li><a href="#/aula/${t.materiaId}/${t.aulaId}/${t.n}">
      <span class="fo-topo">${extra}${selo(t)}</span>
      <strong>${esc(t.titulo)}</strong>
      <span class="mini">${esc(t.materiaNome)} · Aula ${t.aulaNumero}${t.feitas ? ` · ${t.erradas} de ${t.feitas} erradas na última tentativa` : ''}</span></a></li>`

  const prioridadesHtml = prioridades.length
    ? `<ol class="tr-fracos fo-lista">${prioridades.slice(0, 5).map((t) => linhaTopico(t, `<span class="tr-taxa">${pct(t.taxa)} de erro</span>`)).join('')}</ol>`
    : `<p class="suave">Ainda não há tópicos fracos. Eles aparecem quando você responde pelo menos 2 questões de um tópico e erra alguma.</p><a class="botao botao-sec" href="#/diagnostico">Fazer o diagnóstico</a>`

  const naoHtml = naoEstudados.length
    ? `<ol class="tr-fracos fo-lista">${naoEstudados.slice(0, 4).map((t) => linhaTopico(t, '<span class="fo-novo">Não estudado</span>')).join('')}</ol>`
    : '<p class="suave">Você já começou todos os tópicos mais importantes liberados. Bom trabalho.</p>'

  const materiasHtml = porMateria
    .map(
      (m) => `<li class="fo-mat">
        <div><strong>${esc(m.nome)}</strong>
        <span class="mini">${m.feitas ? `${m.feitas} ${m.feitas === 1 ? 'questão feita' : 'questões feitas'} · ${m.comecados} de ${m.topicos} tópicos começados` : 'Nenhuma questão feita ainda'}</span></div>
        <div class="fo-num">${m.acerto === null ? '<span class="mini">—</span>' : `<b>${pct(m.acerto)}</b><span class="mini">de acerto</span>`}</div>
        <div class="fo-num">${m.fracos ? `<b class="fo-ruim">${m.fracos}</b><span class="mini">${m.fracos === 1 ? 'tópico fraco' : 'tópicos fracos'}</span>` : '<b>0</b><span class="mini">tópicos fracos</span>'}</div>
        <button type="button" class="botao botao-sec" data-treinar="${m.id}">Treinar</button>
      </li>`,
    )
    .join('')

  raiz.innerHTML = `<a class="voltar" href="#/">‹ Início</a>${CABECALHO}
    <div class="tr-grade">
      <section class="card" aria-labelledby="t-fo-1"><h3 class="secao" id="t-fo-1">Prioridade agora</h3>
        <p class="mini">Os tópicos em que você mais erra, pesando o quanto eles caem na prova.</p>
        ${prioridadesHtml}</section>
      <section class="card" aria-labelledby="t-fo-2"><h3 class="secao" id="t-fo-2">Caem muito e você ainda não estudou</h3>
        <p class="mini">Aulas de peso máximo no edital ou tópicos que caem muito.</p>
        ${naoHtml}</section>
    </div>
    <section class="card fo-materias" aria-labelledby="t-fo-3"><h3 class="secao" id="t-fo-3">Por matéria</h3>
      <ul class="fo-lista-mat">${materiasHtml}</ul>
      <p class="mini">"Treinar" abre o Treino inteligente da matéria, com mais espaço para os seus pontos fracos.</p></section>`

  raiz.querySelectorAll('[data-treinar]').forEach((b) =>
    b.addEventListener('click', () => {
      lembrarMateria(b.dataset.treinar)
      location.hash = '#/treino'
    }),
  )
}
