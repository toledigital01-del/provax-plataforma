# Plataforma nova de concursos (cópia do Prova X)

Criada em 03/12/2026 a partir de `origin/main` (17622cb) do Prova X. Escopo: `Desktop\apps-concurso\plataforma-nova\PRIMEIRA-VERSAO.md`.

## Isolamento (não desfazer sem OK do dono)
- Banco desligado: endereços trocados por `nuvem-desligada.invalid`, sem chave. Login e sincronização não funcionam.
- Pixel vazio, links de pagamento em `#`, Worker renomeado para `provax-plataforma-copia`, `.github` removido, sem repositório remoto.
- Antes de publicar: banco próprio, revisar `public/_headers`, as páginas públicas e os textos com provaxai.com.br.
- O README e `docs/` vieram do app no ar e não valem para esta cópia.

## Feito
- Tela do bloco com métodos em abas (Aula, Resumo, Lei, Lacunas, Questões, Flashcards) e painel da Athena (`src/telas/athena.js`).
- Visual novo (03/12/2026) em `src/estilos-premium.css`, importado por último: menu lateral no computador, Início refeito (`src/telas/inicio.js`), Matéria e Assunto. Amarelo só para "você está aqui" e progresso.
- Lacunas sem IA (`src/nucleo/lacunas.js`): só números com unidade no texto da lei; a aba aparece com 2 ou mais (148 de 323 blocos).
- Athena preparada e desligada: `api/_athena.js` (servidor), `api/_athena-modelo.js` (chamada da IA, não importada), `supabase/migracoes/0009_produtos_e_athena.sql` (escrita, não aplicada).

## Cursos e endereços (definidos pelo dono, 03/12/2026)
- A plataforma tem vários cursos. Hoje: **PRF completo** (`prf`: 14 matérias do edital + TAF; só Trânsito tem conteúdo) e **Legislação de Trânsito** (`legislacao-transito`: a matéria + TAF). Catálogo em `src/nucleo/cursos.js`; progresso é um só.
- `www.provaxai.com.br` = página principal (`public/vitrine/`, servida na raiz do www pelo Worker); `/prf/` = página do curso PRF completo; `/legislacao-transito/` = página de vendas do trânsito (a antiga `/prf/` do app no ar). `/vendas` e `/ig` vão para a de trânsito. `public/links-app.js` manda os botões do www para o app.
- **Ao publicar:** `/prf/` muda de produto. Antes, trocar o link dos anúncios e conferir bio, e-mails e Hotmart para `/legislacao-transito/`. Nada disso foi feito no site no ar.
- No app: TAF e Matérias (por bloco) no menu lateral; primeira visita escolhe o curso (`#/cursos`); página do curso em `#/curso/<id>`. No curso completo, matéria sem conteúdo aparece como "em preparação": não vender como completo antes de haver conteúdo.
- Nomes das matérias conferidos no texto do edital de 2021; número de questões por bloco veio de notícia da Folha Dirigida: conferir no edital antes de vender.

