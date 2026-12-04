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

const decodifica = (t) => t.replace(/&amp;/g, '&').trim()
for (const b of prf.blocos) {
  const ul = paginaPrf.match(new RegExp(`<ul data-bloco="${b.nome}"[^>]*>([\\s\\S]*?)</ul>`))
  assert.ok(ul, `a página da PRF tem o ${b.nome}`)
  const itens = [...ul[1].matchAll(/<li( class="pronta")?>([^<]+)<\/li>/g)].map((m) => ({ nome: decodifica(m[2]), pronta: Boolean(m[1]) }))
  assert.deepEqual(itens, b.materias.map((m) => ({ nome: m.nome, pronta: Boolean(m.id) })), `página da PRF igual ao catálogo no ${b.nome}`)
}

const materia = JSON.parse(ler('public/conteudo/legislacao-transito/materia.json'))
const cartoes = JSON.parse(ler('public/conteudo/legislacao-transito/flashcards.json')).cartoes.length
const episodios = JSON.parse(ler('public/conteudo/legislacao-transito/podcast.json')).episodios.length
assert.ok(vitrine.includes(`${materia.aulas.length} aulas`), 'número de aulas da vitrine confere')
assert.ok(vitrine.includes(`${episodios} episódios`), 'número de episódios da vitrine confere')
assert.ok(vitrine.includes(`${cartoes.toLocaleString('pt-BR')} cartões`), 'número de flashcards da vitrine confere')
assert.ok(vitrine.includes(`Outras ${materiasDoCurso(prf).filter((m) => !m.id).length} disciplinas`), 'disciplinas em preparação conferem')

for (const c of CURSOS) assert.ok(vitrine.includes(`href="/#/curso/${c.id}"`), `a vitrine leva ao curso ${c.id}`)
const vendas = readFileSync(new URL('../public/legislacao-transito/index.html', import.meta.url), 'utf8')
assert.ok(!/(?:href|APP *=) *=? *["']https:\/\/app\.provaxai|legtransito/.test(vendas), 'a página de vendas da cópia não aponta para o site no ar nem para um endereço que não existe')

assert.ok(paginaPrf.includes(`${materia.aulas.length} aulas`) && paginaPrf.includes(`${episodios} episódios`) && paginaPrf.includes(`${cartoes.toLocaleString('pt-BR')} flashcards`), 'números da página da PRF conferem')
assert.ok(paginaPrf.includes('href="/#/curso/prf"'), 'a página da PRF abre o curso')
for (const [nome, html] of [['principal', vitrine], ['PRF', paginaPrf], ['trânsito', vendas]]) assert.ok(html.includes('/links-app.js'), `a página ${nome} ajusta os links do app no www`)

console.log('cursos: tudo certo')
