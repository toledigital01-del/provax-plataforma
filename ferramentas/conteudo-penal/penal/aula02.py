import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *
from apostila import juntar

B = []

B.append(bloco(
'Tempo do crime: vale o momento da conduta', 'alta', 'CP, art. 4º',
'''Art. 4º - Considera-se praticado o crime no momento da ação ou omissão, ainda que outro seja o momento do resultado.''',
'O Código Penal adotou a **teoria da atividade**: o crime é praticado quando o agente age ou deixa de agir, mesmo que o resultado venha depois. É essa data que define **qual lei se aplica** e **se o agente já era imputável**. Exemplo clássico: quem atira aos 17 anos e vê a vítima morrer depois de completar 18 responde pelas regras do Estatuto da Criança e do Adolescente, porque o que conta é o dia do tiro. Nos crimes **permanentes** (a consumação se prolonga, como no sequestro) a conduta continua acontecendo, e o tempo do crime abrange todo o período. Atenção: a **prescrição** tem regra própria e, em regra, começa a correr da consumação (art. 111, I).',
['Tempo do crime: teoria da atividade.', 'A data do resultado não muda a lei aplicável nem a imputabilidade.', 'Crime permanente: a conduta se renova enquanto durar a permanência.', 'A prescrição começa, em regra, na consumação.'],
'LUTA: Lugar = Ubiquidade; Tempo = Atividade.',
['Trocar atividade por resultado ou por ubiquidade no tempo do crime.', 'Usar a idade na data da morte, e não na data da conduta.', 'Aplicar a regra do tempo do crime ao início da prescrição.'],
[
 ce('Adolescente com 17 anos efetua disparos contra a vítima, que morre uma semana depois, quando o autor já completou 18 anos. Nessa situação, o autor responderá pelo homicídio como imputável, porque o resultado ocorreu após a maioridade.', 'E', 'Vale o momento da conduta. Quando atirou, ele era inimputável pela idade e fica sujeito à legislação especial.', 'CP, arts. 4º e 27'),
 ce('Para definir a lei penal aplicável, o Código Penal considera praticado o crime no momento da ação ou omissão, ainda que o resultado ocorra em outro momento.', 'C', 'É a teoria da atividade, no texto do art. 4º.', 'CP, art. 4º'),
]))

