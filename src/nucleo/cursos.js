// Os cursos da plataforma: o concurso completo (disciplinas do edital separadas por bloco) ou uma disciplina vendida sozinha.
// A mesma disciplina pode estar em mais de um curso: o progresso do aluno é um só.
// Disciplina com `id` tem conteúdo publicado em public/conteudo/<id>; sem `id`, aparece como "em preparação".
// Ao publicar uma disciplina nova: dar o `id` aqui, cadastrar em public/conteudo/materias.json e atualizar public/vitrine/index.html.
//
// Lista da PRF: provas objetivas do edital de 2021. Nomes das disciplinas conferidos no texto do edital; blocos e número de questões,
// em notícia da Folha Dirigida (03/12/2026): conferir o número no edital oficial antes de vender.
// Ids de questão têm de seguir o padrão a<número>-q<número> (caderno, avisos de erro e banco dependem dele): Trânsito usa a1 a a99,
// Direito Penal a101 em diante, Direito Processual Penal a201 em diante; flashcards de Penal c9001 em diante, de Processo Penal c7001 em diante.

export const CURSOS = [
  {
    id: 'prf',
    sigla: 'PRF completo',
    selo: 'PRF',
    titulo: 'PRF completo',
    nome: 'Polícia Rodoviária Federal',
    descricao: 'Policial Rodoviário Federal, com as disciplinas do edital.',
    apresentacao: 'Policial Rodoviário Federal. Disciplinas do edital de 2021, o mais recente; o próximo pode mudar.',
    taf: true,
    blocos: [
      {
        nome: 'Bloco 1',
        questoes: 55,
        materias: [
          { nome: 'Língua Portuguesa' },
          { nome: 'Raciocínio Lógico-Matemático' },
          { nome: 'Informática' },
          { nome: 'Física' },
          { nome: 'Ética e Cidadania' },
          { nome: 'Geopolítica' },
          { nome: 'Língua Estrangeira (Inglês ou Espanhol)', curto: 'Inglês ou Espanhol' },
        ],
      },
      { nome: 'Bloco 2', questoes: 30, materias: [{ nome: 'Legislação de Trânsito', id: 'legislacao-transito' }] },
      {
        nome: 'Bloco 3',
        questoes: 35,
        materias: [
          { nome: 'Direito Administrativo' },
          { nome: 'Direito Constitucional' },
          { nome: 'Direito Penal', id: 'direito-penal' },
          { nome: 'Direito Processual Penal', id: 'direito-processual-penal' },
          { nome: 'Legislação Especial' },
          { nome: 'Direitos Humanos', id: 'direitos-humanos' },
        ],
      },
    ],
  },
  {
    id: 'legislacao-transito',
    sigla: 'Trânsito',
    selo: 'LT',
    titulo: 'Legislação de Trânsito',
    nome: 'Legislação de Trânsito',
    descricao: 'Só a disciplina de trânsito para o concurso da PRF.',
    apresentacao: 'A disciplina de trânsito para o concurso da PRF: 30 das 120 questões objetivas no edital de 2021.',
    pagina: '/transito/',
    taf: true,
    blocos: [{ materias: [{ nome: 'Legislação de Trânsito', id: 'legislacao-transito' }] }],
  },
]

const CHAVE = 'pxlt.curso'

export const cursoPorId = (id) => CURSOS.find((c) => c.id === id) || null
export const materiasDoCurso = (curso) => curso.blocos.flatMap((b) => b.materias)

/** O curso que o aluno escolheu neste aparelho (ou null, se ainda não escolheu). */
export function cursoEscolhido() {
  try {
    return cursoPorId(localStorage.getItem(CHAVE))
  } catch {
    return null
  }
}

export function escolherCurso(id) {
  try {
    if (cursoPorId(id)) localStorage.setItem(CHAVE, id)
  } catch {
    /* sem armazenamento: o aluno escolhe de novo na próxima visita */
  }
}
