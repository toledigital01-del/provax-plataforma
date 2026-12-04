import { CURSOS, cursoPorId, escolherCurso, materiasDoCurso } from '../nucleo/cursos.js'
import { carregarMateria, carregarIndice, idsDeTreino } from '../nucleo/conteudo.js'
import { progresso } from '../nucleo/armazenamento.js'
import { COBRANCA } from '../nucleo/config.js'
import { temAcesso } from '../nucleo/acesso.js'
import { esc, pct, barra, largura } from '../nucleo/ui.js'

const disponiveis = (curso) => materiasDoCurso(curso).filter((m) => m.id)

/** Entrada da plataforma: o aluno escolhe o concurso. */
export async function telaCursos(raiz) {
  const cartao = (c) => {
    const total = materiasDoCurso(c).length
    const prontas = disponiveis(c)
    const tem = total > 1 ? `${total} disciplinas${c.taf ? ' e o treino do TAF' : ''}. Disponível agora: ${prontas.map((m) => esc(m.nome)).join(', ')}.` : `${c.taf ? 'Inclui o treino do TAF.' : ''}`
    return `
      <a class="curso-cartao" href="#/curso/${c.id}">
        <span class="curso-sigla" aria-hidden="true">${esc(c.selo)}</span>
        <span class="curso-txt">
          <strong>${esc(c.titulo)}</strong>
          <span>${esc(c.descricao)} ${tem}</span>
        </span>
        <span class="trecho-botao">Entrar no curso</span>
      </a>`
  }
  raiz.innerHTML = `
    <header class="ini-cab">
      <h2>Escolha o seu curso</h2>
      <p>Cada curso reúne as disciplinas, as ferramentas de estudo e o seu progresso.</p>
    </header>
    <div class="cursos-lista">${CURSOS.map(cartao).join('')}</div>
    <p class="mini">Novos cursos aparecem aqui quando estiverem prontos.</p>`
  largura(raiz, true)
}

/** A página do curso: todas as disciplinas do edital, por bloco, e o TAF. */
export async function telaCurso(raiz, id) {
  const curso = cursoPorId(id)
  if (!curso) {
    raiz.innerHTML = '<p>Curso não encontrado.</p><a class="botao" href="#/cursos">Ver os cursos</a>'
    return
  }
  escolherCurso(curso.id)
  const p = progresso()

  // situação de cada disciplina publicada
  const dados = new Map()
  for (const m of disponiveis(curso)) {
    const materia = await carregarMateria(m.id)
    const indice = await carregarIndice(m.id)
    const treino = Object.keys(indice.aulas).flatMap((a) => idsDeTreino(indice, a))
    dados.set(m.id, { aulas: materia.aulas.length, total: treino.length, feitas: treino.filter((q) => p.respostas[q]).length })
  }
  const milhar = (n) => n.toLocaleString('pt-BR')

  const destaque = curso.blocos
    .flatMap((b) => b.materias.filter((m) => m.id).map((m) => ({ ...m, bloco: b })))
    .map((m) => {
      const d = dados.get(m.id)
      return `
        <a class="trecho materia-pronta" href="#/materia/${m.id}">
          <span class="trecho-rotulo">${m.bloco.nome ? `${esc(m.bloco.nome)} da prova, ${m.bloco.questoes} questões. ` : ''}Disponível agora.</span>
          <h3>${esc(m.nome)}</h3>
          ${barra(d.feitas, d.total, 'Questões feitas')}
          <span class="trecho-onde">${d.aulas} aulas. ${milhar(d.feitas)} de ${milhar(d.total)} questões feitas (${pct(d.feitas, d.total)}%).</span>
          <span class="trecho-botao">Abrir disciplina</span>
        </a>`
    })
    .join('')

  // os blocos que ainda não têm nenhuma disciplina publicada ficam lado a lado, com a mesma altura
  const linhaMateria = (m) =>
    m.id
      ? `<a class="linha linha-edital" href="#/materia/${m.id}"><strong>${esc(m.nome)}</strong><span class="linha-fim">Abrir</span></a>`
      : `<div class="linha linha-edital em-preparo"><span>${esc(m.nome)}</span></div>`
  const blocos = curso.blocos
    .filter((b) => b.materias.some((m) => !m.id))
    .map((b) => {
      const falta = b.materias.every((m) => !m.id)
      return `
        <section class="ini-col">
          <h3 class="ini-h">${esc(b.nome)}</h3>
          <p class="bloco-nota">${b.questoes} questões na prova.${falta ? ' Disciplinas em preparação.' : ''}</p>
          <div class="linhas">${b.materias.map(linhaMateria).join('')}</div>
        </section>`
    })
    .join('')

  const taf = curso.taf
    ? `<h3 class="ini-h">Prova física</h3>
       <a class="taf-faixa" href="#/taf">
         <span class="curso-txt"><strong>Treino do TAF</strong><span>${COBRANCA && !temAcesso() ? 'Grátis para testar: veja a sua nota nos 5 testes.' : 'Plano de treino, cronômetros e histórico dos 5 testes.'}</span></span>
         <span class="botao">Abrir o treino</span>
       </a>`
    : ''

  raiz.innerHTML = `
    <header class="ini-cab">
      <h2>${esc(curso.nome)}</h2>
      <p>${esc(curso.apresentacao)} <a href="#/cursos">Trocar de curso</a></p>
    </header>
    ${destaque}
    ${blocos ? `<div class="ini-dupla edital-dupla">${blocos}</div>` : ''}
    ${taf}`
  largura(raiz, true)
}