B.append(bloco(
'Lei penal no tempo: abolitio, lei melhor e lei pior', 'alta', 'CF, art. 5º, XL; CP, art. 2º',
'''Art. 2º - Ninguém pode ser punido por fato que lei posterior deixa de considerar crime, cessando em virtude dela a execução e os efeitos penais da sentença condenatória.
Parágrafo único - A lei posterior, que de qualquer modo favorecer o agente, aplica-se aos fatos anteriores, ainda que decididos por sentença condenatória transitada em julgado.''',
'A regra é aplicar a lei do tempo do fato (**tempus regit actum**). Quando vem lei nova, há quatro cenários. **Abolitio criminis**: o fato deixa de ser crime; cessam a execução e os efeitos penais, mas os efeitos civis (como o dever de indenizar) permanecem. **Novatio legis in mellius**: continua crime, mas a lei melhora a situação; retroage. **Novatio legis incriminadora** e **in pejus**: criam crime ou pioram; não retroagem. Cuidado com a **continuidade normativo-típica**: revogar um artigo não é abolir o crime se a conduta passou para outro dispositivo (o antigo atentado violento ao pudor foi para o crime de estupro). Depois do trânsito em julgado, quem aplica a lei melhor é o **juízo da execução** (Súmula 611 do STF). No crime **continuado** ou **permanente**, aplica-se a lei mais grave se ela entrar em vigor antes de cessar a continuidade ou a permanência (Súmula 711). Não se monta uma terceira lei juntando pedaços: aplica-se **por inteiro** a que for mais favorável (STF, Tema 169; STJ, Súmula 501). A **lei intermediária** mais benéfica, que vigorou entre o fato e o julgamento, também vale. E regra mista, com conteúdo penal e processual, segue a retroatividade benéfica: o STF admitiu o acordo de não persecução penal em processos sem condenação definitiva (HC 185.913).',
['Abolitio criminis apaga os efeitos penais, não os civis.', 'Lei melhor retroage mesmo após o trânsito em julgado (juízo da execução).', 'Crime continuado ou permanente: incide a lei mais grave vigente antes de cessar (Súmula 711).', 'Vedada a combinação de leis.', 'Conduta que muda de artigo continua crime.'],
'Melhorou, volta. Piorou, não volta. Continuou delinquindo sob a lei nova, aguenta a lei nova.',
['“A abolitio extingue também a obrigação de indenizar.”', '“Crime continuado: aplica-se sempre a lei mais benéfica”: contraria a Súmula 711.', 'Mandar o condenado definitivo pedir a lei melhor ao juiz do processo.', 'Admitir a soma das partes boas de duas leis.'],
[
 ce('A abolitio criminis faz cessar a execução e os efeitos penais da condenação, mas não afasta o dever de reparar o dano causado pelo crime.', 'C', 'O art. 2º fala em efeitos penais. Os civis permanecem.', 'CP, arts. 2º e 91, I'),
 ce('A revogação do artigo que previa determinado crime acarreta necessariamente a abolitio criminis, ainda que a mesma conduta passe a ser punida por outro dispositivo legal.', 'E', 'Se a conduta continua proibida em outro artigo, há continuidade normativo-típica, e não abolitio.', 'CP, art. 2º'),
 ce('Aplica-se ao sequestro que ainda está em curso a lei penal mais grave que entrar em vigor enquanto a vítima permanece privada de liberdade.', 'C', 'Crime permanente: a lei mais grave incide porque a conduta continua sob a sua vigência.', 'STF, Súmula 711'),
]))

B.append(bloco(
'Lei excepcional, lei temporária e norma penal em branco', 'alta', 'CP, art. 3º',
'''Art. 3º - A lei excepcional ou temporária, embora decorrido o período de sua duração ou cessadas as circunstâncias que a determinaram, aplica-se ao fato praticado durante sua vigência.''',
'**Lei temporária** nasce com prazo de validade escrito. **Lei excepcional** vale enquanto durar uma situação anormal (guerra, calamidade, epidemia). As duas são **ultrativas**: quem praticou o fato na vigência delas continua respondendo depois que elas saem de cena. Sem isso, bastaria arrastar o processo até o fim do prazo para ficar impune. Na **norma penal em branco**, a pergunta é se o complemento que mudou tinha também natureza excepcional ou temporária. Se tinha (uma tabela de preços de um período de crise), há ultratividade. Se não tinha, como a retirada definitiva de uma substância da lista de drogas, a mudança **retroage** para beneficiar.',
['Temporária: prazo definido. Excepcional: situação anormal.', 'Ambas se aplicam ao fato praticado na vigência, mesmo depois de encerradas.', 'Complemento de caráter permanente que beneficia, retroage.'],
'Temporária e excepcional morrem, mas o fato praticado nelas não prescreve de impunidade: a lei o segue.',
['Dizer que o fim da vigência da lei temporária é abolitio criminis.', 'Inverter os conceitos de excepcional e temporária.'],
[
 ce('Encerrada a calamidade pública que justificou a edição de lei penal excepcional, ocorre abolitio criminis em favor de quem praticou o fato durante a sua vigência.', 'E', 'A lei excepcional é ultrativa: continua aplicável ao fato ocorrido enquanto vigorava.', 'CP, art. 3º'),
 ce('Lei temporária é a que traz no próprio texto o período de sua vigência, e lei excepcional é a que vigora enquanto persistirem as circunstâncias anormais que a motivaram.', 'C', 'A diferença está no limite: data certa na temporária, situação de fato na excepcional.', 'CP, art. 3º'),
]))

