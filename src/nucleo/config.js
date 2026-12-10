// Cobrança. Enquanto VITE_COBRANCA não for "1" (no build), o app continua 100% aberto, como sempre foi.
// Para ligar: na Cloudflare, no Worker prova-x, em Settings > Build > Variables, criar VITE_COBRANCA=1 e publicar de novo. O build então tira do site as aulas pagas (ver scripts/proteger-conteudo.mjs) e o app passa a pedir a assinatura.
// (o "?." deixa o arquivo funcionar também nos testes que rodam no Node, onde import.meta.env não existe)
const ENV = import.meta.env || {}
export const COBRANCA = ENV.VITE_COBRANCA === '1'

// Aulas liberadas para quem ainda não assina (a amostra). O mesmo valor está em api/_conteudo.js e scripts/proteger-conteudo.mjs.
export const AULAS_GRATIS = ['aula-01']

// Treino do TAF: quem não assina usa uma amostra (nota dos 5 testes, cronômetros, regras dos testes e as primeiras semanas do plano).
// O plano completo e o histórico com gráfico são da assinatura. Para mudar a amostra, mexa só aqui.
export const TAF_SEMANAS_GRATIS = 1

// Athena com IA. false = demonstração (nada sai do aparelho). Só ligar junto com o servidor: ver CLAUDE.md, "Como ligar a Athena".
export const ATHENA_IA = false

export const GARANTIA_DIAS = 7

// E-mail de suporte mostrado nas páginas de termos. Se ficar vazio, as páginas mandam o aluno para o suporte da Hotmart.
export const SUPORTE_EMAIL = 'contato@provaxai.com.br'

// ID do Pixel da Meta (Gerenciador de Eventos > Fontes de dados > seu Pixel). Fica vazio até você ter o ID: enquanto estiver vazio,
// nada é carregado e o aviso de cookies não aparece. Para ligar, preencha aqui E em public/legislacao-transito/pixel.js (a página de vendas tem a própria cópia).
export const META_PIXEL_ID = ''

// Preços mostrados na tela de assinatura. O valor que vale é o que está cadastrado na Hotmart (produto 9204284, assinatura "Prova X · PRF completo"): mantenha os dois iguais.
// Os links são as páginas de pagamento de cada plano na Hotmart (são públicos, como qualquer link de venda).
export const PLANOS = [
  { id: 'mensal', nome: 'Mensal', preco: 'R$ 29,90', detalhe: 'por mês', link: 'https://pay.hotmart.com/O108878204N?off=3k88e09r' },
  { id: 'anual', nome: 'Anual', preco: 'R$ 197,00', detalhe: 'por 12 meses · R$ 16,42 por mês à vista · ou em até 12x no cartão (com acréscimo)', economia: 'Economize R$ 161,80 sobre 12 meses de mensal', link: 'https://pay.hotmart.com/O108878204N?off=rkyazcsi', destaque: true },
]
