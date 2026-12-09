# Plataforma nova de concursos (cópia do Prova X)

Criada em 03/12/2026 a partir de `origin/main` (17622cb) do Prova X. Escopo: `Desktop\apps-concurso\plataforma-nova\PRIMEIRA-VERSAO.md`.

## Isolamento (não desfazer sem OK do dono)
- Banco próprio desde 09/12/2026: Supabase `provax-plataforma` (ref qbhxnkcuvivcvzcvqpqh, plano grátis, São Paulo), nunca o `prova-x-app` do app no ar. Migrações 0001–0004 e 0006–0009 aplicadas (a 0002 entrou junto com a 0001; a 0005 precisa do pg_cron e não foi aplicada). Endereço e chave pública no app, em `api/`, na landing de trânsito e no `connect-src` de `public/_headers`.
- Conta grátis do Supabase aceita 2 bancos ligados: o MassaFit foi PAUSADO em 09/12/2026 para abrir espaço (religar no painel, pausando outro). O dono não quer pagar nada por enquanto.
- Teste feito no computador (09/12/2026): aluno de teste criado direto no banco (e-mail `aluno.teste@plataforma.test`, senha fora do projeto), login e sincronia funcionaram; com `VITE_COBRANCA=1` a Aula 2 de Penal ficou fechada e abriu depois de uma assinatura inserida à mão (`plano = 'teste-manual'`). Apagar esse aluno e a assinatura antes de abrir para o público.
- Falta para vender de verdade: e-mail de confirmação (o e-mail grátis do Supabase só manda para quem é da equipe; ver SMTP grátis), endereço do site no Auth (Site URL e Redirect URLs), funções `hotmart-webhook` e `excluir-conta` no banco novo, produto/webhook na Hotmart (precisa de OK do dono) e publicar.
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
- Prontas as aulas 1 (Princípios), 2 (Aplicação da lei penal), 3 (Fato típico e tipicidade), 4 (Dolo, culpa e erro de tipo), 5 (Consumação, tentativa e crime impossível), 6 (Punibilidade e sua extinção), 7 (Ilicitude e suas excludentes), 8 (Culpabilidade), 9 (Crimes contra a pessoa), 10 (Crimes contra o patrimônio), 11 (Crimes contra a dignidade sexual), 12 (Crimes contra a incolumidade pública), 13 (Crimes contra a fé pública) e 14 (Crimes contra a Administração Pública): o curso está completo. 153 tópicos, 872 questões (575 de prova, 67 delas da PRF, parte de curso de formação; as de FGV, VUNESP, FCC e outras bancas vieram da apostila nas aulas 9 a 12; o resto das de prova é Cebraspe; 297 inéditas), 340 flashcards. Os 3 módulos estão completos. Sem podcast e sem levantamento de peso no radar. O dono aprovou o molde em 03/12/2026. As questões da PRF não têm gabarito oficial conferido: o gabarito é análise do texto legal.
- Para o aluno, a divisão da aula se chama "tópico" (pedido do dono, 03/12/2026). No código, JSON e CSS continua `bloco`. "Bloco 1/2/3" é só o bloco da prova. Ao publicar, mudar junto a página de vendas, o app e a aula "Comece por aqui" da Hotmart.
- Endereços (analisado em 03/12/2026, nada alterado): `/prf/` e `/legislacao-transito/` são pastas no mesmo domínio; não precisa refazer Cloudflare, DNS nem e-mail. Trocar só no dia de publicar: no ar, `/prf/` ainda vende o curso de trânsito.
- Fonte do dono: apostila em `Desktop\ProvaX\3-conteudo-fonte\Curso\Penal` (só leitura). Texto das aulas é escrito do zero a partir de lei, STF e STJ; comentários reescritos. Não copiar livro ou curso de professor nem usar nome deles na venda.
- Questões: as da apostila, com a fonte impressa nela (só amostra conferida na origem: PRF 2019 e 2013, PC-PE 2023, POLC-AL 2023); prova real nova só Cebraspe/CESPE, PRF primeiro; o resto é "Inédita". Não repetir enunciado de prova como inédita.
- Ids: questão `a<100+aula>-q<NN>` e flashcard `c9<NNN>`. Fugir desse padrão quebra caderno, "achei um erro" e o banco.
- Ferramentas por matéria: `src/nucleo/materia-atual.js` (simulado, flashcards, busca, estatísticas, radar). Revisão, caderno e plano juntam as matérias. Questão do dia, infrações e teste grátis seguem só Trânsito. Com cobrança ligada, `aula-01` de Penal também sai como amostra grátis.
- A apostila está desatualizada em pontos da parte geral e, para os crimes em espécie, há leis de 2025 e 2026 a conferir antes de escrever (15.280/2025, 15.353, 15.358, 15.384, 15.397, 15.425 e 15.517/2026).
- Aula 6: sem item da PRF sobre punibilidade nas páginas consultadas. Art. 115 já com a Lei 15.160/2025 (sem redução em violência sexual contra a mulher). A Lei 15.358/2026 revogou o art. 180, § 5º (conferir antes da aula 10).
- Aula 7: art. 25, parágrafo único (Lei 13.964/2019), Lei 13.060/2014 art. 2º e ADPF 779 (honra) conferidos em 04/12/2026. Item da PRF reescrito leva "adaptada" na fonte.
- Aula 8: súmulas STJ 74, 527 e 605 (527 e 605 conferidas em busca em 04/12/2026). PRF 2013 sobre embriaguez fortuita: gabarito E é análise própria. A questão PRF 2014 sobre coação física já está na aula 3; não repetir.
- Aula 9 (17 tópicos): texto do CP lido em 03/12/2026, com Leis 14.994/2024, 15.134, 15.159 e 15.163/2025, 15.358, 15.384 e 15.455/2026; rol de hediondos (Lei 8.072) lido no Planalto em 04/12/2026. Ficaram de fora questões da apostila superadas pela lei nova ou sem banca/ano. Gabaritos da PRF são análise própria.
- Aula 10 (16 tópicos, 87 questões, 75 de prova, 8 da PRF): CP lido em 03/12/2026; Lei 15.397/2026 conferida no Planalto em 04/12/2026 (penas de furto, roubo, estelionato e receptação; estelionato volta a ação pública incondicionada); revogação do art. 180, § 5º, pela Lei 15.358/2026 conferida em busca. Questões Cebraspe novas vieram do QConcursos, sem gabarito oficial visível: gabarito é análise própria. Conferidos em busca em 04/12/2026: Temas 934, 1144 e 1166 e Súmulas 442 e 582 do STJ. Tema 1087, Súmulas 17, 24, 96, 443, 511 e 567 do STJ e 246, 603 e 610 do STF vieram de memória: conferir antes de publicar.
- Aula 11 (13 tópicos, 79 questões, 48 de prova, 1 da PRF): CP lido em 06/12/2026; Lei 15.280/2025 (penas novas dos arts. 217-A, 218, 218-A, 218-B, 218-C; art. 338-A; CPP 300-A; LEP 119-A) e Lei 15.353/2026 (art. 217-A, §§ 4º-A e 5º) conferidas no Planalto. Gabaritos Cebraspe são análise própria (QConcursos esconde o gabarito). Vieram de busca, não de leitura da lei ou da decisão: teses do STJ (Súmula 593/Tema 918, contemplação lasciva, crime único, beijo lascivo, não desclassificar 217-A para 215-A; só o HC 325.411/SP tem número), "boa noite Cinderela" no 217-A, § 1º, e professor/líder religioso fora do art. 216-A. Lista de hediondos (Lei 8.072) citada sem números de inciso e não relida. Ano 2013 do 10º Exame OAB (FGV) é inferido. Não resolvido: o que fazer com as questões de FCC/VUNESP/FGV da apostila.
- Aula 12 (10 tópicos, 61 questões, 23 de prova, nenhuma da PRF: não achei item da PRF sobre o tema): CP lido em 06/12/2026, já com a Lei 15.397/2026 (art. 266: pena de 2 a 4 anos e multa; § 2º em dobro na calamidade e no furto/dano de equipamento de telecomunicação) e a Lei 15.425/2026 (art. 282: médico veterinário, pena de 6 meses a 2 anos, §§ 1º a 5º). Gabaritos Cebraspe são oficiais (a página de filtro do QConcursos mostra as respostas). Tema 1003 do STF (pena do art. 273, § 1º-B, I) conferido em site secundário, porque a página do STF estava bloqueada. Hediondos (epidemia com morte e art. 273) citados de memória. Dois itens VUNESP da apostila levam "adaptada".
- Aula 13 (10 tópicos, 64 questões, 44 de prova, todas Cebraspe, 5 da PRF): CP lido em 08/12/2026 (arts. 289 a 311-A; a única mudança recente é a Lei 14.562/2023 no art. 311; as leis de 2025–2026 não tocaram a fé pública). Gabaritos das listas do QConcursos são oficiais; os itens PC-BA 2013 (Celso, CNH falsa) e PRF curso de formação 2020, 2ª prova (documento falso x falsificado) têm gabarito por análise própria. Súmula 546 do STJ (competência no uso de documento falso) veio de memória. Julgado do STJ de 2026 sobre fita isolante na placa (AgRg no HC 1.076.950/SP) visto só em resultado de busca. Ficou de fora o item da apostila sobre declaração falsa na inscrição da OAB, porque o QConcursos marca questão parecida de 2025 como desatualizada.
- Aula 14 (10 tópicos, 128 questões, 117 de prova, todas Cebraspe, 13 da PRF): CP lido em 08/12/2026 (arts. 312 a 359-H). Mudanças recentes que entraram: art. 338-A (descumprir medida protetiva, Lei 15.280/2025) e art. 337-A, §§ 5º e 6º (devedor contumaz, Lei Complementar 225/2026, conferida no Planalto). Gabaritos das listas do QConcursos são oficiais (PRF 2004, 2013, 2019, 2021 e cursos de formação 2015, 2016 e 2020). Vieram de memória, sem nova busca: STF ADPF 496 (desacato continua crime), STJ Tema 1060 (desobedecer à ordem de parada é crime), Tema 1143 (cigarros até 1.000 maços), Tema 933 e Súmula 599. Ficaram de fora: itens da apostila de FGV e VUNESP sobre licitações, o item de evasão com gabarito ambíguo, o do peculato eletrônico com gabarito impreciso e o item do curso de formação 2014 sobre corrupção ativa, que já estava na aula 5.
- Cópia no GitHub privado: toledigital01-del/provax-plataforma (criada em 04/12/2026; commit só quando o dono pedir). Salvo com o curso de Penal completo (aulas 1 a 14) em 08/12/2026 (f344020). Geradores das aulas de Penal em `ferramentas/conteudo-penal` (copiar os das aulas novas ao salvar).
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
- Banco e login prontos no computador (ver Isolamento); falta e-mail de confirmação, Hotmart e publicar. Ligar a Athena.
- A tabela `permissoes` da 0009 ainda não é usada pelo app (o acesso segue a regra do Prova X).
- Envio de material pelo aluno: fora desta fase.

## Layout no computador (ajuste do dono, 03/12/2026)
- Ele não gostou de tela com uma coluna comprida e outra curta. Manter blocos pareados com a mesma altura ou lista na largura toda em grade.
- Início: destaque, duas colunas iguais e ferramentas em grade. Radar: pegadinhas recolhidas por aula. Matéria, Podcast, Infrações, Caderno e TAF sem coluna lateral.
- Quer clean, minimalista e premium, com degradê nos botões principais, sem cara de site feito por IA. Cores aprovadas.
