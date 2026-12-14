// Diagnóstico inicial: um teste curto que passa por todas as matérias do curso e mostra o ponto de partida.
// Escolhe 1 questão por tópico, dando preferência às aulas de maior peso no edital e aos tópicos que "caem muito",
// espalhando pelas aulas liberadas. Função pura (a tela passa os dados e a sorte); sem IA, tudo no aparelho.
import { pesosDaMateria } from './foco.js'

export const POR_MATERIA = 6
const CHAVE = 'pxlt.diagnostico'
const PESO_INC = { alta: 2, media: 1, baixa: 0 }

/** Monta a lista do diagnóstico: [{ id, materiaId, materiaNome, aulaId, blocoId, titulo }]. */
export function montarDiagnostico({ materias, respostas = {}, liberada = () => true, porMateria = POR_MATERIA, sorte = Math.random }) {
  const itens = []
  for (const { materia, indice } of materias) {
    const pesos = pesosDaMateria(materia)
    const topicos = []
    for (const [aulaId, aula] of Object.entries(indice.aulas || {})) {
      if (!liberada(aulaId)) continue
      aula.blocos.forEach((b, i) => {
        const ids = (b.qt || b.qs || []).filter((id) => !respostas[id]?.tentativas)
        if (ids.length) topicos.push({ aulaId, aulaNumero: aula.numero, blocoId: b.id, n: i + 1, titulo: b.titulo, ids, nota: (pesos[aulaId] || 3) + (PESO_INC[b.inc] ?? 1) + sorte() })
      })
    }
    topicos.sort((a, b) => b.nota - a.nota)
    // primeiro um tópico por aula (variedade), depois completa com os restantes
    const escolhidos = []
    const aulasUsadas = new Set()
    for (const t of topicos) if (escolhidos.length < porMateria && !aulasUsadas.has(t.aulaId)) escolhidos.push(t) && aulasUsadas.add(t.aulaId)
    for (const t of topicos) if (escolhidos.length < porMateria && !escolhidos.includes(t)) escolhidos.push(t)
    escolhidos.sort((a, b) => a.aulaNumero - b.aulaNumero)
    for (const t of escolhidos) itens.push({ id: t.ids[Math.floor(sorte() * t.ids.length)], materiaId: materia.id, materiaNome: materia.nome, aulaId: t.aulaId, aulaNumero: t.aulaNumero, blocoId: t.blocoId, n: t.n, titulo: t.titulo })
  }
  return itens
}

/** Resultado por matéria e o primeiro tópico errado da matéria com menos acerto (onde começar). */
export function resultadoDiagnostico(itens, acertou) {
  const por = new Map()
  for (const i of itens) {
    const m = por.get(i.materiaId) || { id: i.materiaId, nome: i.materiaNome, total: 0, acertos: 0, erros: [] }
    m.total += 1
    if (acertou[i.id]) m.acertos += 1
    else m.erros.push(i)
    por.set(i.materiaId, m)
  }
  const materias = [...por.values()].map((m) => ({ ...m, taxa: m.total ? m.acertos / m.total : 0 }))
  const pior = [...materias].sort((a, b) => a.taxa - b.taxa)[0]
  return { materias, comecePor: pior?.erros[0] || null, acertos: materias.reduce((s, m) => s + m.acertos, 0), total: itens.length }
}

export const diagnosticoFeito = () => {
  try {
    return JSON.parse(localStorage.getItem(CHAVE) || 'null')
  } catch {
    return null
  }
}
export const marcarDiagnostico = (resumo) => {
  try {
    localStorage.setItem(CHAVE, JSON.stringify({ em: Date.now(), ...resumo }))
  } catch {}
}
