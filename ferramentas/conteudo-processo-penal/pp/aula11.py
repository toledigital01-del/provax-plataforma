"""Aula 11 de Direito Processual Penal: inquérito policial e diligências investigatórias
(edital PRF 2021, item 4). Lido no Planalto em 16/12/2026: CPP (arts. 3º-B, 4º a 23, 13-A, 13-B e 14-A).
Conferido em 16/12/2026 em documentos do STF: ADIs 2.943, 3.309 e 3.318 (investigação pelo MP),
ADIs 6.298 e outras (juiz das garantias, notícias) e ADI 5.642 (arts. 13-A e 13-B).
De memória, conferir se houver dúvida: texto da SV 14, Súmula 444 do STJ, Lei 12.830/2013,
Lei 8.906 art. 7º. Da apostila, sem conferência própria: ADI 7447 (autoridade com foro).
Questões de prova: apostila do dono (aulas 03a, 03b e 03c), com a fonte impressa nela; comentários reescritos."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '

B.append(bloco(
'O que é o inquérito e quem o conduz', 'alta', 'CPP, arts. 4º e 12; Lei 12.830/2013',
'''CPP, art. 4º A polícia judiciária será exercida pelas autoridades policiais no território de suas respectivas circunscrições e terá por fim a apuração das infrações penais e da sua autoria.
Parágrafo único. A competência definida neste artigo não excluirá a de autoridades administrativas, a quem por lei seja cometida a mesma função.

CPP, art. 12. O inquérito policial acompanhará a denúncia ou queixa, sempre que servir de base a uma ou outra.''',
'**Inquérito policial** é o conjunto de diligências para apurar **se houve infração** e **quem foi o autor**, a fim de que o titular da ação possa ir a juízo.\n\n**Natureza:** É **procedimento administrativo**, **antes** do processo. Não é processo: não há acusação formada nem réu (há **investigado** e, depois, **indiciado**).\n\n**Quem conduz:** O **delegado de polícia** (Polícia Civil ou Polícia Federal). O **Ministério Público não preside inquérito**, e o controle externo não lhe permite tomar o inquérito para si.\n\n**E a PRF?** A PRF faz **policiamento ostensivo** das rodovias federais (CF, art. 144, § 2º). Não é polícia judiciária e **não instaura inquérito**: apresenta a ocorrência, as pessoas e o material à autoridade competente. O que você registra é o ponto de partida da investigação.\n\n**Outras investigações existem** (art. 4º, parágrafo único): CPI, fiscalização tributária, inquérito civil, procedimento do MP.',
['Procedimento administrativo, anterior ao processo.', 'Presidido pelo delegado de polícia.', 'PRF não instaura inquérito.', 'Outras autoridades também podem apurar.'],
'Inquérito é do DELEGADO; a ocorrência começa com quem está na PISTA.',
['Dizer que o inquérito é fase do processo.', 'Dizer que o MP preside o inquérito policial.', 'Dizer que só a polícia pode investigar infrações.'],
[
 ce('O inquérito é procedimento de natureza administrativa, cuja finalidade é obter informações sobre a autoria e a materialidade do delito.', 'C', 'É pré-processual.', 'CPP, art. 4º', P + 'PF · Agente · 2018 (adaptada)'),
 ce('No controle externo da atividade policial, o membro do Ministério Público pode avocar a presidência do inquérito para dar andamento à investigação.', 'E', 'O controle externo não permite assumir a atividade da polícia; o MP pode abrir procedimento próprio.', 'CPP, art. 4º', P + 'MPE-SC · Promotor · 2023 (adaptada)'),
 ce('O inquérito pode ser presidido por representante do Ministério Público, mediante prévia determinação judicial.', 'E', 'Só a autoridade policial preside o inquérito.', 'Lei 12.830/2013', P + 'PC-GO · Escrivão · 2016 (adaptada)'),
 ce('A competência da polícia judiciária para apurar infrações exclui a de qualquer outra autoridade administrativa.', 'E', 'O parágrafo único diz o contrário.', 'CPP, art. 4º, parágrafo único'),
 ce('O inquérito acompanhará a denúncia ou a queixa sempre que servir de base a uma ou outra.', 'C', 'Art. 12.', 'CPP, art. 12'),
]))

B.append(bloco(
'As características que a banca cobra', 'alta', 'CPP, arts. 9º, 14, 17 e 20',
'''CPP, art. 9º Todas as peças do inquérito policial serão, num só processado, reduzidas a escrito ou datilografadas e, neste caso, rubricadas pela autoridade.

CPP, art. 17. A autoridade policial não poderá mandar arquivar autos de inquérito.

CPP, art. 20. A autoridade assegurará no inquérito o sigilo necessário à elucidação do fato ou exigido pelo interesse da sociedade.''',
'**As oito características:**\n- **escrito:** tudo é reduzido a escrito (art. 9º);\n- **sigiloso:** para o público (art. 20);\n- **inquisitivo:** sem contraditório pleno;\n- **oficioso:** em ação pública incondicionada, instaura **de ofício**;\n- **oficial:** conduzido por **órgão do Estado**, mesmo em ação privada;\n- **indisponível:** o delegado **não arquiva** (art. 17);\n- **dispensável:** a denúncia pode existir sem ele;\n- **discricionário:** o delegado escolhe **como** conduzir (art. 14), não **se** vai instaurar.\n\n**Par que confunde:** **oficioso** = age de ofício; **oficial** = é feito por órgão do Estado.\n\n**Discricionariedade não é arbitrariedade:** E o **exame de corpo de delito** não pode ser negado (art. 184).',
['Escrito, sigiloso e inquisitivo.', 'Indisponível: delegado não arquiva.', 'Dispensável para a denúncia.', 'Oficioso é diferente de oficial.'],
'OFICIOSO age sozinho; OFICIAL é do Estado.',
['Trocar oficiosidade por oficialidade.', 'Dizer que o delegado arquiva quando o fato é atípico.', 'Dizer que o inquérito é indispensável à denúncia.'],
[
 me('"O inquérito policial é atividade investigatória realizada por órgãos oficiais, não podendo ficar a cargo do particular, ainda que a ação caiba ao ofendido." O texto trata da:', ['natureza escrita.', 'indisponibilidade.', 'oficiosidade.', 'oficialidade.', 'dispensabilidade.'], 'D', 'Oficialidade é a condução por órgão do Estado.', 'CPP, art. 4º', P + 'PC-RJ · Delegado · 2022 (adaptada)'),
 ce('O Ministério Público pode oferecer a denúncia ainda que não disponha do inquérito relatado pela autoridade policial.', 'C', 'O inquérito é dispensável.', 'CPP, art. 39, § 5º', P + 'PRF · Policial Rodoviário Federal · 2013'),
 me('O inquérito policial é um procedimento:', ['de natureza inquisitiva.', 'indispensável.', 'público em todos os seus atos.', 'passível de ser presidido pelo Ministério Público.', 'não oficioso.'], 'A', 'É inquisitivo, dispensável, sigiloso, presidido pelo delegado e oficioso.', 'CPP, arts. 4º e 20', P + 'PM-SC · Soldado · 2023 (adaptada)'),
 ce('As investigações policiais são sempre públicas, pelo interesse da sociedade no esclarecimento dos crimes.', 'E', 'O inquérito é sigiloso.', 'CPP, art. 20', P + 'PC-PE · Polícia Científica · 2016 (adaptada)'),
 ce('A autoridade policial pode mandar arquivar o inquérito quando não identificar o autor do fato.', 'E', 'O delegado nunca arquiva.', 'CPP, art. 17'),
 ce('A discricionariedade do delegado está na forma de conduzir a investigação, e não em escolher se instaura o inquérito quando a lei manda agir de ofício.', 'C', 'Nos crimes de ação pública incondicionada há poder-dever de instaurar.', 'CPP, arts. 5º, I, e 14'),
]))

B.append(bloco(
'Quanto vale o que está no inquérito', 'alta', 'CPP, art. 155',
'''CPP, art. 155. O juiz formará sua convicção pela livre apreciação da prova produzida em contraditório judicial, não podendo fundamentar sua decisão exclusivamente nos elementos informativos colhidos na investigação, ressalvadas as provas cautelares, não repetíveis e antecipadas.''',
'O que se colhe no inquérito é **elemento de informação**, com **valor relativo**.\n\n**Condenar:** **Não** só com o inquérito (art. 155).\n**Exceções:** provas **cautelares**, **não repetíveis** e **antecipadas** (exemplo: perícia em vestígio que vai desaparecer).\n**Absolver:** **Pode**, mesmo só com elementos do inquérito, porque a proibição protege o réu.\n\n**Vício do inquérito** (uma irregularidade na investigação) em regra **não anula a ação penal**, porque o inquérito é peça informativa. Isso **não** salva **prova ilícita**: essa é retirada do processo.\n\n**Inquérito em andamento não é maus antecedentes:** Não pode aumentar a pena-base (Súmula 444 do STJ).\n\n**Sem contraditório pleno:** O investigado tem direitos (silêncio, advogado, integridade), mas não há debate entre acusação e defesa como no processo.',
['Valor probatório relativo.', 'Não condena sozinho; pode absolver.', 'Vício do inquérito em regra não anula a ação.', 'Inquérito em curso não aumenta a pena.'],
'Só do inquérito: ABSOLVE, mas não CONDENA.',
['Dizer que irregularidade no inquérito anula sempre o processo.', 'Dizer que o juiz não pode absolver com base no inquérito.'],
[
 ce('Como regra, o valor probatório do inquérito é relativo, mas o juiz pode absolver o réu com fundamento exclusivo em elementos colhidos na investigação.', 'C', 'A vedação do art. 155 protege o réu contra a condenação.', 'CPP, art. 155', P + 'PF · Escrivão · 2013'),
 ce('Ainda que o contraditório e a ampla defesa não sejam observados no inquérito, não serão inválidas, por isso, a investigação e a ação penal que se segue.', 'C', 'Vícios do inquérito em regra não contaminam a ação.', 'CPP, art. 155', P + 'Câmara dos Deputados · Policial Legislativo · 2014 (adaptada)'),
 ce('No inquérito, de natureza inquisitiva, não se exige a aplicação plena do contraditório.', 'C', 'É o entendimento dominante.', 'CPP, art. 155', P + 'PC-SE · Delegado · 2018 (adaptada)'),
 ce('O juiz pode condenar com base exclusiva nos elementos informativos do inquérito, desde que sejam coerentes entre si.', 'E', 'Não pode, salvo provas cautelares, não repetíveis e antecipadas.', 'CPP, art. 155'),
 ce('Para o STJ, inquéritos em andamento podem ser usados para aumentar a pena-base.', 'E', 'É vedado.', 'STJ, Súmula 444'),
]))

B.append(bloco(
'Como o inquérito começa', 'alta', 'CPP, art. 5º',
'''CPP, art. 5º Nos crimes de ação pública o inquérito policial será iniciado:
I - de ofício;
II - mediante requisição da autoridade judiciária ou do Ministério Público, ou a requerimento do ofendido ou de quem tiver qualidade para representá-lo.
§ 2º Do despacho que indeferir o requerimento de abertura de inquérito caberá recurso para o chefe de Polícia.
§ 4º O inquérito, nos crimes em que a ação pública depender de representação, não poderá sem ela ser iniciado.
§ 5º Nos crimes de ação privada, a autoridade policial somente poderá proceder a inquérito a requerimento de quem tenha qualidade para intentá-la.''',
'**Depende do tipo de ação:**\n- **pública incondicionada:** **de ofício** (portaria), por **requisição** do MP ou do juiz, por **requerimento** da vítima, ou pelo **auto de prisão em flagrante**;\n- **pública condicionada:** só com **representação** (ou requisição do ministro da Justiça);\n- **privada:** só com **requerimento** de quem pode propor a queixa.\n\n**Requisição × requerimento:**\n- **requisição** do MP: o delegado **cumpre**, salvo se manifestamente ilegal;\n- **requerimento** da vítima: pode **indeferir**, e cabe **recurso ao chefe de polícia** (§ 2º).\n\n**Representação:** A vítima tem **6 meses** a contar de quando sabe quem é o autor (art. 38). A requisição do ministro da Justiça **não tem** prazo de decadência.\n\n**Autoridade com foro** (deputado federal, por exemplo): a investigação depende de autorização e supervisão do **tribunal** que vai julgar, e não da Câmara.',
['Incondicionada: de ofício.', 'Condicionada: só com representação.', 'Privada: só a requerimento.', 'Indeferido: recurso ao chefe de polícia.'],
'REQUISIÇÃO manda; REQUERIMENTO pede.',
['Dizer que o recurso do indeferimento vai ao juiz ou ao MP.', 'Dizer que o inquérito começa sem a representação, exigida só para a ação.', 'Dizer que o delegado instaura de ofício em crime de ação privada.'],
[
 ce('A representação é imprescindível à ação penal pública condicionada, mas não à instauração do inquérito.', 'E', 'Sem ela o inquérito não começa.', 'CPP, art. 5º, § 4º', P + 'PC-AL · Delegado · 2023'),
 ce('A autoridade policial poderá instaurar inquérito de ofício nos crimes de ação penal privada.', 'E', 'Exige requerimento de quem pode propor a ação.', 'CPP, art. 5º, § 5º', P + 'ABIN · Oficial Técnico · 2018'),
 ce('O estupro é crime de ação pública incondicionada, de modo que o delegado pode instaurar o inquérito sem representação da vítima.', 'C', 'Instaura de ofício.', 'CPP, art. 5º, I; CP, art. 225', P + 'MPE-CE · Promotor · 2020 (adaptada)'),
 ce('Do despacho que indeferir o requerimento de abertura de inquérito cabe recurso ao juiz criminal da comarca.', 'E', 'O recurso é para o chefe de polícia.', 'CPP, art. 5º, § 2º', P + 'PC-GO · Escrivão · 2016 (adaptada)'),
 ce('É de seis meses o prazo para o ministro da Justiça requisitar a instauração de inquérito, sob pena de decadência.', 'E', 'A requisição não tem prazo decadencial; os seis meses são da representação.', 'CPP, art. 38', P + 'MPU · Analista · 2018 (adaptada)'),
 ce('Para instaurar inquérito contra deputado federal, é necessária autorização prévia da Câmara dos Deputados.', 'E', 'A autorização é do tribunal competente para julgar, no caso o STF.', 'CF, art. 102, I, "b"', P + 'PF · Delegado · 2013 (adaptada)'),
 ce('Ainda que a ação seja pública incondicionada, o inquérito não pode ser instaurado só porque o fato foi divulgado pela imprensa.', 'E', 'A autoridade age de ofício ao saber do crime, inclusive pela mídia.', 'CPP, art. 5º, I', P + 'PC-AL · Analista · 2021 (adaptada)'),
]))

B.append(bloco(
'Notícia do crime e denúncia anônima', 'alta', 'CPP, art. 5º, § 3º; CF, art. 5º, IV',
'''CPP, art. 5º, § 3º Qualquer pessoa do povo que tiver conhecimento da existência de infração penal em que caiba ação pública poderá, verbalmente ou por escrito, comunicá-la à autoridade policial, e esta, verificada a procedência das informações, mandará instaurar inquérito.''',
'**Notitia criminis** é o conhecimento do crime pela autoridade:\n- **espontânea** (imediata): descobre na própria atividade;\n- **provocada** (mediata): chega por expediente (requerimento, requisição);\n- **coercitiva:** vem com o **preso em flagrante**.\n\n**Delatio criminis:**\n- **simples:** qualquer pessoa comunica (§ 3º), e o delegado **verifica** antes;\n- **postulatória:** a vítima comunica e **pede** a instauração;\n- **inqualificada:** a **denúncia anônima**.\n\n**Denúncia anônima:** **Sozinha não basta** para instaurar inquérito nem para medida invasiva. Primeiro, **verificação preliminar**. Exceção: quando o próprio escrito anônimo é o **corpo do delito** (uma carta com ameaça).\n\n**Na pista:** A denúncia anônima serve para **direcionar a atenção**. Para abordar, buscar ou entrar, é preciso confirmar com fatos (reveja a Aula 10).',
['Espontânea, provocada e coercitiva.', 'Qualquer do povo pode comunicar.', 'Anônima exige verificação prévia.', 'Vale direto quando é o corpo do delito.'],
'ANÔNIMA: primeiro CONFERE, depois instaura.',
['Dizer que a denúncia anônima é proibida e deve ser ignorada.', 'Dizer que ela basta para instaurar o inquérito.', 'Trocar notícia espontânea por provocada.'],
[
 ce('Com base em denúncia anônima, a autoridade policial pode, independentemente de apuração prévia, instaurar inquérito com fundamento exclusivo nela.', 'E', 'É preciso verificar antes.', 'CPP, art. 5º, § 3º', P + 'PC-RJ · Delegado · 2022'),
 ce('Antônio comunicou por escrito um homicídio que presenciou. Antes de instaurar o inquérito, a autoridade deve verificar a procedência das informações.', 'C', 'Art. 5º, § 3º.', 'CPP, art. 5º, § 3º', P + 'PM-AL · Soldado · 2017 (adaptada)'),
 ce('É vedada a instauração de inquérito com base unicamente em denúncia anônima, salvo quando ela própria constituir o corpo de delito.', 'C', 'É a orientação dos tribunais.', 'CF, art. 5º, IV', P + 'PC-PE · Delegado · 2016 (adaptada)'),
 ce('Delegado recebeu denúncia anônima, instaurou de imediato o inquérito e pediu interceptação telefônica. Agiu corretamente, pelo princípio da moralidade.', 'E', 'Antes é preciso apurar a procedência.', 'STF, jurisprudência sobre delação apócrifa', P + 'PF · Delegado · 2013 (adaptada)'),
 ce('A notícia do crime é chamada direta quando a própria vítima procura a polícia e comunica o fato.', 'E', 'Essa é a provocada; a direta ocorre quando a autoridade descobre sozinha.', 'CPP, art. 5º', P + 'PC-GO · Escrivão · 2016 (adaptada)'),
]))

B.append(bloco(
'Primeiras providências: o art. 6º', 'alta', 'CPP, arts. 6º e 7º',
'''CPP, art. 6º Logo que tiver conhecimento da prática da infração penal, a autoridade policial deverá:
I - dirigir-se ao local, providenciando para que não se alterem o estado e conservação das coisas, até a chegada dos peritos criminais;
II - apreender os objetos que tiverem relação com o fato, após liberados pelos peritos criminais;
III - colher todas as provas que servirem para o esclarecimento do fato e suas circunstâncias;
IV - ouvir o ofendido;
[...]

CPP, art. 7º Para verificar a possibilidade de haver a infração sido praticada de determinado modo, a autoridade policial poderá proceder à reprodução simulada dos fatos, desde que esta não contrarie a moralidade ou a ordem pública.''',
'**O roteiro da autoridade (art. 6º):**\n1. ir ao **local** e preservar até os **peritos**;\n2. apreender os objetos **depois de liberados** pelos peritos;\n3. colher as provas;\n4. ouvir o **ofendido**;\n5. ouvir o **indiciado**, com o termo assinado por **duas testemunhas** da leitura;\n6. reconhecimentos e acareações;\n7. exame de corpo de delito e perícias;\n8. identificação datiloscópica, se possível, e antecedentes;\n9. vida pregressa;\n10. **filhos**: idades, deficiência e responsável.\n\n**Reprodução simulada (art. 7º):** Pode, **sem ordem judicial**, desde que não ofenda a **moralidade** ou a **ordem pública**. O investigado **não é obrigado** a participar.\n\n**Quem chega primeiro ao local** (muitas vezes a PRF) já deve **isolar e preservar**: reveja cadeia de custódia na Aula 7.',
['Preservar o local até os peritos.', 'Apreender depois da liberação pela perícia.', 'Ouvir ofendido e indiciado.', 'Reprodução simulada tem limite na moral e na ordem pública.'],
'PRESERVA, PERÍCIA, depois APREENDE.',
['Dizer que os objetos são apreendidos antes dos peritos.', 'Dizer que os instrumentos do crime são devolvidos após a perícia do local.', 'Dizer que a reprodução simulada depende de ordem judicial.'],
[
 me('Ao tomar conhecimento da infração penal, a autoridade policial deverá:', ['dirigir-se ao local e providenciar que as coisas não se alterem após o término da perícia.', 'oficiar o juiz das garantias antes de qualquer diligência.', 'dirigir-se ao local, preservar o estado das coisas até a chegada dos peritos e apreender os objetos relacionados após liberados por eles.', 'recolher os objetos e liberar o local para a perícia.', 'fazer de imediato a reprodução simulada.'], 'C', 'Art. 6º, I e II.', 'CPP, art. 6º, I e II', P + 'PC-PE · Delegado · 2024 (adaptada)'),
 ce('Concluída a perícia do local, o delegado deve devolver ao proprietário os instrumentos do crime e os demais objetos.', 'E', 'Liberados pelos peritos, os objetos relacionados são apreendidos.', 'CPP, art. 6º, II', P + 'PC-PE · Polícia Científica · 2016 (adaptada)'),
 ce('A autoridade deverá determinar, se for o caso, as perícias necessárias e proceder a acareações.', 'C', 'Art. 6º, VI e VII.', 'CPP, art. 6º', P + 'PF · Agente · 2014 (adaptada)'),
 ce('O indiciado ouvido no inquérito terá o termo assinado por duas testemunhas que lhe tenham ouvido a leitura.', 'C', 'Art. 6º, V.', 'CPP, art. 6º, V', P + 'POLC-AL · Perito · 2023 (adaptada)'),
 ce('A reprodução simulada dos fatos só pode ser feita com autorização judicial.', 'E', 'Não exige; o limite é a moralidade e a ordem pública.', 'CPP, art. 7º', P + 'PC-PE · Escrivão · 2024 (adaptada)'),
]))

B.append(bloco(
'Dados cadastrais e localização: arts. 13-A e 13-B', 'media', 'CPP, arts. 13-A e 13-B; STF, ADI 5.642',
'''CPP, art. 13-A. Nos crimes previstos nos arts. 148, 149 e 149-A, no § 3º do art. 158 e no art. 159 do [Código Penal], e no art. 239 [do ECA], o membro do Ministério Público ou o delegado de polícia poderá requisitar, de quaisquer órgãos do poder público ou de empresas da iniciativa privada, dados e informações cadastrais da vítima ou de suspeitos.

CPP, art. 13-B, § 4º Não havendo manifestação judicial no prazo de 12 (doze) horas, a autoridade competente requisitará às empresas [...] que disponibilizem imediatamente os meios técnicos adequados [...], com imediata comunicação ao juiz.''',
'**Quais crimes:** Cárcere privado, redução a condição análoga à de escravo, **tráfico de pessoas**, **sequestro-relâmpago**, **extorsão mediante sequestro** e envio ilegal de criança ao exterior.\n\n**Art. 13-A, dados cadastrais:** Delegado ou MP **requisitam direto**, **sem juiz**, atendimento em **24 horas**.\n\n**Art. 13-B, localização** (sinal do celular):\n- em regra, **com autorização judicial**;\n- juiz calado por **12 horas**: requisita direto e **comunica**;\n- **não** dá acesso ao **conteúdo** de ligações e mensagens;\n- até **30 dias**, renovável **uma vez**; além disso, ordem judicial;\n- inquérito em até **72 horas** do registro da ocorrência.\n\nO **STF** declarou os dois artigos **constitucionais** (ADI 5.642, 2024), para os crimes dessa lista.',
['Cadastro: sem juiz, em 24 horas.', 'Localização: com juiz; 12 horas de silêncio liberam.', 'Sem acesso ao conteúdo.', 'STF: constitucionais.'],
'CADASTRO direto; SINAL com juiz (ou 12 horas).',
['Dizer que a localização dispensa ordem judicial desde o início.', 'Dizer que o art. 13-B permite ouvir as conversas.', 'Trocar 24 horas (cadastro) por 12 horas (silêncio do juiz).'],
[
 me('No curso de inquérito sobre tráfico de pessoas, é preciso obter informações cadastrais do investigado guardadas por empresa privada. Nesse caso:', ['só o MP pode requisitar, com autorização judicial.', 'o delegado e o MP podem requisitar diretamente à empresa, que tem 24 horas para atender.', 'só o delegado pode requisitar, com autorização judicial.', 'ambos podem requisitar, com autorização judicial.', 'o delegado depende de autorização judicial; o MP, não.'], 'B', 'É o art. 13-A.', 'CPP, art. 13-A', P + 'PC-PE · Agente · 2024 (adaptada)'),
 ce('O delegado pode requisitar, sem autorização judicial, dados cadastrais de suspeito de extorsão mediante sequestro.', 'C', 'O art. 159 do CP está na lista.', 'CPP, art. 13-A', P + 'PC-AL · Delegado · 2023'),
 ce('Para a repressão do tráfico de pessoas, o MP pode requisitar diretamente às operadoras os sinais de localização da vítima, sem autorização judicial.', 'E', 'O art. 13-B exige autorização; só após 12 horas sem resposta é que se requisita direto.', 'CPP, art. 13-B', P + 'PM-SC · 2023 (adaptada)'),
 ce('O acesso ao sinal previsto no art. 13-B permite conhecer o conteúdo das comunicações do suspeito.', 'E', 'O conteúdo depende de autorização judicial própria.', 'CPP, art. 13-B, § 2º, I'),
 ce('Segundo o STF, os arts. 13-A e 13-B do CPP são constitucionais.', 'C', 'ADI 5.642.', 'STF, ADI 5.642'),
]))

B.append(bloco(
'Defesa, sigilo e indiciamento', 'alta', 'CPP, arts. 14, 14-A, 20 e 21; SV 14; Lei 12.830/2013',
'''Súmula Vinculante 14: É direito do defensor, no interesse do representado, ter acesso amplo aos elementos de prova que, já documentados em procedimento investigatório realizado por órgão com competência de polícia judiciária, digam respeito ao exercício do direito de defesa.

CPP, art. 14. O ofendido, ou seu representante legal, e o indiciado poderão requerer qualquer diligência, que será realizada, ou não, a juízo da autoridade.''',
'**Pedidos (art. 14):** Vítima e indiciado **requerem**; o delegado **decide**. Já a **requisição** do MP é **obrigatória**.\n\n**Sigilo e advogado (SV 14):** O defensor vê **tudo o que já está documentado**. **Não** vê diligência **em andamento** (uma interceptação que ainda corre, por exemplo).\n\n**Agente de segurança investigado (art. 14-A):** Por uso de **força letal** no serviço:\n- é **citado** da investigação e tem **48 horas** para constituir defensor;\n- se não o fizer, a **instituição** é intimada a indicar um em 48 horas.\nVale para os órgãos do **art. 144**, o que **inclui a PRF**.\n\n**Indiciamento:** É **privativo do delegado**, por ato **fundamentado** (Lei 12.830, art. 2º, § 6º). Só **na investigação**: recebida a denúncia, não se indicia mais. Não vira anotação em atestado (art. 20, parágrafo único).\n\n**Incomunicabilidade (art. 21):** O texto fala em até 3 dias, mas o entendimento é que a **Constituição não a recepcionou**.\n\n**Menor de 18** não é indiciado: responde pelo ECA.',
['Requerimento: delegado decide. Requisição: cumpre.', 'Defensor acessa o que já foi documentado.', 'Força letal: defensor em 48 horas (art. 14-A).', 'Indiciamento é privativo do delegado.'],
'DOCUMENTADO, o advogado VÊ; em ANDAMENTO, não.',
['Dizer que o defensor tem acesso também às diligências em curso.', 'Dizer que o MP ou o juiz podem indiciar.', 'Dizer que o delegado é obrigado a fazer a diligência requerida pela vítima.'],
[
 ce('O investigado deve ter acesso aos elementos já documentados no inquérito, ressalvadas as diligências em andamento cuja eficácia dependa do sigilo.', 'C', 'É a SV 14.', 'STF, SV 14', P + 'PC-RJ · Delegado · 2022 (adaptada)'),
 ce('É direito do defensor ter acesso inclusive às interceptações telefônicas em curso e ainda não documentadas.', 'E', 'A SV 14 alcança só o que já está documentado.', 'STF, SV 14', P + 'TJ-SE · Notarial · 2014 (adaptada)'),
 ce('A autoridade policial pode, fundamentadamente, recusar diligência requisitada pelo Ministério Público por considerá-la inconveniente.', 'E', 'Requisição se cumpre, salvo ilegalidade; o juízo do art. 14 é para requerimentos.', 'CPP, arts. 13, II, e 14', P + 'PC-RJ · Delegado · 2022 (adaptada)'),
 ce('O indiciamento pode ser feito pela autoridade policial depois de oferecida e recebida a denúncia.', 'E', 'É ato da fase de investigação.', 'Lei 12.830/2013, art. 2º, § 6º', P + 'PC-PE · Delegado · 2016 (adaptada)'),
 ce('O policial militar investigado em inquérito sobre uso de força letal no exercício profissional poderá constituir defensor.', 'C', 'Art. 14-A.', 'CPP, art. 14-A', P + 'PM-SC · 2023 (adaptada)'),
 ce('O indiciamento autoriza divulgar o andamento das investigações e anotar o fato no atestado de antecedentes.', 'E', 'O sigilo permanece, e o atestado não menciona inquéritos.', 'CPP, art. 20', P + 'Câmara dos Deputados · Policial Legislativo · 2014 (adaptada)'),
]))

B.append(bloco(
'Investigação pelo MP e juiz das garantias', 'media', 'STF, ADIs 2.943, 3.309 e 3.318; CPP, art. 3º-B',
'''STF, ADIs 2.943, 3.309 e 3.318, tese 1: O Ministério Público dispõe de atribuição concorrente para promover, por autoridade própria, e por prazo razoável, investigações de natureza penal, desde que respeitados os direitos e garantias que assistem a qualquer indiciado ou a qualquer pessoa sob investigação do Estado.

CPP, art. 3º-B. O juiz das garantias é responsável pelo controle da legalidade da investigação criminal e pela salvaguarda dos direitos individuais cuja franquia tenha sido reservada à autorização prévia do Poder Judiciário [...].''',
'**O MP pode investigar** (STF, 2024), em **concorrência** com a polícia, por **procedimento próprio**, desde que:\n- **comunique o juiz** na abertura e no encerramento;\n- siga os **mesmos prazos** do inquérito; para prorrogar, **autorização judicial**;\n- aplique o **art. 18** (reabrir só com prova nova);\n- respeite a SV 14 e a reserva de jurisdição.\n\nQuando houver suspeita contra **agente de segurança**, ou **morte ou ferimento grave** por arma de fogo de agente, a instauração pelo MP deve ser **motivada**, e a recusa também.\n\n**Juiz das garantias** (art. 3º-B; o STF o considerou obrigatório em 2023):\n- atua **na investigação**: controla a legalidade, recebe o flagrante, decide cautelares e é **informado** de toda investigação;\n- sua competência vai **até o oferecimento da denúncia**; depois, o **juiz da instrução**;\n- **não** atua no **Júri** nem na **violência doméstica**.',
['MP investiga por procedimento próprio, sob controle judicial.', 'Comunica abertura e encerramento ao juiz.', 'Juiz das garantias atua até o oferecimento da denúncia.', 'Fora: Júri e violência doméstica.'],
'MP INVESTIGA, mas não PRESIDE inquérito.',
['Dizer que o MP não pode investigar.', 'Dizer que o juiz das garantias atua até a sentença.', 'Dizer que o juiz das garantias atua no Júri.'],
[
 ce('Segundo o STF, o Ministério Público dispõe de atribuição concorrente para promover, por autoridade própria, investigações de natureza penal.', 'C', 'É a tese 1.', 'STF, ADIs 2.943, 3.309 e 3.318'),
 ce('Ao abrir procedimento investigatório criminal, o MP está dispensado de comunicar o juiz.', 'E', 'A comunicação da abertura e do encerramento é exigida.', 'STF, ADIs 2.943, 3.309 e 3.318'),
 ce('A competência do juiz das garantias termina com o oferecimento da denúncia.', 'C', 'Foi o que o STF decidiu ao interpretar a lei.', 'STF, ADIs 6.298, 6.299, 6.300 e 6.305'),
 ce('O juiz das garantias atua também nos processos de competência do Tribunal do Júri.', 'E', 'Júri e violência doméstica ficaram de fora.', 'STF, ADIs 6.298, 6.299, 6.300 e 6.305'),
]))

grava_aula(11, 'Inquérito policial e diligências investigatórias',
 'O que é o inquérito e suas características, como começa, a denúncia anônima, as primeiras providências, os dados do art. 13, a defesa, o indiciamento e a investigação pelo MP.',
 'Direito Processual Penal, item 4 (inquérito policial) (edital PRF/Cebraspe 2021).', 120,
 {'baseadoEm': 'Programa do edital, texto do CPP lido no Planalto, decisões do STF e questões do Cebraspe e de outras provas.',
  'peso': 'É um dos temas mais cobrados de Processo Penal, principalmente as características e a instauração. Avaliação do curso, não estatística oficial.',
  'pegadinhasClassicas': ['Trocar oficiosidade por oficialidade.', 'Dizer que o delegado pode arquivar.', 'Dizer que o inquérito é indispensável.', 'Dizer que a denúncia anônima basta.', 'Dizer que o advogado vê diligência em andamento.']},
 B)
