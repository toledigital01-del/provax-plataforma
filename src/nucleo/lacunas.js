// "Preencha as lacunas": esconde os números e prazos do texto de lei do próprio bloco. Sem IA: é o texto oficial já conferido.
// Só vira lacuna o número seguido de uma unidade (dias, meses, km/h...), para nunca esconder número de artigo, parágrafo ou lei.
const PALAVRAS = {
  um: 1, uma: 1, dois: 2, duas: 2, 'três': 3, quatro: 4, cinco: 5, seis: 6, sete: 7, oito: 8, nove: 9, dez: 10, onze: 11, doze: 12,
  treze: 13, quatorze: 14, catorze: 14, quinze: 15, dezesseis: 16, dezessete: 17, dezoito: 18, dezenove: 19, vinte: 20, trinta: 30,
  quarenta: 40, cinquenta: 50, 'cinqüenta': 50, sessenta: 60, setenta: 70, oitenta: 80, noventa: 90, cem: 100, cento: 100,
  duzentos: 200, duzentas: 200, trezentos: 300, trezentas: 300, quinhentos: 500, quinhentas: 500,
}
const P = `(?:${[...Object.keys(PALAVRAS), 'mil'].sort((a, b) => b.length - a.length).join('|')})(?![A-Za-zÀ-ÿ])`
const NUMERO = `(?:\\d{1,3}(?:\\.\\d{3})+(?:,\\d+)?|\\d+(?:,\\d+)?|${P}(?:(?:\\s+e)?\\s+${P})*)`
const UNIDADE = '(?:quil[oô]metros?|km/h|km|dias?|m[eê]s|meses|anos?|horas?|minutos?|metros?|cent[ií]metros?|mil[ií]metros?|pontos?|vezes|toneladas?|quilogramas?|kg|cm|mm|m)'
const ALVO = new RegExp(`(?<![A-Za-zÀ-ÿ\\d.,º°])(${NUMERO}(?:\\s*\\([^)\\d]{2,40}\\))?)(?=\\s+${UNIDADE}(?![A-Za-zÀ-ÿ]))`, 'gi')

/** Valor numérico de "30 (trinta)", "cento e oitenta", "3.500" ou "1,5". Devolve null se não for número. */
export function valorDe(texto) {
  const t = String(texto).toLowerCase().replace(/\(.*?\)/g, '').trim()
  if (/^\d{1,3}(\.\d{3})+(,\d+)?$/.test(t)) return Number(t.replace(/\./g, '').replace(',', '.'))
  if (/^\d+([.,]\d+)?$/.test(t)) return Number(t.replace(',', '.'))
  const partes = t.split(/\s+/).filter((x) => x && x !== 'e')
  if (!partes.length) return null
  let total = 0
  let grupo = 0
  for (const x of partes) {
    if (x === 'mil') {
      total += (grupo || 1) * 1000
      grupo = 0
    } else if (Object.hasOwn(PALAVRAS, x)) grupo += PALAVRAS[x]
    else return null
  }
  return total + grupo
}

/** Divide o texto em pedaços: { texto } ou { lacuna }. */
export function partirEmLacunas(texto, maximo = 12) {
  const pedacos = []
  let fim = 0
  let total = 0
  for (const m of String(texto).matchAll(ALVO)) {
    if (total >= maximo) break
    if (valorDe(m[1]) === null) continue
    pedacos.push({ texto: texto.slice(fim, m.index) }, { lacuna: m[1] })
    fim = m.index + m[1].length
    total += 1
  }
  pedacos.push({ texto: String(texto).slice(fim) })
  return { pedacos, total }
}

export const respostaCerta = (digitado, lacuna) => {
  const v = valorDe(digitado)
  return v !== null && v === valorDe(lacuna)
}
