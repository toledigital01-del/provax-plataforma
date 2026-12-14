import { listarMaterias, carregarMateria, carregarIndice, idsDaAula, idsDeTreino } from '../nucleo/conteudo.js'
import { progresso, idsParaRevisar, sequenciaDeDias, lerPlano } from '../nucleo/armazenamento.js'
import { esc, pct, barra, largura } from '../nucleo/ui.js'
import { resumoDeHoje } from './cartoes.js'
import { temSessao } from '../nucleo/nuvem.js'
import { COBRANCA } from '../nucleo/config.js'
import { temAcesso, aulaGratis } from '../nucleo/acesso.js'
import { avisoAssinatura } from './assinar.js'
import { faixaTeste } from './teste.js'
import { situacaoDoPlano } from './plano.js'
import { contarEpisodios } from './podcast.js'
import { situacaoDoDia } from './hoje.js'
import { totalNoCaderno } from './caderno.js'
import { iconeGrupo } from '../nucleo/capas.js'
import { carregarEpisodios, episodiosDaAula } from '../nucleo/podcast.js'
import { cursoEscolhido, materiasDoCurso, CURSOS } from '../nucleo/cursos.js'
import { materiaAtual, lembrarMateria } from '../nucleo/materia-atual.js'
import { diagnosticoFeito } from '../nucleo/diagnostico.js'

/** O trecho atual: o bloco aberto por último, ou o seguinte se ele já foi todo respondido. Cada faixa é um bloco da aula. */
function cartaoContinuar(materia, indice, p) {
  const ordem = []
  for (const a of materia.aulas) {
    const ia = indice.aulas[a.id]
    ia?.blocos.forEach((bloco, i) => ordem.push({ aulaId: a.id, n: i + 1, numeroAula: ia.numero, total: ia.blocos.length, bloco }))
  }
  if (!ordem.length) return ''
  const u = p.ultimo
  const pos = u && u.materia === materia.id ? ordem.findIndex((x) => x.aulaId === u.aula && x.n === u.bloco) : -1
  const treino = (bloco) => bloco.qt || bloco.qs || []
  const completo = (bloco) => treino(bloco).length > 0 && treino(bloco).every((id) => p.respostas[id])
  let alvo = ordem[pos >= 0 ? pos : 0]
  let rotulo = pos >= 0 ? 'Continue de onde parou' : 'Comece por aqui'
  if (pos >= 0 && completo(alvo.bloco) && pos < ordem.length - 1) {
    alvo = ordem[pos + 1]
    rotulo = 'Próximo tópico'
  }
  const feitas = treino(alvo.bloco).filter((id) => p.respostas[id]).length
  const estrada = indice.aulas[alvo.aulaId].blocos
    .map((b, i) => `<i class="${i + 1 === alvo.n ? 'aqui' : p.lidos[b.id] || completo(b) ? 'feito' : ''}"></i>`)
    .join('')
  return `
    <a class="trecho" href="#/aula/${materia.id}/${alvo.aulaId}/${alvo.n}">
      <span class="trecho-rotulo">${rotulo} em ${esc(materia.nome)}</span>
      <h3>${esc(alvo.bloco.titulo)}</h3>
      <span class="estrada" aria-hidden="true">${estrada}</span>
      <span class="trecho-onde">Aula ${alvo.numeroAula}, tópico ${alvo.n} de ${alvo.total}. ${feitas} de ${treino(alvo.bloco).length} questões feitas.</span>
      <span class="trecho-botao">${pos >= 0 ? 'Continuar' : 'Começar'}</span>
    </a>`
}

const ICONES = {
  plano: '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
  simulado: '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>',
  cartoes: '<rect x="3" y="7" width="14" height="12" rx="2"/><path d="M7 3h13a1 1 0 0 1 1 1v11"/>',
  radar: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
  stats: '<path d="M4 20V10M10 20V4M16 20v-8M2 20h20"/>',
  busca: '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
  tabela: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M9 4v16"/>',
  caderno: '<path d="M6 3h12a1 1 0 0 1 1 1v17l-7-4-7 4V4a1 1 0 0 1 1-1z"/>',
  livro: '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5M9 7h6"/>',
  podcast: '<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="2.5" y="13" width="4" height="7" rx="2"/><rect x="17.5" y="13" width="4" height="7" rx="2"/>',
  alvo: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
  revisar: '<path d="M3 12a9 9 0 0 1 15.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.2L3 16M3 21v-5h5"/>',
}

