// Testes do Treino inteligente (regra pura, sem tela): node scripts/teste-treino.mjs
import { montarTreino, pontosFracos, desempenhoPorTopico, TAMANHO_TREINO } from '../src/nucleo/treino.js'
let falhas = 0
const ok = (nome, cond, extra = '') => { if (!cond) { falhas++; console.log('FALHOU:', nome, extra) } else console.log('ok    ', nome) }
const sorte = (() => { let s = 7; return () => ((s = (s * 16807) % 2147483647) / 2147483647) })()
const AGORA = Date.UTC(2026, 11, 11, 15)
const H = 3600000
// 2 aulas x 3 tópicos x 6 questões
const indice = { aulas: {} }
for (const a of [1, 2]) indice.aulas[`aula-0${a}`] = { numero: a, blocos: [1, 2, 3].map((b) => ({ id: `a${a}-b${b}`, titulo: `Aula ${a} tópico ${b}`, qs: [1, 2, 3, 4, 5, 6].map((q) => `a${a}b${b}q${q}`) })) }
const resp = (ok, horasAtras) => ({ tentativas: 1, acertos: ok ? 1 : 0, erros: ok ? 0 : 1, ok, ultima: AGORA - horasAtras * H })

// 1) aluno novo: só questões novas, dos dois primeiros tópicos da trilha
let t = montarTreino({ indice, agora: AGORA, sorte })
ok('novo: 12 questões dos 2 primeiros tópicos', t.itens.length === 12 && t.itens.every((i) => i.motivo === 'novo' && ['a1-b1', 'a1-b2'].includes(i.topico.blocoId)), JSON.stringify(t.contagem))
ok('novo: sem pontos fracos', t.fracos.length === 0)

// 2) aluno com histórico
const respostas = {}
for (let q = 1; q <= 6; q++) respostas[`a1b1q${q}`] = resp(true, 72) // tópico 1: tudo certo há 3 dias
for (let q = 1; q <= 4; q++) respostas[`a1b2q${q}`] = resp(q > 3, 48) // tópico 2: 3 erros de 4
respostas['a1b3q1'] = resp(false, 2) // tópico 3: 1 erro de 2, respondido há 2h
respostas['a1b3q2'] = resp(true, 2)
const revisar = ['a1b2q1', 'a1b2q2', 'x-outra-materia']
t = montarTreino({ indice, respostas, lidos: { 'a1-b3': 1 }, revisar, agora: AGORA, sorte })
const ids = t.itens.map((i) => i.id)
ok('tamanho padrão', t.itens.length === TAMANHO_TREINO, String(t.itens.length))
ok('sem repetição', new Set(ids).size === ids.length)
ok('revisão vencida entra primeiro', t.itens[0].motivo === 'revisao' && t.contagem.revisao === 2)
ok('revisão de outra matéria fica de fora', !ids.includes('x-outra-materia'))
ok('pior tópico é o fraco nº 1', t.fracos[0].blocoId === 'a1-b2' && Math.abs(t.fracos[0].taxa - 0.75) < 1e-9)
ok('tópico com 1 de 2 erros também é fraco', t.fracos.some((f) => f.blocoId === 'a1-b3'))
ok('tópico todo certo não é fraco', !t.fracos.some((f) => f.blocoId === 'a1-b1'))
ok('pontos fracos até 40%', t.contagem.fraco <= Math.round(TAMANHO_TREINO * 0.4) && t.contagem.fraco > 0, JSON.stringify(t.contagem))
ok('respondida há 2h não volta', !ids.includes('a1b3q1') && !ids.includes('a1b3q2'))
ok('fracos começam pelas não feitas', ids.includes('a1b2q5') && ids.includes('a1b2q6'))

// 3) liberada: aula 2 bloqueada não entra
t = montarTreino({ indice, respostas, revisar, liberada: (a) => a === 'aula-01', agora: AGORA, sorte, tamanho: 40 })
ok('aula bloqueada fica de fora', t.itens.every((i) => i.topico.aulaId === 'aula-01'))

// 4) dominada não volta no reforço
const r2 = { ...respostas, a1b1q1: { ...resp(true, 500), dominada: true } }
t = montarTreino({ indice, respostas: r2, agora: AGORA, sorte, tamanho: 60 })
ok('dominada não volta', !t.itens.some((i) => i.id === 'a1b1q1'))
ok('reforço pega acertadas antigas', t.contagem.reforco > 0)

// 5) desempenho por tópico
const d = desempenhoPorTopico({ indice, respostas })
ok('desempenho: 6 tópicos, taxa do 2º = 75%', d.length === 6 && d[1].feitas === 4 && d[1].erradas === 3)
ok('pontosFracos ordena', pontosFracos(d).map((x) => x.blocoId).join() === 'a1-b2,a1-b3')

console.log(falhas ? `\n${falhas} FALHA(S)` : '\nTODOS OS TESTES PASSARAM')
process.exit(falhas ? 1 : 0)
