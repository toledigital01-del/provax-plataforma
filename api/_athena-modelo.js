// A única parte que fala com a IA, pelo pacote oficial da Anthropic. AINDA NÃO É IMPORTADA POR NINGUÉM (o pacote não está instalado).
// Para ligar: 1) npm install @anthropic-ai/sdk  2) em worker/index.js, importar chamarModelo e passar em criarAthena({ modelo: chamarModelo })
// 3) criar os segredos no painel da Cloudflare (nunca em arquivo): ANTHROPIC_API_KEY e SUPABASE_SERVICE_KEY.
import Anthropic from '@anthropic-ai/sdk'

export async function chamarModelo({ modelo, sistema, pergunta, maxTokens }, env) {
  const cliente = new Anthropic({ apiKey: env.ANTHROPIC_API_KEY, maxRetries: 1 })
  const r = await cliente.messages.create({
    model: modelo,
    max_tokens: maxTokens,
    system: sistema,
    messages: [{ role: 'user', content: pergunta }],
  })
  const texto = r.content
    .filter((p) => p.type === 'text')
    .map((p) => p.text)
    .join('\n')
    .trim()
  return { texto: r.stop_reason === 'refusal' ? '' : texto, entrada: r.usage.input_tokens, saida: r.usage.output_tokens }
}
