"""Liga uma segunda matéria na cópia da plataforma (não toca no app no ar)."""
import json, pathlib

R = pathlib.Path('C:/Users/fmtol/Desktop/Projetos/provax-plataforma')


def ed(arq, pares):
    p = R / arq
    b = p.read_bytes().decode('utf-8')
    crlf = '\r\n' in b
    t = b.replace('\r\n', '\n')
    for v, n, *q in pares:
        vezes = q[0] if q else 1
        assert t.count(v) >= 1, (arq, v[:70])
        t = t.replace(v, n) if vezes == 0 else t.replace(v, n, vezes)
    p.write_bytes((t.replace('\n', '\r\n') if crlf else t).encode('utf-8'))


(R / 'src/nucleo/materia-atual.js').write_text("""// Qual matéria as ferramentas (simulado, flashcards, busca, estatísticas, radar) mostram: a última que o aluno abriu,
// desde que faça parte do curso escolhido. Com uma matéria só no curso, o seletor nem aparece.
import { cursoEscolhido, CURSOS, materiasDoCurso } from './cursos.js'
import { esc } from './ui.js'

const CHAVE = 'pxlt.materia'

export const materiasProntasDoCurso = () => materiasDoCurso(cursoEscolhido() || CURSOS[0]).filter((m) => m.id)

export function materiaAtual() {
  const prontas = materiasProntasDoCurso()
  let salva = null
  try {
    salva = localStorage.getItem(CHAVE)
  } catch {
    /* sem armazenamento: vale a primeira matéria do curso */
  }
  return prontas.some((m) => m.id === salva) ? salva : prontas[0].id
}

export function lembrarMateria(id) {
  try {
    localStorage.setItem(CHAVE, id)
  } catch {
    /* sem armazenamento: não lembra */
  }
}

/** Põe os botões de matéria logo abaixo do título da tela. `redesenhar` monta a tela de novo. */
export function seletorDeMateria(raiz, redesenhar) {
  const prontas = materiasProntasDoCurso()
  const titulo = raiz.querySelector('.tela-cab') || raiz.querySelector('h2')
  if (prontas.length < 2 || !titulo) return
  const atual = materiaAtual()
  titulo.insertAdjacentHTML(
    'afterend',
    `<div class="filtros seletor-materia" role="group" aria-label="Matéria">${prontas.map((m) => `<button type="button" class="filtro" data-materia="${m.id}" aria-pressed="${m.id === atual}">${esc(m.nome)}</button>`).join('')}</div>`,
  )
  raiz.querySelectorAll('[data-materia]').forEach((b) =>
    b.addEventListener('click', () => {
      if (b.dataset.materia === materiaAtual()) return
      lembrarMateria(b.dataset.materia)
      redesenhar()
    }),
  )
}
""", encoding='utf-8')

# --- carregar questões de qualquer matéria pelo id (revisão e caderno juntam tudo) ---
ed('src/nucleo/conteudo.js', [
 ("/** Todas as questões de uma matéria", """/** Onde está cada questão, em todas as matérias publicadas: id -> { materia, aula }. */
export async function ondeEstaoAsQuestoes() {
  const onde = {}
  for (const m of await listarMaterias()) {
    const indice = await carregarIndice(m.id)
    for (const [aula, a] of Object.entries(indice.aulas)) for (const b of a.blocos) for (const id of b.qs) onde[id] = { materia: m.id, nome: m.nome, aula }
  }
  return onde
}

/** Questões pedidas por id, de qualquer matéria: baixa só as aulas necessárias. */
export async function questoesPorIds(ids, onde, liberada = () => true) {
  const aulas = {}
  for (const id of ids) {
    const o = onde[id]
    if (o && liberada(o.aula)) (aulas[o.materia] ||= new Set()).add(o.aula)
  }
  const saida = new Map()
  for (const [materia, conjunto] of Object.entries(aulas))
    for (const q of await questoesDasAulas(materia, [...conjunto])) saida.set(q.id, { ...q, materiaId: materia, materiaNome: onde[q.id]?.nome })
  return saida
}

/** Todas as questões de uma matéria"""),
 ("urls.push(`${BASE}/${m.pasta}/materia.json`, `${BASE}/${m.pasta}/radar-dados.json`, `${BASE}/${m.pasta}/indice.json`, `${BASE}/${m.pasta}/podcast.json`, `${BASE}/${m.pasta}/infracoes.json`)",
  "urls.push(`${BASE}/${m.pasta}/materia.json`, `${BASE}/${m.pasta}/indice.json`, `${BASE}/${m.pasta}/podcast.json`)\n    for (const extra of m.extras || []) urls.push(`${BASE}/${m.pasta}/${extra}.json`) // só quem tem: radar e tabela de infrações"),
])

