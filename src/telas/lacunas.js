// Tela do método "Lacunas", dentro do assunto. A regra de quais números esconder está em nucleo/lacunas.js.
import { esc } from '../nucleo/ui.js'
import { respostaCerta } from '../nucleo/lacunas.js'

export const htmlLacunas = ({ pedacos, total }, artigo) => {
  let n = 0
  const corpo = pedacos
    .map((p) => {
      if (p.texto !== undefined) return esc(p.texto)
      n += 1
      const tamanho = Math.max(4, Math.min(p.lacuna.replace(/\(.*?\)/, '').trim().length + 2, 18))
      return `<input type="text" autocomplete="off" autocapitalize="off" spellcheck="false" size="${tamanho}" aria-label="Lacuna ${n} de ${total}" data-r="${esc(p.lacuna)}" />`
    })
    .join('')
  return `<section class="lacunas" aria-label="Preencha as lacunas">
    <p class="mini">Complete os números e prazos, em algarismo ou por extenso. Texto: ${esc(artigo)}</p>
    <div class="lacunas-texto">${corpo}</div>
    <div class="lacunas-acoes">
      <button type="button" class="botao" data-acao="conferir">Conferir</button>
      <button type="button" class="botao botao-sec" data-acao="ver">Ver respostas</button>
      <button type="button" class="botao botao-sec" data-acao="limpar">Limpar</button>
      <p aria-live="polite"></p>
    </div>
  </section>`
}

export function ligarLacunas(raiz) {
  const secao = raiz.querySelector('.lacunas')
  if (!secao) return
  const campos = [...secao.querySelectorAll('input')]
  const aviso = secao.querySelector('[aria-live]')
  const conferir = () => {
    let certas = 0
    let vazias = 0
    campos.forEach((c) => {
      const ok = respostaCerta(c.value, c.dataset.r)
      const vazio = !c.value.trim()
      if (vazio) vazias += 1
      if (ok) certas += 1
      c.classList.toggle('ok', ok)
      c.classList.toggle('erro', !ok && !vazio)
    })
    aviso.textContent = `${certas} de ${campos.length} certas${vazias ? `, ${vazias} em branco` : ''}.`
  }
  secao.addEventListener('click', (e) => {
    const acao = e.target.closest('[data-acao]')?.dataset.acao
    if (acao === 'conferir') conferir()
    if (acao === 'ver' || acao === 'limpar') {
      campos.forEach((c) => {
        c.value = acao === 'ver' ? c.dataset.r : ''
        c.classList.remove('ok', 'erro')
        if (acao === 'ver') c.size = Math.max(4, Math.min(c.dataset.r.length + 1, 34))
      })
      aviso.textContent = acao === 'ver' ? 'Respostas conforme o texto da lei.' : ''
    }
  })
  secao.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && e.target.matches('input')) conferir()
  })
}