const icone = (nome) =>
  `<span class="linha-ico" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${ICONES[nome]}</svg></span>`

/** Uma linha de lista: ícone, nome, detalhe e, à direita, um número ou estado. */
const linha = (href, nome, titulo, texto, fim = '', pendente = false) =>
  `<a class="linha" href="${href}">${icone(nome)}<span class="linha-txt"><strong>${titulo}</strong><span>${texto}</span></span><span class="linha-fim${pendente ? ' pendente' : ''}">${fim || '<span aria-hidden="true">›</span>'}</span></a>`

/** As ferramentas em grade, na ordem do método: ouvir, estudar, treinar, revisar e planejar. O TAF fica no menu. */
function ferramentas({ nEpisodios }) {
  const noCaderno = totalNoCaderno()
  const item = (href, nome, titulo, texto) => `<a class="ferr" href="${href}">${icone(nome)}<strong>${titulo}</strong><span>${texto}</span></a>`
  return `<div class="ferr-grade">${[
    nEpisodios ? item('#/podcast', 'podcast', 'Podcast', `${nEpisodios} episódios, uma conversa por aula`) : '',
    item(`#/radar/${materiaAtual()}`, 'radar', 'Radar da prova', 'O que mais cai e as pegadinhas'),
    item('#/busca', 'busca', 'Buscar na lei', 'Ache o trecho exato do texto'),
    item('#/treino', 'alvo', 'Treino inteligente', 'Questões escolhidas pelo seu desempenho'),
    item('#/diagnostico', 'radar', 'Diagnóstico', 'Seu ponto de partida em todas as matérias'),
    item('#/foco', 'stats', 'Onde focar', 'O que estudar primeiro, em todas as matérias'),
    item('#/simulado', 'simulado', 'Simulado', 'No estilo da banca, com cronômetro'),
    item('#/infracoes', 'tabela', 'Tabela de infrações', 'Gravidade, multa e medida'),
    item('#/cartoes', 'cartoes', 'Flashcards', 'Números, prazos e resumos'),
    item('#/caderno', 'caderno', 'Meu caderno', noCaderno ? `${noCaderno} ${noCaderno === 1 ? 'item guardado ou anotado' : 'itens guardados ou anotados'}` : 'Questões guardadas e anotações'),
    item('#/plano', 'plano', 'Plano de estudos', 'A meta por dia até a data da prova'),
  ].join('')}</div>`
}

/** O destaque do estudo adaptativo: diagnóstico (até ser feito), treino do dia e onde focar. */
function destaqueAdaptativo() {
  const feito = diagnosticoFeito()
  return `<section class="adaptativo" aria-labelledby="t-adapta">
    <div><h3 id="t-adapta">O app aprende onde você erra e monta o seu treino</h3>
    <p>${feito ? 'Treino do dia, seus pontos fracos e revisão no momento certo.' : 'Comece pelo diagnóstico: um teste curto em todas as disciplinas mostra o seu ponto de partida.'}</p></div>
    <div class="adapta-acoes">
      <a class="botao" href="${feito ? '#/treino' : '#/diagnostico'}">${feito ? 'Treinar agora' : 'Fazer o diagnóstico'}</a>
      ${feito ? '<a class="botao botao-sec" href="#/foco">Onde focar</a>' : '<a class="botao botao-sec" href="#/treino">Treino inteligente</a><a class="adapta-link" href="#/foco">Onde focar ›</a>'}
    </div>
  </section>`
}

/** A lista "Para hoje": o que pede ação agora, numa superfície só. */
function paraHoje({ erros, cartoes, situacao, temPlano }) {
  const dia = situacaoDoDia()
  const linhas = [
    linha('#/hoje', 'plano', 'Questão do dia', dia.fim ? `Feita hoje: ${dia.acertos} de ${dia.total} certas` : '3 questões rápidas, uns 2 minutos', dia.fim ? 'Feita' : `${dia.feitas} de ${dia.total}`),
    linha('#/revisao', 'revisar', 'Revisão de erros', erros ? 'Questões que você errou e vencem hoje' : 'O que você errar volta no dia certo', erros ? String(erros) : 'Em dia', erros > 0),
  ]
  if (cartoes && (cartoes.hoje || cartoes.novos))
    linhas.push(linha('#/cartoes', 'cartoes', 'Flashcards', cartoes.hoje ? 'Para rever hoje' : `${milhar(cartoes.novos)} novos para aprender`, cartoes.hoje ? String(cartoes.hoje) : '', cartoes.hoje > 0))
  if (!temPlano) linhas.push(linha('#/plano', 'stats', 'Monte seu plano de estudos', 'Informe a data da prova e veja a meta por dia'))
  else if (situacao?.meta > 0) linhas.push(linha('#/plano', 'stats', 'Meta de hoje', 'Tópicos lidos hoje', `${situacao.feitoHoje} de ${situacao.meta}`, situacao.feitoHoje < situacao.meta))
  else linhas.push(linha('#/plano', 'stats', 'Plano de estudos', 'Ver o seu plano'))
  return `<div class="linhas">${linhas.join('')}</div>`
}

const saudacao = () => {
  const h = new Date().getHours()
  return h < 12 ? 'Bom dia!' : h < 18 ? 'Boa tarde!' : 'Boa noite!'
}
const milhar = (n) => n.toLocaleString('pt-BR')
const dataDeHoje = () => {
  const t = new Date().toLocaleDateString('pt-BR', { weekday: 'long', day: 'numeric', month: 'long' })
  return t.charAt(0).toUpperCase() + t.slice(1)
}
export async function telaInicio(raiz) {
  const doCurso = materiasDoCurso(cursoEscolhido() || CURSOS[0]).map((m) => m.id)
  const materias = (await listarMaterias()).filter((m) => doCurso.includes(m.id))
  const p = progresso()
  const erros = idsParaRevisar().length
  const cards = []
  let continuar = ''
  // números do curso e do aluno, somando todas as disciplinas
  let feitas = 0
  let acertos = 0
  let totalBlocos = 0
  let blocosLidos = 0
  for (const m of materias) {
    const materia = await carregarMateria(m.id)
    const indice = await carregarIndice(m.id)
    const todosIds = Object.keys(indice.aulas).flatMap((a) => idsDaAula(indice, a))
    if (!continuar || p.ultimo?.materia === m.id) continuar = cartaoContinuar(materia, indice, p)
    feitas += todosIds.filter((id) => p.respostas[id]).length
    acertos += todosIds.filter((id) => p.respostas[id]?.ok).length
    // o progresso da disciplina conta só as questões dos blocos (as que só caem nos simulados não travam os 100%)
    const treinoM = Object.keys(indice.aulas).flatMap((a) => idsDeTreino(indice, a))
    const feitasM = treinoM.filter((id) => p.respostas[id]).length
    for (const a of Object.values(indice.aulas)) {
      totalBlocos += a.blocos.length
      blocosLidos += a.blocos.filter((b) => p.lidos[b.id]).length
    }
    const perc = pct(feitasM, treinoM.length)
    cards.push(
      `<a class="linha linha-materia" href="#/materia/${m.id}"><span class="linha-txt"><strong>${esc(m.nome)}</strong><span>${materia.aulas.length} aulas, ${milhar(feitasM)} de ${milhar(treinoM.length)} questões feitas</span>${barra(feitasM, treinoM.length, `Questões dos tópicos feitas: ${perc}%`)}</span><span class="linha-fim">${perc}%</span></a>`,
    )
  }
  const curso = cursoEscolhido() || CURSOS[0]
  const seq = sequenciaDeDias()
  const resumoCartoes = await resumoDeHoje()
  const nEpisodios = await contarEpisodios()
  let situacao = null
  try {
    situacao = await situacaoDoPlano(p)
  } catch {
    /* o plano nunca pode impedir a tela inicial de abrir */
  }
  const numero = (valor, rotulo) => `<span><strong>${valor}</strong><small>${rotulo}</small></span>`
  raiz.innerHTML = `
    <header class="ini-cab">
      <h2>${saudacao()} Vamos estudar?</h2>
      <p>${dataDeHoje()}. Curso: ${esc(curso.titulo)}.</p>
    </header>
    ${continuar}
    ${faixaTeste()}
    ${destaqueAdaptativo()}
    <div class="ini-dupla">
      <section class="ini-col">
        <h3 class="ini-h">Para hoje</h3>
        ${paraHoje({ erros, cartoes: resumoCartoes, situacao, temPlano: Boolean(lerPlano()) })}
      </section>
      <section class="ini-col">
        <h3 class="ini-h">Disciplinas</h3>
        <div class="linhas">${cards.join('')}${materiasDoCurso(curso).length > 1 ? linha(`#/curso/${curso.id}`, 'livro', 'Todas as disciplinas do edital', `${materiasDoCurso(curso).length} disciplinas da prova, por bloco`) : linha(`#/curso/${curso.id}`, 'livro', 'Página do curso', 'A disciplina e o treino do TAF')}</div>
        <h3 class="ini-h">Seu desempenho</h3>
        <a class="linhas numeros" href="#/estatisticas" aria-label="Ver estatísticas completas">
          ${numero(milhar(feitas), 'respondidas')}
          ${numero(feitas >= 10 ? pct(acertos, feitas) + '%' : '–', 'de acerto')}
          ${numero(seq, seq === 1 ? 'dia seguido' : 'dias seguidos')}
          ${numero(pct(blocosLidos, totalBlocos) + '%', 'do curso')}
        </a>
      </section>
    </div>
    <h3 class="ini-h">Ferramentas</h3>
    ${ferramentas({ nEpisodios })}
    ${temSessao() ? '' : `<div class="linhas ini-conta">${linha('#/conta', 'livro', 'Salve seu progresso', 'Crie uma conta grátis e continue em qualquer aparelho')}</div>`}`
  largura(raiz, true)
}

const normaliza = (t) => String(t || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')

/** Explicação do curso para o aluno: como se divide, o que há em cada aula e bloco e o que significam os sinais. */
function comoFunciona({ modulos, aulas, blocos, ordem, aberta, orientacao, comoDivide, podcast }) {
  return `
    <details class="card como-funciona" ${aberta ? 'open' : ''}>
      <summary>Como o curso funciona</summary>
      <div class="cf">
        <h3>O método: ${podcast ? 4 : 3} passos em cada aula</h3>
        <ol>
          ${podcast ? '<li><strong>Ouça:</strong> o podcast da aula dá a visão geral em poucos minutos.</li>' : ''}
          <li><strong>Estude:</strong> tópicos curtos, um de cada vez. Leia com atenção uma vez; não precisa reler tudo.</li>
          <li><strong>Treine:</strong> responda as questões do tópico e o simulado da aula. Tentar lembrar a resposta, mesmo errando, fixa mais do que reler.</li>
          <li><strong>Revise:</strong> o que você erra volta em 1, 3, 7, 15, 30, 60 e 120 dias. Os flashcards também voltam em intervalos cada vez maiores, até cerca de 6 meses.</li>
        </ol>
        <p class="mini">Treinar com questões e revisar em intervalos são as duas técnicas de estudo que a pesquisa em educação mais apoia.</p>
        <h3>Como o curso é dividido</h3>
        <ul>
          <li><strong>${modulos} módulos:</strong> os grandes temas. ${esc(comoDivide || '')}</li>
          <li><strong>${aulas} aulas:</strong> cada módulo tem várias aulas.</li>
          <li><strong>${blocos} tópicos:</strong> cada aula é dividida em partes curtas, para você estudar uma de cada vez.</li>
        </ul>
        <h3>Por onde começar</h3>
        <p>${esc(orientacao)} A etiqueta “próximo passo” mostra onde você está.</p>
        <p class="mini">${esc(ordem)}</p>
        <h3>Dentro de uma aula</h3>
        <p>Você encontra o resumo,${podcast ? ' o podcast (quase todas as aulas têm),' : ''} a lista de tópicos e, no fim, a <strong>Revisão final</strong>, com as pegadinhas e o simulado da aula.</p>
        <h3>Dentro de um tópico, nesta ordem</h3>
        <ol>
          <li><strong>Na prática:</strong> a explicação em linguagem simples.</li>
          <li><strong>Texto de lei:</strong> o artigo como está na norma.</li>
          <li><strong>Quadro-resumo:</strong> o essencial em tópicos.</li>
          <li><strong>Macete:</strong> um jeito de guardar.</li>
          <li><strong>Pegadinhas:</strong> o que a banca costuma trocar.</li>
          <li><strong>Exercícios:</strong> questões com gabarito comentado.</li>
        </ol>
        <h3>O que significam os sinais</h3>
        <ul>
          <li><strong>Cai muito, Cai bastante, Cai menos:</strong> a prioridade de cada tópico.</li>
          <li><strong>Peso de 1 a 5:</strong> quanto o assunto da aula costuma ser cobrado. É uma estimativa: 5 é o mais cobrado.</li>
          <li><strong>Questões nos tópicos:</strong> contam no progresso da aula. As que aparecem como “no simulado” só caem nos simulados.</li>
        </ul>
        <h3>Para não esquecer</h3>
        <p>A questão que você erra vai para a <strong>Revisão</strong>. A cada acerto no dia marcado, ela volta mais tarde: em 1, 3, 7, 15, 30, 60 e 120 dias. No oitavo acerto seguido, ela sai da revisão. Os <strong>flashcards</strong> nunca saem: voltam em intervalos cada vez maiores, até cerca de 6 meses. Se você informou a data da prova no plano, nada volta depois dela.</p>
      </div>
    </details>`
}

const ICO_METODO = {
  ouvir: ICONES.podcast,
  estudar: ICONES.livro,
  treinar: '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
  revisar: '<path d="M3 12a9 9 0 0 1 15.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.2L3 16M3 21v-5h5"/>',
}
const ICO_SVG = (corpo, t = 22) => `<svg viewBox="0 0 24 24" width="${t}" height="${t}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${corpo}</svg>`

