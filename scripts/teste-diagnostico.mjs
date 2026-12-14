// Testes do Diagnóstico inicial (regra pura): node scripts/teste-diagnostico.mjs
import { montarDiagnostico, resultadoDiagnostico } from '../src/nucleo/diagnostico.js'
let falhas = 0
const ok = (nome, cond, extra = '') => { if (!cond) { falhas++; console.log('FALHOU:', nome, extra) } else console.log('ok    ', nome) }
const sorte = (() => { let s = 3; return () => ((s = (s * 16807) % 2147483647) / 2147483647) })()
const mk = (id, pesos) => {
  const materia = { id, nome: id, modulos: [{ aulas: pesos.map((p, i) => ({ id: `aula-0${i + 1}`, peso: p })) }] }
  const indice = { aulas: {} }
  pesos.forEach((_, a) => (indice.aulas[`aula-0${a + 1}`] = { numero: a + 1, blocos: [1, 2, 3].map((b) => ({ id: `${id}-${a}-${b}`, titulo: 't', inc: b === 1 ? 'alta' : 'baixa', qs: [1, 2, 3].map((q) => `${id}-${a}-${b}-${q}`) })) }))
  return { materia, indice }
}
const A = mk('ctb', [5, 2, 4, 3]), B = mk('penal', [3, 3])
let d = montarDiagnostico({ materias: [A, B], sorte })
ok('6 por matéria quando há tópicos', d.filter((i) => i.materiaId === 'ctb').length === 6 && d.filter((i) => i.materiaId === 'penal').length === 6)
ok('sem repetir questão', new Set(d.map((i) => i.id)).size === d.length)
ok('um tópico de cada aula antes de repetir aula', new Set(d.filter((i) => i.materiaId === 'ctb').map((i) => i.aulaId)).size === 4)
ok('ordem da trilha dentro da matéria', d.filter((i) => i.materiaId === 'ctb').every((x, k, v) => !k || v[k - 1].aulaNumero <= x.aulaNumero))
d = montarDiagnostico({ materias: [A], liberada: (a) => a === 'aula-01', sorte })
ok('só aulas liberadas (3 tópicos na aula 1)', d.length === 3 && d.every((i) => i.aulaId === 'aula-01'))
const resp = { 'ctb-0-1-1': { tentativas: 1 }, 'ctb-0-1-2': { tentativas: 1 }, 'ctb-0-1-3': { tentativas: 1 } }
d = montarDiagnostico({ materias: [A], liberada: (a) => a === 'aula-01', respostas: resp, sorte })
ok('tópico já todo respondido fica de fora', d.length === 2 && !d.some((i) => i.blocoId === 'ctb-0-1'))
const itens = [{ id: 'a', materiaId: 'm1', materiaNome: 'M1' }, { id: 'b', materiaId: 'm1', materiaNome: 'M1' }, { id: 'c', materiaId: 'm2', materiaNome: 'M2' }, { id: 'd', materiaId: 'm2', materiaNome: 'M2' }]
const r = resultadoDiagnostico(itens, { a: true, b: true, c: false, d: true })
ok('resultado: 3 de 4, começa pela M2 no erro c', r.acertos === 3 && r.total === 4 && r.comecePor.id === 'c')
ok('tudo certo: sem "comece por"', resultadoDiagnostico(itens, { a: 1, b: 1, c: 1, d: 1 }).comecePor === null)
console.log(falhas ? `\n${falhas} FALHA(S)` : '\nTODOS OS TESTES PASSARAM')
process.exit(falhas ? 1 : 0)
