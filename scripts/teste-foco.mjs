// Testes do painel Onde focar (regra pura): node scripts/teste-foco.mjs
import { ondeFocar, pesosDaMateria } from '../src/nucleo/foco.js'
let falhas = 0
const ok = (nome, cond, extra = '') => { if (!cond) { falhas++; console.log('FALHOU:', nome, extra) } else console.log('ok    ', nome) }
const mk = (id, pesos, incs) => {
  const materia = { id, nome: id.toUpperCase(), modulos: [{ aulas: pesos.map((p, i) => ({ id: `aula-0${i + 1}`, peso: p })) }] }
  const indice = { aulas: {} }
  pesos.forEach((_, a) => (indice.aulas[`aula-0${a + 1}`] = { numero: a + 1, blocos: incs.map((inc, b) => ({ id: `${id}-a${a + 1}b${b + 1}`, titulo: `${id} A${a + 1} T${b + 1}`, inc, qs: [1, 2, 3, 4, 5].map((q) => `${id}-${a + 1}-${b + 1}-${q}`) })) }))
  return { materia, indice }
}
const A = mk('ctb', [5, 2], ['alta', 'baixa'])
const B = mk('penal', [3], ['media', 'alta'])
const r = (ok) => ({ tentativas: 1, ok, acertos: ok ? 1 : 0, erros: ok ? 0 : 1, ultima: 1 })
const respostas = {}
// CTB aula 1 (peso 5) tópico 1 (alta): 2 erros de 4
;[false, false, true, true].forEach((v, i) => (respostas[`ctb-1-1-${i + 1}`] = r(v)))
// CTB aula 2 (peso 2) tópico 2 (baixa): 2 erros de 4 — mesma taxa, peso menor
;[false, false, true, true].forEach((v, i) => (respostas[`ctb-2-2-${i + 1}`] = r(v)))
// Penal tópico 1: 1 erro de 1 (amostra pequena)
respostas['penal-1-1-1'] = r(false)
// Penal tópico 2: 1 erro em 2
;[false, true].forEach((v, i) => (respostas[`penal-1-2-${i + 1}`] = r(v)))

const f = ondeFocar({ materias: [A, B], respostas })
ok('pesos da matéria', pesosDaMateria(A.materia)['aula-01'] === 5)
ok('peso e incidência desempatam: CTB A1 T1 na frente de CTB A2 T2', f.prioridades[0].blocoId === 'ctb-a1b1' && f.prioridades.findIndex((p) => p.blocoId === 'ctb-a2b2') > 0, f.prioridades.map((p) => p.blocoId).join())
ok('1 erro em 1 não entra (precisa de 2 respondidas)', !f.prioridades.some((p) => p.blocoId === 'penal-a1b1'))
ok('penal T2 (1 de 2, alta) entra', f.prioridades.some((p) => p.blocoId === 'penal-a1b2'))
ok('não estudados de peso 5 ou alta', f.naoEstudados.every((t) => t.peso >= 5 || t.inc === 'alta') && f.naoEstudados.some((t) => t.blocoId === 'ctb-a1b2'))
ok('no máximo 2 não estudados por matéria', Object.values(f.naoEstudados.reduce((c, t) => ((c[t.materiaId] = (c[t.materiaId] || 0) + 1), c), {})).every((n) => n <= 2))
const ctb = f.porMateria.find((m) => m.id === 'ctb')
ok('resumo por matéria: 8 feitas, 50% de acerto, 2 fracos', ctb.feitas === 8 && ctb.acerto === 0.5 && ctb.fracos === 2, JSON.stringify(ctb))
const vazio = ondeFocar({ materias: [A], respostas: {} })
ok('sem respostas: sem prioridades, acerto nulo', vazio.prioridades.length === 0 && vazio.porMateria[0].acerto === null)
const bloq = ondeFocar({ materias: [A], respostas, liberada: (a) => a === 'aula-02' })
ok('aula bloqueada fica de fora', bloq.prioridades.every((p) => p.aulaId === 'aula-02'))
console.log(falhas ? `\n${falhas} FALHA(S)` : '\nTODOS OS TESTES PASSARAM')
process.exit(falhas ? 1 : 0)
