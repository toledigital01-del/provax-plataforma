"""Aula 12 de Direito Processual Penal: prazos, arquivamento do inquérito e identificação criminal
(edital PRF 2021, item 4). Lido no Planalto em 16/12/2026: CPP (arts. 3º-B, 10, 11, 16 a 19 e 28),
Lei 12.037/2009 (com a Lei 15.295/2025, em vigor 30 dias após 22/12/2025), Lei 5.010/66 art. 66,
Lei 1.521/51 arts. 7º e 10, Lei 11.343/06 art. 51. Conferido em 16/12/2026: resultado das ADIs 6.298,
6.299, 6.300 e 6.305 (arts. 3º-B, § 2º, e 28), em documento reproduzido pelo MPGO.
De memória, conferir se houver dúvida: texto da Súmula 524 do STF, CPPM art. 20, Lei 8.072 art. 2º, § 4º,
divergência STF/STJ sobre arquivamento por excludente de ilicitude.
Questões de prova: apostila do dono (aulas 03d e 03e), com a fonte impressa nela; comentários reescritos.
Questões sem fonte são inéditas."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '

B.append(bloco(
'O prazo do inquérito no CPP', 'alta', 'CPP, art. 10',
'''CPP, art. 10. O inquérito deverá terminar no prazo de 10 dias, se o indiciado tiver sido preso em flagrante, ou estiver preso preventivamente, contado o prazo, nesta hipótese, a partir do dia em que se executar a ordem de prisão, ou no prazo de 30 dias, quando estiver solto, mediante fiança ou sem ela.
§ 3º Quando o fato for de difícil elucidação, e o indiciado estiver solto, a autoridade poderá requerer ao juiz a devolução dos autos, para ulteriores diligências, que serão realizadas no prazo marcado pelo juiz.''',
'**A regra:**\n- indiciado **preso** (flagrante ou preventiva): **10 dias**;\n- indiciado **solto** (com ou sem fiança): **30 dias**.\n\n**De quando conta:** Com o indiciado preso, do dia em que se **executa a prisão**, e não da portaria de instauração. A posição que prevalece é a de prazo que **inclui o dia do começo**.\n\n**Solto e fato difícil:** A autoridade pede ao **juiz** a devolução dos autos para novas diligências, no prazo que **o juiz marcar**. Pode se repetir.\n\n**Estourou o prazo:** A investigação **não acaba** por isso. Demora sem justificativa pode ser **constrangimento ilegal**; para o preso, pode levar ao relaxamento da prisão.',
['Preso: 10 dias.', 'Solto: 30 dias.', 'Conta da execução da prisão.', 'Prazo vencido não encerra a investigação.'],
'PRESO, DEZ. SOLTO, TRINTA.',
['Contar o prazo do preso a partir da portaria.', 'Dizer que o prazo do solto nunca pode ser prorrogado.', 'Dizer que o prazo vencido extingue a investigação.'],
[
 me('Estando o indiciado solto, o inquérito policial:', ['deve ser concluído em 30 dias, podendo ser devolvido para novas diligências quando o fato for de difícil elucidação.', 'deve ser concluído impreterivelmente em 30 dias.', 'não pode ser encerrado sem relatório, o que impede a denúncia.', 'não tem limite algum de tempo, nunca havendo constrangimento ilegal.', 'deve ser concluído em 10 dias, prorrogáveis pelo juiz.'], 'A', 'É o art. 10, caput e § 3º.', 'CPP, art. 10, § 3º', P + 'DPE-AC · Defensor · 2024 (adaptada)'),
 me('Preso em flagrante por furto, o investigado recebeu liberdade provisória na audiência de custódia. O prazo para concluir o inquérito é de:', ['5 dias improrrogáveis.', '30 dias, prorrogáveis uma única vez.', '10 dias improrrogáveis.', '30 dias improrrogáveis.', '30 dias, prorrogáveis sucessivamente se o fato for de difícil elucidação.'], 'E', 'Solto, aplica-se o prazo de 30 dias.', 'CPP, art. 10 e § 3º', P + 'TJ-SC · Remoção · 2023 (adaptada)'),
 ce('O prazo para o delegado terminar o inquérito é de 30 dias, se o indiciado estiver solto, ou de 10 dias, se preso preventivamente, contado, nos dois casos, da data da portaria de instauração.', 'E', 'Com o indiciado preso, conta da execução da prisão.', 'CPP, art. 10', P + 'TRE-GO · Analista · 2015 (adaptada)'),
 ce('O inquérito deve terminar em trinta dias se o indiciado tiver sido preso em flagrante.', 'E', 'Preso em flagrante: 10 dias.', 'CPP, art. 10', P + 'PC-PE · Polícia Científica · 2016 (adaptada)'),
 ce('A superação do prazo encerra a persecução penal na esfera policial, esteja o indiciado preso ou solto.', 'E', 'Não encerra.', 'CPP, art. 10', P + 'PC-GO · Escrivão · 2016 (adaptada)'),
]))

B.append(bloco(
'Prorrogação com investigado preso', 'alta', 'CPP, art. 3º-B, VIII e § 2º; STF, ADIs 6.298 e outras',
'''CPP, art. 3º-B, § 2º Se o investigado estiver preso, o juiz das garantias poderá, mediante representação da autoridade policial e ouvido o Ministério Público, prorrogar, uma única vez, a duração do inquérito por até 15 (quinze) dias, após o que, se ainda assim a investigação não for concluída, a prisão será imediatamente relaxada.''',
'**O texto da lei:** Com o investigado preso, **uma** prorrogação de **até 15 dias**, pelo **juiz das garantias**, a pedido do **delegado**, ouvido o **MP**.\n\n**O que o STF mudou na leitura:**\n- o juiz **pode conceder novas prorrogações**, com fundamento em fatos concretos e na complexidade do caso;\n- passar do prazo **não revoga automaticamente** a prisão preventiva: o juiz precisa **reavaliar** os motivos dela.\n\n**Em prova:** Se a questão pergunta a **letra da lei**, é uma vez, até 15 dias. Se pergunta o **entendimento do STF**, são possíveis novas prorrogações e não há soltura automática.',
['Lei: uma vez, até 15 dias.', 'Pedido do delegado, ouvido o MP.', 'STF: novas prorrogações são possíveis.', 'STF: sem soltura automática.'],
'LEI diz UMA; STF admite MAIS, fundamentadas.',
['Dizer que o delegado prorroga o prazo sozinho.', 'Dizer que, para o STF, vencido o prazo o preso é solto automaticamente.'],
[
 ce('Pela literalidade do CPP, estando o investigado preso, o juiz das garantias pode prorrogar a duração do inquérito por até 15 dias, uma única vez.', 'C', 'É o texto do § 2º.', 'CPP, art. 3º-B, § 2º'),
 ce('Segundo o STF, o juiz pode, de forma fundamentada, reconhecer a necessidade de novas prorrogações do inquérito, diante da complexidade da investigação.', 'C', 'Foi a interpretação conforme fixada.', 'STF, ADIs 6.298, 6.299, 6.300 e 6.305'),
 ce('Para o STF, a inobservância do prazo do inquérito implica a revogação automática da prisão preventiva.', 'E', 'O juiz deve reavaliar os motivos; não há revogação automática.', 'STF, ADIs 6.298 e outras'),
 ce('A prorrogação do inquérito com investigado preso pode ser decidida pela própria autoridade policial, ouvido o Ministério Público.', 'E', 'Quem prorroga é o juiz, mediante representação do delegado.', 'CPP, art. 3º-B, § 2º'),
]))

B.append(bloco(
'Prazos das leis especiais', 'alta', 'Lei 11.343/06, art. 51; Lei 5.010/66, art. 66; Lei 1.521/51, art. 10, § 1º',
'''Lei 11.343/06, art. 51. O inquérito policial será concluído no prazo de 30 (trinta) dias, se o indiciado estiver preso, e de 90 (noventa) dias, quando solto.
Parágrafo único. Os prazos a que se refere este artigo podem ser duplicados pelo juiz, ouvido o Ministério Público, mediante pedido justificado da autoridade de polícia judiciária.

Lei 5.010/66, art. 66. O prazo para conclusão do inquérito policial será de quinze dias, quando o indiciado estiver preso, podendo ser prorrogado por mais quinze dias [...].''',
'**Quadro (preso / solto):**\n- **CPP:** 10 / 30;\n- **Justiça Federal** (Lei 5.010): **15 + 15** / 30;\n- **Drogas** (Lei 11.343): **30 / 90**, podendo o juiz **duplicar**;\n- **Economia popular** (Lei 1.521): **10 / 10**;\n- **Militar** (CPPM, art. 20): **20 / 40**, este prorrogável por mais 20;\n- **Hediondo com prisão temporária:** a temporária é de **30 + 30** dias.\n\n**Na pista:** O flagrante de **tráfico** segue a Lei de Drogas. Flagrante de competência **federal** feito pela PRF vai para a **Polícia Federal**, com o prazo de 15 dias.',
['Federal preso: 15 + 15.', 'Drogas: 30 preso, 90 solto, dobráveis.', 'Economia popular: 10 dias.', 'Militar: 20 preso, 40 solto.'],
'DROGAS: 30 e 90 (tudo vezes três).',
['Aplicar os 10 dias do CPP ao inquérito federal.', 'Trocar 30 e 90 da Lei de Drogas.'],
[
 ce('Na Justiça Federal, estando o indiciado preso, o prazo do inquérito é de quinze dias, prorrogável por mais quinze.', 'C', 'Art. 66 da Lei 5.010.', 'Lei 5.010/66, art. 66'),
 ce('João integra organização que contrabandeia cigarros estrangeiros. Se a competência for federal e João estiver preso, a Polícia Federal deverá concluir o inquérito em até dez dias.', 'E', 'São 15 dias, prorrogáveis por mais 15.', 'Lei 5.010/66, art. 66', P + 'PF · Escrivão · 2018 (adaptada)'),
 ce('Pela Lei de Drogas, estando preso o indiciado por tráfico, o prazo do inquérito é de noventa dias, prorrogável por igual período.', 'E', 'Preso: 30 dias; solto: 90; ambos duplicáveis.', 'Lei 11.343/06, art. 51', P + 'PC-PE · Delegado · 2016 (adaptada)'),
 me('Uma vez instaurado, o inquérito policial regido pelo CPP deve ser concluído no prazo de:', ['cinco dias, em caso de prisão em flagrante.', 'quinze dias, se o investigado estiver solto.', 'dez dias, em caso de prisão preventiva.', 'trinta dias, em qualquer crime hediondo.', 'dez dias, prorrogáveis por igual período, sem ordem judicial.'], 'C', 'Preso: 10 dias.', 'CPP, art. 10', P + 'PM-SC · Soldado · 2023 (adaptada)'),
 ce('Nos inquéritos sobre crime contra a economia popular, o prazo de conclusão é de 10 dias.', 'C', 'Art. 10, § 1º, da Lei 1.521.', 'Lei 1.521/51, art. 10, § 1º'),
]))

B.append(bloco(
'Relatório e destino dos autos', 'media', 'CPP, arts. 10, §§ 1º e 2º, 11, 16 e 19',
'''CPP, art. 10, § 1º A autoridade fará minucioso relatório do que tiver sido apurado e enviará os autos ao juiz competente.

CPP, art. 11. Os instrumentos do crime, bem como os objetos que interessarem à prova, acompanharão os autos do inquérito.

CPP, art. 16. O Ministério Público não poderá requerer a devolução do inquérito à autoridade policial, senão para novas diligências, imprescindíveis ao oferecimento da denúncia.''',
'**O fim do inquérito:** O delegado faz um **relatório** e remete os autos ao **juiz** (é o texto da lei; na prática, em muitos lugares vão direto ao MP). No relatório, pode indicar **testemunhas ainda não ouvidas**.\n\n**Junto vão** os instrumentos do crime e os objetos de interesse para a prova.\n\n**Devolução (art. 16):** O MP só pede que os autos voltem à polícia para **diligência imprescindível** à denúncia.\n\n**Sem relatório ou sem indiciamento:** É **mera irregularidade**; não impede a denúncia.\n\n**Ação privada (art. 19):** Os autos vão ao **juízo** e esperam a iniciativa do ofendido, ou são entregues a ele, **se pedir**, por **traslado** (cópia).',
['Relatório e remessa ao juiz.', 'Instrumentos acompanham os autos.', 'Devolução só para diligência imprescindível.', 'Ação privada: aguarda o ofendido.'],
'Voltou para a polícia? Só se for IMPRESCINDÍVEL.',
['Dizer que a falta de relatório impede a denúncia.', 'Dizer que o MP devolve o inquérito para qualquer diligência.', 'Dizer que, na ação privada, os autos são entregues de ofício ao ofendido.'],
[
 ce('O Ministério Público pode requerer a devolução do inquérito para nova diligência imprescindível ao oferecimento da denúncia, como o laudo do local arrombado.', 'C', 'Art. 16.', 'CPP, art. 16', P + 'TRE-GO · Analista · 2015 (adaptada)'),
 ce('A ausência do relatório final e do indiciamento não prejudica a persecução penal, tratando-se de irregularidade funcional.', 'C', 'Não são diligências indispensáveis.', 'CPP, arts. 10, § 1º, e 16', P + 'PF · Escrivão · 2013 (adaptada)'),
 ce('Na ação penal privada, concluído o inquérito, os autos são remetidos ao juízo competente, onde aguardam a iniciativa do ofendido.', 'C', 'Art. 19.', 'CPP, art. 19', P + 'TJ-ES · Analista · 2023 (adaptada)'),
 me('Conforme o CPP, é correto afirmar que:', ['o MP não poderá requerer a devolução do inquérito senão para novas diligências imprescindíveis ao oferecimento da denúncia.', 'com o indiciado solto, o prazo das diligências é marcado pela própria autoridade policial.', 'não cabe recurso do despacho que indefere o requerimento de abertura de inquérito.', 'os instrumentos do crime não acompanham os autos.', 'a autoridade policial pode, excepcionalmente, arquivar o inquérito.'], 'A', 'É o art. 16.', 'CPP, art. 16', P + 'PM-SC · Oficial · 2023 (adaptada)'),
 ce('Após o inquérito, a autoridade deverá enviar os autos com o relatório ao Ministério Público, para que este necessariamente ofereça denúncia.', 'E', 'A lei fala em juiz, e denunciar ou não é decisão do MP.', 'CPP, art. 10, § 1º', P + 'PC-PE · Polícia Científica · 2016 (adaptada)'),
]))

B.append(bloco(
'Arquivamento: quem faz e como', 'alta', 'CPP, arts. 17 e 28; STF, ADIs 6.298 e outras',
'''CPP, art. 17. A autoridade policial não poderá mandar arquivar autos de inquérito.

CPP, art. 28. Ordenado o arquivamento do inquérito policial ou de quaisquer elementos informativos da mesma natureza, o órgão do Ministério Público comunicará à vítima, ao investigado e à autoridade policial e encaminhará os autos para a instância de revisão ministerial para fins de homologação, na forma da lei.
§ 1º Se a vítima, ou seu representante legal, não concordar com o arquivamento do inquérito policial, poderá, no prazo de 30 (trinta) dias do recebimento da comunicação, submeter a matéria à revisão da instância competente do órgão ministerial, conforme dispuser a respectiva lei orgânica.''',
'**O delegado NUNCA arquiva**, nem quando o fato é atípico, nem quando há legítima defesa.\n\n**Quem decide** é o **Ministério Público**.\n\n**Como o STF mandou ler o art. 28:**\n- o MP **submete** a manifestação ao **juiz**;\n- **comunica** vítima, investigado e delegado;\n- **pode** encaminhar ao procurador-geral ou à instância de revisão.\n\n**Quem provoca a revisão:**\n- a **vítima**, em **30 dias** da comunicação;\n- o **juiz**, se houver **ilegalidade patente** ou teratologia (STF);\n- em crime contra União, Estado ou Município, a **chefia** do órgão que o representa (§ 2º).\n\n**Curiosidade cobrada:** Há **recurso de ofício** no arquivamento de inquérito de crime contra a **economia popular** ou a **saúde pública** (Lei 1.521, art. 7º).',
['Delegado nunca arquiva.', 'MP decide e comunica os interessados.', 'Vítima: 30 dias para pedir revisão.', 'STF: juiz recebe a manifestação.'],
'DELEGADO relata; MP arquiva.',
['Dizer que o delegado arquiva em caso de atipicidade.', 'Dizer que a vítima não tem como contestar o arquivamento.', 'Trocar o prazo de 30 dias da vítima.'],
[
 ce('A autoridade policial não poderá determinar o arquivamento do inquérito, salvo na hipótese de manifesta atipicidade.', 'E', 'A proibição não tem exceção.', 'CPP, art. 17', P + 'TJ-SC · Juiz · 2019 (adaptada)'),
 ce('Comprovada excludente de ilicitude em favor do investigado, o delegado deverá arquivar o inquérito.', 'E', 'Ele apenas relata.', 'CPP, art. 17', P + 'TJ-SE · Analista · 2014 (adaptada)'),
 ce('A vítima que não concordar com o arquivamento tem 30 dias, a contar da comunicação, para submeter a matéria à revisão ministerial.', 'C', 'Art. 28, § 1º.', 'CPP, art. 28, § 1º'),
 ce('Para o STF, ao se manifestar pelo arquivamento, o Ministério Público submete sua manifestação ao juiz competente e comunica a vítima, o investigado e a autoridade policial.', 'C', 'É a interpretação conforme do art. 28.', 'STF, ADIs 6.298 e outras'),
 ce('A autoridade policial pode mandar arquivar o inquérito quando a requisição de instauração não trouxer o mínimo para investigar.', 'E', 'Nunca arquiva.', 'CPP, art. 17', P + 'PC-PE · Escrivão · 2016 (adaptada)'),
 ce('Há recurso de ofício quando o juiz determina o arquivamento de inquérito sobre crime contra a economia popular.', 'C', 'Art. 7º da Lei 1.521.', 'Lei 1.521/51, art. 7º'),
]))

B.append(bloco(
'Efeitos do arquivamento', 'alta', 'CPP, art. 18; STF, Súmula 524',
'''CPP, art. 18. Depois de ordenado o arquivamento do inquérito pela autoridade judiciária, por falta de base para a denúncia, a autoridade policial poderá proceder a novas pesquisas, se de outras provas tiver notícia.

STF, Súmula 524: Arquivado o inquérito policial, por despacho do juiz, a requerimento do Promotor de Justiça, não pode a ação penal ser iniciada, sem novas provas.''',
'**Depende do motivo do arquivamento.**\n\n**Falta de provas:** **Coisa julgada formal.** Pode **reabrir** se houver **prova nova**. Para **pesquisar**, basta a **notícia** de outras provas (art. 18); para **denunciar**, é preciso a prova nova (Súmula 524).\n\n**Atipicidade** ou **extinção da punibilidade** (prescrição, por exemplo): **Coisa julgada material.** **Não** reabre, nem com prova nova.\n\n**Excludente de ilicitude:** Há **divergência** entre os tribunais; confira o que o enunciado pede.\n\n**Arquivamento implícito** (o MP silencia sobre um fato ou suspeito): **não é aceito** pelos tribunais.\n\n**Trancamento:** Inquérito sem justa causa (fato claramente atípico, punibilidade extinta) pode ser encerrado por **habeas corpus**.',
['Falta de prova: reabre com prova nova.', 'Atipicidade: não reabre.', 'Extinção da punibilidade: não reabre.', 'Trancamento por habeas corpus.'],
'FALTA PROVA, VOLTA. FATO ATÍPICO, MORTO.',
['Dizer que todo arquivamento faz coisa julgada material.', 'Dizer que atipicidade permite reabrir com prova nova.', 'Dizer que basta mudar de opinião para reabrir.'],
[
 ce('O arquivamento por atipicidade da conduta faz apenas coisa julgada formal, permitindo reabrir as investigações em certas situações.', 'E', 'Faz coisa julgada material.', 'CPP, art. 18', P + 'POLC-AL · Papiloscopista · 2023 (adaptada)'),
 ce('Ordenado o arquivamento por falta de base para a denúncia, a autoridade policial não poderá proceder a novas pesquisas, ainda que tenha notícia de outras provas.', 'E', 'Pode, com notícia de outras provas.', 'CPP, art. 18', P + 'PGE-RN · Procurador · 2024 (adaptada)'),
 me('O inquérito foi arquivado por falta de indícios de autoria. Dois anos depois, a polícia obtém imagens de câmeras que registraram o crime e nunca tinham sido vistas. Assinale a correta:', ['não pode ser reaberto, por haver coisa julgada material.', 'pode ser reaberto por simples mudança de opinião.', 'havendo notícia de prova nova, é possível o desarquivamento.', 'não pode ser reaberto, porque as imagens são anteriores ao arquivamento.', 'o próprio delegado poderia ter arquivado o caso desde o início.'], 'C', 'Vale a novidade da prova para a investigação, não a data da gravação.', 'CPP, art. 18; STF, Súmula 524', P + 'PM-SC · Soldado · 2023 (adaptada)'),
 ce('O arquivamento por atipicidade impede que o agente seja denunciado depois pela mesma conduta, ainda que surjam novos elementos.', 'C', 'Coisa julgada material.', 'CPP, art. 18', P + 'TJ-AM · Analista · 2019 (adaptada)'),
 ce('Instaurado inquérito sobre crime já prescrito, é possível impetrar habeas corpus para trancá-lo.', 'C', 'Há constrangimento ilegal.', 'CPP, art. 648, VII', P + 'PC-MA · Delegado · 2018 (adaptada)'),
 ce('O arquivamento por falta de provas impede a reabertura das investigações, pois faz coisa julgada material.', 'E', 'Reabre com prova nova.', 'CPP, art. 18; STF, Súmula 524', P + 'PC-PE · Delegado · 2016 (adaptada)'),
]))

B.append(bloco(
'Identificação criminal: quando pode', 'alta', 'CF, art. 5º, LVIII; Lei 12.037/2009, arts. 1º a 3º',
'''CF, art. 5º, LVIII: o civilmente identificado não será submetido a identificação criminal, salvo nas hipóteses previstas em lei.

Lei 12.037/09, art. 3º Embora apresentado documento de identificação, poderá ocorrer identificação criminal quando:
I - o documento apresentar rasura ou tiver indício de falsificação;
II - o documento apresentado for insuficiente para identificar cabalmente o indiciado;
III - o indiciado portar documentos de identidade distintos, com informações conflitantes entre si;
IV - a identificação criminal for essencial às investigações policiais, segundo despacho da autoridade judiciária competente [...]''',
'**Identificação criminal** é colher **digitais e fotografia** (e, em alguns casos, **material genético**) da pessoa investigada.\n\n**A regra:** Quem apresenta documento civil **não** é identificado criminalmente. Valem RG, CTPS, carteira profissional, passaporte, funcional, outro documento público e os **militares**.\n\n**As exceções (art. 3º):**\n- documento **rasurado** ou com indício de **falsificação**;\n- documento **insuficiente**;\n- documentos **conflitantes**;\n- **essencial à investigação**, por decisão do **juiz** (de ofício ou a pedido do delegado, do MP ou da defesa);\n- registro policial de **outros nomes**;\n- documento **mal conservado**, antigo ou de lugar distante que impeça conferir;\n- **denúncia recebida** por crime com **grave violência**, crime **sexual**, certos crimes do ECA ou **organização criminosa armada** (incluído em 2025).\n\n**Na abordagem:** As cópias dos documentos apresentados **vão para os autos**, mesmo os insuficientes.',
['Com documento civil, a regra é não identificar.', 'Documento militar equivale ao civil.', 'Essencial à investigação: só com o juiz.', 'Rasura ou suspeita de falsidade autoriza.'],
'Documento BOM, sem identificação criminal.',
['Dizer que todo preso é identificado criminalmente.', 'Dizer que o delegado decide sozinho que é essencial à investigação.', 'Dizer que a carteira de trabalho não serve como identificação civil.'],
[
 ce('O civilmente identificado não será submetido a identificação criminal, salvo nas hipóteses previstas em lei.', 'C', 'É a regra constitucional.', 'CF, art. 5º, LVIII'),
 ce('Apresentado documento com indício de falsificação, poderá ocorrer a identificação criminal.', 'C', 'Art. 3º, I.', 'Lei 12.037/09, art. 3º, I'),
 ce('Quando a identificação criminal for essencial às investigações, o delegado pode determiná-la independentemente de decisão judicial.', 'E', 'Exige despacho do juiz.', 'Lei 12.037/09, art. 3º, IV'),
 ce('O documento de identificação militar não se equipara ao civil para os fins da Lei 12.037.', 'E', 'Equipara-se.', 'Lei 12.037/09, art. 2º, parágrafo único'),
 me('Na abordagem, o indiciado apresenta RG íntegro e legível, sem qualquer suspeita ou registro de outro nome, e não há decisão judicial. A identificação criminal:', ['é obrigatória em toda prisão em flagrante.', 'não deve ser feita, pois ele está civilmente identificado.', 'depende apenas da vontade do delegado.', 'deve ser feita sempre que o crime for punido com reclusão.', 'deve incluir sempre a coleta de material genético.'], 'B', 'Só nas hipóteses da lei; há regra própria para o flagrante dos crimes graves do inciso VII.', 'Lei 12.037/09, arts. 1º e 3º'),
]))

B.append(bloco(
'Identificação criminal: cuidados e perfil genético', 'media', 'Lei 12.037/2009, arts. 4º a 7º-B (com a Lei 15.295/2025)',
'''Lei 12.037/09, art. 5º A identificação criminal incluirá o processo datiloscópico e o fotográfico [...].
§ 2º Nos casos de prisão em flagrante em decorrência do cometimento dos crimes referidos no inciso VII do caput do art. 3º desta Lei, também será realizada a identificação criminal que incluirá a coleta de material biológico para a obtenção do perfil genético.

Lei 12.037/09, art. 6º É vedado mencionar a identificação criminal do indiciado em atestados de antecedentes ou em informações não destinadas ao juízo criminal, antes do trânsito em julgado da sentença condenatória.''',
'**Como fazer:** Sem **constrangimento** (art. 4º), com **digitais e foto** juntadas aos autos do flagrante ou do inquérito.\n\n**Perfil genético:** Entra quando o **juiz** considera essencial à investigação e quando há **denúncia recebida** pelos crimes graves do inciso VII. A lei de **2025** acrescentou: também no **flagrante** desses crimes.\n\n**Banco de perfis genéticos:** É **sigiloso**, gerido por unidade oficial de perícia, e **não** pode revelar traços físicos ou de comportamento (salvo o sexo genético).\n\n**Antecedentes:** A identificação criminal **não aparece** em atestado antes da condenação definitiva.\n\n**Saída dos dados:**\n- foto: pode pedir retirada se não houver denúncia, se for rejeitada ou se for absolvido, **provando a identificação civil**;\n- perfil genético: excluído na **absolvição** ou, na condenação, a pedido, **20 anos** após cumprida a pena.',
['Digitais e foto, sem constrangimento.', 'DNA no flagrante dos crimes graves (2025).', 'Não vai para atestado de antecedentes.', 'DNA sai na absolvição ou 20 anos após a pena.'],
'DNA: ABSOLVEU, apaga; CONDENOU, 20 anos depois.',
['Dizer que a identificação criminal aparece no atestado de antecedentes.', 'Dizer que o banco genético pode revelar comportamento.', 'Dizer que o perfil genético nunca é excluído.'],
[
 ce('A identificação criminal não pode ser mencionada em atestado de antecedentes antes do trânsito em julgado da condenação.', 'C', 'Art. 6º.', 'Lei 12.037/09, art. 6º'),
 ce('Os bancos de perfis genéticos podem revelar traços comportamentais da pessoa identificada.', 'E', 'É vedado; só a determinação genética de gênero.', 'Lei 12.037/09, art. 5º-A, § 1º'),
 ce('No caso de absolvição, o perfil genético do acusado será excluído do banco de dados.', 'C', 'Art. 7º-A, I.', 'Lei 12.037/09, art. 7º-A, I'),
 ce('No flagrante por crime praticado com grave violência contra a pessoa, a identificação criminal inclui a coleta de material biológico para perfil genético.', 'C', 'Regra incluída pela Lei 15.295/2025.', 'Lei 12.037/09, art. 5º, § 2º'),
 ce('Não oferecida a denúncia, a foto da identificação criminal é retirada automaticamente, independentemente de requerimento.', 'E', 'Depende de requerimento, após o arquivamento definitivo, com prova da identificação civil.', 'Lei 12.037/09, art. 7º'),
]))

grava_aula(12, 'Prazos, arquivamento do inquérito e identificação criminal',
 'Os prazos do inquérito no CPP e nas leis especiais, a prorrogação, o relatório, quem arquiva e com quais efeitos, e quando cabe a identificação criminal.',
 'Direito Processual Penal, item 4 (inquérito policial) (edital PRF/Cebraspe 2021).', 110,
 {'baseadoEm': 'Programa do edital, texto das leis lido no Planalto, decisão do STF e questões do Cebraspe e de outras provas.',
  'peso': 'Prazos e arquivamento estão entre os pontos mais cobrados do inquérito. Avaliação do curso, não estatística oficial.',
  'pegadinhasClassicas': ['Contar o prazo do preso da portaria.', 'Trocar os prazos da Lei de Drogas.', 'Dizer que o delegado arquiva.', 'Dizer que atipicidade permite reabrir.', 'Dizer que todo preso passa por identificação criminal.']},
 B)
