// Onde focar: cruza onde o aluno erra com o que mais cai na prova. Função pura, sem IA (tudo no aparelho).
// Prioridade de um tópico = taxa de erro ajustada × peso da aula no edital × incidência do tópico.
//   - taxa ajustada = erradas / (feitas + 1): poucos acertos/erros pesam menos que muitos (1 erro em 1 não é 100%).
//   - peso da aula (1 a 5, do materia.json): 0,7 a 1,1.
//   - incidência do tópico (alta/média/baixa, da aula): 1,2 / 1,0 / 0,8.
// Também aponta os tópicos que ainda nem foram estudados e caem muito (aula de peso 5 ou tópico de incidência alta).
import { desempenhoPorTopico } from './treino.js'

const FATOR_INC = { alta: 1.2, media: 1, baixa: 0.8 }
const fatorPeso = (peso) => 0.6 + 0.1 * Math.min(5, Math.max(1, peso || 3))
export const ROTULO_INC = { alta: 'Cai muito', media: 'Cai bastante', baixa: 'Cai pouco' }

/** Peso (1 a 5) de cada aula da trilha: aulaId -> peso. */
export const pesosDaMateria = (materia) => Object.fromEntries((materia.modulos || []).flatMap((m) => m.aulas || []).map((a) => [a.id, a.peso]))

/**
 * Para cada matéria: [{ materia: {id, nome, modulos}, indice }]. Devolve
 * { prioridades, naoEstudados, porMateria } já ordenados.
 */
export function ondeFocar({ materias, respostas = {}, lidos = {}, liberada = () => true }) {
  const prioridades = []
  const naoEstudados = []
  const porMateria = []
  for (const { materia, indice } of materias) {
    const pesos = pesosDaMateria(materia)
    const topicos = desempenhoPorTopico({ indice, respostas, lidos, liberada })
    let feitas = 0
    let erradas = 0
    let fracos = 0
    for (const t of topicos) {
      feitas += t.feitas
      erradas += t.erradas
      const peso = pesos[t.aulaId] || 3
      const base = { ...t, materiaId: materia.id, materiaNome: materia.nome, peso }
      if (t.feitas >= 2 && t.erradas > 0) {
        fracos += 1
        prioridades.push({ ...base, nota: (t.erradas / (t.feitas + 1)) * fatorPeso(peso) * (FATOR_INC[t.inc] || 1) })
      } else if (!t.comecado && (peso >= 5 || t.inc === 'alta')) {
        naoEstudados.push({ ...base, nota: fatorPeso(peso) * (FATOR_INC[t.inc] || 1) })
      }
    }
    const total = topicos.reduce((s, t) => s + t.ids.length, 0)
    porMateria.push({ id: materia.id, nome: materia.nome, feitas, acerto: feitas ? (feitas - erradas) / feitas : null, fracos, total, topicos: topicos.length, comecados: topicos.filter((t) => t.comecado).length })
  }
  prioridades.sort((a, b) => b.nota - a.nota || b.erradas - a.erradas)
  // não estudados: os mais importantes primeiro, respeitando a ordem da trilha em caso de empate
  naoEstudados.sort((a, b) => b.nota - a.nota || a.aulaNumero - b.aulaNumero || a.n - b.n)
  // no máximo 2 por matéria, para a lista não ficar toda numa disciplina só
  const conta = {}
  const naoEstudadosVariados = naoEstudados.filter((t) => (conta[t.materiaId] = (conta[t.materiaId] || 0) + 1) <= 2)
  return { prioridades, naoEstudados: naoEstudadosVariados, porMateria }
}