/** O método do curso em 4 passos, sempre à vista: é a mesma ordem que cada aula segue. */
function metodo(podcast) {
  const passo = (n, icone, nome, texto) =>
    `<li class="mp"><span class="mp-ico" aria-hidden="true">${ICO_SVG(ICO_METODO[icone])}<b>${n}</b></span><span class="mp-txt"><strong>${nome}</strong><span class="suave">${texto}</span></span></li>`
  return `
    <section class="metodo" aria-labelledby="t-metodo">
      <h2 class="secao" id="t-metodo">Como estudar cada aula</h2>
      <ol class="metodo-passos${podcast ? '' : ' tres'}">
        ${podcast ? passo(1, 'ouvir', 'Ouça', 'O podcast dá a visão geral, em poucos minutos.') : ''}
        ${passo(podcast ? 2 : 1, 'estudar', 'Estude', 'Tópicos curtos: explicação simples, texto de lei e macete.')}
        ${passo(podcast ? 3 : 2, 'treinar', 'Treine', 'Questões em cada tópico e o simulado da aula no fim.')}
        ${passo(podcast ? 4 : 3, 'revisar', 'Revise', 'O que você erra volta em 1, 3, 7, 15, 30, 60 e 120 dias. Os flashcards também voltam em intervalos cada vez maiores.')}
      </ol>
    </section>`
}

