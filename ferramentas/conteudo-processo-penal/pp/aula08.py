"""Aula 8 de Direito Processual Penal: interrogatório, confissão e ofendido (edital PRF 2021, item 3.5).
Lido no Planalto em 16/12/2026: CPP (arts. 185 a 201, 260, 400, 400-A, 474, 474-A e 564, III, "e"),
Lei 13.869/2019 (arts. 13, 15, 15-A e 18) e Lei 13.431/2017 (arts. 7º, 8º, 11 e 12).
Conferido em busca: Tema 1.194 e Súmulas 545 e 630 do STJ (revisão de 10/09/2025, notícia do STJ) e
Tema 1.185 do STF (julgamento suspenso em 15/04/2026, sem tese). Conferidos também nas notícias do STJ: AREsp 2.123.334 (teses e modulação) e Tema 1.255.
De memória, conferir se houver dúvida:
ADPF 395 e 444, HC 127.900, Súmulas 523 (STF) e 522 (STJ).
Questões de prova: apostila do dono (aulas 02c e 02d), com a fonte impressa nela; comentários reescritos."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '

B.append(bloco(
'Interrogatório: o que é, quando acontece e o defensor', 'alta', 'CPP, arts. 185, 196, 400 e 564, III, "e"',
'''CPP, art. 185. O acusado que comparecer perante a autoridade judiciária, no curso do processo penal, será qualificado e interrogado na presença de seu defensor, constituído ou nomeado.

CPP, art. 196. A todo tempo o juiz poderá proceder a novo interrogatório de ofício ou a pedido fundamentado de qualquer das partes.

CPP, art. 400. Na audiência de instrução e julgamento [...] proceder-se-á à tomada de declarações do ofendido, à inquirição das testemunhas arroladas pela acusação e pela defesa, nesta ordem [...], interrogando-se, em seguida, o acusado.''',
'O **interrogatório** é o momento em que o acusado fala ao juiz. É **meio de prova** e, sobretudo, **meio de defesa** (a autodefesa).\n\n**Quando:** É o **último ato** da instrução (art. 400). Primeiro o ofendido, depois as testemunhas, peritos, acareações e reconhecimentos; só então o réu. Assim ele se defende sabendo tudo o que se disse contra ele. O STF estendeu essa ordem também aos procedimentos especiais (HC 127.900).\n\n**Características:** É ato **personalíssimo** (ninguém responde no lugar do réu), em regra **oral** e **individual**.\n\n**Defensor:**\n- no interrogatório **judicial**, a presença é **obrigatória**;\n- o juiz garante **entrevista prévia e reservada** com o defensor (art. 185, § 5º);\n- no interrogatório **policial**, o investigado **pode** ter advogado, mas a ausência, em regra, não anula o inquérito.\n\n**Falta de defesa × defesa fraca (Súmula 523 do STF):** A **falta** é nulidade **absoluta**; a **deficiência** só anula com prova de **prejuízo**.\n\n**Réu presente e não interrogado:** Há nulidade (art. 564, III, "e").\n\n**Novo interrogatório:** A **qualquer tempo**, de ofício ou a pedido fundamentado de qualquer das partes (art. 196).',
['Meio de prova e, principalmente, de defesa.', 'Último ato da instrução (art. 400).', 'Defensor obrigatório no interrogatório judicial.', 'Pode ser repetido a qualquer tempo (art. 196).'],
'O RÉU fala por ÚLTIMO, e acompanhado.',
['Dizer que o interrogatório é o primeiro ato da instrução.', 'Exigir defensor no interrogatório policial sob pena de nulidade.', 'Dizer que o interrogatório só pode ser feito uma vez.'],
[
 ce('É imprescindível a presença de defensor no interrogatório realizado em sede extrajudicial.', 'E', 'A presença é obrigatória no interrogatório judicial. Na fase policial, a ausência em regra não gera nulidade.', 'CPP, art. 185', P + 'PC-AL · Delegado · 2023'),
 ce('No processo penal, o momento adequado para a especificação de provas pelo réu é a resposta à acusação, o que não impede que, no interrogatório, ele indique outros meios de prova que deseje produzir.', 'C', 'A resposta é o momento próprio, mas quem nega a acusação pode indicar provas ao ser interrogado.', 'CPP, arts. 189 e 396-A', P + 'PGE-BA · Procurador · 2014 (adaptada)'),
 ce('Na audiência de instrução e julgamento do procedimento comum, o acusado é interrogado antes da inquirição das testemunhas de acusação, para que possa indicar as provas que pretende produzir.', 'E', 'O interrogatório vem por último.', 'CPP, art. 400'),
 ce('O juiz pode, de ofício ou a pedido fundamentado de qualquer das partes, proceder a novo interrogatório do acusado a todo tempo.', 'C', 'Texto do art. 196.', 'CPP, art. 196'),
 ce('No processo penal, a falta de defesa constitui nulidade absoluta, mas a sua deficiência só anulará o processo se houver prova de prejuízo para o réu.', 'C', 'É a Súmula 523 do STF.', 'STF, Súmula 523'),
 ce('Antes do interrogatório judicial, o juiz garantirá ao réu o direito de entrevista prévia e reservada com o seu defensor.', 'C', 'Vale em qualquer modalidade de interrogatório.', 'CPP, art. 185, § 5º'),
]))

B.append(bloco(
'Direito ao silêncio e o limite da autodefesa', 'alta', 'CF, art. 5º, LXIII; CPP, arts. 186 e 198; Lei 13.869/2019, arts. 15 e 18',
'''CPP, art. 186. Depois de devidamente qualificado e cientificado do inteiro teor da acusação, o acusado será informado pelo juiz, antes de iniciar o interrogatório, do seu direito de permanecer calado e de não responder perguntas que lhe forem formuladas.
Parágrafo único. O silêncio, que não importará em confissão, não poderá ser interpretado em prejuízo da defesa.

CPP, art. 198. O silêncio do acusado não importará confissão, mas poderá constituir elemento para a formação do convencimento do juiz.''',
'**O réu pode ficar calado**, no todo ou só em algumas perguntas. E precisa ser **avisado** disso antes.\n\n**Cuidado com o art. 198:** A parte final ("poderá constituir elemento para o convencimento") **não vale mais**. Ela bate de frente com a Constituição e com o art. 186, parágrafo único. O silêncio **não é confissão** e **não pesa contra a defesa**.\n\n**O silêncio não cobre tudo:** Vale para o **mérito**, não autoriza mentir sobre **quem você é**. Atribuir-se **falsa identidade** diante da polícia é **crime**, mesmo alegando autodefesa (Súmula 522 do STJ). É crime **formal**: consuma-se ao **dar o dado falso**, sem precisar de vantagem ou prejuízo (STJ, Tema 1.255). Guarde esta: cai muito e acontece em abordagem.\n\n**Para o policial (Lei 13.869/2019, abuso de autoridade):**\n- **prosseguir o interrogatório** de quem decidiu ficar calado, ou de quem quer advogado e está sem ele: crime (art. 15, parágrafo único);\n- interrogar o preso **no repouso noturno**: crime, **salvo** se capturado em flagrante ou se, assistido, consentir (art. 18).\n\nO abuso de autoridade exige **finalidade específica**: prejudicar alguém, beneficiar a si ou a terceiro, capricho ou satisfação pessoal (art. 1º, § 1º).\n\n**Aviso na abordagem:** Se a falta do aviso do silêncio **na abordagem** torna a prova ilícita está em julgamento no STF (**Tema 1.185**), **suspenso** em abril de 2026, sem tese.',
['O réu deve ser avisado do direito de calar.', 'Silêncio não é confissão nem pesa contra a defesa.', 'A parte final do art. 198 está superada.', 'Falsa identidade é crime, mesmo em autodefesa (Súmula 522).'],
'Pode CALAR; não pode FINGIR ser outro.',
['Dizer que o silêncio pode pesar contra o réu (parte final do art. 198).', 'Dizer que a autodefesa permite dar nome falso ao policial.', 'Afirmar que o STF já decidiu o Tema 1.185.'],
[
 me('Sobre o interrogatório do acusado, assinale a opção correta.', ['É válido o interrogatório judicial sem advogado se o réu permanecer em silêncio, pois não há prejuízo.', 'Se o interrogado não souber escrever, o juiz nomeará curador para assinar o termo.', 'A confissão extrajudicial não é admitida como meio de prova.', 'O exercício do direito ao silêncio não gera presunção de culpa nem pode ser interpretado em prejuízo da defesa.'], 'D', 'É o art. 186, parágrafo único. A falta de defensor anula; quem não sabe escrever tem o fato consignado no termo (art. 195); a confissão extrajudicial é admitida (art. 199).', 'CPP, arts. 185, 186, 195 e 199', P + 'TJ-PR · Juiz · 2017 (adaptada)'),
 ce('O silêncio do acusado no interrogatório judicial não importa confissão nem pode ser interpretado em prejuízo da defesa.', 'C', 'Art. 186, parágrafo único.', 'CPP, art. 186, parágrafo único'),
 ce('O abordado que fornece ao policial rodoviário federal o nome do irmão, para esconder um mandado de prisão contra si, age amparado pelo direito de não produzir prova contra si mesmo.', 'E', 'Atribuir-se falsa identidade é conduta típica, ainda que alegada a autodefesa.', 'STJ, Súmula 522; CP, art. 307'),
 ce('Submeter o preso a interrogatório policial durante o repouso noturno é crime de abuso de autoridade, mesmo que ele tenha sido capturado em flagrante delito.', 'E', 'A lei ressalva o capturado em flagrante e o que, devidamente assistido, consentir.', 'Lei 13.869/2019, art. 18'),
 ce('Pode configurar abuso de autoridade prosseguir com o interrogatório de pessoa que tenha decidido exercer o direito ao silêncio.', 'C', 'Art. 15, parágrafo único, I, presente a finalidade específica da lei.', 'Lei 13.869/2019, art. 15, parágrafo único, I'),
 ce('O acusado será informado do direito de permanecer calado depois de encerrado o interrogatório, antes de assinar o termo.', 'E', 'O aviso vem antes de o interrogatório começar.', 'CPP, art. 186'),
]))

B.append(bloco(
'Como o interrogatório é feito', 'media', 'CPP, arts. 185, § 10, e 187 a 195',
'''CPP, art. 187. O interrogatório será constituído de duas partes: sobre a pessoa do acusado e sobre os fatos.

CPP, art. 188. Após proceder ao interrogatório, o juiz indagará das partes se restou algum fato para ser esclarecido, formulando as perguntas correspondentes se o entender pertinente e relevante.

CPP, art. 191. Havendo mais de um acusado, serão interrogados separadamente.

CPP, art. 193. Quando o interrogando não falar a língua nacional, o interrogatório será feito por meio de intérprete.''',
'**Duas partes (art. 187):**\n1. sobre a **pessoa** do acusado (residência, trabalho, vida pregressa);\n2. sobre os **fatos** (se a acusação é verdadeira, onde estava, provas, vítimas e testemunhas, instrumento do crime).\n\n**Quem pergunta:** Primeiro o **juiz**; depois ele pergunta às partes se falta esclarecer algo (art. 188). No **Júri** é diferente: MP, assistente, querelante e defensor perguntam **diretamente**, e os **jurados** perguntam **por intermédio do juiz** (art. 474).\n\n**Negou?** Pode esclarecer e indicar provas (art. 189). **Confessou?** É perguntado sobre motivos, circunstâncias e outras pessoas envolvidas (art. 190).\n\n**Vários réus:** Interrogados **separadamente** (art. 191).\n\n**Comunicação (art. 192):**\n- **surdo:** pergunta **escrita**, resposta **oral**;\n- **mudo:** pergunta **oral**, resposta **escrita**;\n- **surdo-mudo:** tudo por **escrito**;\n- não sabe ler ou escrever: pessoa habilitada, sob compromisso;\n- não fala português: **intérprete**.\n\n**Filhos (art. 185, § 10):** Do interrogatório consta se há filhos, idades, deficiência e quem cuida deles.',
['Duas partes: pessoa e fatos.', 'Corréus são ouvidos separadamente.', 'Surdo lê e fala; mudo ouve e escreve.', 'No Júri, as partes perguntam direto ao réu.'],
'Primeiro QUEM é, depois o QUE fez.',
['Dizer que os corréus são interrogados juntos.', 'Trocar a forma do surdo pela do mudo.', 'Dizer que os jurados perguntam diretamente ao réu.'],
[
 ce('O interrogatório dos investigados por um mesmo fato deverá ser tomado em conjunto, para evitar contradições.', 'E', 'Havendo mais de um acusado, são interrogados separadamente.', 'CPP, art. 191', P + 'PC-PE · Escrivão · 2024 (adaptada)'),
 ce('O interrogatório é constituído de duas partes: sobre a pessoa do acusado e sobre os fatos.', 'C', 'Texto do art. 187.', 'CPP, art. 187'),
 ce('Ao interrogando surdo as perguntas serão apresentadas por escrito, e ele as responderá oralmente.', 'C', 'Art. 192, I.', 'CPP, art. 192, I'),
 ce('No plenário do Júri, o Ministério Público e o defensor formulam perguntas ao acusado somente por intermédio do juiz presidente.', 'E', 'As partes perguntam diretamente; os jurados é que perguntam por intermédio do juiz.', 'CPP, art. 474, §§ 1º e 2º'),
 ce('Se o interrogado não souber escrever, não puder ou não quiser assinar, o fato será consignado no termo.', 'C', 'Art. 195.', 'CPP, art. 195'),
 ce('Do interrogatório deve constar informação sobre a existência de filhos do acusado, idades, eventual deficiência e o responsável pelos cuidados deles.', 'C', 'Art. 185, § 10.', 'CPP, art. 185, § 10'),
]))

B.append(bloco(
'Réu preso, videoconferência e condução coercitiva', 'alta', 'CPP, arts. 185, §§ 1º a 9º, e 260',
'''CPP, art. 185, § 2º. Excepcionalmente, o juiz, por decisão fundamentada, de ofício ou a requerimento das partes, poderá realizar o interrogatório do réu preso por sistema de videoconferência [...], desde que a medida seja necessária para atender a uma das seguintes finalidades:
I - prevenir risco à segurança pública, quando exista fundada suspeita de que o preso integre organização criminosa ou de que, por outra razão, possa fugir durante o deslocamento;
II - viabilizar a participação do réu no referido ato processual, quando haja relevante dificuldade para seu comparecimento em juízo, por enfermidade ou outra circunstância pessoal;
III - impedir a influência do réu no ânimo de testemunha ou da vítima, desde que não seja possível colher o depoimento destas por videoconferência [...];
IV - responder à gravíssima questão de ordem pública.''',
'**Réu preso, três caminhos:**\n1. **regra:** sala própria no **presídio**, com segurança, defensor e publicidade (§ 1º);\n2. **excepcional:** **videoconferência**, por decisão **fundamentada**;\n3. se nenhum dos dois: o preso é **requisitado** ao fórum (§ 7º).\n\n**Videoconferência (§§ 2º a 5º):**\n- só **réu preso**, por uma das **quatro finalidades**: segurança pública (organização criminosa ou risco de fuga), dificuldade de comparecimento, influência sobre vítima ou testemunha, gravíssima questão de ordem pública;\n- partes intimadas com **10 dias** de antecedência;\n- entrevista reservada e canal telefônico entre os defensores.\n\n**Condução coercitiva (art. 260):** O texto permite conduzir quem não atende à intimação para **interrogatório**, reconhecimento ou outro ato. Mas o **STF** decidiu (**ADPF 395 e 444**) que a condução **para interrogatório não foi recepcionada** pela Constituição: quem pode calar não pode ser arrastado para falar. Para **reconhecimento** e outros atos que dependem da presença, a condução continua possível.',
['Videoconferência é exceção, só para réu preso, com decisão fundamentada.', 'Intimação das partes: 10 dias antes.', 'Não cabe condução coercitiva para interrogatório (STF).', 'Cabe para reconhecimento.'],
'VÍDEO é exceção; ARRASTAR para falar não pode.',
['Dizer que a videoconferência é a regra ou vale para réu solto.', 'Dizer que o juiz pode conduzir coercitivamente para interrogatório.', 'Negar a condução também para o reconhecimento.'],
[
 ce('Júlio, réu preso em regime disciplinar diferenciado, foi interrogado por videoconferência antes da Lei 11.900/2009. Segundo o STF, o ato é válido porque a lei nova, de caráter processual, retroage aos atos anteriores.', 'E', 'A lei processual vale dali para frente (tempus regit actum): o ato anterior não fica convalidado.', 'CPP, arts. 2º e 185, § 2º', P + 'DPE-DF · Defensor · 2013 (adaptada)'),
 ce('O interrogatório do investigado pode, em regra, ser realizado por videoconferência no inquérito, desde que ele esteja recolhido em outra unidade da Federação e haja risco à segurança pública.', 'E', 'O § 2º trata do réu preso em processo judicial, em caráter excepcional, e não exige outro Estado.', 'CPP, art. 185, § 2º', P + 'PC-BA · Delegado · 2013 (adaptada)'),
 ce('Se o acusado, devidamente intimado, não comparecer ao interrogatório, poderá ser conduzido coercitivamente por ordem do juiz.', 'E', 'O interrogatório é meio de autodefesa, e o STF afastou a condução coercitiva para esse ato.', 'CPP, art. 260; STF, ADPF 395 e 444', P + 'TJDFT · Técnico · 2013'),
 ce('Da decisão que determinar o interrogatório por videoconferência, as partes serão intimadas com dez dias de antecedência.', 'C', 'Art. 185, § 3º.', 'CPP, art. 185, § 3º'),
 ce('Prevenir risco à segurança pública, diante de fundada suspeita de que o preso integre organização criminosa, autoriza o interrogatório por videoconferência.', 'C', 'É a finalidade do inciso I.', 'CPP, art. 185, § 2º, I'),
 ce('Se o acusado não atender à intimação para um reconhecimento que não possa ser feito sem ele, a autoridade poderá mandar conduzi-lo à sua presença.', 'C', 'O art. 260 segue valendo para atos que dependem da presença, como o reconhecimento.', 'CPP, art. 260'),
]))

B.append(bloco(
'Confissão: valor, espécies e características', 'alta', 'CPP, arts. 197, 199 e 200',
'''CPP, art. 197. O valor da confissão se aferirá pelos critérios adotados para os outros elementos de prova, e para a sua apreciação o juiz deverá confrontá-la com as demais provas do processo, verificando se entre ela e estas existe compatibilidade ou concordância.

CPP, art. 199. A confissão, quando feita fora do interrogatório, será tomada por termo nos autos, observado o disposto no art. 195.

CPP, art. 200. A confissão será divisível e retratável, sem prejuízo do livre convencimento do juiz, fundado no exame das provas em conjunto.''',
'**Confissão** é o acusado admitir, contra si, o fato que lhe atribuem.\n\n**Ela não é a rainha das provas.** Vale como as outras e precisa **combinar** com o restante (art. 197). Sozinha, não supre o exame de corpo de delito (art. 158).\n\n**Duas características (art. 200):**\n- **divisível:** o juiz pode aceitar uma parte e rejeitar outra;\n- **retratável:** o réu pode voltar atrás, e o juiz ainda assim avalia o conjunto.\n\n**Espécies:**\n- **judicial** × **extrajudicial** (policial, por exemplo);\n- **simples** (só admite) × **qualificada** (admite, mas alega excludente, como legítima defesa);\n- **ficta:** **não existe** no processo penal. Silêncio e revelia **não** fazem o fato virar verdade.\n\n**Só a confissão do inquérito** não basta para condenar: falta o contraditório (art. 155).\n\n**Fora do interrogatório** também vale: é tomada **por termo** (art. 199).\n\n**Confissão fora do processo (STJ, AREsp 2.123.334, de 2024):**\n- só é **admitida** se for **formal**, **documentada** e feita em **estabelecimento público e oficial**; o preso **não pode renunciar** a essas garantias;\n- sem isso, **não entra**, nem pela boca do policial que a ouviu;\n- mesmo admitida, serve para **buscar outras provas**, e **não** para fundamentar a condenação.\nA própria decisão vale para **fatos posteriores** à sua publicação (02/07/2024).\n\n**Na abordagem:** O que o suspeito \"confessa\" na rua não substitui a prova. Registre os fatos que você viu e apreendeu.',
['Vale como qualquer prova e é confrontada com as demais.', 'Divisível e retratável.', 'Não existe confissão ficta.', 'Confissão policial sozinha não condena.', 'STJ: confissão extrajudicial só entra se formal, documentada e em local oficial.'],
'Confissão se DIVIDE e se RETIRA; não REINA.',
['Dizer que a confissão tem valor superior às outras provas.', 'Dizer que a revelia gera confissão ficta.', 'Dizer que a confissão fora do interrogatório não tem efeito.', 'Dizer que o policial pode levar ao processo a confissão informal ouvida na rua.'],
[
 ce('José foi denunciado por lavagem de capitais, citado por edital, e não apresentou defesa. A decretação da sua revelia não geraria confissão ficta nem presunção de veracidade dos fatos da denúncia, cabendo à acusação prová-los.', 'C', 'No processo penal não há confissão ficta.', 'CPP, arts. 197 e 367', P + 'CNJ · Analista Judiciário · 2024 (adaptada)'),
 me('Acerca da prova no processo penal, assinale a opção correta.', ['A confissão será divisível e retratável, sem prejuízo do livre convencimento do juiz, fundado no exame das provas em conjunto.', 'É vedada a nomeação de defensor ao investigado no inquérito.', 'O interrogatório dos investigados por um mesmo fato deve ser conjunto.', 'Não tem efeito a confissão feita fora do interrogatório.', 'Reconhecendo afirmação falsa de testemunha, o juiz a condenará desde logo por falso testemunho.'], 'A', 'É o art. 200. A confissão fora do interrogatório é tomada por termo (art. 199), e os acusados são ouvidos separadamente (art. 191).', 'CPP, arts. 191, 199 e 200', P + 'PC-PE · Escrivão · 2024 (adaptada)'),
 ce('A confissão extrajudicial do réu e outros elementos indiciários de participação no crime são suficientes para autorizar sentença condenatória.', 'E', 'A confissão da fase policial, sem contraditório, é indício, e precisa de prova judicial.', 'CPP, arts. 155 e 197', P + 'PF · Escrivão · 2013'),
 ce('A confissão feita durante o inquérito é suficiente para fundamentar a condenação, pois o valor desse meio de prova é superior aos demais.', 'E', 'Não há hierarquia: a confissão é confrontada com as demais provas.', 'CPP, art. 197', P + 'PC-BA · Escrivão · 2013 (adaptada)'),
 ce('O juiz pode aproveitar apenas parte da confissão, e o réu pode retratá-la.', 'C', 'Divisível e retratável.', 'CPP, art. 200'),
 ce('A confissão feita fora do interrogatório será tomada por termo nos autos.', 'C', 'Texto do art. 199.', 'CPP, art. 199'),
 ce('Para o STJ, a confissão extrajudicial só é admitida no processo se feita formalmente, de maneira documentada e dentro de estabelecimento público e oficial.', 'C', 'É a primeira tese do AREsp 2.123.334.', 'STJ, AREsp 2.123.334'),
 ce('Segundo o STJ, a confissão informal ouvida pelo policial durante a abordagem pode ser levada ao processo pelo depoimento desse policial.', 'E', 'É inadmissível, ainda que introduzida pelo testemunho de quem a ouviu (para fatos posteriores a 02/07/2024).', 'STJ, AREsp 2.123.334'),
 ce('Para o STJ, a confissão extrajudicial admissível pode orientar a busca de provas, mas não serve para fundamentar a sentença condenatória.', 'C', 'É a segunda tese.', 'STJ, AREsp 2.123.334'),
]))

B.append(bloco(
'Confissão e redução da pena: a mudança do STJ', 'media', 'CP, art. 65, III, "d"; STJ, Súmulas 545 e 630',
'''CP, art. 65. São circunstâncias que sempre atenuam a pena: [...] III - ter o agente: [...] d) confessado espontaneamente, perante a autoridade, a autoria do crime;

STJ, Súmula 545 (revista em 10/09/2025). A confissão do autor possibilita a atenuação da pena prevista no art. 65, III, "d", do Código Penal, independentemente de ser utilizada na formação do convencimento do julgador.''',
'É assunto de pena, mas a banca mistura com a prova. **Muita apostila está desatualizada aqui.**\n\n**Antes:** A atenuante dependia de o juiz **usar** a confissão para condenar.\n\n**Agora (Tema 1.194 do STJ, 2025):**\n- confessou, **há atenuante**, mesmo que o juiz não precise dela;\n- **retratou**: perde a atenuante, **salvo** se a confissão inicial tiver **ajudado a apurar os fatos**;\n- confissão **parcial ou qualificada** (admite fato menos grave ou alega excludente): atenua em **proporção menor**.\n\n**Tráfico (Súmula 630, revista):** Quem admite que a droga era **para uso próprio**, negando o tráfico, tem redução **menor** que a da confissão plena.',
['A atenuante não depende de o juiz usar a confissão.', 'Retratação tira a atenuante, salvo se a confissão ajudou a apurar.', 'Confissão parcial ou qualificada atenua menos.'],
'CONFESSOU, atenua; VOLTOU ATRÁS, só se ajudou.',
['Repetir a regra antiga: só atenua se o juiz usar a confissão.', 'Dizer que no tráfico quem admite só o uso não tem redução alguma.'],
[
 ce('Segundo o STJ, a confissão possibilita a atenuação da pena mesmo que não tenha sido utilizada na formação do convencimento do julgador.', 'C', 'É a Súmula 545 na redação de 2025.', 'STJ, Súmula 545 e Tema 1.194'),
 ce('De acordo com o entendimento atual do STJ, a atenuante da confissão somente incide quando o juiz a utiliza como fundamento da condenação.', 'E', 'Essa era a orientação antiga, superada em 2025.', 'STJ, Tema 1.194'),
 ce('Mesmo havendo retratação, a atenuante pode ser aplicada se a confissão inicial tiver servido à apuração dos fatos.', 'C', 'É a ressalva fixada pelo STJ.', 'STJ, Tema 1.194'),
 ce('No tráfico de drogas, o acusado que admite a posse para uso próprio e nega o tráfico tem direito à redução na mesma proporção da confissão plena.', 'E', 'A redução é em proporção inferior.', 'STJ, Súmula 630'),
]))

B.append(bloco(
'Ofendido: não é testemunha', 'alta', 'CPP, art. 201',
'''CPP, art. 201. Sempre que possível, o ofendido será qualificado e perguntado sobre as circunstâncias da infração, quem seja ou presuma ser o seu autor, as provas que possa indicar, tomando-se por termo as suas declarações.
§ 1º Se, intimado para esse fim, deixar de comparecer sem motivo justo, o ofendido poderá ser conduzido à presença da autoridade.
§ 2º O ofendido será comunicado dos atos processuais relativos ao ingresso e à saída do acusado da prisão, à designação de data para audiência e à sentença e respectivos acórdãos que a mantenham ou modifiquem.''',
'O **ofendido** é a vítima. Ele **não é testemunha**: presta **declarações**.\n\n**O que isso muda:**\n- **não presta compromisso** de dizer a verdade;\n- **não responde por falso testemunho** (se acusar um inocente sabendo disso, pode responder por **denunciação caluniosa**);\n- não entra na contagem do número de testemunhas.\n\n**Mas tem de comparecer:** Faltando sem motivo justo, pode ser **conduzido** (§ 1º).\n\n**Direitos (§§ 2º a 6º):**\n- ser **comunicado** da entrada e da saída do acusado da prisão, da audiência, da sentença e dos acórdãos (pode escolher meio eletrônico);\n- **espaço separado** antes e durante a audiência;\n- atendimento **multidisciplinar**, pago pelo ofensor ou pelo Estado;\n- proteção da **intimidade**, inclusive com segredo de justiça.\n\nA palavra da vítima tem **peso especial** em crimes feitos às escondidas, como os sexuais e a violência doméstica, desde que firme e coerente.',
['Ofendido presta declarações, não depõe como testemunha.', 'Sem compromisso e sem falso testemunho.', 'Pode ser conduzido se faltar sem motivo.', 'Deve ser avisado da soltura do acusado.'],
'Vítima DECLARA; testemunha JURA.',
['Dizer que o ofendido presta compromisso.', 'Dizer que o ofendido não pode ser conduzido.', 'Chamar a oitiva da vítima de prova testemunhal.'],
[
 ce('A vítima que, intimada para ser ouvida, deixar de comparecer sem motivo justo não poderá ser conduzida à presença do juiz.', 'E', 'Pode ser conduzida.', 'CPP, art. 201, § 1º', P + 'TJ-ES · Comissário · 2023 (adaptada)'),
 ce('Caracteriza prova testemunhal a oitiva do ofendido perante a autoridade judiciária, em depoimento prestado oralmente.', 'E', 'O ofendido não é testemunha: presta declarações.', 'CPP, art. 201', P + 'POLC-AL · Papiloscopista · 2023'),
 me('Julgue os itens: I) o exame de corpo de delito pode ser suprido pela confissão; II) desaparecidos os vestígios, a prova testemunhal poderá suprir a falta do exame; III) do ofendido não se colhe compromisso, nem ele responde por falso testemunho; IV) reputa-se verdadeira a acusação contra o acusado que silencia no interrogatório. Estão certos apenas os itens:', ['I e II.', 'I e III.', 'I e IV.', 'II e III.', 'III e IV.'], 'D', 'I contraria o art. 158 e IV, o art. 186, parágrafo único. II é o art. 167, e III decorre de o ofendido não ser testemunha.', 'CPP, arts. 158, 167, 186 e 201', P + 'TRE-BA · Analista · 2017 (adaptada)'),
 ce('O ofendido será comunicado do ingresso e da saída do acusado da prisão.', 'C', 'Art. 201, § 2º.', 'CPP, art. 201, § 2º'),
 ce('Antes do início da audiência e durante a sua realização, será reservado espaço separado para o ofendido.', 'C', 'Art. 201, § 4º.', 'CPP, art. 201, § 4º'),
 ce('O ofendido presta compromisso de dizer a verdade antes de fazer suas declarações.', 'E', 'O compromisso é da testemunha.', 'CPP, arts. 201 e 203'),
]))

B.append(bloco(
'Proteção da vítima: revitimização e depoimento especial', 'media', 'CPP, arts. 400-A e 474-A; Lei 13.869/2019, art. 15-A; Lei 13.431/2017',
'''CPP, art. 400-A. Na audiência de instrução e julgamento [...] todas as partes e demais sujeitos processuais presentes no ato deverão zelar pela integridade física e psicológica da vítima, sob pena de responsabilização civil, penal e administrativa, cabendo ao juiz garantir o cumprimento do disposto neste artigo, vedadas:
I - a manifestação sobre circunstâncias ou elementos alheios aos fatos objeto de apuração nos autos;
II - a utilização de linguagem, de informações ou de material que ofendam a dignidade da vítima ou de testemunhas.''',
'A vítima não pode sofrer **de novo** dentro do processo (a chamada **revitimização**).\n\n**Na audiência (art. 400-A) e no Júri (art. 474-A)**, é proibido:\n- falar de assuntos **alheios aos fatos**;\n- usar linguagem ou material que **ofenda a dignidade** da vítima ou das testemunhas.\n\n**Violência institucional (Lei 13.869, art. 15-A):** É crime o agente público submeter a vítima, ou a testemunha de crime violento, a procedimentos **desnecessários, repetitivos ou invasivos** que a façam reviver a violência.\n\n**Criança e adolescente (Lei 13.431):**\n- **escuta especializada:** entrevista na **rede de proteção**, limitada ao necessário;\n- **depoimento especial:** oitiva perante autoridade **policial ou judiciária**, **gravada**, em regra **uma única vez**;\n- segue o rito de **prova antecipada** quando a criança tem **menos de 7 anos** ou há **violência sexual**.\n\n**Na prática policial:** Atendendo criança vítima, pergunte só o **necessário** para a ocorrência e acione a rede de proteção.',
['Audiência: nada de assunto alheio nem ofensa à vítima.', 'Revitimizar pode ser crime de abuso de autoridade.', 'Escuta especializada: rede de proteção.', 'Depoimento especial: autoridade, gravado, em regra uma vez.'],
'ESCUTA é na REDE; DEPOIMENTO é na AUTORIDADE.',
['Trocar escuta especializada por depoimento especial.', 'Dizer que o depoimento especial pode ser repetido livremente.', 'Trocar "menos de 7 anos" por outra idade.'],
[
 ce('Na audiência de instrução, é vedada a manifestação sobre circunstâncias ou elementos alheios aos fatos objeto de apuração.', 'C', 'Art. 400-A, I.', 'CPP, art. 400-A, I'),
 ce('A escuta especializada é o procedimento de oitiva de criança ou adolescente perante autoridade policial ou judiciária.', 'E', 'Essa é a definição de depoimento especial. A escuta é feita na rede de proteção.', 'Lei 13.431/2017, arts. 7º e 8º'),
 ce('O depoimento especial seguirá o rito de antecipação de prova quando a criança tiver menos de sete anos ou em caso de violência sexual.', 'C', 'Art. 11, § 1º.', 'Lei 13.431/2017, art. 11, § 1º'),
 ce('Submeter a vítima de infração penal a procedimentos repetitivos e desnecessários que a levem a reviver a violência pode configurar abuso de autoridade.', 'C', 'É o crime de violência institucional.', 'Lei 13.869/2019, art. 15-A'),
]))

grava_aula(8, 'Interrogatório, confissão e ofendido',
 'O interrogatório como meio de prova e de defesa, o direito ao silêncio e seus limites, a videoconferência e a condução coercitiva, o valor da confissão, a mudança do STJ sobre a atenuante e a posição da vítima no processo.',
 'Direito Processual Penal, item 3.5 (interrogatório, confissão e perguntas ao ofendido) (edital PRF/Cebraspe 2021).', 90,
 {'baseadoEm': 'Programa do edital, texto do CPP, da Lei 13.869 e da Lei 13.431 lido no Planalto, jurisprudência do STF e do STJ e questões do Cebraspe.',
  'peso': 'Cobrado com frequência, sobretudo direito ao silêncio, confissão e a diferença entre ofendido e testemunha. Avaliação do curso, não estatística oficial.',
  'pegadinhasClassicas': ['Dizer que o silêncio pode pesar contra o réu.', 'Dizer que a confissão vale mais que as outras provas.', 'Dizer que o ofendido presta compromisso.', 'Dizer que cabe condução coercitiva para interrogatório.', 'Dizer que a autodefesa permite dar nome falso.']},
 B)
