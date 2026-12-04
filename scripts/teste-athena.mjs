// Testa o servidor da Athena e as lacunas sem internet e sem gastar nada (banco e modelo são de mentira).
import assert from 'node:assert/strict'
import { criarAthena, custoUsd } from '../api/_athena.js'
import { partirEmLacunas, respostaCerta, valorDe } from '../src/nucleo/lacunas.js'

const ENV = { ATHENA_ATIVA: '1', SUPABASE_URL: 'http://banco.teste', SUPABASE_CHAVE_PUBLICA: 'publica', SUPABASE_SERVICE_KEY: 'servico' }
const json = (corpo, status = 200) => new Response(JSON.stringify(corpo), { status, headers: { 'Content-Type': 'application/json' } })
const BLOCO = { id: 'b1', lei: { artigo: 'CTB, art. 1', texto: 'Texto.' }, explicacao: 'Explica.', resumo: ['a'], pegadinhas: ['b'] }
const lerArquivo = async (c) => (c.startsWith('/conteudo/') ? json({ blocos: [BLOCO] }) : new Response('nao', { status: 404 }))
const pedir = (corpo = { materia: 'legislacao-transito', aula: 'aula-01', bloco: 'b1', pergunta: 'O que é?' }, token = 'a.b.c') =>
  new Request('http://app/api/athena', { method: 'POST', headers: { Authorization: `Bearer ${token}` }, body: JSON.stringify(corpo) })

function banco({ acesso = { ativo: true }, reserva = { ok: true, id: 7, restantes: 9 } } = {}) {
  const chamadas = []
  const buscar = async (url, o) => {
    chamadas.push({ url, corpo: o.body && JSON.parse(o.body), auth: o.headers.Authorization })
    if (url.endsWith('/auth/v1/user')) return json({ id: 'u1' })
    if (url.endsWith('/acesso_ativo')) return json(acesso)
    if (url.endsWith('/athena_reservar')) return json(reserva)
    return json(null)
  }
  return { buscar, chamadas, de: (n) => chamadas.find((c) => c.url.endsWith(n)) }
}
const certo = async () => ({ texto: 'Resposta.', entrada: 2000, saida: 300 })

// desligada: sem a variável, sem o modelo ou sem as chaves, nada é chamado
for (const [modelo, env] of [[certo, { ...ENV, ATHENA_ATIVA: '0' }], [null, ENV], [certo, { ...ENV, SUPABASE_SERVICE_KEY: '' }]]) {
  const b = banco()
  assert.equal((await criarAthena({ modelo, buscar: b.buscar })(pedir(), env, lerArquivo)).status, 503)
  assert.equal(b.chamadas.length, 0)
}

// caminho certo: responde com fonte e grava o custo real; o texto do bloco vem do servidor
{
  const b = banco()
  let visto
  const r = await criarAthena({ modelo: async (p) => ((visto = p), certo()), buscar: b.buscar })(pedir(), ENV, lerArquivo)
  assert.equal(r.status, 200)
  assert.deepEqual(await r.json(), { texto: 'Resposta.', fonte: 'CTB, art. 1', restantes: 9 })
  assert.match(visto.sistema, /Texto\./)
  assert.equal(b.de('/athena_reservar').corpo.p_limite, 10)
  assert.equal(b.de('/athena_reservar').auth, 'Bearer servico')
  assert.equal(b.de('/athena_concluir').corpo.p_estado, 'ok')
  assert.equal(b.de('/athena_concluir').corpo.p_custo_usd, custoUsd({ entrada: 2000, saida: 300 }))
}

// teste grátis tem limite menor; sem acesso, limite estourado e teto batido não chamam o modelo
{
  const b = banco({ acesso: { ativo: true, teste: true } })
  await criarAthena({ modelo: certo, buscar: b.buscar })(pedir(), ENV, lerArquivo)
  assert.equal(b.de('/athena_reservar').corpo.p_limite, 3)
}
const nunca = async () => assert.fail('o modelo não podia ser chamado')
for (const [opcoes, status] of [[{ acesso: { ativo: false } }, 403], [{ reserva: { ok: false, motivo: 'limite' } }, 429], [{ reserva: { ok: false, motivo: 'teto' } }, 503]]) {
  assert.equal((await criarAthena({ modelo: nunca, buscar: banco(opcoes).buscar })(pedir(), ENV, lerArquivo)).status, status)
}
assert.equal((await criarAthena({ modelo: nunca, buscar: banco().buscar })(pedir(undefined, 'ruim'), ENV, lerArquivo)).status, 401)
assert.equal((await criarAthena({ modelo: nunca, buscar: banco().buscar })(pedir({ materia: '../x', aula: 'aula-01', bloco: 'b1', pergunta: 'a' }), ENV, lerArquivo)).status, 400)
assert.equal((await criarAthena({ modelo: nunca, buscar: banco().buscar })(pedir({ materia: 'legislacao-transito', aula: 'aula-01', bloco: 'b1', pergunta: 'x'.repeat(501) }), ENV, lerArquivo)).status, 400)

// falha do modelo: avisa o aluno e não desconta a pergunta
{
  const b = banco()
  const r = await criarAthena({ modelo: async () => { throw new Error('caiu') }, buscar: b.buscar })(pedir(), ENV, lerArquivo)
  assert.equal(r.status, 502)
  assert.equal(b.de('/athena_concluir').corpo.p_estado, 'falhou')
}

// lacunas: escondem prazo e velocidade, nunca o número do artigo
{
  const r = partirEmLacunas('Art. 61. A velocidade é de oitenta quilômetros por hora e o prazo é de 30 (trinta) dias. Lei nº 9.503, § 1º.')
  assert.deepEqual(r.pedacos.filter((p) => p.lacuna).map((p) => p.lacuna), ['oitenta', '30 (trinta)'])
  assert.equal(r.pedacos.map((p) => p.texto ?? p.lacuna).join(''), 'Art. 61. A velocidade é de oitenta quilômetros por hora e o prazo é de 30 (trinta) dias. Lei nº 9.503, § 1º.')
  assert.equal(valorDe('cento e oitenta'), 180)
  assert.equal(valorDe('três mil e quinhentos'), 3500)
  assert.ok(respostaCerta('80', 'oitenta'))
  assert.ok(respostaCerta('3500', '3.500'))
  assert.ok(!respostaCerta('31', '30 (trinta)'))
  assert.ok(!respostaCerta('', 'oitenta'))
}
console.log('Athena e lacunas: tudo certo.')
