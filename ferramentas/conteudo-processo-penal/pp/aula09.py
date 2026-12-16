"""Aula 9 de Direito Processual Penal: testemunhas, reconhecimento, acareação, documentos e indícios
(edital PRF 2021, item 3.5). Lido no Planalto em 16/12/2026: CPP (arts. 145, 202 a 239, 401, 479 e 532).
Conferido na notícia do STJ de 04/08/2025: as seis teses do Tema 1.258.
De memória, conferir se houver dúvida: Súmulas 74, 273 e 455 do STJ, 155 do STF
e a orientação sobre condenação por conjunto de indícios.
Questões de prova: apostila do dono (aulas 02e, 02f e 02g), com a fonte impressa nela; comentários reescritos."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '

B.append(bloco(
'Testemunha: quem pode ser e como depõe', 'alta', 'CPP, arts. 202 a 205, 210, 213, 215 e 216',
'''CPP, art. 202. Toda pessoa poderá ser testemunha.

CPP, art. 204. O depoimento será prestado oralmente, não sendo permitido à testemunha trazê-lo por escrito.
Parágrafo único. Não será vedada à testemunha, entretanto, breve consulta a apontamentos.

CPP, art. 210. As testemunhas serão inquiridas cada uma de per si, de modo que umas não saibam nem ouçam os depoimentos das outras, devendo o juiz adverti-las das penas cominadas ao falso testemunho.''',
'**Toda pessoa pode ser testemunha** (art. 202): criança, parente, policial, perito.\n\n**O compromisso (art. 203):** A testemunha promete, sob palavra de honra, dizer a verdade, informa quem é, se é parente das partes e **como sabe** do que conta.\n\n**Como o depoimento é prestado:**\n- **oral:** não pode trazer por escrito, mas pode **consultar rapidamente anotações**;\n- **individual:** uma não ouve a outra (há espaços separados);\n- **objetivo:** sem opiniões pessoais, salvo se inseparáveis do fato (art. 213);\n- **fiel:** o juiz registra, quanto possível, as expressões usadas (art. 215).\n\n**Dúvida sobre a identidade:** O juiz verifica e **pode ouvir desde logo** (art. 205).\n\n**O policial como testemunha:** Pode depor sobre a ocorrência que atendeu. Seu depoimento vale como o de outra pessoa e é pesado junto com o resto das provas. Daí a importância de registrar bem a ocorrência.',
['Toda pessoa pode ser testemunha.', 'Depoimento oral, com breve consulta a apontamentos.', 'Testemunhas são ouvidas em separado.', 'Sem opinião pessoal, salvo se inseparável do fato.'],
'FALA, não LÊ; pode ESPIAR a anotação.',
['Dizer que a testemunha pode entregar o depoimento por escrito (fora das autoridades do art. 221, § 1º).', 'Proibir qualquer consulta a apontamentos.', 'Dizer que policial não pode ser testemunha.'],
[
 me('Acerca da prova testemunhal, assinale a opção correta.', ['As pessoas impossibilitadas de comparecer para depor, por enfermidade ou velhice, serão inquiridas onde estiverem.', 'Na redação do depoimento, o juiz não precisa se cingir às expressões usadas pela testemunha.', 'O depoimento é oral, vedada qualquer consulta a apontamentos.', 'O juiz não pode ouvir testemunhas além das indicadas pelas partes.', 'Havendo dúvida sobre a identidade da testemunha, o juiz deve suspender a oitiva.'], 'A', 'É o art. 220. As demais contrariam os arts. 215, 204, parágrafo único, 209 e 205.', 'CPP, arts. 204, 205, 209, 215 e 220', P + 'TJ-CE · Juiz · 2023 (adaptada)'),
 ce('O depoimento da testemunha será prestado oralmente, permitida breve consulta a apontamentos.', 'C', 'Art. 204 e parágrafo único.', 'CPP, art. 204'),
 ce('As testemunhas serão inquiridas em conjunto, para que o juiz confronte de imediato as versões.', 'E', 'Cada uma é ouvida de per si, sem ouvir as outras.', 'CPP, art. 210'),
 ce('Havendo dúvida sobre a identidade da testemunha, o juiz procederá à verificação, podendo tomar-lhe o depoimento desde logo.', 'C', 'Texto do art. 205.', 'CPP, art. 205'),
 ce('O policial que efetuou a prisão está impedido de depor como testemunha no processo.', 'E', 'Toda pessoa pode ser testemunha.', 'CPP, art. 202'),
]))

B.append(bloco(
'Quem pode recusar, quem é proibido e quem não jura', 'alta', 'CPP, arts. 206 a 208',
'''CPP, art. 206. A testemunha não poderá eximir-se da obrigação de depor. Poderão, entretanto, recusar-se a fazê-lo o ascendente ou descendente, o afim em linha reta, o cônjuge, ainda que desquitado, o irmão e o pai, a mãe, ou o filho adotivo do acusado, salvo quando não for possível, por outro modo, obter-se ou integrar-se a prova do fato e de suas circunstâncias.

CPP, art. 207. São proibidas de depor as pessoas que, em razão de função, ministério, ofício ou profissão, devam guardar segredo, salvo se, desobrigadas pela parte interessada, quiserem dar o seu testemunho.

CPP, art. 208. Não se deferirá o compromisso a que alude o art. 203 aos doentes e deficientes mentais e aos menores de 14 (quatorze) anos, nem às pessoas a que se refere o art. 206.''',
'**Três grupos que não se confundem:**\n\n**1. Podem recusar (art. 206):** Ascendente, descendente, afim em linha reta, **cônjuge (mesmo desquitado)**, irmão, pai, mãe e filho adotivo do acusado. **Salvo** se não houver outro meio de provar o fato: aí têm de depor.\n\n**2. São proibidos (art. 207):** Quem deve guardar **segredo** pela função ou profissão (advogado, médico, padre). Só depõem se **liberados** pela parte interessada **e** se **quiserem**.\n\n**3. Não prestam compromisso (art. 208):** **doentes e deficientes mentais**, **menores de 14 anos** e os **parentes** do art. 206. São os **informantes**.\n\n**Informante não conta** no número de testemunhas (art. 401, § 1º).',
['Parente próximo pode recusar, salvo falta de outra prova.', 'Segredo profissional: proibido, salvo liberado e querendo.', 'Sem compromisso: menor de 14, doente mental e parentes do art. 206.'],
'PARENTE pode; PROFISSIONAL não deve; MENOR não jura.',
['Trocar "menores de 14" por "menores de 18".', 'Dizer que o liberado do segredo é obrigado a depor.', 'Dizer que o parente está impedido de depor.'],
[
 ce('Os menores de 14 anos podem depor no processo penal sem assumir o compromisso de dizer a verdade.', 'C', 'Art. 208.', 'CPP, art. 208', P + 'TJ-ES · Comissário · 2023 (adaptada)'),
 ce('Arrolada pela acusação a mãe do acusado, o juiz deve informá-la de que pode abster-se de depor e de que, se depuser, não prestará compromisso, sem que haja impedimento para ser ouvida.', 'C', 'Arts. 206 e 208: ela pode recusar, mas não está impedida.', 'CPP, arts. 206 e 208', P + 'TRE-GO · Analista · 2015 (adaptada)'),
 me('Acerca das testemunhas, assinale a opção correta.', ['Menor de 14 anos não pode ser testemunha.', 'O deficiente mental pode ser testemunha, sem compromisso de dizer a verdade.', 'O advogado pode testemunhar sobre o que o cliente lhe revelou no exercício da profissão.', 'O perito está impedido de prestar esclarecimentos sobre a própria perícia.', 'Os pais do indiciado devem prestar compromisso.'], 'B', 'Art. 208. O advogado está proibido (art. 207), e pais não prestam compromisso.', 'CPP, arts. 202, 207 e 208', P + 'PC-RN · Escrivão · 2009 (adaptada)'),
 ce('O cônjuge do acusado, ainda que desquitado, pode recusar-se a depor, salvo quando não for possível obter de outro modo a prova do fato.', 'C', 'Art. 206.', 'CPP, art. 206', P + 'OAB · Exame Unificado · 2010 (adaptada)'),
 ce('O médico desobrigado do sigilo pelo paciente é obrigado a depor, ainda que não queira.', 'E', 'Ele só depõe se, liberado, quiser.', 'CPP, art. 207'),
 ce('Não prestam compromisso os menores de 18 anos.', 'E', 'O limite é 14 anos.', 'CPP, art. 208'),
]))

B.append(bloco(
'A audiência: perguntas, contradita, réu na sala e número', 'alta', 'CPP, arts. 209, 212, 214, 217, 401 e 532',
'''CPP, art. 212. As perguntas serão formuladas pelas partes diretamente à testemunha, não admitindo o juiz aquelas que puderem induzir a resposta, não tiverem relação com a causa ou importarem na repetição de outra já respondida.
Parágrafo único. Sobre os pontos não esclarecidos, o juiz poderá complementar a inquirição.

CPP, art. 214. Antes de iniciado o depoimento, as partes poderão contraditar a testemunha ou argüir circunstâncias ou defeitos, que a tornem suspeita de parcialidade, ou indigna de fé. O juiz fará consignar a contradita ou argüição e a resposta da testemunha, mas só excluirá a testemunha ou não Ihe deferirá compromisso nos casos previstos nos arts. 207 e 208.''',
'**Perguntas diretas (art. 212):** As partes perguntam **diretamente** à testemunha. O juiz barra a pergunta que **induz**, que **não tem relação** ou que **repete**, e **complementa** no fim.\n\n**Contradita (art. 214):** É a impugnação da testemunha. Faz-se **antes** de o depoimento começar. O juiz só **exclui** ou dispensa o compromisso nos casos dos **arts. 207 e 208**; nos demais, a suspeita serve para pesar o depoimento.\n\n**Réu que constrange (art. 217):** Primeiro, **videoconferência**; só se não for possível, o réu é **retirado**, ficando o **defensor**. Os motivos vão para o termo.\n\n**Juiz pode ouvir outras** testemunhas, além das indicadas (art. 209). Quem nada sabe não conta.\n\n**Quantas cada lado arrola:**\n- procedimento **ordinário:** até **8** (art. 401);\n- procedimento **sumário:** até **5** (art. 532).\nNão contam as que não prestam compromisso nem as **referidas**.',
['Partes perguntam direto; juiz complementa.', 'Contradita: antes do depoimento.', 'Réu constrange: vídeo primeiro, retirada depois.', '8 no ordinário, 5 no sumário.'],
'CONTRADITA antes; VÍDEO antes de RETIRAR.',
['Permitir contradita depois do depoimento.', 'Dizer que o juiz retira o réu antes de tentar a videoconferência.', 'Trocar 8 por 5 entre ordinário e sumário.'],
[
 ce('Para preservar a imparcialidade, o CPP não admite que o juiz ouça testemunhas além das indicadas pelas partes.', 'E', 'O art. 209 permite.', 'CPP, art. 209', P + 'TJ-SE · Técnico · 2014 (adaptada)'),
 ce('As perguntas são formuladas pelas partes diretamente à testemunha, cabendo ao juiz complementar sobre os pontos não esclarecidos.', 'C', 'Art. 212 e parágrafo único.', 'CPP, art. 212'),
 ce('A contradita da testemunha pode ser apresentada a qualquer momento antes da sentença.', 'E', 'É feita antes de iniciado o depoimento.', 'CPP, art. 214'),
 ce('Se a presença do réu causar temor à vítima, o juiz determinará desde logo a retirada do réu, reservando a videoconferência para os réus presos.', 'E', 'A videoconferência vem primeiro; a retirada só quando ela for impossível.', 'CPP, art. 217'),
 ce('No procedimento comum ordinário, podem ser inquiridas até oito testemunhas arroladas pela acusação e oito pela defesa, sem contar as não compromissadas e as referidas.', 'C', 'Art. 401, caput e § 1º.', 'CPP, art. 401'),
 ce('No procedimento sumário, cada parte pode arrolar até oito testemunhas.', 'E', 'No sumário são cinco.', 'CPP, art. 532'),
]))

B.append(bloco(
'Comparecimento, autoridades, precatória e prova antecipada', 'media', 'CPP, arts. 218 a 225',
'''CPP, art. 218. Se, regularmente intimada, a testemunha deixar de comparecer sem motivo justificado, o juiz poderá requisitar à autoridade policial a sua apresentação ou determinar seja conduzida por oficial de justiça, que poderá solicitar o auxílio da força pública.

CPP, art. 221, § 1º. O Presidente e o Vice-Presidente da República, os presidentes do Senado Federal, da Câmara dos Deputados e do Supremo Tribunal Federal poderão optar pela prestação de depoimento por escrito.

CPP, art. 222, § 1º. A expedição da precatória não suspenderá a instrução criminal.''',
'**Faltou sem motivo:** **condução** (art. 218), **multa**, crime de desobediência e custas (art. 219).\n\n**Doente ou idoso** impossibilitado: é ouvido **onde estiver** (art. 220).\n\n**Autoridades (art. 221):** Combinam local, dia e hora com o juiz. **Por escrito**, só cinco: **Presidente**, **Vice**, presidentes do **Senado**, da **Câmara** e do **STF**.\n\n**Militares** são **requisitados** ao superior. **Servidores** são intimados, com aviso ao chefe.\n\n**Mora em outra comarca (art. 222):** **carta precatória**, que **não suspende** a instrução; pode ser por **videoconferência**. O STJ entende que basta intimar a defesa da **expedição** (Súmula 273), e a falta dessa intimação é nulidade **relativa** (Súmula 155 do STF).\n\n**Mudou de endereço** dentro de **um ano:** a testemunha avisa o juiz (art. 224).\n\n**Risco de não poder depor depois** (viagem, doença, velhice): o juiz pode **antecipar** o depoimento (art. 225). O simples passar do tempo não justifica a antecipação (Súmula 455 do STJ, sobre o art. 366).',
['Faltosa pode ser conduzida e multada.', 'Depoimento escrito: só os cinco do § 1º.', 'Precatória não suspende o processo.', 'Mudança de endereço em um ano: avisar.'],
'Por ESCRITO, só quem comanda: República, Senado, Câmara e STF.',
['Incluir governador, prefeito ou senador comum no depoimento por escrito.', 'Dizer que a precatória suspende a instrução.'],
[
 me('O réu arrolou como testemunhas o presidente da República, o presidente do Senado Federal, um prefeito, um desembargador aposentado, um vereador e um militar. Poderão optar pelo depoimento por escrito:', ['o presidente do Senado e o desembargador.', 'o prefeito e o militar.', 'o desembargador e o vereador.', 'o presidente da República e o presidente do Senado.', 'o presidente da República e o vereador.'], 'D', 'Art. 221, § 1º.', 'CPP, art. 221, § 1º', P + 'PC-GO · Delegado · 2017 (adaptada)'),
 ce('Inquirido como testemunha, o presidente da República poderá optar pelo depoimento por escrito, caso em que as perguntas formuladas pelas partes e deferidas pelo juiz lhe serão transmitidas por ofício.', 'C', 'Art. 221, § 1º.', 'CPP, art. 221, § 1º', P + 'PC-CE · Inspetor · 2012 (adaptada)'),
 ce('Testemunha da acusação foi ouvida por precatória sem que a defesa fosse intimada da data da audiência no juízo deprecado, embora intimada da expedição. Segundo o STJ, a oitiva é nula.', 'E', 'Intimada da expedição, é desnecessário intimar da data.', 'STJ, Súmula 273', P + 'TJ-SE · Técnico · 2014 (adaptada)'),
 me('Em relação à prova testemunhal, assinale a opção correta.', ['O juiz não pode ouvir testemunhas não arroladas pelas partes.', 'As testemunhas devem comunicar ao juiz qualquer mudança de residência dentro de um ano, sob as penas do não comparecimento.', 'Ascendentes e descendentes, se depuserem, prestam compromisso.', 'A contradita pode ser feita durante o depoimento.', 'A testemunha deve obrigatoriamente depor na presença do réu.'], 'B', 'Art. 224. As demais contrariam os arts. 209, 208, 214 e 217.', 'CPP, art. 224', P + 'TRE-MA · Analista · 2009 (adaptada)'),
 ce('A expedição de carta precatória para ouvir testemunha suspende a instrução criminal até a sua devolução.', 'E', 'Não suspende.', 'CPP, art. 222, § 1º'),
]))

B.append(bloco(
'Reconhecimento: o passo a passo do art. 226', 'alta', 'CPP, arts. 226 a 228',
'''CPP, art. 226. Quando houver necessidade de fazer-se o reconhecimento de pessoa, proceder-se-á pela seguinte forma:
I - a pessoa que tiver de fazer o reconhecimento será convidada a descrever a pessoa que deva ser reconhecida;
II - a pessoa, cujo reconhecimento se pretender, será colocada, se possível, ao lado de outras que com ela tiverem qualquer semelhança, convidando-se quem tiver de fazer o reconhecimento a apontá-la;
III - se houver razão para recear que a pessoa chamada para o reconhecimento, por efeito de intimidação ou outra influência, não diga a verdade em face da pessoa que deve ser reconhecida, a autoridade providenciará para que esta não veja aquela;
IV - do ato de reconhecimento lavrar-se-á auto pormenorizado, subscrito pela autoridade, pela pessoa chamada para proceder ao reconhecimento e por duas testemunhas presenciais.
Parágrafo único. O disposto no nº III deste artigo não terá aplicação na fase da instrução criminal ou em plenário de julgamento.''',
'**Quatro passos, na ordem:**\n1. **descrever** a pessoa **antes** de ver;\n2. **alinhar** com outras **semelhantes** e apontar;\n3. se houver medo de intimidação, o reconhecedor **não é visto**;\n4. **auto detalhado**, assinado pela autoridade, pelo reconhecedor e por **duas testemunhas**.\n\n**Onde a proteção do item III não vale:** Pela letra da lei, na **instrução** e no **plenário do júri** (parágrafo único). Nesses momentos protege-se a vítima pelas regras do art. 217.\n\n**Objetos:** Mesmas cautelas, no que couber (art. 227).\n\n**Várias pessoas reconhecendo:** Cada uma **em separado**, sem comunicação (art. 228).',
['Descrever antes de apontar.', 'Alinhar com pessoas semelhantes.', 'Auto com autoridade, reconhecedor e duas testemunhas.', 'Cada reconhecedor em separado.'],
'DESCREVE, ALINHA, PROTEGE, LAVRA.',
['Inverter a ordem: apontar antes de descrever.', 'Dizer que vários reconhecedores atuam juntos.', 'Dizer que o auto dispensa testemunhas.'],
[
 ce('No reconhecimento de pessoa, quem vai reconhecer é convidado primeiro a descrever a pessoa a ser reconhecida.', 'C', 'Art. 226, I.', 'CPP, art. 226, I'),
 ce('Se várias forem as pessoas chamadas a reconhecer, o ato será realizado com todas reunidas, para evitar divergências.', 'E', 'Cada uma faz a prova em separado.', 'CPP, art. 228'),
 ce('Do reconhecimento lavra-se auto pormenorizado, subscrito pela autoridade, pelo reconhecedor e por duas testemunhas presenciais.', 'C', 'Art. 226, IV.', 'CPP, art. 226, IV'),
 ce('Pela letra do CPP, a providência para que o reconhecido não veja o reconhecedor aplica-se também no plenário do júri.', 'E', 'O parágrafo único afasta o inciso III na instrução e no plenário.', 'CPP, art. 226, parágrafo único'),
]))

B.append(bloco(
'Reconhecimento na jurisprudência: o que o STJ exige', 'alta', 'STJ, Tema 1.258; CPP, art. 226',
'''STJ, Tema 1.258, tese 1: As regras postas no art. 226 do CPP são de observância obrigatória tanto em sede inquisitorial quanto em juízo, sob pena de invalidade da prova destinada a demonstrar a autoria delitiva [...]. O reconhecimento fotográfico e/ou pessoal inválido não poderá servir de lastro nem a condenação nem a decisões que exijam menor rigor quanto ao standard probatório, tais como a decretação de prisão preventiva, o recebimento de denúncia ou a pronúncia.''',
'Este é o ponto **mais atual** da aula. O STJ fixou teses em 2025 (Tema 1.258):\n\n1. o art. 226 é **obrigatório**, na polícia e em juízo. Reconhecimento irregular **é inválido**, inclusive o **por foto**, e não serve **nem** para prisão preventiva, denúncia ou pronúncia;\n2. devem ser alinhadas pessoas **semelhantes**; diferença gritante esvazia a prova;\n3. o reconhecimento é **irrepetível**: o primeiro ato viciado **contamina a memória**, e repetir certo não conserta;\n4. o juiz pode se convencer por **outras provas independentes** do ato viciado;\n5. mesmo o reconhecimento **válido** precisa **combinar** com as demais provas;\n6. o rito **não é necessário** quando se trata de identificar alguém que a pessoa **já conhecia**.\n\n**Atenção na rua:** Mostrar **uma foto só** do suspeito à vítima (no celular) antes do reconhecimento pode **perder a prova** para sempre.',
['Art. 226 obrigatório na polícia e em juízo.', 'Reconhecimento irregular não serve nem para preventiva.', 'É irrepetível: erro inicial não se conserta.', 'Pessoa já conhecida: dispensa o rito.'],
'Reconheceu ERRADO, não se REFAZ.',
['Dizer que o art. 226 é mera recomendação.', 'Dizer que a ratificação em juízo conserta o reconhecimento viciado.', 'Dizer que reconhecimento irregular nunca permite condenar, mesmo com outras provas.'],
[
 ce('É desnecessário sujeitar a vítima ao procedimento legal de reconhecimento de pessoa se ela for capaz de individualizar o agente.', 'C', 'O rito vale "quando houver necessidade". O STJ dispensa quando a pessoa já era conhecida e é apenas identificada.', 'CPP, art. 226; STJ, Tema 1.258', P + 'PC-AL · Delegado · 2023'),
 ce('Segundo o STJ, o reconhecimento fotográfico feito sem as formalidades do art. 226 pode fundamentar a prisão preventiva, embora não sirva para condenar.', 'E', 'Não serve nem para decisões de menor rigor.', 'STJ, Tema 1.258, tese 1'),
 ce('Para o STJ, a repetição, com todas as formalidades, de um reconhecimento inicialmente viciado sana o defeito.', 'E', 'O reconhecimento é prova irrepetível.', 'STJ, Tema 1.258, tese 3'),
 ce('Mesmo havendo reconhecimento inválido, o juiz pode condenar com base em provas independentes, sem relação de causa e efeito com o ato viciado.', 'C', 'É a tese 4 do Tema 1.258.', 'STJ, Tema 1.258, tese 4'),
 ce('O reconhecimento pessoal realizado com observância do art. 226 dispensa a confrontação com as demais provas.', 'E', 'Mesmo válido, deve guardar congruência com o conjunto.', 'STJ, Tema 1.258, tese 5'),
]))

B.append(bloco(
'Acareação', 'media', 'CPP, arts. 229 e 230',
'''CPP, art. 229. A acareação será admitida entre acusados, entre acusado e testemunha, entre testemunhas, entre acusado ou testemunha e a pessoa ofendida, e entre as pessoas ofendidas, sempre que divergirem, em suas declarações, sobre fatos ou circunstâncias relevantes.
Parágrafo único. Os acareados serão reperguntados, para que expliquem os pontos de divergências, reduzindo-se a termo o ato de acareação.''',
'**Acarear** é colocar frente a frente (ou confrontar) quem **contou versões diferentes**.\n\n**Entre quem:** **todos com todos**: acusados, acusado e testemunha, testemunhas, acusado ou testemunha e ofendido, ofendidos entre si.\n\n**Requisito:** Divergência sobre fato ou circunstância **relevante**.\n\n**Quando:** Na **investigação** (art. 6º, VI) e no **processo**.\n\n**Um está ausente (art. 230):** Mostram-se ao presente os pontos da divergência, anota-se o que ele explicar e, se a discordância continuar, expede-se **precatória** para ouvir o ausente. Só se não atrasar o processo e o juiz achar conveniente.\n\nO acusado pode exercer o **silêncio** também na acareação.',
['Cabe entre quaisquer declarantes: acusados, testemunhas e ofendidos.', 'Exige divergência relevante.', 'Cabe no inquérito e no processo.', 'Ausente um: pontos ao presente e precatória.'],
'Divergiu no que IMPORTA? ACAREIA.',
['Dizer que só testemunhas podem ser acareadas.', 'Dizer que a acareação é exclusiva do inquérito.', 'Dizer que não se acareia acusado e vítima.'],
[
 ce('Havendo divergência entre as declarações do investigado e as das testemunhas, pode haver acareação, medida cabível exclusivamente na fase investigatória.', 'E', 'Também cabe no processo.', 'CPP, arts. 6º, VI, e 229', P + 'PF · Agente de Polícia Federal · 2018 (adaptada)'),
 ce('Não se admite a acareação entre o acusado e a pessoa ofendida, porque o acusado tem direito ao silêncio e o ofendido não é compromissado.', 'E', 'O art. 229 admite.', 'CPP, art. 229', P + 'PF · Agente de Polícia Federal · 2009'),
 me('Admitida a acareação entre testemunhas que divergiram sobre fato relevante, uma delas reside fora da comarca e está ausente. O juiz deve:', ['dar a conhecer à presente os pontos da divergência, registrar o que ela explicar e, subsistindo a discordância, expedir precatória para ouvir a ausente.', 'conduzir coercitivamente a testemunha de fora.', 'declarar prejudicado o ato.', 'indeferir a acareação por prejudicar o processo.', 'suspender o processo até que ambas compareçam.'], 'A', 'É o procedimento do art. 230.', 'CPP, art. 230', P + 'DPE-AC · Defensor · 2012 (adaptada)'),
 ce('A acareação pressupõe divergência sobre fatos ou circunstâncias relevantes.', 'C', 'Art. 229.', 'CPP, art. 229'),
]))

B.append(bloco(
'Prova documental', 'media', 'CPP, arts. 231 a 238, 145 e 479',
'''CPP, art. 231. Salvo os casos expressos em lei, as partes poderão apresentar documentos em qualquer fase do processo.

CPP, art. 232. Consideram-se documentos quaisquer escritos, instrumentos ou papéis, públicos ou particulares.
Parágrafo único. À fotografia do documento, devidamente autenticada, se dará o mesmo valor do original.

CPP, art. 233. As cartas particulares, interceptadas ou obtidas por meios criminosos, não serão admitidas em juízo.
Parágrafo único. As cartas poderão ser exibidas em juízo pelo respectivo destinatário, para a defesa de seu direito, ainda que não haja consentimento do signatário.''',
'**Documento:** Qualquer **escrito, instrumento ou papel**, público ou particular. A **foto autenticada** do documento vale como o original.\n\n**Quando juntar:** Em **qualquer fase** (art. 231).\n**Exceção que cai:** no **Júri**, para usar no plenário, o documento deve ser juntado com **3 dias úteis** de antecedência, com ciência à outra parte (art. 479).\n\n**Cartas particulares** obtidas por crime **não entram**. Mas o **destinatário** pode exibi-las para defender um direito seu, mesmo sem o remetente concordar.\n\n**O juiz** pode buscar o documento **de ofício** (art. 234).\n\n**Autenticidade contestada:** **perícia** na letra e na assinatura (art. 235). Falsidade alegada por escrito abre o **incidente de falsidade** (art. 145).\n\n**Outra língua:** Traduz-se, se necessário (art. 236).\n\n**Menoridade:** Para efeitos penais, exige **documento hábil** (Súmula 74 do STJ). Na abordagem, a idade se prova com documento, não com a aparência.',
['Documento: qualquer escrito ou papel.', 'Pode ser juntado em qualquer fase; no Júri, 3 dias úteis antes.', 'Destinatário pode exibir a carta em sua defesa.', 'Menoridade exige documento hábil.'],
'Documento entra a QUALQUER hora; no JÚRI, 3 dias úteis antes.',
['Dizer que há preclusão se o documento não for juntado logo.', 'Dizer que o destinatário precisa do consentimento do remetente.', 'Dizer que o juiz não pode juntar documento de ofício.'],
[
 me('Sobre os meios de prova no CPP, assinale a opção correta.', ['O juiz que souber de documento relevante não pode providenciar a juntada sem requerimento.', 'A testemunha, em regra, não pode eximir-se de depor, mas o cônjuge do acusado, ainda que desquitado, pode recusar-se.', 'As partes devem juntar os documentos na primeira oportunidade, sob pena de preclusão.', 'A acareação só é admitida entre acusados.'], 'B', 'Art. 206. As demais contrariam os arts. 234, 231 e 229.', 'CPP, arts. 206, 229, 231 e 234', P + 'OAB · Exame Unificado · 2010 (adaptada)'),
 ce('À fotografia do documento, devidamente autenticada, se dará o mesmo valor do original.', 'C', 'Art. 232, parágrafo único.', 'CPP, art. 232, parágrafo único'),
 ce('O destinatário de carta particular pode exibi-la em juízo, para a defesa de seu direito, mesmo sem consentimento do signatário.', 'C', 'Art. 233, parágrafo único.', 'CPP, art. 233, parágrafo único'),
 ce('No plenário do Júri, pode ser lido documento juntado no próprio dia do julgamento, desde que a outra parte esteja presente.', 'E', 'Exige juntada com três dias úteis de antecedência.', 'CPP, art. 479'),
 ce('Para efeitos penais, a menoridade do réu pode ser reconhecida apenas pela sua aparência.', 'E', 'Exige documento hábil.', 'STJ, Súmula 74'),
]))

B.append(bloco(
'Indícios e presunções', 'media', 'CPP, art. 239',
'''CPP, art. 239. Considera-se indício a circunstância conhecida e provada, que, tendo relação com o fato, autorize, por indução, concluir-se a existência de outra ou outras circunstâncias.''',
'**Indício** é um fato **provado** que leva a **concluir** outro, por **indução**.\n\nExemplo: o veículo roubado é parado minutos depois, com o abordado ao volante e a chave falsa no contato. Esses fatos, provados, apontam para algo que ninguém viu.\n\n**Três elementos:** Circunstância **conhecida e provada**, **relação** com o fato e conclusão por **indução**.\n\n**Vale para condenar?** Um indício **isolado e fraco** não basta. Os tribunais superiores admitem a condenação com um **conjunto de indícios fortes e convergentes**.\n\n**Indício × presunção:** Na presunção, é a **lei** que manda considerar o fato; no indício, é o **raciocínio** do julgador.\n\n**Palavra "indício" em outro sentido:** "indícios suficientes de autoria" (para denúncia ou preventiva) quer dizer um começo de prova, exigência menor que a da condenação.',
['Indício: circunstância provada que leva a outra por indução.', 'Indício isolado não condena.', 'Conjunto forte e convergente pode condenar.', 'Presunção vem da lei; indício, do raciocínio.'],
'Indício é PROVADO e leva por INDUÇÃO.',
['Trocar "indução" por "dedução" no conceito legal.', 'Dizer que indício é mera suspeita sem prova.'],
[
 ce('Considera-se indício a circunstância conhecida e provada que, tendo relação com o fato, autorize, por indução, concluir-se a existência de outra ou outras circunstâncias.', 'C', 'Texto do art. 239.', 'CPP, art. 239'),
 ce('O indício é a suspeita ainda não provada, que dispensa demonstração no processo.', 'E', 'A circunstância precisa ser conhecida e provada.', 'CPP, art. 239'),
 ce('A presunção decorre da lei, enquanto o indício exige raciocínio do julgador a partir de uma circunstância provada.', 'C', 'É a distinção entre os dois.', 'CPP, art. 239'),
]))

grava_aula(9, 'Testemunhas, reconhecimento, acareação, documentos e indícios',
 'Quem pode e quem não pode depor, o compromisso, a audiência, o reconhecimento de pessoas e o que o STJ exige, a acareação, os documentos e os indícios.',
 'Direito Processual Penal, item 3.5 (testemunhas, reconhecimento de pessoas e coisas, acareação, documentos e indícios) (edital PRF/Cebraspe 2021).', 110,
 {'baseadoEm': 'Programa do edital, texto do CPP lido no Planalto, jurisprudência do STJ e do STF e questões do Cebraspe e de outras provas.',
  'peso': 'Testemunhas e reconhecimento são os pontos mais cobrados; o reconhecimento tem jurisprudência nova de 2025. Avaliação do curso, não estatística oficial.',
  'pegadinhasClassicas': ['Trocar "menores de 14" por "menores de 18".', 'Dizer que o parente está proibido de depor.', 'Dizer que o art. 226 é mera recomendação.', 'Dizer que a acareação só cabe no inquérito.', 'Dizer que o documento tem prazo para ser juntado fora do Júri.']},
 B)