B.append(bloco(
'Lugar do crime e territorialidade', 'alta', 'CP, arts. 5º e 6º',
'''Art. 5º - Aplica-se a lei brasileira, sem prejuízo de convenções, tratados e regras de direito internacional, ao crime cometido no território nacional.
§ 1º - Para os efeitos penais, consideram-se como extensão do território nacional as embarcações e aeronaves brasileiras, de natureza pública ou a serviço do governo brasileiro onde quer que se encontrem, bem como as aeronaves e as embarcações brasileiras, mercantes ou de propriedade privada, que se achem, respectivamente, no espaço aéreo correspondente ou em alto-mar.
§ 2º - É também aplicável a lei brasileira aos crimes praticados a bordo de aeronaves ou embarcações estrangeiras de propriedade privada, achando-se aquelas em pouso no território nacional ou em vôo no espaço aéreo correspondente, e estas em porto ou mar territorial do Brasil.

Art. 6º - Considera-se praticado o crime no lugar em que ocorreu a ação ou omissão, no todo ou em parte, bem como onde se produziu ou deveria produzir-se o resultado.''',
'Para o **lugar** do crime, vale a **ubiquidade**: o crime ocorre onde houve a conduta, onde aconteceu o resultado ou onde ele deveria ter acontecido. Isso resolve os crimes que cruzam a fronteira (crimes à distância). A **territorialidade** brasileira é **temperada**: a regra é aplicar a lei do Brasil ao que acontece aqui, mas tratados e normas internacionais podem abrir exceção. São extensão do território: embarcações e aeronaves brasileiras **públicas ou a serviço do governo, onde estiverem**; as **privadas ou mercantes**, em alto-mar ou no espaço aéreo correspondente. E a lei brasileira alcança embarcações e aeronaves **estrangeiras privadas** que estejam em porto, mar territorial, pouso ou voo no nosso espaço aéreo. O mar territorial tem 12 milhas marítimas (Lei nº 8.617/1993), que também garante aos navios estrangeiros o direito de **passagem inocente**. Embarcação ou aeronave **pública estrangeira** não entra nessa regra: segue a bandeira.',
['Lugar do crime: ubiquidade.', 'Territorialidade temperada: admite exceções por tratado.', 'Pública brasileira: é Brasil em qualquer lugar.', 'Privada brasileira: é Brasil em alto-mar.', 'Privada estrangeira em porto ou mar territorial: aplica-se a lei brasileira.'],
'Governo leva o Brasil junto; particular só leva em terra de ninguém.',
['Tratar embarcação privada brasileira em porto estrangeiro como território nacional.', 'Aplicar a ubiquidade ao tempo do crime.', 'Dizer que a territorialidade brasileira é absoluta.'],
[
 ce('Crime cometido a bordo de embarcação mercante brasileira atracada em porto estrangeiro é considerado praticado em território nacional.', 'E', 'A embarcação privada só é extensão do território em alto-mar. Atracada no exterior, o caso pode alcançar a lei brasileira pela extraterritorialidade, se ali não for julgado.', 'CP, arts. 5º, § 1º, e 7º, II, c'),
 ce('Se a conduta é praticada no exterior e o resultado ocorre no Brasil, considera-se o crime praticado também em território brasileiro.', 'C', 'Pela ubiquidade, basta que a conduta ou o resultado (ainda que apenas esperado) tenha lugar aqui.', 'CP, art. 6º'),
]))

