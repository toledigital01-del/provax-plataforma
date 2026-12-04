// Menu principal. No computador fica na lateral, com as disciplinas do edital; no celular é a barra de baixo.
import { cursoEscolhido, CURSOS } from './nucleo/cursos.js'
import { esc } from './nucleo/ui.js'

const svg = (corpo) => `<span aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${corpo}</svg></span>`

const ITENS = [
  { aba: 'inicio', href: '#/', nome: 'Início', ico: '<path d="M3 11 12 4l9 7M5 10v10h14V10"/>' },
  { aba: 'simulado', href: '#/simulado', nome: 'Simulado', ico: '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>' },
  { aba: 'revisao', href: '#/revisao', nome: 'Revisão', ico: '<path d="M3 12a9 9 0 0 1 15.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.2L3 16M3 21v-5h5"/>', selo: true },
  { aba: 'stats', href: '#/estatisticas', nome: 'Estatísticas', ico: '<path d="M5 20v-8M12 20V4M19 20v-5"/>' },
  { aba: 'taf', href: '#/taf', nome: 'TAF', ico: '<path d="M6 7v10M3 9v6M18 7v10M21 9v6M6 12h12"/>' },
  { aba: 'materia', href: '#/curso/prf', nome: 'Disciplinas', ico: '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 21V5"/>' },
]

export const htmlDoMenu = () => `
  <nav class="abas" aria-label="Navegação principal">
    <a class="menu-curso" href="#/cursos"><strong></strong><span>Trocar</span></a>
    ${ITENS.map((i) => `<a class="aba aba-${i.aba}" href="${i.href}" data-aba="${i.aba}">${svg(i.ico)}${i.nome}${i.selo ? '<i id="selo-revisao" hidden></i>' : ''}</a>`).join('')}
    <div class="menu-materias"></div>
  </nav>`

/** Atualiza o menu a cada tela: item ativo, curso escolhido e a lista de disciplinas. */
export function atualizarMenu(nav, hash, aba) {
  const curso = cursoEscolhido() || CURSOS[0]
  nav.querySelector('.menu-curso strong').textContent = curso.sigla
  nav.querySelector('.menu-curso').setAttribute('aria-label', `Curso ${curso.titulo}. Trocar de curso.`)
  nav.querySelector('.aba-materia').setAttribute('href', `#/curso/${curso.id}`)
  nav.querySelectorAll('a.aba').forEach((a) => a.classList.toggle('ativa', a.dataset.aba === aba))
  const aberta = (hash.match(/^#\/(?:materia|aula|radar)\/([\w-]+)/) || [])[1]
  nav.querySelector('.menu-materias').innerHTML = curso.blocos
    .map(
      (b) => `${b.nome ? `<p class="menu-bloco">${esc(b.nome)}</p>` : ''}${b.materias
        .map((m) => {
          const nome = esc(m.curto || m.nome)
          if (!m.id) return `<span class="menu-materia em-preparo">${nome}<span class="so-leitor">, em preparação</span></span>`
          return `<a class="menu-materia${m.id === aberta ? ' aberta' : ''}" href="#/materia/${m.id}">${nome}</a>`
        })
        .join('')}`,
    )
    .join('')
}