## Direito Penal (começado em 03/12/2026)
- Prontas as aulas 1 (Princípios), 2 (Aplicação da lei penal), 3 (Fato típico e tipicidade), 4 (Dolo, culpa e erro de tipo), 5 (Consumação, tentativa e crime impossível) e 6 (Punibilidade e sua extinção): 58 tópicos, 309 questões (168 de prova Cebraspe, 24 delas da PRF, parte de curso de formação; 141 inéditas), 128 flashcards. Aulas 7–14 aparecem "em breve". Sem podcast e sem levantamento de peso no radar. O dono aprovou o molde em 03/12/2026. As questões da PRF não têm gabarito oficial conferido: o gabarito é análise do texto legal.
- Para o aluno, a divisão da aula se chama "tópico" (pedido do dono, 03/12/2026). No código, JSON e CSS continua `bloco`. "Bloco 1/2/3" é só o bloco da prova. Ao publicar, mudar junto a página de vendas, o app e a aula "Comece por aqui" da Hotmart.
- Endereços (analisado em 03/12/2026, nada alterado): `/prf/` e `/legislacao-transito/` são pastas no mesmo domínio; não precisa refazer Cloudflare, DNS nem e-mail. Trocar só no dia de publicar: no ar, `/prf/` ainda vende o curso de trânsito.
- Fonte do dono: apostila em `Desktop\ProvaX\3-conteudo-fonte\Curso\Penal` (só leitura). Texto das aulas é escrito do zero a partir de lei, STF e STJ; comentários reescritos. Não copiar livro ou curso de professor nem usar nome deles na venda.
- Questões: as da apostila, com a fonte impressa nela (só amostra conferida na origem: PRF 2019 e 2013, PC-PE 2023, POLC-AL 2023); prova real nova só Cebraspe/CESPE, PRF primeiro; o resto é "Inédita". Não repetir enunciado de prova como inédita.
- Ids: questão `a<100+aula>-q<NN>` e flashcard `c9<NNN>`. Fugir desse padrão quebra caderno, "achei um erro" e o banco.
- Ferramentas por matéria: `src/nucleo/materia-atual.js` (simulado, flashcards, busca, estatísticas, radar). Revisão, caderno e plano juntam as matérias. Questão do dia, infrações e teste grátis seguem só Trânsito. Com cobrança ligada, `aula-01` de Penal também sai como amostra grátis.
- A apostila está desatualizada em pontos da parte geral e, para os crimes em espécie, há leis de 2025 e 2026 a conferir antes de escrever (15.280/2025, 15.353, 15.358, 15.384, 15.397, 15.425 e 15.517/2026).
- Aula 6: sem item da PRF sobre punibilidade nas páginas consultadas. Art. 115 já com a Lei 15.160/2025 (sem redução em violência sexual contra a mulher). A Lei 15.358/2026 revogou o art. 180, § 5º (conferir antes da aula 10).
- Nome para o aluno: "disciplina" (não "matéria"), desde 04/12/2026; nas listas, "Aula 1", "Aula 2"… (nunca só o número). No código e nos arquivos continua `materia`.

## Como ligar a Athena
Precisa de OK do dono antes: cria custo.
1. Criar o banco novo da plataforma (nunca o do Prova X no ar), aplicar as migrações nele e testar a 0009. Cadastrar a chave pública e o endereço no app, no Worker e em `public/_headers` (connect-src).
2. `npm install @anthropic-ai/sdk`.
3. Em `worker/index.js`: importar `chamarModelo` de `api/_athena-modelo.js` e usar `criarAthena({ modelo: chamarModelo })`.
4. No painel da Cloudflare (nunca em arquivo ou chat): segredos `ANTHROPIC_API_KEY` e `SUPABASE_SERVICE_KEY`; variáveis `SUPABASE_URL`, `SUPABASE_CHAVE_PUBLICA`, `ATHENA_TETO_USD` e, por último, `ATHENA_ATIVA=1`.
5. Na conta da IA, o dono põe crédito e limite mensal.
6. `ATHENA_IA = true` em `src/nucleo/config.js`, `npm run teste` e as 40 dúvidas reais (PRIMEIRA-VERSAO, seção 11).

Limites: 10 perguntas por dia (assinante), 3 (teste grátis), teto padrão de US$ 15 no mês. Os botões prontos não gastam IA. Para desligar: tirar `ATHENA_ATIVA`.

## Pendências
- Banco, login e compra de teste; ligar a Athena; Direito Penal.
- A tabela `permissoes` da 0009 ainda não é usada pelo app (o acesso segue a regra do Prova X).
- `scripts/teste-revisao.mjs` tem 4 falhas que já existem no original; como o `npm run teste` para nelas, rodar os demais um a um.
- Envio de material pelo aluno: fora desta fase.

## Layout no computador (ajuste do dono, 03/12/2026)
- Ele não gostou de tela com uma coluna comprida e outra curta. Manter blocos pareados com a mesma altura ou lista na largura toda em grade.
- Início: destaque, duas colunas iguais e ferramentas em grade. Radar: pegadinhas recolhidas por aula. Matéria, Podcast, Infrações, Caderno e TAF sem coluna lateral.
- Quer clean, minimalista e premium, com degradê nos botões principais, sem cara de site feito por IA. Cores aprovadas.
