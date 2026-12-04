// Qual matéria as ferramentas (simulado, flashcards, busca, estatísticas, radar) mostram: a última que o aluno abriu,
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
    `<div class="filtros seletor-materia" role="group" aria-label="Disciplina">${prontas.map((m) => `<button type="button" class="filtro" data-materia="${m.id}" aria-pressed="${m.id === atual}">${esc(m.nome)}</button>`).join('')}</div>`,
  )
  raiz.querySelectorAll('[data-materia]').forEach((b) =>
    b.addEventListener('click', () => {
      if (b.dataset.materia === materiaAtual()) return
      lembrarMateria(b.dataset.materia)
      redesenhar()
    }),
  )
}