B.append(bloco(
'Extraterritorialidade: a lei brasileira fora do Brasil', 'alta', 'CP, art. 7º',
'''Art. 7º - Ficam sujeitos à lei brasileira, embora cometidos no estrangeiro:
I - os crimes:
a) contra a vida ou a liberdade do Presidente da República;
b) contra o patrimônio ou a fé pública da União, do Distrito Federal, de Estado, de Território, de Município, de empresa pública, sociedade de economia mista, autarquia ou fundação instituída pelo Poder Público;
c) contra a administração pública, por quem está a seu serviço;
d) de genocídio, quando o agente for brasileiro ou domiciliado no Brasil;
II - os crimes:
a) que, por tratado ou convenção, o Brasil se obrigou a reprimir;
b) praticados por brasileiro;
c) praticados em aeronaves ou embarcações brasileiras, mercantes ou de propriedade privada, quando em território estrangeiro e aí não sejam julgados.
§ 1º - Nos casos do inciso I, o agente é punido segundo a lei brasileira, ainda que absolvido ou condenado no estrangeiro.
§ 2º - Nos casos do inciso II, a aplicação da lei brasileira depende do concurso das seguintes condições:
a) entrar o agente no território nacional;
b) ser o fato punível também no país em que foi praticado;
c) estar o crime incluído entre aqueles pelos quais a lei brasileira autoriza a extradição;
d) não ter sido o agente absolvido no estrangeiro ou não ter aí cumprido a pena;
e) não ter sido o agente perdoado no estrangeiro ou, por outro motivo, não estar extinta a punibilidade, segundo a lei mais favorável.
§ 3º - A lei brasileira aplica-se também ao crime cometido por estrangeiro contra brasileiro fora do Brasil, se, reunidas as condições previstas no parágrafo anterior:
a) não foi pedida ou foi negada a extradição;
b) houve requisição do Ministro da Justiça.''',
'Há três degraus. **Incondicionada** (inciso I): o Brasil aplica a sua lei mesmo que o agente já tenha sido julgado lá fora. **Condicionada** (inciso II): exige as **cinco condições juntas** do § 2º. **Hipercondicionada** (§ 3º): estrangeiro contra brasileiro no exterior; além das cinco, exige extradição não pedida ou negada **e** requisição do Ministro da Justiça. Cada hipótese tem um princípio por trás: **real ou de defesa** (bens do Estado: Presidente, patrimônio e fé pública, administração), **justiça universal** (tratados; o genocídio também é ligado a ele), **personalidade ou nacionalidade ativa** (crime de brasileiro), **representação ou bandeira** (aeronave ou embarcação privada brasileira no exterior não julgada) e **nacionalidade passiva** (vítima brasileira, para a maior parte da doutrina). Fora do art. 7º, a Lei de Tortura também alcança o crime no exterior quando a vítima é brasileira ou o agente está em local sob jurisdição brasileira (Lei nº 9.455/1997, art. 2º). Contravenção penal não tem extraterritorialidade.',
['Inciso I: incondicionada.', 'Inciso II: cinco condições cumulativas.', '§ 3º: as cinco condições, mais duas.', 'Contra a vida ou a liberdade do Presidente; o patrimônio dele não está na lista.', 'Contravenção cometida no exterior não é alcançada.'],
'Incondicionada: PAG — Presidente (vida e liberdade), Administração, patrimônio e fé pública, e Genocídio.',
['Incluir a honra ou o patrimônio do Presidente no inciso I.', 'Exigir a entrada no território nos casos do inciso I.', 'Esquecer a requisição do Ministro da Justiça no § 3º.', 'Chamar crime de brasileiro no exterior de territorialidade.'],
[
 ce('Crime contra a vida do Presidente da República cometido no estrangeiro fica sujeito à lei brasileira, ainda que o agente já tenha sido absolvido no país onde o fato ocorreu.', 'C', 'É extraterritorialidade incondicionada.', 'CP, art. 7º, I, a, e § 1º'),
 ce('A aplicação da lei brasileira a crime praticado por brasileiro no exterior independe de o agente entrar no território nacional.', 'E', 'É caso condicionado: entrar no Brasil é a primeira das condições.', 'CP, art. 7º, II, b, e § 2º, a'),
 me('Um estrangeiro mata um brasileiro em outro país e depois ingressa no Brasil. Além das condições exigidas para os casos de extraterritorialidade condicionada, a aplicação da lei brasileira depende de:', ['apenas representação da família da vítima.', 'extradição não pedida ou negada e requisição do Ministro da Justiça.', 'autorização do Supremo Tribunal Federal.', 'condenação definitiva no país onde ocorreu o fato.', 'nenhuma outra condição, pois a vítima é brasileira.'], 'B', 'São as duas exigências extras do § 3º.', 'CP, art. 7º, § 3º'),
]))

