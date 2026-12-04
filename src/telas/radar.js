import { carregarMateria, carregarRadar, carregarAula } from '../nucleo/conteudo.js'
import { ErroSemAcesso } from '../nucleo/acesso.js'
import { avisoAssinatura } from './assinar.js'
import { esc, lista, barra, largura } from '../nucleo/ui.js'

/** Radar da prova: o que está no edital, o que mais cai e as pegadinhas da banca. */
export async function telaRadar(raiz, materiaId) {
  const materia = await carregarMateria(materiaId)
  const dados = (materia.extras || []).includes('radar-dados') ? await carregarRadar(materiaId) : null

  const linhas = (grupo, destaques = []) => {
    const max = Math.max(1, ...grupo.porTopico.map((t) => t.qtd))
    return grupo.porTopico
      .filter((t) => t.topico)
      .slice(0, 10)
      .map(
        (t) => `<div class="linha-stat ${destaques.includes(t.topico) ? 'em-aula' : ''}"><span>${esc(t.topico)}</span>${barra(t.qtd, max, t.topico)}<b>${t.qtd}</b></div>`,
      )
      .join('')
  }
  const emAula = ['Classificação das Vias e Velocidades Genéricas', 'Disposições Preliminares do CTB', 'Anexo I do CTB', 'Normas Gerais de Circulação']

  // reúne as pegadinhas de todas as aulas publicadas
  const pegadinhas = []
  let semAcesso = false
  for (const ref of materia.aulas) {
    try {
      const { aula } = await carregarAula(materiaId, ref.id)
      const itens = aula.radar.pegadinhasClassicas || aula.radar.pegadinhas || []
      if (itens.length) pegadinhas.push(`<details class="pega"><summary><span><small>Aula ${aula.numero}</small>${esc(aula.titulo)}</span><b>${itens.length}</b></summary>${lista(itens)}</details>`)
    } catch (e) {
      if (!(e instanceof ErroSemAcesso)) throw e
      semAcesso = true // aula só para assinantes: fica de fora
    }
  }

  largura(raiz, true)
  raiz.innerHTML = `
    <a class="voltar" href="#/">‹ Início</a>
    <h2>Radar da prova</h2>
    <p class="suave">${esc(materia.nome)}</p>

    <h3 class="secao">O que o edital cobra</h3>
    <div class="card rad-edital">
      <p class="mini">${esc(materia.edital.origem)}</p>
      ${lista(materia.edital.itens.map((i) => i.length > 260 ? i.replace(/;\s/g, '; ').slice(0, 260) + '…' : i))}
      ${dados ? `<details><summary>Ver a lista completa de resoluções</summary><p class="mini">${esc(materia.edital.itens[2] || '')}</p></details>` : ''}
    </div>

    ${dados ? `<h3 class="secao">Peso: o que mais cai</h3>
    <div class="rad-pesos">
      <div class="card">
        <p class="mini"><strong>Provas da PRF de 2019 a 2021</strong> (${dados.prf_2019_2021.total} questões de trânsito)</p>
        ${linhas(dados.prf_2019_2021, emAula)}
      </div>
      <div class="card">
        <p class="mini"><strong>Todas as provas Cebraspe</strong> do banco (${dados.cebraspe_geral.total} questões)</p>
        ${linhas(dados.cebraspe_geral, emAula)}
      </div>
    </div>
    <p class="mini">Em destaque: assuntos das aulas já disponíveis. ${esc(dados.aviso)}</p>` : ''}

    <h3 class="secao">Pegadinhas da banca, por aula</h3>
    <div class="pega-grade">${pegadinhas.join('')}</div>
    ${semAcesso ? avisoAssinatura('As pegadinhas das demais aulas aparecem para quem assina.') : ''}
    <p class="mini">Os limites e valores variam com as mudanças da lei. Quando houver dúvida sobre a redação atual, o app marca <em>[CONFERIR NA LEGISLAÇÃO ATUALIZADA]</em>.</p>`
}
