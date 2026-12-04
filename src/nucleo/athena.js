// De onde vem a resposta da Athena. Enquanto ATHENA_IA for false, nada sai do aparelho: as respostas são trechos do próprio bloco.
// Com ATHENA_IA true, o app pede ao servidor (/api/athena), e é o servidor que confere acesso, limite e teto de gasto.
import { ATHENA_IA } from './config.js'
import { tokenAtual } from './nuvem.js'

export const iaLigada = () => ATHENA_IA

/** Devolve { texto, fonte, restantes }. Em caso de recusa do servidor, lança Error com a frase para o aluno. */
export async function perguntarAoServidor({ materia, aula, bloco, pergunta }, { buscar = (...a) => fetch(...a), token = tokenAtual } = {}) {
  const t = await token()
  if (!t) throw new Error('Entre na sua conta para perguntar à Athena.')
  let r
  try {
    r = await buscar('/api/athena', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${t}` },
      body: JSON.stringify({ materia, aula, bloco, pergunta }),
    })
  } catch {
    throw new Error('Sem conexão. A Athena precisa de internet; o resto do material continua aqui.')
  }
  const corpo = await r.json().catch(() => null)
  if (!r.ok || !corpo?.texto) throw new Error(corpo?.erro || 'A Athena não conseguiu responder agora. Tente de novo daqui a pouco.')
  return corpo
}
