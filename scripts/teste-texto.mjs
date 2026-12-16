// Confere o texto "Na prática" de todas as aulas: nada se perde ao virar parágrafos e listas, e as tags fecham certo.
import { readdirSync, readFileSync, statSync } from 'node:fs'
import { explicacaoHtml } from '../src/nucleo/ui.js'

const RAIZ = 'public/conteudo'
const letras = (s) => s.replace(/[^\p{L}]/gu, '')
let total = 0
let falhas = 0
let maior = 0
for (const m of readdirSync(RAIZ).filter((d) => statSync(`${RAIZ}/${d}`).isDirectory())) {
  for (const f of readdirSync(`${RAIZ}/${m}`).filter((x) => /^aula-\d+\.json$/.test(x))) {
    for (const b of JSON.parse(readFileSync(`${RAIZ}/${m}/${f}`, 'utf8')).blocos) {
      total++
      const html = explicacaoHtml(b.explicacao)
      const texto = html.replace(/<[^>]+>/g, ' ').replace(/&(?:amp|lt|gt|quot|#39);/g, ' ')
      // as letras dos marcadores "(a)", "(II)" saem de propósito quando o trecho vira lista
      const origem = b.explicacao.replace(/\((?:[a-z]|[ivxIVX]{1,5})\)/g, '').replace(/&/g, ' ').replace(/[<>"']/g, ' ')
      const sobra = letras(origem).length - letras(texto.replace(/\((?:[a-z]|[ivxIVX]{1,5})\)/g, '')).length
      const abre = (tag) => (html.match(new RegExp(`<${tag}[ >]`, 'g')) || []).length
      const fecha = (tag) => (html.match(new RegExp(`</${tag}>`, 'g')) || []).length
      const erros = []
      if (html.includes('**')) erros.push('sobrou **')
      if (Math.abs(sobra) > 8) erros.push(`letras a mais ou a menos: ${sobra}`)
      for (const tag of ['p', 'ul', 'ol', 'li', 'strong']) if (abre(tag) !== fecha(tag)) erros.push(`<${tag}> sem par`)
      for (const p of html.match(/<p>.*?<\/p>/g) || []) maior = Math.max(maior, p.replace(/<[^>]+>/g, '').length)
      if (erros.length) {
        falhas++
        console.log(`✗ ${m}/${f} ${b.id}: ${erros.join('; ')}`)
      }
    }
  }
}
console.log(`texto das aulas: ${total} tópicos, ${falhas} com problema, maior parágrafo ${maior} letras`)
if (falhas) process.exit(1)