B.append(bloco(
'Pena e sentença estrangeiras, prazos e legislação especial', 'media', 'CP, arts. 8º a 12',
'''Art. 8º - A pena cumprida no estrangeiro atenua a pena imposta no Brasil pelo mesmo crime, quando diversas, ou nela é computada, quando idênticas.

Art. 9º - A sentença estrangeira, quando a aplicação da lei brasileira produz na espécie as mesmas conseqüências, pode ser homologada no Brasil para:
I - obrigar o condenado à reparação do dano, a restituições e a outros efeitos civis;
II - sujeitá-lo a medida de segurança.

Art. 10 - O dia do começo inclui-se no cômputo do prazo. Contam-se os dias, os meses e os anos pelo calendário comum.

Art. 11 - Desprezam-se, nas penas privativas de liberdade e nas restritivas de direitos, as frações de dia, e, na pena de multa, as frações de cruzeiro.

Art. 12 - As regras gerais deste Código aplicam-se aos fatos incriminados por lei especial, se esta não dispuser de modo diverso.''',
'Pena cumprida lá fora pelo mesmo crime não é ignorada: se for **diferente** (multa lá, prisão aqui), **atenua**; se for **igual**, é **computada** (descontada). A sentença estrangeira é homologada pelo **STJ** (CF, art. 105, I, i) e não vale sem prova do trânsito em julgado (Súmula 420 do STF). O art. 9º cita reparação do dano, outros efeitos civis e medida de segurança, mas a **Lei de Migração** (Lei nº 13.445/2017, art. 100) passou a permitir também a **transferência da execução da pena** para o Brasil, quando preenchidos os requisitos da lei; foi o caminho usado pelo STJ no caso do jogador Robinho (HDE 7.986). Nos prazos **penais** (prescrição, duração da pena), conta-se o dia do começo e não há prorrogação; prazo **processual** exclui o dia do começo. Frações de dia e de real são desprezadas. A parte geral vale para as leis especiais, salvo regra própria.',
['Pena diversa atenua; pena idêntica computa.', 'Homologação de sentença estrangeira: STJ.', 'Prazo penal inclui o dia do começo e é improrrogável.', 'Desprezam-se frações de dia e de moeda.', 'Lei especial diferente prevalece sobre a regra geral do CP.'],
'Diferente atenua, igual desconta.',
['Atribuir a homologação ao STF.', 'Contar prazo penal como prazo processual.', 'Afirmar que sentença estrangeira nunca permite cumprir pena no Brasil: a Lei de Migração prevê a transferência da execução.'],
[
 ce('A pena cumprida no estrangeiro é computada na pena imposta no Brasil pelo mesmo crime quando forem diversas, e a atenua quando idênticas.', 'E', 'A banca inverteu: diversas atenuam, idênticas são computadas.', 'CP, art. 8º'),
 ce('Compete ao Superior Tribunal de Justiça a homologação de sentenças estrangeiras.', 'C', 'A competência passou ao STJ com a Emenda Constitucional nº 45/2004.', 'CF, art. 105, I, i'),
 ce('A Lei de Migração admite a transferência da execução de pena imposta no exterior para o Brasil, observados os requisitos legais.', 'C', 'O art. 100 prevê a medida, entre outros requisitos, para nacional ou residente no Brasil com condenação transitada em julgado.', 'Lei nº 13.445/2017, art. 100'),
]))

