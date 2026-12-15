// Confere o catálogo de cursos: toda matéria publicada tem conteúdo, e a página de entrada mostra a mesma lista e os mesmos números.
import { readFileSync, existsSync } from 'node:fs'
import assert from 'node:assert/strict'
import { CURSOS, materiasDoCurso, cursoPorId } from '../src/nucleo/cursos.js'

const ler = (c) => readFileSync(new URL(`../${c}`, import.meta.url), 'utf8')
const publicadas = JSON.parse(ler('public/conteudo/materias.json'))
const lista = publicadas.materias || publicadas
const vitrine = ler('public/vitrine/index.html')
const paginaPrf = ler('public/prf/index.html')

const prf = cursoPorId('prf')
assert.ok(prf, 'o curso da PRF existe')
const transito = cursoPorId('legislacao-transito')
assert.deepEqual(materiasDoCurso(transito).map((m) => m.id), ['legislacao-transito'], 'o curso de trânsito tem só a matéria de trânsito')
assert.ok(existsSync(new URL(`../public${transito.pagina}index.html`, import.meta.url)), 'a página de vendas de trânsito existe')
assert.equal(cursoPorId('nao-existe'), null)
assert.equal(materiasDoCurso(prf).length, 14, 'a PRF tem 14 matérias')
assert.equal(prf.blocos.reduce((s, b) => s + b.questoes, 0), 120, 'as provas objetivas somam 120 questões')

for (const curso of CURSOS) {
  for (const m of materiasDoCurso(curso).filter((x) => x.id)) {
    assert.ok(lista.some((p) => p.id === m.id), `${m.nome} está em materias.json`)
    assert.ok(existsSync(new URL(`../public/conteudo/${m.id}/materia.json`, import.meta.url)), `${m.nome} tem conteúdo`)
  }
}

function estadoDaMateria(m) {
  if (!m.id) return ''
  const trilha = JSON.parse(ler(`public/conteudo/${m.id}/materia.json`)).modulos.flatMap((x) => x.aulas)
  return trilha.every((a) => a.status === 'pronta') ? 'pronta' : 'andamento'
}
const decodifica = (t) => t.replace(/&amp;/g, '&').trim()
for (const b of prf.blocos) {
  const ul = paginaPrf.match(new RegExp(`<ul data-bloco="${b.nome}"[^>]*>([\\s\\S]*?)</ul>`))
  assert.ok(ul, `a página da PRF tem o ${b.nome}`)
  // Com conteúdo e todas as aulas da trilha prontas: "pronta"; com conteúdo, mas ainda faltando aulas: "andamento"; sem conteúdo: em preparação.
  // cada matéria vem marcada com data-materia e data-estado; a ordem na página pode juntar as em preparação numa frase
  const itens = [...ul[1].matchAll(/data-materia="([^"]+)" data-estado="(pronta|andamento|)"/g)].map((m) => ({ nome: decodifica(m[1]), estado: m[2] }))
  const porNome = (x, y) => x.nome.localeCompare(y.nome)
  assert.deepEqual(itens.sort(porNome), b.materias.map((m) => ({ nome: m.nome, estado: estadoDaMateria(m) })).sort(porNome), `página da PRF igual ao catálogo no ${b.nome}`)
}

const materia = JSON.parse(ler('public/conteudo/legislacao-transito/materia.json'))
const cartoes = JSON.parse(ler('public/conteudo/legislacao-transito/flashcards.json')).cartoes.length
const episodios = JSON.parse(ler('public/conteudo/legislacao-transito/podcast.json')).episodios.length
assert.ok(vitrine.includes(`${materia.aulas.length} aulas`), 'número de aulas da vitrine confere')
assert.ok(vitrine.includes(`${episodios} episódios`), 'número de episódios da vitrine confere')
assert.ok(vitrine.includes(`${cartoes.toLocaleString('pt-BR')} cartões`), 'número de flashcards da vitrine confere')
assert.ok(vitrine.includes(`Outras ${materiasDoCurso(prf).filter((m) => !m.id).length} disciplinas`), 'disciplinas em preparação conferem')

assert.ok(vitrine.includes('href="/#/curso/prf"'), 'a vitrine leva ao curso PRF completo')
// Legislação de Trânsito é vendida e estudada no app antigo: a vitrine leva para lá.
assert.ok(vitrine.includes('href="https://app.provaxai.com.br/"') && vitrine.includes('href="/transito/"'), 'a vitrine leva ao curso de Legislação no app antigo')
// A página de Legislação de Trânsito é a do curso vendido no app antigo (app.provaxai.com.br, pagamento único): não leva à plataforma.
const vendas = readFileSync(new URL('../public/transito/index.html', import.meta.url), 'utf8')
assert.ok(vendas.includes('https://app.provaxai.com.br') && !vendas.includes('plataforma.provaxai'), 'a página de trânsito leva ao app antigo')
assert.ok(!/legtransito/.test(vendas), 'a página de trânsito não aponta para um endereço que não existe')

// A página de vendas do PRF completo leva à plataforma e aos planos da assinatura.
const textoPrf = paginaPrf.replace(/<[^>]+>/g, '')
assert.ok(textoPrf.includes(`${materia.aulas.length} aulas`) && textoPrf.includes(`${episodios} episódios`) && textoPrf.includes(`${cartoes.toLocaleString('pt-BR')} flashcards`), 'números da página da PRF conferem')
assert.ok(paginaPrf.includes('https://plataforma.provaxai.com.br/#/teste'), 'a página da PRF leva ao teste grátis da plataforma')
assert.ok(!paginaPrf.includes('app.provaxai.com.br/#'), 'a página da PRF não leva ao app antigo')
const { PLANOS } = await import('../src/nucleo/config.js')
for (const p of PLANOS) assert.ok(paginaPrf.includes(p.link) && paginaPrf.includes(p.preco.replace('R$ ', '')), `a página da PRF tem o plano ${p.nome} com o mesmo link e preço do app`)
for (const [nome, html] of [['principal', vitrine], ['PRF', paginaPrf]]) assert.ok(html.includes('/links-app.js'), `a página ${nome} ajusta os links do app no www`)

console.log('cursos: tudo certo')