/** "Módulo 1 — Regras da pista" vira { rotulo: "Módulo 1", nome: "Regras da pista" }. */
function partesDoModulo(titulo) {
  const m = /^(Módulo\s+\d+)\s*[—–-]\s*(.+)$/.exec(titulo)
  return m ? { rotulo: m[1], nome: m[2] } : { rotulo: '', nome: titulo }
}

export async function telaMateria(raiz, id) {
  const materia = await carregarMateria(id)
  lembrarMateria(materia.id)
  const p = progresso()
  const indice = await carregarIndice(id)
  const prontas = new Set(materia.aulas.map((a) => a.id))
  // aulas que têm podcast (o 1º passo do método); sem o índice do podcast, a lista abre do mesmo jeito
  let comPodcast = new Set()
  try {
    const eps = await carregarEpisodios(materia.pasta)
    comPodcast = new Set(materia.aulas.filter((a) => episodiosDaAula(eps, a.id).length).map((a) => a.id))
  } catch {
    /* sem podcast: nenhuma aula mostra o sinal */
  }
  // peso da aula na prova, de 1 a 5 (5 é o assunto mais cobrado)
  const seloPeso = (n) => `<span class="peso-num peso-${n}" title="Peso na prova: ${n} de 5"><span class="so-leitor">peso na prova </span><span aria-hidden="true">Peso </span><b>${n}</b><span aria-hidden="true">/5</span><span class="so-leitor"> de 5</span></span>`

  // próximo passo: primeira aula pronta que ainda não terminou (todas as questões dos blocos feitas).
  // As questões que só caem nos simulados aparecem à parte e não travam a aula em menos de 100%.
  const progressoAula = (aulaId) => {
    const todas = idsDaAula(indice, aulaId)
    const treino = idsDeTreino(indice, aulaId)
    const respondidas = todas.filter((qid) => p.respostas[qid])
    return {
      total: treino.length,
      feitas: treino.filter((qid) => p.respostas[qid]).length,
      soSimulado: todas.length - treino.length,
      respondidas: respondidas.length,
      acertos: respondidas.filter((qid) => p.respostas[qid].ok).length,
    }
  }
  const concluida = (aulaId) => {
    const pr = progressoAula(aulaId)
    return pr.total > 0 && pr.feitas >= pr.total
  }
  const proxima = materia.aulas.map((a) => a.id).find((aid) => !concluida(aid))
  const totalAulas = materia.modulos.reduce((s, m) => s + m.aulas.length, 0)
  const aulasConcluidas = materia.aulas.filter((a) => concluida(a.id)).length

  const itemAula = (a) => {
    const busca = normaliza(`aula ${a.numero} ${a.titulo} ${indice.aulas[a.id]?.busca || ''}`)
    if (!prontas.has(a.id)) {
      return `<div class="aula-item aula-linha breve" aria-disabled="true" data-busca="${esc(busca)}">
        <span class="al-num"><span class="so-leitor">Aula </span>${a.numero}</span>
        <span class="al-corpo"><span class="al-titulo">${esc(a.titulo)}</span><span class="al-meta">Em breve · ${seloPeso(a.peso)}</span></span>
      </div>`
    }
    const pr = progressoAula(a.id)
    const feita = concluida(a.id)
    const travada = COBRANCA && !temAcesso() && !aulaGratis(a.id)
    const nBlocos = indice.aulas[a.id]?.blocos.length || 0
    const etiqueta = a.id === proxima ? '<span class="tag-prox">próximo passo</span>' : feita ? '<span class="tag-prox tag-feita">feita</span>' : ''
    const meta = [
      comPodcast.has(a.id) ? `<span class="al-pod">${ICO_SVG(ICO_METODO.ouvir, 14)}Podcast</span>` : '',
      `${nBlocos} ${nBlocos === 1 ? 'tópico' : 'tópicos'}`,
      `${pr.feitas}/${pr.total} questões`,
      pr.respondidas ? `${pct(pr.acertos, pr.respondidas)}% de acerto` : '',
    ].filter(Boolean)
    return `<a class="aula-item aula-linha${a.id === proxima ? ' proxima' : ''}${feita ? ' feita' : ''}${travada ? ' travada' : ''}" href="#/aula/${id}/${a.id}" data-busca="${esc(busca)}">
      <span class="al-num"><span class="so-leitor">Aula </span>${a.numero}</span>
      <span class="al-corpo">
        <span class="al-titulo">${esc(a.titulo)}${etiqueta ? ` ${etiqueta}` : ''}${travada ? ' <span class="tag-prox tag-assinatura">assinatura</span>' : ''}</span>
        <span class="al-meta">${meta.join('<i aria-hidden="true">·</i>')}<i aria-hidden="true">·</i>${seloPeso(a.peso)}</span>
        ${pr.feitas && !feita ? barra(pr.feitas, pr.total, 'Progresso da aula') : ''}
      </span>
    </a>`
  }

  const modulos = materia.modulos
    .map((m) => {
      let corpo
      if (m.grupos?.length) {
        const porId = new Map(m.aulas.map((a) => [a.id, a]))
        corpo = m.grupos
          .map((g, gi) => {
            const aulas = g.aulas.map((aid) => porId.get(aid)).filter(Boolean)
            const feitas = aulas.reduce((s, a) => s + progressoAula(a.id).feitas, 0)
            const total = aulas.reduce((s, a) => s + progressoAula(a.id).total, 0)
            const abre = aulas.some((a) => a.id === proxima)
            return `<details class="grupo" ${abre ? 'open' : ''}>
              <summary>${iconeGrupo(gi) ? `<span class="grupo-ico" aria-hidden="true">${iconeGrupo(gi)}</span>` : ''}<span class="grupo-txt"><span class="grupo-nome">${esc(g.titulo)}</span><span class="mini">${aulas.length} aulas · ${pct(feitas, total)}% feito</span></span></summary>
              <div class="aulas-lista">${aulas.map(itemAula).join('')}</div>
            </details>`
          })
          .join('')
      } else {
        corpo = `<div class="aulas-lista">${m.aulas.map(itemAula).join('')}</div>`
      }
      const { rotulo, nome } = partesDoModulo(m.titulo)
      const nFeitas = m.aulas.filter((a) => prontas.has(a.id) && concluida(a.id)).length
      return `<section class="modulo">
        <header class="modulo-cab">
          <h3 class="modulo-titulo">${rotulo ? `<span class="modulo-rotulo">${esc(rotulo)}</span><span class="so-leitor">, </span><span aria-hidden="true"> · </span>` : ''}${esc(nome)}</h3>
          <p class="modulo-obj">${esc(m.objetivo)}</p>
          <div class="modulo-prog"><span>${nFeitas} de ${m.aulas.length} ${m.aulas.length === 1 ? 'aula' : 'aulas'}</span>${barra(nFeitas, m.aulas.length, 'Aulas concluídas do módulo')}</div>
        </header>
        ${corpo}
      </section>`
    })
    .join('')

  const totalBlocos = Object.values(indice.aulas).reduce((s, a) => s + a.blocos.length, 0)

  raiz.innerHTML = `
    <a class="voltar" href="#/curso/${(cursoEscolhido() || CURSOS[0]).id}">‹ Disciplinas</a>
    <h2 class="titulo-materia">${esc(materia.nome)}</h2>
    <div class="trilha-resumo">
      <p class="tr-linha"><span><strong>${aulasConcluidas}</strong> de ${materia.aulas.length} aulas concluídas${materia.aulas.length < totalAulas ? ` · ${totalAulas - materia.aulas.length} em breve` : ''}</span><span class="tr-pct">${pct(aulasConcluidas, materia.aulas.length)}%</span></p>
      ${barra(aulasConcluidas, materia.aulas.length, 'Aulas concluídas')}
      <p class="mini">${esc(materia.orientacao || '')}</p>
    </div>
    ${avisoAssinatura('A Aula 1 é grátis. As demais aulas fazem parte da assinatura.')}
    <div class="mat-grade">
      <div class="mat-lado">
        ${metodo(comPodcast.size > 0)}
        ${comoFunciona({ modulos: materia.modulos.length, aulas: materia.aulas.length, blocos: totalBlocos, ordem: materia.trilhaNota, aberta: false, orientacao: materia.orientacao || '', comoDivide: materia.comoDivide, podcast: comPodcast.size > 0 })}
        <a class="card card-link destaque" href="#/radar/${id}">
          <h3>Radar da prova</h3>
          <p class="suave">Edital, assuntos que mais caem e pegadinhas.</p>
        </a>
      </div>
      <div class="mat-lista">
        <h2 class="secao">Aulas</h2>
        <input id="busca" class="busca" type="search" placeholder="Buscar aula ou assunto" aria-label="Buscar aula" autocomplete="off" />
        <p id="busca-vazia" class="mini" hidden>Nenhuma aula encontrada. Tente outra palavra ou só o número da resolução.</p>
        <div id="trilha">${modulos}</div>
      </div>
    </div>`

  // busca: filtra as aulas e abre os grupos que tiverem resultado
  const campo = raiz.querySelector('#busca')
  const trilha = raiz.querySelector('#trilha')
  const aplicar = () => {
    const palavras = normaliza(campo.value).split(/\s+/).filter(Boolean)
    const itens = [...trilha.querySelectorAll('.aula-item')]
    let achou = 0
    itens.forEach((el) => {
      const ok = !palavras.length || palavras.every((w) => el.dataset.busca.includes(w))
      el.hidden = !ok
      if (ok) achou += 1
    })
    trilha.querySelectorAll('details.grupo').forEach((d) => {
      const tem = [...d.querySelectorAll('.aula-item')].some((el) => !el.hidden)
      d.hidden = !tem
      if (palavras.length && tem) d.open = true
    })
    trilha.querySelectorAll('.modulo').forEach((m) => (m.hidden = !!palavras.length && ![...m.querySelectorAll('.aula-item')].some((el) => !el.hidden)))
    raiz.querySelector('#busca-vazia').hidden = !palavras.length || achou > 0
  }
  campo.addEventListener('input', aplicar)
}