B.append(bloco(
'Interpretação da lei penal e analogia', 'alta', 'CP, art. 1º',
'''Art. 1º - Não há crime sem lei anterior que o defina. Não há pena sem prévia cominação legal.''',
'**Interpretar** é descobrir o alcance de uma lei que existe. Quanto a **quem** interpreta: **autêntica** (o próprio legislador, como no conceito de funcionário público do art. 327), **doutrinária** (estudiosos, e aqui entra a exposição de motivos) e **jurisprudencial** (juízes e tribunais, em decisões). Quanto ao **resultado**: declaratória, restritiva ou extensiva. Na **interpretação analógica**, a lei dá exemplos e fecha com uma fórmula genérica (“mediante paga ou promessa de recompensa, ou por outro motivo torpe”): vale inclusive para incriminar. **Analogia** é outra coisa: não é interpretar, é **preencher uma lacuna** aplicando a regra de um caso parecido. Em Direito Penal ela só é aceita **a favor do réu** (in bonam partem). Contra o réu, é proibida, porque criaria crime ou pena sem lei.',
['Autêntica, doutrinária e jurisprudencial: quanto ao sujeito.', 'Exposição de motivos do CP: interpretação doutrinária.', 'Interpretação analógica está na própria lei e pode prejudicar.', 'Analogia preenche lacuna e só favorece.', 'Lei clara também é interpretada.'],
'Analogia só se for amiga do réu.',
['“A analogia é proibida em caráter absoluto”: errado.', 'Confundir analogia com interpretação analógica.', 'Classificar a exposição de motivos como autêntica.'],
[
 ce('A norma penal deve ser instituída por lei em sentido estrito, razão por que é proibida, em caráter absoluto, a analogia no direito penal, seja para criar tipo penal incriminador, seja para fundamentar ou alterar a pena.', 'E', 'A analogia não pode criar crime nem piorar a pena, mas é admitida quando favorece o réu. O erro está em “em caráter absoluto”.', 'CF, art. 5º, XXXIX; CP, art. 1º', 'CESPE/Cebraspe · PRF · Policial Rodoviário Federal · 2019'),
]))

B.append(bloco(
'Conflito aparente de normas', 'media', 'CP, arts. 12 e 132 (exemplo de subsidiariedade expressa)',
'''Art. 12 - As regras gerais deste Código aplicam-se aos fatos incriminados por lei especial, se esta não dispuser de modo diverso.

Art. 132 - Expor a vida ou a saúde de outrem a perigo direto e iminente:
Pena - detenção, de três meses a um ano, se o fato não constitui crime mais grave.''',
'Há **conflito aparente** quando um só fato parece caber em duas ou mais normas em vigor, mas só uma deve ser aplicada, para não punir duas vezes. Quatro critérios resolvem. **Especialidade**: a norma que tem tudo o que a geral tem, mais um detalhe, prevalece (infanticídio sobre homicídio). **Subsidiariedade**: a norma reserva só entra se a principal não couber; pode ser expressa (“se o fato não constitui crime mais grave”) ou tácita. **Consunção**: o crime maior absorve o que serviu de meio, de preparação ou de esgotamento; é a lógica da Súmula 17 do STJ, pela qual o falso que se esgota no estelionato é absorvido por ele. **Alternatividade**: no tipo com vários verbos (como o tráfico de drogas), praticar mais de um no mesmo contexto gera um crime só. Isso não se confunde com sucessão de leis no tempo: aqui as normas convivem.',
['Pressupõe um fato e várias normas vigentes que parecem aplicáveis.', 'Especialidade, subsidiariedade, consunção e alternatividade.', 'Consunção: o fim absorve o meio.', 'Tipo misto alternativo: vários verbos, um crime.'],
'SECA: Subsidiariedade, Especialidade, Consunção e Alternatividade.',
['Descrever a alternatividade e chamar de subsidiariedade.', 'Tratar consunção como solução para leis sucessivas no tempo.', 'Dizer que a consunção está prevista na parte geral do CP.'],
[
 ce('Havendo conflito aparente de normas, aplica-se o princípio da subsidiariedade, que incide no caso de a norma descrever várias formas de realização da figura típica, bastando a realização de uma delas para que se configure o crime.', 'E', 'A descrição é da alternatividade. Na subsidiariedade, a norma só se aplica se o fato não for alcançado por outra mais grave.', 'Conflito aparente de normas', 'CESPE/Cebraspe · PRF · Policial Rodoviário Federal · 2013'),
 ce('Quando a falsificação de documento se esgota no estelionato, sem mais potencialidade lesiva, o agente responde apenas pelo estelionato.', 'C', 'O crime-meio é absorvido pelo crime-fim.', 'STJ, Súmula 17'),
 ce('Pelo princípio da especialidade, a norma geral prevalece sobre a especial quando cominar pena mais grave.', 'E', 'A especial afasta a geral, seja a pena maior, seja menor.', 'CP, art. 12'),
]))