mats = json.loads((R / 'public/conteudo/materias.json').read_text(encoding='utf-8'))
mats['materias'] = [m for m in mats['materias'] if m['id'] != 'direito-penal']
mats['materias'][0]['extras'] = ['radar-dados', 'infracoes']
mats['materias'].append({'id': 'direito-penal', 'nome': 'Direito Penal', 'descricao': 'Parte geral e crimes do edital, a partir do texto legal.', 'pasta': 'direito-penal', 'cor': '#1b4a96', 'ativa': True})
(R / 'public/conteudo/materias.json').write_text(json.dumps(mats, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

mt = R / 'public/conteudo/legislacao-transito/materia.json'
t = mt.read_bytes().decode('utf-8')
if '"orientacao"' not in t:
    i = t.index('"trilhaNota"')
    t = t[:i] + '"orientacao": "Siga os módulos 1 a 4 na ordem. No módulo 5, escolha pelo assunto.",\n  "comoDivide": "O Módulo 5, das resoluções do CONTRAN, é separado por assunto.",\n  ' + t[i:]
    json.loads(t)
    mt.write_bytes(t.encode('utf-8'))

# --- catálogo e página da PRF ---
ed('src/nucleo/cursos.js', [
 ("{ nome: 'Noções de Física' }", "{ nome: 'Física' }"),
 ("{ nome: 'Ética no Serviço Público' }", "{ nome: 'Ética e Cidadania' }"),
 ("{ nome: 'Geopolítica Brasileira' }", "{ nome: 'Geopolítica' }"),
 ("{ nome: 'Direito Penal' }", "{ nome: 'Direito Penal', id: 'direito-penal' }"),
 ("{ nome: 'Direitos Humanos e Cidadania' }", "{ nome: 'Direitos Humanos' }"),
])

# --- início: só as matérias do curso; "continuar" volta para a matéria em que o aluno parou ---
ed('src/telas/inicio.js', [
 ("import { cursoEscolhido, materiasDoCurso, CURSOS } from '../nucleo/cursos.js'",
  "import { cursoEscolhido, materiasDoCurso, CURSOS } from '../nucleo/cursos.js'\nimport { materiaAtual, lembrarMateria } from '../nucleo/materia-atual.js'"),
 ("item('#/radar/legislacao-transito', 'radar'", "item(`#/radar/${materiaAtual()}`, 'radar'"),
 ("  const materias = await listarMaterias()\n  const p = progresso()",
  "  const doCurso = materiasDoCurso(cursoEscolhido() || CURSOS[0]).map((m) => m.id)\n  const materias = (await listarMaterias()).filter((m) => doCurso.includes(m.id))\n  const p = progresso()"),
 ("    if (!continuar) continuar = cartaoContinuar(materia, indice, p)", "    if (!continuar || p.ultimo?.materia === m.id) continuar = cartaoContinuar(materia, indice, p)"),
 ("function comoFunciona({ modulos, aulas, blocos, ordem, aberta }) {", "function comoFunciona({ modulos, aulas, blocos, ordem, aberta, orientacao, comoDivide, podcast }) {"),
 ("<h3>O método: 4 passos em cada aula</h3>", "<h3>O método: ${podcast ? 4 : 3} passos em cada aula</h3>"),
 ("          <li><strong>Ouça:</strong> o podcast da aula dá a visão geral em poucos minutos.</li>\n", "          ${podcast ? '<li><strong>Ouça:</strong> o podcast da aula dá a visão geral em poucos minutos.</li>' : ''}\n"),
 ("<li><strong>${modulos} módulos:</strong> os grandes temas. O Módulo 5, das resoluções do CONTRAN, é separado por assunto.</li>", "<li><strong>${modulos} módulos:</strong> os grandes temas. ${esc(comoDivide || '')}</li>"),
 ("<p>Siga os módulos 1 a 4 na ordem. No módulo 5, escolha pelo assunto. A etiqueta “próximo passo” mostra onde você está.</p>", "<p>${esc(orientacao)} A etiqueta “próximo passo” mostra onde você está.</p>"),
 ("<p>Você encontra o resumo, o podcast (quase todas as aulas têm), a lista de blocos", "<p>Você encontra o resumo,${podcast ? ' o podcast (quase todas as aulas têm),' : ''} a lista de blocos"),
 ("function metodo() {", "function metodo(podcast) {"),
 ("      <ol class=\"metodo-passos\">\n        ${passo(1, 'ouvir', 'Ouça', 'O podcast dá a visão geral, em poucos minutos.')}\n        ${passo(2, 'estudar',", "      <ol class=\"metodo-passos${podcast ? '' : ' tres'}\">\n        ${podcast ? passo(1, 'ouvir', 'Ouça', 'O podcast dá a visão geral, em poucos minutos.') : ''}\n        ${passo(podcast ? 2 : 1, 'estudar',"),
 ("${passo(3, 'treinar',", "${passo(podcast ? 3 : 2, 'treinar',"),
 ("${passo(4, 'revisar',", "${passo(podcast ? 4 : 3, 'revisar',"),
 ("  const materia = await carregarMateria(id)\n  const p = progresso()", "  const materia = await carregarMateria(id)\n  lembrarMateria(materia.id)\n  const p = progresso()"),
 ('<p class="mini">Siga os módulos 1 a 4 na ordem. No módulo 5, escolha pelo assunto.</p>', '<p class="mini">${esc(materia.orientacao || \'\')}</p>'),
 ("        ${metodo()}\n        ${comoFunciona({ modulos: materia.modulos.length, aulas: materia.aulas.length, blocos: totalBlocos, ordem: materia.trilhaNota, aberta: false })}",
  "        ${metodo(comPodcast.size > 0)}\n        ${comoFunciona({ modulos: materia.modulos.length, aulas: materia.aulas.length, blocos: totalBlocos, ordem: materia.trilhaNota, aberta: false, orientacao: materia.orientacao || '', comoDivide: materia.comoDivide, podcast: comPodcast.size > 0 })}"),
 ('placeholder="Buscar aula, resolução ou assunto (ex.: 882, cinto, ATV)"', 'placeholder="Buscar aula ou assunto"'),
])

# --- aula: lembra a matéria, para os atalhos de flashcards e simulado abrirem a certa ---
ed('src/telas/aula.js', [
 ("import { podcastDaAula } from './podcast.js'", "import { podcastDaAula } from './podcast.js'\nimport { lembrarMateria } from '../nucleo/materia-atual.js'"),
 ("  const { materia, aula } = await carregarAula(materiaId, aulaId)", "  const { materia, aula } = await carregarAula(materiaId, aulaId)\n  lembrarMateria(materiaId)"),
 ("export async function telaRevisaoAula(raiz, materiaId, aulaId) {\n  const { aula } = await carregarAula(materiaId, aulaId)", "export async function telaRevisaoAula(raiz, materiaId, aulaId) {\n  const { aula } = await carregarAula(materiaId, aulaId)\n  lembrarMateria(materiaId)"),
])

IMP = "import { materiaAtual, seletorDeMateria } from '../nucleo/materia-atual.js'\n"
FIXA = ["const MATERIA = 'legislacao-transito' // com mais matérias, vira parâmetro da rota", "const MATERIA = 'legislacao-transito'"]


def troca_constante(arq, nova):
    t = (R / arq).read_text(encoding='utf-8')
    v = next(f for f in FIXA if f in t)
    ed(arq, [(v, nova)])


# estatísticas
troca_constante('src/telas/estatisticas.js', 'let MATERIA')
ed('src/telas/estatisticas.js', [
 ("let MATERIA", IMP + "\nlet MATERIA"),
 ("export async function telaEstatisticas(raiz) {\n", "export async function telaEstatisticas(raiz) {\n  MATERIA = materiaAtual()\n"),
 ("  const tentativas = Object.values(p.respostas).reduce((s, r) => s + r.tentativas, 0)\n  const blocosLidos = Object.keys(p.lidos).length",
  "  const tentativas = respondidas.reduce((s, id) => s + p.respostas[id].tentativas, 0)\n  const blocosLidos = Object.values(indice.aulas).flatMap((a) => a.blocos).filter((b) => p.lidos[b.id]).length"),
 ('href="#/materia/legislacao-transito">Ir para as aulas', 'href="#/materia/${MATERIA}">Ir para as aulas'),
])
t = (R / 'src/telas/estatisticas.js').read_text(encoding='utf-8')
i = t.index('export async function telaEstatisticas')
j = t.index('\n}\n', i)
ed('src/telas/estatisticas.js', [(t[i:j + 3].replace('\r\n', '\n'), t[i:j].replace('\r\n', '\n') + '\n  seletorDeMateria(raiz, () => telaEstatisticas(raiz))\n}\n')])

# busca: o texto preparado é guardado por matéria
troca_constante('src/telas/busca.js', 'let MATERIA')
ed('src/telas/busca.js', [
 ("let MATERIA", IMP + "\nlet MATERIA"),
 ("let preparado = null", "let preparados = {}"),
 ("() => (preparado = null))", "() => (preparados = {}))"),
 ("  if (!preparado) {\n    const dados = await carregarBusca(MATERIA)\n    preparado = dados.itens.map(", "  const materia = MATERIA\n  if (!preparados[materia]) {\n    const dados = await carregarBusca(materia)\n    preparados[materia] = dados.itens.map("),
 ("  return preparado\n", "  return preparados[materia]\n"),
 ("export async function telaBusca(raiz, parametros) {\n", "export async function telaBusca(raiz, parametros) {\n  MATERIA = materiaAtual()\n"),
 ("  raiz.innerHTML = `\n    <a class=\"voltar\" href=\"#/\">‹ Início</a>\n    <h2>Buscar no texto da lei</h2>", "  raiz.innerHTML = `\n    <a class=\"voltar\" href=\"#/\">‹ Início</a>\n    <h2>Buscar no texto da lei</h2>"),
 ("  const params = new URLSearchParams(parametros || '')", "  const params = new URLSearchParams(parametros || '')\n  queueMicrotask(() => seletorDeMateria(raiz, () => telaBusca(raiz, parametros)))"),
])

# flashcards
troca_constante('src/telas/cartoes.js', 'let MATERIA = materiaAtual()')
ed('src/telas/cartoes.js', [
 ("let MATERIA = materiaAtual()", "let MATERIA"),
 ("let MATERIA", IMP + "\nlet MATERIA"),
 ("export async function telaCartoes(raiz, temaId, livre) {\n", "export async function telaCartoes(raiz, temaId, livre) {\n  MATERIA = materiaAtual()\n"),
 ("export async function resumoDeHoje() {\n  try {\n", "export async function resumoDeHoje() {\n  try {\n    MATERIA = materiaAtual()\n"),
 ("  if (!temaId) return escolherTema(raiz, dados, filtro)", "  if (!temaId) {\n    await escolherTema(raiz, dados, filtro)\n    seletorDeMateria(raiz, () => telaCartoes(raiz, null))\n    return\n  }"),
])

# simulado
troca_constante('src/telas/simulado.js', 'let MATERIA')
ed('src/telas/simulado.js', [
 ("let MATERIA", IMP + "\nlet MATERIA"),
 ("export async function telaSimulado(raiz, aulaSel = null) {\n", "export async function telaSimulado(raiz, aulaSel = null) {\n  MATERIA = materiaAtual()\n"),
 ("    if (temRascunho && !confirm(", "    if (rascunho?.ids?.length && !confirm("),
 ("  largura(raiz, true)\n  raiz.innerHTML = `\n    <a class=\"voltar\" href=\"#/\">‹ Início</a>\n    <header class=\"tela-cab\"><h2>Simulado</h2>", "  largura(raiz, true)\n  queueMicrotask(() => seletorDeMateria(raiz, () => telaSimulado(raiz)))\n  raiz.innerHTML = `\n    <a class=\"voltar\" href=\"#/\">‹ Início</a>\n    <header class=\"tela-cab\"><h2>Simulado</h2>"),
])

# plano: conta os blocos de todas as matérias do curso
troca_constante('src/telas/plano.js', '')
ed('src/telas/plano.js', [
 ("import { esc, barra } from '../nucleo/ui.js'", "import { esc, barra } from '../nucleo/ui.js'\nimport { materiasProntasDoCurso } from '../nucleo/materia-atual.js'"),
 ("  const materia = await carregarMateria(MATERIA)\n  const indice = await carregarIndice(MATERIA)\n  const ids = []\n  for (const a of materia.aulas) {\n    if (COBRANCA && !temAcesso() && !aulaGratis(a.id)) continue\n    for (const b of indice.aulas[a.id]?.blocos || []) ids.push(b.id)\n  }",
  "  const ids = []\n  for (const m of materiasProntasDoCurso()) {\n    const materia = await carregarMateria(m.id)\n    const indice = await carregarIndice(m.id)\n    for (const a of materia.aulas) {\n      if (COBRANCA && !temAcesso() && !aulaGratis(a.id)) continue\n      for (const b of indice.aulas[a.id]?.blocos || []) ids.push(b.id)\n    }\n  }"),
])

# revisão de erros: junta todas as matérias
troca_constante('src/telas/revisao.js', "")
ed('src/telas/revisao.js', [
 ("import { carregarIndice, questoesDasAulas } from '../nucleo/conteudo.js'", "import { ondeEstaoAsQuestoes, questoesPorIds } from '../nucleo/conteudo.js'\nimport { materiaAtual } from '../nucleo/materia-atual.js'"),
])
t = (R / 'src/telas/revisao.js').read_text(encoding='utf-8').replace('\r\n', '\n')
i = t.index('  // baixa só as aulas das questões a revisar')
j = t.index('  const fila = ids.map', i)
ed('src/telas/revisao.js', [
 (t[i:j], "  // junta todas as matérias e baixa só as aulas das questões a revisar\n  const ids = idsParaRevisar()\n  const porId = await questoesPorIds(ids, await ondeEstaoAsQuestoes())\n"),
 ('href="#/materia/${MATERIA}">Ir para as aulas', 'href="#/materia/${materiaAtual()}">Ir para as aulas'),
 ('<p class="mini rev-onde">Aula ${q.aulaNumero}, ', '<p class="mini rev-onde">${esc(q.materiaNome)}, aula ${q.aulaNumero}, '),
])

# caderno: junta todas as matérias
troca_constante('src/telas/caderno.js', "")
ed('src/telas/caderno.js', [
 ("import { carregarIndice, questoesDasAulas } from '../nucleo/conteudo.js'", "import { ondeEstaoAsQuestoes, questoesPorIds } from '../nucleo/conteudo.js'\nimport { materiaAtual } from '../nucleo/materia-atual.js'"),
 ("  const indice = await carregarIndice(MATERIA)\n  const aulaDoId = {}\n  for (const [aulaId, aula] of Object.entries(indice.aulas)) for (const b of aula.blocos) for (const id of b.qs) aulaDoId[id] = aulaId\n", "  const onde = await ondeEstaoAsQuestoes()\n"),
 ("    const itens = itensDoCaderno().filter((x) => aulaDoId[x.id]) // some o que saiu do curso\n    const aulas = [...new Set(itens.map((x) => aulaDoId[x.id]).filter(liberada))]\n    const baixadas = aulas.length ? await questoesDasAulas(MATERIA, aulas) : []\n    const porId = new Map(baixadas.map((q) => [q.id, q]))\n",
  "    const itens = itensDoCaderno().filter((x) => onde[x.id]) // some o que saiu do curso\n    const porId = await questoesPorIds(itens.map((x) => x.id), onde, liberada)\n"),
 ('Aula ${q.aulaNumero}, ${esc(q.blocoTitulo)}', '${esc(q.materiaNome)}, aula ${q.aulaNumero}, ${esc(q.blocoTitulo)}'),
 ('href="#/materia/${MATERIA}">Ir para as aulas', 'href="#/materia/${materiaAtual()}">Ir para as aulas'),
])

# radar: matéria sem levantamento de peso mostra edital e pegadinhas
ed('src/telas/radar.js', [
 ("  const dados = await carregarRadar(materiaId)", "  const dados = (materia.extras || []).includes('radar-dados') ? await carregarRadar(materiaId) : null"),
 ("      <details><summary>Ver a lista completa de resoluções</summary><p class=\"mini\">${esc(materia.edital.itens[2] || '')}</p></details>\n", "      ${dados ? `<details><summary>Ver a lista completa de resoluções</summary><p class=\"mini\">${esc(materia.edital.itens[2] || '')}</p></details>` : ''}\n"),
 ('    <h3 class="secao">Peso: o que mais cai</h3>', '    ${dados ? `<h3 class="secao">Peso: o que mais cai</h3>'),
 ('<p class="mini">Em destaque: assuntos das aulas já disponíveis. ${esc(dados.aviso)}</p>', '<p class="mini">Em destaque: assuntos das aulas já disponíveis. ${esc(dados.aviso)}</p>` : \'\'}'),
])
t = (R / 'src/telas/radar.js').read_text(encoding='utf-8').replace('\r\n', '\n')
i = t.index("materia.edital.itens.map(")
j = t.index('\n', i)
ed('src/telas/radar.js', [(t[i:j], "materia.edital.itens.map((i) => (dados && i.length > 260 ? i.slice(0, 260) + '…' : i)))}")] if False else [])
print('ok')
