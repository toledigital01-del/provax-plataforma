"""Aula 14 de Direito Processual Penal: prisão em flagrante (edital PRF 2021, item 5).
Lido no Planalto em 16/12/2026: CPP (arts. 301 a 310-A e 322, já com as Leis 15.272/2025 e 15.358/2026),
CTB art. 301, Lei 9.099/95 art. 69, Lei 11.343/06 arts. 48 e 53, Lei 12.850/13 art. 8º.
Conferido em 16/12/2026: STF, Tema 280 (portal do STF, em resultado de busca); audiência pública do STF
sobre a Lei 15.358/2026 (agosto de 2026); nenhuma decisão encontrada sobre a videoconferência.
De memória, conferir se houver dúvida: Súmula 145 do STF (texto também na apostila), Lei 11.343 art. 33,
§ 1º, IV, ADIs 6.298 sobre o art. 310, § 4º, entendimento do STJ sobre conversão em preventiva.
Questões de prova: apostila do dono (aulas 03h e 03i), com a fonte impressa nela; comentários reescritos.
Questões sem fonte são inéditas."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '

B.append(bloco(
'Flagrante: o que é e quem prende', 'alta', 'CPP, art. 301; CF, art. 5º, LXI',
'''CPP, art. 301. Qualquer do povo poderá e as autoridades policiais e seus agentes deverão prender quem quer que seja encontrado em flagrante delito.''',
'**O que é:** a prisão de quem é surpreendido cometendo a infração, ou logo depois. **Não depende de ordem do juiz**.\n\n**Quem prende:**\n- **Qualquer pessoa:** **pode** (flagrante **facultativo**). Age no **exercício regular de direito**;\n- **Policiais:** **devem** (flagrante **obrigatório**). Agem no **estrito cumprimento do dever legal**. Não há escolha.\n\n**As etapas:** **captura**, **condução**, **lavratura do auto** e **recolhimento** ao cárcere.\n\n**Quem sofre:** em regra, qualquer pessoa. As exceções estão no tópico 4.',
['Povo pode, polícia deve.', 'Não precisa de ordem judicial.', 'Policial: estrito cumprimento do dever legal.', 'Captura, condução, auto e recolhimento.'],
'POVO PODE, POLÍCIA PRECISA.',
['Dizer que o policial decide se prende ou não.', 'Trocar estrito cumprimento do dever legal por exercício regular de direito para o policial.', 'Dizer que o cidadão é obrigado a prender.'],
[
 ce('Qualquer do povo poderá prender quem seja encontrado em flagrante delito.', 'C', 'É o flagrante facultativo.', 'CPP, art. 301', P + 'TJ-AC · Técnico · 2012 (adaptada)'),
 ce('José portava arma de fogo sem autorização e foi abordado em operação de rotina. Os agentes podem decidir, discricionariamente, sobre a conveniência de prendê-lo em flagrante.', 'E', 'Para autoridades policiais e agentes a prisão é obrigatória.', 'CPP, art. 301', P + 'PF · Agente · 2018 (adaptada)'),
 ce('Para o policial, o flagrante é obrigatório, e a ação de prender está amparada pelo exercício regular de direito.', 'E', 'A excludente é o estrito cumprimento do dever legal.', 'CPP, art. 301; CP, art. 23, III', P + 'PRF · Policial Rodoviário Federal · 2019 (adaptada)'),
 ce('A prisão em flagrante dispensa ordem escrita e fundamentada do juiz.', 'C', 'É uma das exceções constitucionais à ordem judicial.', 'CF, art. 5º, LXI'),
]))

B.append(bloco(
'As quatro situações de flagrante', 'alta', 'CPP, arts. 302 e 303',
'''CPP, art. 302. Considera-se em flagrante delito quem: I - está cometendo a infração penal; II - acaba de cometê-la; III - é perseguido, logo após, pela autoridade, pelo ofendido ou por qualquer pessoa, em situação que faça presumir ser autor da infração; IV - é encontrado, logo depois, com instrumentos, armas, objetos ou papéis que façam presumir ser ele autor da infração.
Art. 303. Nas infrações permanentes, entende-se o agente em flagrante delito enquanto não cessar a permanência.''',
'**Os três nomes:**\n- **Próprio (real):** está cometendo ou **acaba** de cometer (I e II);\n- **Impróprio (quase flagrante):** é **perseguido**, **logo após** (III);\n- **Presumido (ficto):** é **encontrado**, **logo depois**, com coisas que o ligam ao crime (IV). Não precisa de perseguição.\n\n**A chave da prova:** teve perseguição? É **impróprio**. Foi apenas encontrado com o objeto? É **presumido**.\n\n**Não existe prazo de 24 horas** para o flagrante: o que vale é a perseguição sem interrupção ou a proximidade no tempo.\n\n**Crime permanente** (cárcere privado, ter droga guardada): flagrante **enquanto durar**.',
['I e II: próprio.', 'III: impróprio, com perseguição.', 'IV: presumido, encontrado com objetos.', 'Permanente: enquanto durar.'],
'PERSEGUIDO é impróprio; ENCONTRADO é presumido.',
['Chamar de impróprio quem foi só encontrado com a arma.', 'Dizer que o flagrante dura 24 horas.', 'Negar flagrante em crime permanente porque o fato começou dias antes.'],
[
 ce('Policiais rodoviários federais abordaram, em bloqueio a 200 km do local de um homicídio, o autor, que ainda estava com a arma do crime. Trata-se de flagrante presumido ou ficto.', 'C', 'Não houve perseguição; foi encontrado, logo depois, com a arma.', 'CPP, art. 302, IV', P + 'PRF · Policial Rodoviário Federal · 2019 (adaptada)'),
 ce('Marcela trancou Pablo no banheiro e levou seus bens. Na mesma noite, policiais rodoviários a abordaram na rodovia com os itens. Como já não estava sob a vigilância da vítima, a prisão foi ilegal.', 'E', 'Era flagrante presumido.', 'CPP, art. 302, IV', P + 'PRF · Curso de Formação · 2019 (adaptada)'),
 ce('No flagrante impróprio, o agente é encontrado, logo depois, com instrumentos, armas ou objetos que façam presumir ser o autor.', 'E', 'Essa é a definição do presumido; o impróprio exige perseguição.', 'CPP, art. 302, III e IV', P + 'DEPEN · Agente Penitenciário · 2013 (adaptada)'),
 me('José roubou o carro de Ana com arma de fogo e fugiu, sendo perseguido por outros motoristas. É correto afirmar:', ['preso, a nota de culpa será entregue em até 48 horas.', 'poderá ser preso em flagrante enquanto estiver com o carro, seja qual for o tempo passado.', 'interrompida a perseguição, não há o flagrante impróprio, mas pode haver o presumido se for encontrado em seguida com o objeto do crime.', 'tem direito à identificação completa da vítima.', 'a perseguição por particulares não caracteriza flagrante.'], 'C', 'Sem perseguição, ainda é possível o inciso IV.', 'CPP, art. 302, III e IV', P + 'PC-GO · Agente · 2016 (adaptada)'),
 ce('Nas infrações permanentes, o agente está em flagrante enquanto não cessar a permanência.', 'C', 'É o art. 303.', 'CPP, art. 303'),
]))

B.append(bloco(
'Flagrante esperado, preparado, forjado e adiado', 'alta', 'STF, Súmula 145; Lei 11.343/06, art. 53; Lei 12.850/13, art. 8º',
'''STF, Súmula 145. Não há crime, quando a preparação do flagrante pela polícia torna impossível a sua consumação.
Lei 12.850/13, art. 8º Consiste a ação controlada em retardar a intervenção policial ou administrativa relativa à ação praticada por organização criminosa ou a ela vinculada, desde que mantida sob observação e acompanhamento [...].
§ 1º O retardamento da intervenção policial ou administrativa será previamente comunicado ao juiz competente [...].''',
'**Quatro figuras:**\n- **Esperado:** a polícia sabe, **espera** e prende. Ninguém provocou. **Válido**;\n- **Preparado (provocado):** alguém **induz** o crime e impede que se consume. **Crime impossível** (Súmula 145);\n- **Forjado:** o crime **não existiu** e é plantado. **Ilegal**, e quem forja responde por crime;\n- **Adiado (diferido):** a polícia **retarda** a prisão para pegar mais gente ou mais prova.\n\n**Ação controlada:** na **organização criminosa**, há **comunicação prévia ao juiz**. Na **Lei de Drogas**, a não atuação depende de **autorização judicial**.\n\n**Tráfico:** como **guardar** e **trazer consigo** já são crime antes da conversa com o policial disfarçado, não há flagrante preparado quanto a essas condutas.',
['Esperado: vale.', 'Preparado: crime impossível.', 'Forjado: ilegal.', 'Ação controlada: retardar para prender melhor.'],
'ESPERAR pode, PROVOCAR não, PLANTAR é crime.',
['Confundir esperado com preparado.', 'Dizer que toda ação controlada dispensa o juiz.', 'Dizer que o flagrante forjado é apenas irregularidade.'],
[
 ce('Não há crime quando a preparação do flagrante pela polícia torna impossível a sua consumação.', 'C', 'É a Súmula 145.', 'STF, Súmula 145', P + 'PF · Agente · 2009 (adaptada)'),
 ce('O flagrante forjado não é admitido e constitui, em tese, crime de quem o forjou.', 'C', 'O fato é simulado para incriminar um inocente.', 'CPP, art. 302', P + 'PF · Agente · 2009 (adaptada)'),
 ce('No flagrante esperado, em que a polícia apenas aguarda o crime sem provocá-lo, a prisão é ilegal.', 'E', 'É válido: não há indução.', 'CPP, art. 302'),
 ce('Na investigação de organização criminosa, o retardamento da intervenção policial deve ser previamente comunicado ao juiz competente.', 'C', 'É o art. 8º, § 1º.', 'Lei 12.850/13, art. 8º, § 1º'),
]))

B.append(bloco(
'Quando não se prende em flagrante', 'alta', 'CTB, art. 301; Lei 9.099/95, art. 69; Lei 11.343/06, art. 48; CF, arts. 53 e 86',
'''CTB, art. 301. Ao condutor de veículo, nos casos de sinistros de trânsito que resultem em vítima, não se imporá a prisão em flagrante nem se exigirá fiança, se prestar pronto e integral socorro àquela.
Lei 9.099/95, art. 69, parágrafo único. Ao autor do fato que, após a lavratura do termo, for imediatamente encaminhado ao juizado ou assumir o compromisso de a ele comparecer, não se imporá prisão em flagrante, nem se exigirá fiança. [...]
Lei 11.343/06, art. 48, § 2º Tratando-se da conduta prevista no art. 28 desta Lei, não se imporá prisão em flagrante [...].''',
'**Pela situação:**\n- **Sinistro com vítima:** o condutor que presta **pronto e integral socorro** não é preso em flagrante nem paga fiança;\n- **Menor potencial ofensivo:** assinou o **compromisso** de ir ao Juizado, não há prisão;\n- **Droga para uso próprio:** **nunca** há prisão em flagrante;\n- **Apresentação espontânea:** pela doutrina que prevalece, não há flagrante (pode haver preventiva).\n\n**Pela pessoa:**\n- **Presidente:** não é preso antes de sentença condenatória;\n- **Diplomata:** imunidade;\n- **Parlamentar, juiz e membro do MP:** só em flagrante de crime **inafiançável**;\n- **Adolescente:** é **apreendido**, não preso. **Criança:** vai ao Conselho Tutelar.',
['Socorreu a vítima: sem flagrante.', 'Compromisso no Juizado: sem flagrante.', 'Uso de droga: sem flagrante.', 'Menor: apreensão.'],
'SOCORREU, assinou o COMPROMISSO ou era só USO: não vai preso.',
['Prender em flagrante o condutor que socorreu a vítima.', 'Dizer que o socorro livra o condutor do processo (livra só do flagrante e da fiança).', 'Dizer que adolescente é preso em flagrante.'],
[
 ce('Ao condutor que, em sinistro de trânsito com vítima, presta pronto e integral socorro não se imporá prisão em flagrante nem se exigirá fiança.', 'C', 'É o art. 301 do CTB.', 'CTB, art. 301'),
 ce('O motorista que causa lesão culposa e socorre a vítima de imediato fica isento de responsabilidade penal.', 'E', 'O benefício é só quanto à prisão em flagrante e à fiança.', 'CTB, art. 301'),
 ce('Quem é surpreendido com droga para consumo pessoal deve ser preso em flagrante e recolhido até a audiência de custódia.', 'E', 'Não se impõe prisão em flagrante.', 'Lei 11.343/06, art. 48, § 2º'),
 ce('Paulo, de 17 anos, e João, adulto, foram surpreendidos subtraindo celulares. Ambos devem ser presos, e o juiz comunicado em 24 horas para converter as prisões em preventiva.', 'E', 'O menor é apreendido; e a comunicação da prisão é imediata.', 'CPP, art. 306; ECA', P + 'Câmara dos Deputados · Policial Legislativo · 2014 (adaptada)'),
 ce('Nas infrações de menor potencial ofensivo, o autor que assume o compromisso de comparecer ao Juizado não será preso em flagrante.', 'C', 'É o art. 69, parágrafo único.', 'Lei 9.099/95, art. 69'),
]))

B.append(bloco(
'Flagrante dentro de casa', 'alta', 'CF, art. 5º, XI; STF, Tema 280',
'''CF, art. 5º, XI - a casa é asilo inviolável do indivíduo, ninguém nela podendo penetrar sem consentimento do morador, salvo em caso de flagrante delito ou desastre, ou para prestar socorro, ou, durante o dia, por determinação judicial;
STF, Tema 280: a entrada forçada em domicílio sem mandado judicial só é lícita, mesmo em período noturno, quando amparada em fundadas razões, devidamente justificadas a posteriori, que indiquem que dentro da casa ocorre situação de flagrante delito, sob pena de responsabilidade disciplinar, civil e penal do agente ou da autoridade, e de nulidade dos atos praticados.''',
'**Regra:** com **flagrante**, pode entrar **de dia ou de noite**, sem mandado.\n\n**Condição do STF:** é preciso ter **fundadas razões** **antes** de entrar, e **justificá-las** depois. O que se acha dentro **não** legitima uma entrada sem motivo.\n\n**Não basta:** denúncia anônima sozinha ou mera suspeita. A denúncia anônima permite **verificar** e **vigiar**.\n\n**Se entrar sem razão:** responsabilidade **disciplinar, civil e penal** e **nulidade** do que foi feito.',
['Flagrante permite entrar a qualquer hora.', 'Fundadas razões antes de entrar.', 'Justificativa depois.', 'Achado não convalida entrada ilegal.'],
'Primeiro a RAZÃO, depois a PORTA.',
['Dizer que encontrar droga dentro torna a entrada legal.', 'Aceitar denúncia anônima isolada como fundada razão.', 'Dizer que sem mandado nunca se entra à noite.'],
[
 ce('É considerada válida a prisão em flagrante no período noturno, mesmo sem mandado judicial e com ingresso no domicílio do preso.', 'C', 'O flagrante é exceção à inviolabilidade, havendo fundadas razões.', 'CF, art. 5º, XI', P + 'TJ-DF · Oficial de Justiça · 2013 (adaptada)'),
 ce('Para o STF, a entrada em domicílio sem mandado exige fundadas razões, justificadas posteriormente, de que ali ocorre flagrante delito.', 'C', 'É a tese do Tema 280.', 'STF, Tema 280'),
 ce('A apreensão de drogas dentro da casa torna lícita a entrada feita sem qualquer razão prévia.', 'E', 'As razões precisam existir antes da entrada.', 'STF, Tema 280'),
 ce('Havendo flagrante, o policial só pode ingressar na casa durante o dia.', 'E', 'A limitação ao dia é da ordem judicial.', 'CF, art. 5º, XI'),
]))

B.append(bloco(
'O auto de prisão em flagrante', 'alta', 'CPP, arts. 304, 305, 307 e 308',
'''CPP, art. 304. Apresentado o preso à autoridade competente, ouvirá esta o condutor e colherá, desde logo, sua assinatura, entregando a este cópia do termo e recibo de entrega do preso. Em seguida, procederá à oitiva das testemunhas que o acompanharem e ao interrogatório do acusado [...].
§ 2º A falta de testemunhas da infração não impedirá o auto de prisão em flagrante; mas, nesse caso, com o condutor, deverão assiná-lo pelo menos duas pessoas que hajam testemunhado a apresentação do preso à autoridade.
Art. 305. Na falta ou no impedimento do escrivão, qualquer pessoa designada pela autoridade lavrará o auto, depois de prestado o compromisso legal.''',
'**A ordem (a PRF costuma ser o condutor):**\n- 1º **condutor**, que assina, recebe cópia e **recibo do preso** e é **liberado**;\n- 2º **testemunhas**;\n- 3º **preso** (interrogatório).\n\n**Sem testemunha do crime:** o auto **sai mesmo assim**; assinam com o condutor **duas pessoas** que viram a apresentação do preso.\n\n**Preso não assina:** duas testemunhas que **ouviram a leitura**.\n\n**Deve constar:** se o preso tem **filhos**, idades, deficiência e quem cuida deles.\n\n**Sem escrivão:** qualquer pessoa designada, com **compromisso**.\n**Sem autoridade no local:** leva à do **lugar mais próximo**.',
['Condutor é o primeiro.', 'Falta de testemunha não impede o auto.', 'Constam os filhos do preso.', 'Sem escrivão: designado com compromisso.'],
'CTP: Condutor, Testemunhas, Preso.',
['Ouvir o condutor por último.', 'Dizer que sem testemunha não há auto.', 'Ouvir o preso antes das testemunhas.'],
[
 ce('No auto de prisão em flagrante, o policial rodoviário condutor deve ser ouvido depois das testemunhas e do interrogatório do preso.', 'E', 'O condutor é o primeiro.', 'CPP, art. 304', P + 'PRF · Policial Rodoviário Federal · 2019 (adaptada)'),
 ce('Impedido o escrivão, a autoridade policial pode designar qualquer pessoa para lavrar o auto, depois do compromisso legal.', 'C', 'É o art. 305.', 'CPP, art. 305', P + 'PF · Escrivão · 2018 (adaptada)'),
 ce('A falta de testemunhas da infração impede a lavratura do auto de prisão em flagrante.', 'E', 'Assinam duas pessoas que presenciaram a apresentação.', 'CPP, art. 304, § 2º', P + 'TJ-CE · Técnico · 2014 (adaptada)'),
 ce('O auto de prisão em flagrante deve informar a existência de filhos do preso, suas idades e eventual deficiência.', 'C', 'É o art. 304, § 4º.', 'CPP, art. 304, § 4º'),
]))

B.append(bloco(
'Comunicações, nota de culpa e fiança', 'alta', 'CPP, arts. 306 e 322',
'''CPP, art. 306. A prisão de qualquer pessoa e o local onde se encontre serão comunicados imediatamente ao juiz competente, ao Ministério Público e à família do preso ou à pessoa por ele indicada.
§ 1º Em até 24 (vinte e quatro) horas após a realização da prisão, será encaminhado ao juiz competente o auto de prisão em flagrante e, caso o autuado não informe o nome de seu advogado, cópia integral para a Defensoria Pública.
§ 2º No mesmo prazo, será entregue ao preso, mediante recibo, a nota de culpa, assinada pela autoridade, com o motivo da prisão, o nome do condutor e os das testemunhas.
Art. 322. A autoridade policial somente poderá conceder fiança nos casos de infração cuja pena privativa de liberdade máxima não seja superior a 4 (quatro) anos.''',
'**Imediatamente:** avisar **juiz**, **MP** e **família** (ou quem o preso indicar) sobre a prisão e o local.\n\n**Em até 24 horas:**\n- **auto** ao juiz;\n- **cópia integral** à **Defensoria**, se o preso não indicar advogado;\n- **nota de culpa** ao preso, com recibo.\n\n**Nota de culpa tem:** motivo da prisão, nome do condutor e das testemunhas, assinatura da autoridade.\n\n**Fiança pelo delegado:** pena máxima de **até 4 anos**. Acima disso, pede-se ao **juiz**, que decide em **48 horas**.',
['Avisos: imediatos.', 'Auto e nota de culpa: 24 horas.', 'Defensoria se não houver advogado.', 'Delegado: fiança até 4 anos.'],
'AVISA na hora, MANDA o papel em 24.',
['Trocar comunicação imediata por 24 horas.', 'Esquecer o MP entre os comunicados.', 'Dizer que o delegado dá fiança para pena de até 8 anos.'],
[
 ce('A prisão e o local onde se encontre o preso são comunicados imediatamente ao juiz, ao Ministério Público e à família ou pessoa indicada; o auto segue ao juiz em até 24 horas, com cópia à Defensoria se não houver advogado.', 'C', 'Reproduz o art. 306 e o § 1º.', 'CPP, art. 306', P + 'TRE-RJ · Analista · 2012 (adaptada)'),
 ce('A autoridade policial tem até 24 horas para comunicar a prisão em flagrante ao juiz, ao MP e à família.', 'E', 'A comunicação é imediata.', 'CPP, art. 306', P + 'PF · Escrivão · 2013 (adaptada)'),
 ce('A comunicação imediata da prisão deve ser feita ao juiz e à família, mas não necessariamente ao Ministério Público.', 'E', 'O MP também deve ser comunicado.', 'CPP, art. 306', P + 'PC-CE · Inspetor · 2012 (adaptada)'),
 ce('A autoridade policial pode conceder fiança nos crimes com pena máxima de até oito anos.', 'E', 'O limite é de 4 anos.', 'CPP, art. 322', P + 'TJ-SE · Notarial · 2014 (adaptada)'),
 ce('A nota de culpa deve ser entregue ao preso, mediante recibo, em até 24 horas após a prisão.', 'C', 'É o art. 306, § 2º.', 'CPP, art. 306, § 2º'),
]))

B.append(bloco(
'Audiência de custódia e decisão do juiz', 'alta', 'CPP, arts. 310 e 310-A (Leis 15.272/2025 e 15.358/2026)',
'''CPP, art. 310. Após receber o auto de prisão em flagrante, no prazo máximo de até 24 (vinte e quatro) horas após a realização da prisão, o juiz deverá promover, por meio de videoconferência em tempo real, audiência de custódia [...], e, nessa audiência, o juiz deverá, fundamentadamente: I - relaxar a prisão ilegal; ou II - converter a prisão em flagrante em preventiva, quando presentes os requisitos constantes do art. 312 [...]; ou III - conceder liberdade provisória, com ou sem fiança.
§ 2º Se o juiz verificar que o agente é reincidente ou que integra organização criminosa armada ou milícia, ou que porta arma de fogo de uso restrito, deverá denegar a liberdade provisória, com ou sem medidas cautelares.''',
'**Prazo:** até **24 horas** da prisão.\n\n**Três caminhos:**\n- prisão **ilegal:** **relaxa**;\n- presentes os requisitos e insuficientes as cautelares: **converte em preventiva** (nunca de ofício);\n- nos demais casos: **liberdade provisória**, com ou sem fiança.\n\n**Novidades de 2025 e 2026:**\n- a lei passou a prever a audiência por **videoconferência** como regra (presencial só por **força maior**). A mudança é **discutida no STF**, que antes a admitia apenas em caso de urgência;\n- a lei lista circunstâncias que **recomendam** a preventiva (reiteração, violência, soltura anterior em custódia, fuga, risco à prova);\n- em crimes **violentos**, **sexuais**, **hediondos** ou de organização armada, o MP ou o delegado deve pedir a coleta do **perfil genético**.\n\n**Sem audiência:** quem deu causa sem motivo responde; a ilegalidade da prisão **não** é automática, segundo o STF.',
['24 horas da prisão.', 'Relaxar, converter ou soltar.', 'Videoconferência virou regra na lei.', 'Juiz não converte de ofício.'],
'RELAXA o ilegal, CONVERTE o necessário, SOLTA o resto.',
['Dizer que o juiz converte em preventiva sem pedido.', 'Dizer que prisão ilegal gera liberdade provisória (gera relaxamento).', 'Dizer que crime hediondo impede a liberdade provisória.'],
[
 me('Ivo, primário, com endereço fixo, foi preso em flagrante por homicídio qualificado, que é hediondo. Sendo o flagrante legal, cabe ao juiz:', ['manter a prisão, porque o crime não admite liberdade provisória.', 'conceder liberdade provisória pela primariedade, ainda que presentes os requisitos da preventiva.', 'ausentes os requisitos da preventiva, conceder liberdade provisória sem fiança.', 'ausentes os requisitos da preventiva, conceder liberdade provisória com fiança.', 'manter a prisão mesmo que o flagrante fosse ilegal.'], 'C', 'Hediondo é inafiançável, mas admite liberdade provisória sem fiança.', 'CPP, art. 310; CF, art. 5º, XLIII', P + 'TRE-BA · Analista · 2017 (adaptada)'),
 ce('Verificando que a prisão em flagrante é ilegal, o juiz deve relaxá-la.', 'C', 'É o inciso I.', 'CPP, art. 310, I'),
 ce('O juiz pode converter a prisão em flagrante em preventiva de ofício, sem pedido do Ministério Público ou da polícia.', 'E', 'A conversão depende de provocação.', 'CPP, arts. 282, § 2º, e 311'),
 ce('Pela redação atual do CPP, a audiência de custódia deve ser promovida no prazo de até 24 horas da prisão, por videoconferência em tempo real, admitida a forma presencial em situações excepcionais de força maior.', 'C', 'É a redação dada em 2026.', 'CPP, art. 310, caput e § 13'),
 ce('A lei exige que o juiz examine, na decisão da custódia, as circunstâncias que recomendam a preventiva, como o agente ter praticado o fato na pendência de inquérito ou ação penal.', 'C', 'É o art. 310, §§ 5º e 6º.', 'CPP, art. 310, §§ 5º e 6º'),
]))

grava_aula(14, 'Prisão em flagrante',
'Quem prende, as espécies de flagrante, quando não se prende, a entrada em casa, o auto, as comunicações e a audiência de custódia.',
'Edital PRF 2021, Noções de Direito Processual Penal, item 5: prisão em flagrante.',
50,
{'baseadoEm': 'Questões de prova sobre o tema reunidas no material de origem e o texto de lei atualizado.',
 'peso': 'Muito alto: flagrante é a situação mais frequente do trabalho na rodovia e já caiu em prova da PRF.',
 'pegadinhasClassicas': ['Impróprio trocado por presumido.', 'Comunicação imediata trocada por 24 horas.', 'Condutor ouvido por último.', 'Flagrante esperado confundido com preparado.']},
B)
