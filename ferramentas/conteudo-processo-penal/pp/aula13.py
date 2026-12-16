"""Aula 13 de Direito Processual Penal: prisão (conceito, espécies, mandado e cumprimento), edital PRF 2021.
Lido no Planalto em 16/12/2026: CF (art. 5º, XI e LXI a LXVII; arts. 53 e 86), CPP (arts. 282 a 300, 310 a 320,
já com as Leis 15.272/2025, 15.358/2026 e 15.487/2026), Lei 7.960/89, Lei 8.072/90 (art. 2º, § 4º),
Lei 13.060/2014, Decreto 8.858/2016, Lei 4.737/65 (art. 236), Lei 8.906/94 (art. 7º, § 3º), LC 35/79 (art. 33).
Conferido em 16/12/2026: STF, Tema 1.068 (portal do STF) e ADPF 334 (notícia do STF).
De memória, conferir se houver dúvida: texto da Súmula Vinculante 11; requisitos da prisão temporária nas
ADIs 3.360 e 4.109 (só o número de requisitos e a vedação de averiguações foram vistos); ADCs 43, 44 e 54;
imunidade de governador.
Questões de prova: apostila do dono (aulas 03g e 03h), com a fonte impressa nela; comentários reescritos.
Questões sem fonte são inéditas."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '

B.append(bloco(
'Conceito e espécies de prisão', 'alta', 'CF, art. 5º, LXI; CPP, art. 283; STF, Tema 1.068',
'''CF, art. 5º, LXI - ninguém será preso senão em flagrante delito ou por ordem escrita e fundamentada de autoridade judiciária competente, salvo nos casos de transgressão militar ou crime propriamente militar, definidos em lei;
LXVII - não haverá prisão civil por dívida, salvo a do responsável pelo inadimplemento voluntário e inescusável de obrigação alimentícia e a do depositário infiel;
CPP, art. 283. Ninguém poderá ser preso senão em flagrante delito ou por ordem escrita e fundamentada da autoridade judiciária competente, em decorrência de prisão cautelar ou em virtude de condenação criminal transitada em julgado.''',
'**Prisão** é a privação da liberdade de ir e vir.\n\n**As duas grandes espécies:**\n- **prisão pena:** Cumpre uma condenação definitiva;\n- **prisão sem pena (cautelar ou processual):** Protege a investigação ou o processo, antes do fim. São o **flagrante**, a **preventiva** e a **temporária**.\n\n**Fora do processo penal:** Prisão **civil** (hoje, só a do devedor de alimentos; a do depositário infiel, embora escrita na CF, o STF não admite) e prisão **militar** (transgressão ou crime propriamente militar).\n\n**Depois da condenação:** Em regra, só se executa a pena após o **trânsito em julgado**. A exceção é o **Tribunal do Júri**: o STF fixou que a condenação dos jurados pode ser **executada imediatamente**, qualquer que seja o total da pena.',
['Pena: condenação definitiva. Cautelar: antes dela.', 'Cautelares: flagrante, preventiva, temporária.', 'Prisão civil: só alimentos.', 'Júri: execução imediata (STF, Tema 1.068).'],
'CAUTELAR PROTEGE, PENA PUNE.',
['Tratar a preventiva como antecipação de pena.', 'Dizer que no júri só há execução imediata com pena de 15 anos ou mais.', 'Dizer que a prisão do depositário infiel ainda é aplicada.'],
[
 ce('A prisão cautelar não tem natureza de pena: destina-se a proteger a investigação, o processo ou a aplicação da lei penal.', 'C', 'Essa é a diferença entre prisão pena e prisão sem pena.', 'CPP, arts. 282 e 283'),
 ce('Fora do flagrante delito, ninguém será preso senão por ordem escrita e fundamentada da autoridade judiciária competente, ressalvados os casos de transgressão militar ou crime propriamente militar.', 'C', 'É o texto do art. 5º, LXI.', 'CF, art. 5º, LXI'),
 ce('Para o STF, a execução imediata da condenação imposta pelo Tribunal do Júri só é possível quando a pena for igual ou superior a 15 anos.', 'E', 'A tese do Tema 1.068 vale independentemente do total da pena.', 'STF, Tema 1.068'),
 ce('A autoridade policial pode, por ordem escrita e fundamentada, decretar a prisão preventiva quando houver urgência.', 'E', 'Só a autoridade judiciária decreta.', 'CF, art. 5º, LXI; CPP, art. 311'),
]))

B.append(bloco(
'Prisão como último recurso: as outras cautelares', 'alta', 'CPP, arts. 282, 283, § 1º, e 319',
'''CPP, art. 282, § 6º A prisão preventiva somente será determinada quando não for cabível a sua substituição por outra medida cautelar [...].
CPP, art. 283, § 1º As medidas cautelares previstas neste Título não se aplicam à infração a que não for isolada, cumulativa ou alternativamente cominada pena privativa de liberdade.
CPP, art. 319. São medidas cautelares diversas da prisão: I - comparecimento periódico em juízo [...]; II - proibição de acesso ou frequência a determinados lugares [...]; III - proibição de manter contato com pessoa determinada [...]; IV - proibição de ausentar-se da Comarca [...]; V - recolhimento domiciliar no período noturno e nos dias de folga [...]; VI - suspensão do exercício de função pública ou de atividade de natureza econômica ou financeira [...]; VII - internação provisória [...]; VIII - fiança [...]; IX - monitoração eletrônica.''',
'**A lógica do CPP:** Antes de prender, o juiz verifica se uma medida **mais leve** resolve.\n\n**Os dois critérios:** **necessidade** (para quê) e **adequação** (à gravidade do crime, às circunstâncias e à pessoa).\n\n**Quem decreta:** O **juiz**, a pedido das partes ou, na investigação, por **representação da polícia** ou requerimento do **MP**. **Não há decretação de ofício**.\n\n**Contraditório:** Em regra, a outra parte é ouvida em **5 dias**, salvo urgência ou risco de a medida perder o efeito.\n\n**Quando não cabe nenhuma:** Infração **sem pena privativa de liberdade** prevista (só multa, por exemplo).\n\n**Descumpriu:** O juiz pode **trocar**, **somar** outra ou, em **último caso**, decretar a preventiva.',
['Prisão preventiva é a última opção.', 'Juiz não decreta de ofício.', 'Sem pena de prisão prevista, não há cautelar.', 'Descumprir pode levar à preventiva.'],
'Primeiro o art. 319, por último a grade.',
['Dizer que o juiz decreta cautelar de ofício no processo.', 'Aplicar cautelar a infração punida só com multa.', 'Dizer que o descumprimento gera preventiva automática.'],
[
 ce('As medidas cautelares diversas da prisão podem ser aplicadas isolada ou cumulativamente.', 'C', 'É o art. 282, § 1º.', 'CPP, art. 282, § 1º'),
 ce('Cabe monitoração eletrônica em processo por infração penal punida exclusivamente com multa.', 'E', 'Sem pena privativa de liberdade, não se aplicam as cautelares do Título.', 'CPP, art. 283, § 1º'),
 ce('Durante a instrução, o juiz pode decretar de ofício a proibição de o acusado manter contato com a vítima.', 'E', 'Depende de requerimento das partes (ou representação na investigação).', 'CPP, art. 282, § 2º'),
 me('Descumprida uma medida cautelar imposta ao acusado, o juiz:', ['deve decretar automaticamente a prisão preventiva.', 'só pode aplicar multa.', 'pode, mediante requerimento, substituir a medida, impor outra em cumulação ou, em último caso, decretar a preventiva.', 'nada pode fazer antes da sentença.', 'deve remeter o caso à autoridade policial, que decide sobre a prisão.'], 'C', 'É o art. 282, § 4º.', 'CPP, art. 282, § 4º'),
 ce('São medidas cautelares diversas da prisão a fiança e a suspensão do exercício de função pública.', 'C', 'Incisos VI e VIII do art. 319.', 'CPP, art. 319'),
]))

B.append(bloco(
'Preventiva e temporária em linhas gerais', 'media', 'CPP, arts. 311 a 313 e 318; Lei 7.960/89; Lei 8.072/90, art. 2º, § 4º',
'''CPP, art. 311. Em qualquer fase da investigação policial ou do processo penal, caberá a prisão preventiva decretada pelo juiz, a requerimento do Ministério Público, do querelante ou do assistente, ou por representação da autoridade policial.
Art. 312, § 4º É incabível a decretação da prisão preventiva com base em alegações de gravidade abstrata do delito [...].
Lei 7.960/89, art. 2º A prisão temporária será decretada pelo Juiz, em face da representação da autoridade policial ou de requerimento do Ministério Público, e terá o prazo de 5 (cinco) dias, prorrogável por igual período em caso de extrema e comprovada necessidade.''',
'**Preventiva:**\n- cabe na **investigação e no processo**;\n- **sem prazo** fixado em lei;\n- motivos: ordem pública, ordem econômica, instrução ou aplicação da lei penal, com prova do crime, indício de autoria e **perigo da liberdade**;\n- em regra, crime **doloso** com pena máxima **superior a 4 anos** (há outras hipóteses, como reincidência em crime doloso e violência doméstica);\n- nunca pela **gravidade em abstrato** nem como antecipação de pena.\n\n**Temporária:**\n- **só na investigação**, para os crimes da Lei 7.960 e os hediondos;\n- **5 + 5** dias; hediondo e equiparado, **30 + 30**;\n- juiz **não** decreta de ofício;\n- o **STF** exige requisitos **cumulativos** e proíbe usar para mera **averiguação** ou só porque a pessoa não tem residência fixa.\n\n**Domiciliar:** Forma de cumprir a preventiva em casa (por exemplo, maior de 80 anos, gestante, mãe de criança até 12 anos).',
['Preventiva: inquérito e processo, sem prazo.', 'Temporária: só inquérito, 5 + 5.', 'Hediondo: 30 + 30.', 'Gravidade abstrata não basta.'],
'TEMPORÁRIA tem TEMPO e só na INVESTIGAÇÃO.',
['Decretar temporária durante a ação penal.', 'Dizer que a preventiva tem prazo de 90 dias (o que há é o dever de revisar a cada 90).', 'Prender preventivamente só pela gravidade do crime.'],
[
 ce('A prisão temporária pode ser decretada no curso da ação penal, a requerimento do Ministério Público.', 'E', 'É cautelar própria da investigação.', 'Lei 7.960/89, art. 1º'),
 ce('A prisão temporária tem prazo de 5 dias, prorrogável por igual período em caso de extrema e comprovada necessidade; nos crimes hediondos, o prazo é de 30 dias, também prorrogável.', 'C', 'É a soma das duas leis.', 'Lei 7.960/89, art. 2º; Lei 8.072/90, art. 2º, § 4º'),
 ce('A gravidade abstrata do delito é fundamento suficiente para a prisão preventiva.', 'E', 'A lei veda expressamente.', 'CPP, art. 312, § 4º'),
 ce('A prisão preventiva pode ser decretada tanto na investigação quanto no processo, mediante requerimento ou representação.', 'C', 'É o art. 311.', 'CPP, art. 311'),
 ce('A prisão temporária pode ser usada para manter o suspeito preso para averiguações, quando ele não tiver residência fixa.', 'E', 'O STF proíbe a prisão para averiguação e não aceita a falta de residência, sozinha, como motivo.', 'STF, ADIs 3.360 e 4.109'),
]))

B.append(bloco(
'Quando e onde se pode prender', 'alta', 'CF, art. 5º, XI e LXII a LXV; CPP, art. 283, § 2º; Código Eleitoral, art. 236',
'''CF, art. 5º, XI - a casa é asilo inviolável do indivíduo, ninguém nela podendo penetrar sem consentimento do morador, salvo em caso de flagrante delito ou desastre, ou para prestar socorro, ou, durante o dia, por determinação judicial;
LXII - a prisão de qualquer pessoa e o local onde se encontre serão comunicados imediatamente ao juiz competente e à família do preso ou à pessoa por ele indicada;
CPP, art. 283, § 2º A prisão poderá ser efetuada em qualquer dia e a qualquer hora, respeitadas as restrições relativas à inviolabilidade do domicílio.
Código Eleitoral, art. 236. Nenhuma autoridade poderá, desde 5 (cinco) dias antes e até 48 (quarenta e oito) horas depois do encerramento da eleição, prender ou deter qualquer eleitor, salvo em flagrante delito ou em virtude de sentença criminal condenatória por crime inafiançável, ou, ainda, por desrespeito a salvo-conduto.''',
'**Regra:** Qualquer **dia** e qualquer **hora**, inclusive domingo, feriado e de madrugada.\n\n**Limite da casa (sem consentimento):**\n- **flagrante, desastre ou socorro:** Dia ou noite;\n- **ordem judicial:** **só durante o dia**. Cumprir mandado em casa entre **21h e 5h** pode ser abuso de autoridade.\n\n**Eleições:** De **5 dias antes** até **48 horas depois**, o eleitor só pode ser preso em **flagrante**, por **sentença condenatória por crime inafiançável** ou por desrespeito a **salvo-conduto**. Candidatos têm proteção desde **15 dias antes** (salvo flagrante).\n\n**Direitos do preso:** Comunicação **imediata** ao juiz e à família; ser informado de que pode **ficar calado**; assistência de família e advogado; **identificar** quem o prendeu; **relaxamento imediato** da prisão ilegal.',
['Prisão: qualquer dia e hora.', 'Mandado em casa: só de dia.', 'Flagrante em casa: a qualquer hora.', 'Eleição: 5 dias antes a 48 horas depois.'],
'MANDADO dorme à noite; FLAGRANTE não.',
['Dizer que mandado de prisão pode ser cumprido em casa de madrugada.', 'Dizer que na eleição ninguém pode ser preso, nem em flagrante.', 'Trocar comunicação imediata por 24 horas.'],
[
 ce('É considerada válida a prisão em flagrante no período noturno, ainda que não haja mandado judicial e ainda que ocorra ingresso no domicílio do preso sem consentimento.', 'C', 'O flagrante autoriza o ingresso a qualquer hora.', 'CF, art. 5º, XI', P + 'TJ-DF · Oficial de Justiça · 2013 (adaptada)'),
 ce('Munido de mandado de prisão, o policial pode entrar na casa do procurado durante a noite, contra a vontade do morador.', 'E', 'Com ordem judicial, só durante o dia.', 'CF, art. 5º, XI; CPP, art. 293'),
 ce('No período eleitoral protegido, o eleitor pode ser preso em flagrante delito.', 'C', 'O flagrante é uma das exceções.', 'Lei 4.737/65, art. 236'),
 ce('A prisão de qualquer pessoa e o local onde se encontre serão comunicados imediatamente ao juiz competente e à família do preso ou à pessoa por ele indicada.', 'C', 'É o texto constitucional.', 'CF, art. 5º, LXII'),
 ce('Como o mandado deve ser cumprido em dia útil, não se admite prisão preventiva efetuada em feriado.', 'E', 'A prisão pode ser efetuada em qualquer dia.', 'CPP, art. 283, § 2º'),
]))

B.append(bloco(
'O mandado de prisão', 'alta', 'CPP, arts. 285 a 288, 291, 297 e 299',
'''CPP, art. 285, parágrafo único. O mandado de prisão: a) será lavrado pelo escrivão e assinado pela autoridade; b) designará a pessoa, que tiver de ser presa, por seu nome, alcunha ou sinais característicos; c) mencionará a infração penal que motivar a prisão; d) declarará o valor da fiança arbitrada, quando afiançável a infração; e) será dirigido a quem tiver qualidade para dar-lhe execução.
Art. 286. O mandado será passado em duplicata, e o executor entregará ao preso, logo depois da prisão, um dos exemplares com declaração do dia, hora e lugar da diligência. [...]
Art. 287. Se a infração for inafiançável, a falta de exibição do mandado não obstará a prisão, e o preso, em tal caso, será imediatamente apresentado ao juiz que tiver expedido o mandado, para a realização de audiência de custódia.
Art. 291. A prisão em virtude de mandado entender-se-á feita desde que o executor, fazendo-se conhecer do réu, lhe apresente o mandado e o intime a acompanhá-lo.''',
'**O que o mandado tem:** Escrito pelo escrivão e **assinado pela autoridade**; identifica a pessoa (**nome, apelido ou sinais**); diz a **infração**; informa a **fiança**, se couber; é dirigido a quem pode cumprir.\n\n**Duas vias:** Uma fica com o **preso**, com dia, hora e lugar; na outra ele passa **recibo**. Se não assinar, duas **testemunhas**.\n\n**Sem o mandado na mão:**\n- infração **inafiançável:** Pode prender e apresentar **imediatamente** ao juiz que expediu;\n- a polícia pode fazer **cópias** fiéis e a captura pode ser requisitada por **qualquer meio de comunicação**, conferida a autenticidade.\n\n**Na cadeia:** Ninguém é recolhido sem a exibição do mandado ao diretor ou carcereiro, com **recibo** da entrega do preso.',
['Assinado pela autoridade judiciária.', 'Em duas vias.', 'Inafiançável: prende sem exibir.', 'Recolhimento exige mandado e recibo.'],
'INAFIANÇÁVEL dispensa mostrar o papel, não dispensa a ordem.',
['Dizer que sem o mandado em mãos nunca há prisão.', 'Dizer que o nome completo é sempre obrigatório.', 'Aplicar a dispensa de exibição a qualquer infração.'],
[
 ce('Se a infração for inafiançável, a falta de exibição do mandado não impede a prisão, devendo o preso ser imediatamente apresentado ao juiz que o expediu.', 'C', 'É o art. 287.', 'CPP, art. 287'),
 ce('O mandado de prisão deve designar a pessoa obrigatoriamente pelo nome completo e pelo CPF, sob pena de nulidade.', 'E', 'Admite nome, alcunha ou sinais característicos.', 'CPP, art. 285, parágrafo único, b'),
 me('Sobre o mandado de prisão, é correto afirmar:', ['é expedido e assinado pelo delegado.', 'é passado em duplicata, ficando um exemplar com o preso.', 'não precisa mencionar a infração.', 'não pode indicar o valor da fiança.', 'só pode ser cumprido pelo oficial de justiça.'], 'B', 'Art. 286.', 'CPP, arts. 285 e 286'),
 ce('Para o cumprimento de mandado expedido pelo juiz, a autoridade policial pode expedir outros, reproduzindo fielmente o teor do original.', 'C', 'É o art. 297.', 'CPP, art. 297'),
]))

B.append(bloco(
'Cumprimento: perseguição, outra comarca e casa', 'alta', 'CPP, arts. 289, 289-A, 290, 293 e 294',
'''CPP, art. 289-A, § 1º Qualquer agente policial poderá efetuar a prisão determinada no mandado de prisão registrado no Conselho Nacional de Justiça, ainda que fora da competência territorial do juiz que o expediu.
Art. 290. Se o réu, sendo perseguido, passar ao território de outro município ou comarca, o executor poderá efetuar-lhe a prisão no lugar onde o alcançar, apresentando-o imediatamente à autoridade local [...].
Art. 293. Se o executor do mandado verificar, com segurança, que o réu entrou ou se encontra em alguma casa, o morador será intimado a entregá-lo, à vista da ordem de prisão. Se não for obedecido imediatamente, o executor convocará duas testemunhas e, sendo dia, entrará à força na casa, arrombando as portas, se preciso; sendo noite, o executor, depois da intimação ao morador, se não for atendido, fará guardar todas as saídas, tornando a casa incomunicável, e, logo que amanheça, arrombará as portas e efetuará a prisão.''',
'**Mandado no CNJ:** Registrado no banco nacional, **qualquer policial** cumpre em **qualquer lugar**. Sem registro, também pode, conferindo a autenticidade e avisando o juiz. O preso é informado dos direitos; sem advogado, comunica-se a **Defensoria**.\n\n**Fora da comarca:** O juiz expede **precatória**; na urgência, qualquer meio de comunicação. A remoção do preso é em até **30 dias**.\n\n**Perseguição:** Passou para outro município, o executor **prende onde alcançar** e apresenta à autoridade local. Há perseguição quando avista e segue **sem interrupção** (mesmo perdendo de vista) ou vai no encalço por **informação fidedigna** recente.\n\n**Procurado dentro de casa:**\n- intima o morador a entregar;\n- recusou de **dia:** Duas testemunhas e entra, **arrombando** se preciso;\n- de **noite:** **cerca a casa** e entra ao **amanhecer**.\nO morador que esconde o procurado é levado à autoridade.',
['Mandado no CNJ vale em todo o país.', 'Perseguição atravessa município.', 'De noite: cercar e esperar.', 'Remoção em até 30 dias.'],
'DE DIA ENTRA, DE NOITE CERCA.',
['Dizer que o policial não pode cumprir mandado de juiz de outro estado.', 'Dizer que perder de vista encerra a perseguição.', 'Arrombar a casa à noite com mandado.'],
[
 ce('Qualquer agente policial pode cumprir mandado de prisão registrado no CNJ, mesmo fora da competência territorial do juiz que o expediu.', 'C', 'É o art. 289-A, § 1º.', 'CPP, art. 289-A, § 1º'),
 ce('Se o réu perseguido passar a outro município, o executor deve interromper a diligência e pedir carta precatória.', 'E', 'Prende onde alcançar e apresenta à autoridade local.', 'CPP, art. 290'),
 me('À noite, o policial com mandado de prisão tem certeza de que o procurado está numa casa, e o morador se recusa a entregá-lo. O policial deve:', ['arrombar a porta na presença de duas testemunhas.', 'desistir da diligência.', 'entrar, porque o mandado autoriza a qualquer hora.', 'guardar as saídas e, logo que amanheça, arrombar e prender.', 'pedir autorização ao delegado para entrar.'], 'D', 'É o art. 293.', 'CPP, art. 293'),
 ce('Considera-se em perseguição o executor que, tendo avistado o réu, o segue sem interrupção, ainda que depois o perca de vista.', 'C', 'É a alínea a do art. 290, § 1º.', 'CPP, art. 290, § 1º, a'),
 ce('Havendo urgência, o juiz pode requisitar a prisão de acusado que está em outra jurisdição por qualquer meio de comunicação.', 'C', 'É o art. 289, § 1º.', 'CPP, art. 289, § 1º'),
]))

B.append(bloco(
'Força e algemas', 'alta', 'CPP, arts. 284 e 292; Súmula Vinculante 11; Lei 13.060/14',
'''CPP, art. 284. Não será permitido o emprego de força, salvo a indispensável no caso de resistência ou de tentativa de fuga do preso.
Art. 292, parágrafo único. É vedado o uso de algemas em mulheres grávidas durante os atos médico-hospitalares preparatórios para a realização do parto e durante o trabalho de parto, bem como em mulheres durante o período de puerpério imediato.
Súmula Vinculante 11 - Só é lícito o uso de algemas em casos de resistência e de fundado receio de fuga ou de perigo à integridade física própria ou alheia, por parte do preso ou de terceiros, justificada a excepcionalidade por escrito, sob pena de responsabilidade disciplinar, civil e penal do agente ou da autoridade e de nulidade da prisão ou do ato processual a que se refere, sem prejuízo da responsabilidade civil do Estado.
Lei 13.060/14, art. 2º, parágrafo único. Não é legítimo o uso de arma de fogo: I - contra pessoa em fuga que esteja desarmada ou que não represente risco imediato de morte ou de lesão aos agentes de segurança pública ou a terceiros; e II - contra veículo que desrespeite bloqueio policial em via pública, exceto quando o ato represente risco de morte ou lesão [...].''',
'**Força:** Só a **indispensável**, contra resistência ou fuga. Na resistência, o executor e quem ajuda usam os **meios necessários**, e lavra-se **auto** com **duas testemunhas**.\n\n**Algemas (SV 11), três hipóteses:**\n- **resistência**;\n- **fundado receio de fuga**;\n- **perigo** à integridade do preso, do policial ou de terceiros.\nSempre com **justificativa por escrito**.\n\n**Se abusar:** Responsabilidade **disciplinar, civil e penal**, **nulidade** da prisão ou do ato e responsabilidade civil do **Estado**.\n\n**Proibido:** Algemar mulher no **parto** e no **puerpério imediato**.\n\n**Na rodovia (Lei 13.060):** **não** é legítimo atirar em quem foge **desarmado** e sem risco imediato, nem em veículo que **fura bloqueio** sem risco de morte ou lesão. Os órgãos devem priorizar instrumentos de **menor potencial ofensivo**.',
['Força só a indispensável.', 'Algema: resistência, fuga ou perigo, por escrito.', 'Abuso gera nulidade.', 'Furar bloqueio não autoriza tiro.'],
'R-F-P por escrito: Resistência, Fuga, Perigo.',
['Dizer que algema é regra em qualquer prisão.', 'Dizer que a justificativa pode ser verbal.', 'Atirar em veículo apenas porque furou o bloqueio.'],
[
 ce('O Supremo Tribunal Federal, por súmula vinculante, trata o uso de algemas como excepcional e exige justificativa por escrito.', 'C', 'É a SV 11.', 'Súmula Vinculante 11', P + 'PRF · Curso de Formação · 2020 (adaptada)'),
 me('De acordo com o STF, o uso de algemas:', ['é excepcional e deve ser justificado, podendo a justificativa ser apenas oral.', 'é restrito à prisão pena.', 'quando injustificado, gera responsabilidade disciplinar, civil e penal de quem o determinou.', 'quando injustificado, gera apenas anulabilidade, sem outra consequência.', 'é lícito somente em caso de fuga ou de perigo a terceiros.'], 'C', 'A SV 11 prevê essas responsabilidades e a nulidade; inclui a resistência e exige forma escrita.', 'Súmula Vinculante 11', P + 'TJ-PA · Oficial de Justiça · 2020 (adaptada)'),
 ce('Em fiscalização na rodovia, é legítimo atirar contra o veículo que desrespeita bloqueio policial, mesmo sem risco de morte ou lesão a alguém.', 'E', 'Só quando o ato representar esse risco.', 'Lei 13.060/14, art. 2º, parágrafo único, II'),
 ce('Havendo resistência à prisão, o executor pode usar os meios necessários para vencê-la, lavrando-se auto subscrito por duas testemunhas.', 'C', 'É o art. 292.', 'CPP, art. 292'),
 ce('É permitido algemar a mulher presa durante o trabalho de parto, desde que haja justificativa escrita.', 'E', 'A vedação é absoluta nesse período.', 'CPP, art. 292, parágrafo único'),
]))

B.append(bloco(
'Prisão especial e imunidades', 'media', 'CPP, arts. 295, 296 e 300; CF, arts. 53, § 2º, e 86, § 3º; STF, ADPF 334',
'''CF, art. 53, § 2º Desde a expedição do diploma, os membros do Congresso Nacional não poderão ser presos, salvo em flagrante de crime inafiançável. Nesse caso, os autos serão remetidos dentro de vinte e quatro horas à Casa respectiva, para que, pelo voto da maioria de seus membros, resolva sobre a prisão.
CF, art. 86, § 3º Enquanto não sobrevier sentença condenatória, nas infrações comuns, o Presidente da República não estará sujeito a prisão.
CPP, art. 295, § 1º A prisão especial, prevista neste Código ou em outras leis, consiste exclusivamente no recolhimento em local distinto da prisão comum.
Art. 300, parágrafo único. O militar preso em flagrante delito, após a lavratura dos procedimentos legais, será recolhido a quartel da instituição a que pertencer [...].''',
'**Quem tem proteção contra a prisão:**\n- **Presidente:** Em infração comum, só depois de **sentença condenatória**;\n- **deputados e senadores** (e deputados estaduais): só **flagrante de crime inafiançável**; os autos vão à Casa em **24 horas**;\n- **juízes e membros do MP:** Ordem do tribunal competente ou flagrante de crime inafiançável;\n- **advogado:** Por motivo da profissão, só flagrante de crime **inafiançável**.\n**Governador e prefeito** não têm essa imunidade.\n\n**Prisão especial:** Vale **antes** da condenação definitiva e é apenas **local separado**, sem transporte junto com preso comum. Os demais direitos e deveres são iguais.\n\n**Atenção:** O STF decidiu que o **diploma de nível superior** não dá mais direito a prisão especial.\n\n**Militar** preso em flagrante vai para o **quartel** da instituição. Presos provisórios ficam separados dos condenados.',
['Parlamentar: só flagrante inafiançável.', 'Presidente: só após condenação.', 'Prisão especial é local separado.', 'Diploma superior não dá prisão especial.'],
'DIPLOMA de eleito protege; DIPLOMA de faculdade, não mais.',
['Dizer que curso superior ainda garante prisão especial.', 'Dizer que vereador só pode ser preso por crime inafiançável.', 'Dizer que a prisão especial é prisão domiciliar.'],
[
 ce('Segundo o STF, o diploma de curso superior não garante ao preso provisório o direito à prisão especial.', 'C', 'O inciso VII do art. 295 não foi recepcionado.', 'STF, ADPF 334'),
 ce('Desde a diplomação, o deputado federal pode ser preso em flagrante por qualquer crime.', 'E', 'Só por crime inafiançável.', 'CF, art. 53, § 2º'),
 ce('A prisão especial consiste exclusivamente no recolhimento em local distinto da prisão comum.', 'C', 'É o texto do § 1º.', 'CPP, art. 295, § 1º'),
 ce('Nas infrações comuns, o Presidente da República não está sujeito a prisão enquanto não sobrevier sentença condenatória.', 'C', 'É o art. 86, § 3º.', 'CF, art. 86, § 3º'),
 ce('O militar preso em flagrante delito será recolhido, após os procedimentos legais, a estabelecimento prisional comum.', 'E', 'Vai para o quartel da sua instituição.', 'CPP, art. 300, parágrafo único'),
]))

grava_aula(13, 'Prisão: conceito, espécies, mandado e cumprimento',
'O que é prisão e suas espécies, quando e onde se pode prender, o mandado, o cumprimento, força e algemas, imunidades.',
'Edital PRF 2021, Noções de Direito Processual Penal, item 5: prisão: conceito, espécies, mandado de prisão e cumprimento.',
45,
{'baseadoEm': 'Questões de prova sobre o tema reunidas no material de origem e o texto de lei atualizado.',
 'peso': 'Alto: mandado, cumprimento, algemas e domicílio são situações do dia a dia do policial rodoviário.',
 'pegadinhasClassicas': ['Mandado cumprido em casa à noite.', 'Algema sem justificativa escrita.', 'Temporária na fase da ação penal.', 'Prisão especial por diploma superior.']},
B)