B.append(bloco(
'Imunidades: quando a lei penal não alcança a pessoa', 'baixa', 'CF, arts. 27, § 1º, 29, VIII, e 53, caput',
'''Art. 53. Os Deputados e Senadores são invioláveis, civil e penalmente, por quaisquer de suas opiniões, palavras e votos.

Art. 29, VIII - inviolabilidade dos Vereadores por suas opiniões, palavras e votos no exercício do mandato e na circunscrição do Município;''',
'A **imunidade diplomática** vem da Convenção de Viena: o agente diplomático e os familiares que vivem com ele como dependentes não são julgados pela lei penal brasileira. A imunidade não é prêmio pessoal: só o **Estado que envia** pode renunciá-la, e de forma expressa. Quem a tem continua podendo responder no seu país. Para **cônsules**, a regra é mais estreita e cobre os atos ligados à função. Entre os parlamentares, a **imunidade material** alcança opiniões, palavras e votos. Deputados estaduais seguem as regras de imunidade da Constituição (art. 27, § 1º). **Vereadores** têm inviolabilidade apenas **na circunscrição do município** e com pertinência com o mandato (STF, Tema 469).',
['Diplomata: imunidade ampla, estendida a dependentes.', 'Renúncia: só do Estado que envia, de forma expressa.', 'Cônsul: imunidade ligada aos atos de função.', 'Vereador: inviolável só no município e em razão do mandato.'],
'Diplomata leva a imunidade para o bar; cônsul, só para o expediente.',
['Dizer que o próprio diplomata pode renunciar à imunidade.', 'Estender a inviolabilidade do vereador a todo o país.', 'Dizer que a imunidade impede o julgamento também no país de origem.'],
[
 ce('A inviolabilidade dos vereadores por opiniões, palavras e votos limita-se à circunscrição do município e exige relação com o exercício do mandato.', 'C', 'É a tese do STF sobre o art. 29, VIII.', 'CF, art. 29, VIII; STF, Tema 469'),
 ce('O agente diplomático pode renunciar, por vontade própria, à imunidade de jurisdição penal.', 'E', 'A renúncia compete ao Estado que envia o agente e precisa ser expressa.', 'Convenção de Viena sobre Relações Diplomáticas, art. 32'),
]))

B = juntar(2, B)

grava_aula(2, 'Aplicação da lei penal',
 'Tempo e lugar do crime, lei nova e lei antiga, territorialidade, extraterritorialidade, prazos, interpretação, conflito de normas e imunidades.',
 'Direito Penal, item 2: Aplicação da lei penal (tempo; tempo do crime; conflito de leis no tempo; espaço; lugar do crime; territorialidade e extraterritorialidade), edital PRF/Cebraspe 2021.', 100,
 {'baseadoEm': 'Programa do edital, texto da Constituição e do Código Penal e entendimentos do STF e do STJ conferidos em dezembro de 2026.',
  'peso': 'Lei no tempo, tempo e lugar do crime e extraterritorialidade são os assuntos centrais do item. Avaliação do curso, não estatística oficial.',
  'pegadinhasClassicas': ['Trocar as teorias de tempo (atividade) e lugar (ubiquidade).', 'Negar a aplicação da lei mais grave ao crime permanente.', 'Tratar o fim da lei temporária como abolitio criminis.', 'Inverter pena idêntica e pena diversa no art. 8º.', 'Dizer que a analogia é proibida em qualquer hipótese.']},
 B)
