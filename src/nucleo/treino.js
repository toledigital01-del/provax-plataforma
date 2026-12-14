// Treino inteligente: o app escolhe as questões pelo histórico do aluno, sem IA paga (só regras, tudo no aparelho).
// A sessão mistura quatro tipos, nesta ordem de prioridade:
//   revisão  - questões erradas cujo dia de revisar chegou (a mesma agenda da aba Revisão);
//   fraco    - questões dos tópicos onde ele mais erra (taxa de erro da última resposta de cada questão);
//   novo     - questões ainda não respondidas dos tópicos que ele já começou e, depois, do próximo tópico da trilha;
//   reforço  - questões acertadas há mais tempo, para não esquecer.
// Nada respondido nas últimas 20 horas volta (a não ser pela revisão). Função pura: a tela passa os dados e a sorte.

export const TAMANHO_TREINO = 15
const HORA = 3600000
const DESCANSO = 20 * HORA
const MAX_REVISAO = 0.4 // até 40% da sessão em revisão
const MAX_FRACO = 0.4 // até 40% nos pontos fracos
const MIN_FEITAS_FRACO = 2 // um tópico só conta como fraco com pelo menos 2 questões respondidas

export const MOTIVOS = {
  revisao: 'Revisão do dia',
  fraco: 'Ponto fraco',
  novo: 'Nova para você',
  reforco: 'Reforço',
}

/** Blocos (tópicos) das aulas liberadas, na ordem da trilha, com o desempenho do aluno em cada um. */
export function desempenhoPorTopico({ indice, respostas = {}, lidos = {}, liberada = () => true }) {
  const lista = []
  const aulas = Object.entries(indice.aulas || {}).sort((a, b) => (a[1].numero || 0) - (b[1].numero || 0))
  for (const [aulaId, aula] of aulas) {
    if (!liberada(aulaId)) continue
    aula.blocos.forEach((b, i) => {
      const ids = b.qt || b.qs || []
      let feitas = 0
      let erradas = 0
      for (const id of ids) {
        const r = respostas[id]
        if (!r || !r.tentativas) continue
        feitas += 1
        if (r.ok === false) erradas += 1
      }
      lista.push({ aulaId, aulaNumero: aula.numero, n: i + 1, blocoId: b.id, titulo: b.titulo, inc: b.inc || null, ids, feitas, erradas, taxa: feitas ? erradas / feitas : 0, comecado: feitas > 0 || Boolean(lidos[b.id]) })
    })
  }
  return lista
}

/** Os tópicos onde o aluno mais erra (com pelo menos 2 respondidas e 1 erro), do pior para o melhor. */
export const pontosFracos = (topicos) =>
  topicos
    .filter((t) => t.feitas >= MIN_FEITAS_FRACO && t.erradas > 0)
    .sort((a, b) => b.taxa - a.taxa || b.erradas - a.erradas || a.aulaNumero - b.aulaNumero || a.n - b.n)

const embaralhar = (v, sorte) => {
  const a = [...v]
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(sorte() * (i + 1))
    ;[a[i], a[j]] = [a[j], a[i]]
  }
  return a
}

/**
 * Monta a sessão. Devolve { itens: [{ id, motivo, topico }], fracos, contagem }.
 * `revisar`: ids da revisão já vencidos (de qualquer matéria; aqui só entram os desta). `sorte`: função 0..1.
 */
export function montarTreino({ indice, respostas = {}, lidos = {}, revisar = [], liberada = () => true, agora = Date.now(), tamanho = TAMANHO_TREINO, sorte = Math.random }) {
  const topicos = desempenhoPorTopico({ indice, respostas, lidos, liberada })
  const topicoDe = new Map()
  for (const t of topicos) for (const id of t.ids) topicoDe.set(id, t)
  const usados = new Set()
  const itens = []
  const por = (motivo) => itens.filter((i) => i.motivo === motivo).length
  const pegar = (id, motivo) => {
    if (usados.has(id) || itens.length >= tamanho) return false
    usados.add(id)
    itens.push({ id, motivo, topico: topicoDe.get(id) })
    return true
  }
  const descansou = (id) => {
    const r = respostas[id]
    return !r || !r.ultima || agora - r.ultima >= DESCANSO
  }
  const naoFeita = (id) => !respostas[id]?.tentativas

  // 1) revisão vencida desta matéria (as mais atrasadas primeiro, como vieram)
  const limiteRev = Math.round(tamanho * MAX_REVISAO)
  for (const id of revisar) {
    if (por('revisao') >= limiteRev) break
    if (topicoDe.has(id)) pegar(id, 'revisao')
  }

  // 2) pontos fracos: um tópico de cada vez (rodízio), primeiro as não feitas, depois as erradas, depois as acertadas há tempo
  const fracos = pontosFracos(topicos)
  const limiteFraco = Math.round(tamanho * MAX_FRACO)
  const filas = fracos.slice(0, 4).map((t) => {
    const nao = embaralhar(t.ids.filter(naoFeita), sorte)
    const erradas = embaralhar(t.ids.filter((id) => respostas[id]?.ok === false && !respostas[id]?.dominada && descansou(id)), sorte)
    const certas = t.ids.filter((id) => respostas[id]?.ok === true && !respostas[id]?.dominada && descansou(id)).sort((a, b) => (respostas[a].ultima || 0) - (respostas[b].ultima || 0))
    return [...nao, ...erradas, ...certas]
  })
  let andou = true
  while (por('fraco') < limiteFraco && andou) {
    andou = false
    for (const f of filas) {
      while (f.length && usados.has(f[0])) f.shift()
      if (f.length && por('fraco') < limiteFraco && pegar(f.shift(), 'fraco')) andou = true
    }
  }

  // 3) novas: dos tópicos já começados e, depois, dos próximos tópicos da trilha (no máximo 2 tópicos novos por sessão)
  const comecados = topicos.filter((t) => t.comecado)
  const proximos = topicos.filter((t) => !t.comecado).slice(0, 2)
  for (const grupo of [comecados, proximos]) {
    const fila = embaralhar(grupo.flatMap((t) => t.ids.filter(naoFeita)), sorte)
    for (const id of fila) if (!pegar(id, 'novo') && itens.length >= tamanho) break
  }

  // 4) reforço: acertadas há mais tempo, que não estão dominadas
  const reforco = topicos
    .flatMap((t) => t.ids)
    .filter((id) => respostas[id]?.ok === true && !respostas[id]?.dominada && descansou(id))
    .sort((a, b) => (respostas[a].ultima || 0) - (respostas[b].ultima || 0))
  for (const id of reforco) if (!pegar(id, 'reforco') && itens.length >= tamanho) break

  // intercala os tipos para a sessão não ficar em blocos; a revisão abre
  const grupos = ['revisao', 'fraco', 'novo', 'reforco'].map((m) => itens.filter((i) => i.motivo === m))
  const ordem = []
  while (grupos.some((g) => g.length)) for (const g of grupos) if (g.length) ordem.push(g.shift())

  const contagem = { revisao: 0, fraco: 0, novo: 0, reforco: 0 }
  for (const i of ordem) contagem[i.motivo] += 1
  return { itens: ordem, fracos, contagem, topicos }
}
