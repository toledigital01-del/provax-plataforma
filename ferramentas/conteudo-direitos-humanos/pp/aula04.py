"""Aula 4 de Direitos Humanos: Convenção Americana (Pacto de São José), direitos protegidos (edital 2021, item 3).
Lido no Planalto em 16/12/2026: Decreto 678/1992 (declaração interpretativa e texto da Convenção, arts. 1º a 26, 27 a 32).
De memória ou só do material de origem: assinatura em 1969; Decreto Legislativo 27/1992; reconhecimento da
jurisdição obrigatória da Corte em 10/12/1998; caso Ximenes Lopes.
Questões de prova: apostila do dono (aula 03a), com a fonte impressa nela; comentários reescritos.
Questões sem fonte são inéditas."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '
C = 'CADH, '

B.append(bloco(
'A Convenção e o Brasil', 'alta', 'CADH e Decreto 678/1992',
'''Decreto 678/1992: promulga a Convenção Americana sobre Direitos Humanos (Pacto de São José da Costa Rica), de 22 de novembro de 1969.
Declaração interpretativa do Brasil: os artigos 43 e 48, alínea "d", não incluem o direito automático de visitas e inspeções in loco da Comissão Interamericana de Direitos Humanos, as quais dependerão da anuência expressa do Estado.''',
'**O que é:** o principal tratado do **sistema interamericano** (OEA), assinado em **São José da Costa Rica, em 1969**.\n\n**Caminho no Brasil:**\n- **1992:** aprovação pelo Congresso, **adesão** e **Decreto 678**;\n- **1998:** reconhecimento da **jurisdição obrigatória da Corte**.\n\n**Declaração do Brasil:** visita da **Comissão** no país depende de **concordância expressa**.\n\n**Força:** **supralegal** (não passou pelo rito do art. 5º, § 3º).\n\n**Conteúdo:** direitos **civis e políticos**. Os sociais aparecem só como **desenvolvimento progressivo** e foram detalhados no **Protocolo de San Salvador**.',
['Pacto de São José, 1969.', 'Decreto 678/1992.', 'Corte: jurisdição reconhecida em 1998.', 'Visita da Comissão exige concordância.'],
'69 nasceu, 92 entrou, 98 aceitou a Corte.',
['Dizer que o Brasil reconheceu a Corte no mesmo ano da adesão.', 'Dizer que a Convenção detalha os direitos sociais.', 'Dizer que tem força de emenda constitucional.'],
[
 ce('O Brasil reconheceu a jurisdição obrigatória da Corte Interamericana no mesmo ano em que passou a fazer parte da Convenção Americana.', 'E', 'Entrou em 1992; reconheceu a Corte em 1998.', 'Decreto 678/1992', P + 'DPE-AC · 2012 (adaptada)'),
 ce('O Brasil, que reconhece a jurisdição obrigatória da Corte Interamericana, nunca foi réu por violação geradora de responsabilidade internacional.', 'E', 'Já foi réu em vários casos.', C + 'art. 62', P + 'DPU · 2007 (adaptada)'),
 me('O decreto que promulgou a Convenção Americana no Brasil é o:', ['Decreto 592/1992.', 'Decreto 678/1992.', 'Decreto 6.949/2009.', 'Decreto 10.932/2022.', 'Decreto 9.522/2018.'], 'B', 'Decreto 678/1992.', 'Decreto 678/1992'),
 ce('Ao aderir à Convenção, o Brasil declarou que as visitas e inspeções da Comissão Interamericana no país dependem de sua anuência expressa.', 'C', 'É a declaração interpretativa dos artigos 43 e 48, d.', 'Decreto 678/1992'),
]))

B.append(bloco(
'Obrigações do Estado', 'alta', 'CADH, artigos 1 e 2',
'''Art. 1.1. Os Estados-Partes nesta Convenção comprometem-se a respeitar os direitos e liberdades nela reconhecidos e a garantir seu livre e pleno exercício a toda pessoa que esteja sujeita à sua jurisdição, sem discriminação alguma [...].
1.2. Para os efeitos desta Convenção, pessoa é todo ser humano.
Art. 2. [...] os Estados-Partes comprometem-se a adotar [...] as medidas legislativas ou de outra natureza que forem necessárias para tornar efetivos tais direitos e liberdades.''',
'**Dois deveres:** **respeitar** (não violar) e **garantir** (fazer valer), para **todos** sob a jurisdição do Estado, **sem discriminação**.\n\n**Adaptar o direito interno** (art. 2): criar lei ou outra medida se o direito ainda não estiver garantido.\n\n**Pessoa** é **todo ser humano**.\n\n**Quando o Estado responde:**\n- por ato ou omissão de **seus agentes**;\n- por **falta de devida diligência** para prevenir ou apurar violação cometida por **particular**.\n\n**Quem violou direitos continua protegido** por eles.',
['Respeitar e garantir.', 'Sem discriminação.', 'Também responde por omissão diante de particular.', 'Pessoa é todo ser humano.'],
'RESPEITA, GARANTE e ADAPTA.',
['Dizer que o Estado só responde por atos de seus agentes.', 'Dizer que criminoso perde a proteção.', 'Admitir discriminação por motivo de saúde pública.'],
[
 ce('Apenas por atos de seus agentes o Estado pode ser responsabilizado por violação de direitos reconhecidos na Convenção Americana.', 'E', 'Responde também quando falha em prevenir violações de particulares.', C + 'art. 1', P + 'PRF · Policial Rodoviário Federal · 2019 (adaptada)'),
 ce('As pessoas naturais que violam direitos humanos continuam a gozar da proteção das normas sobre direitos humanos.', 'C', 'Os direitos não se perdem por isso.', C + 'art. 1.2', P + 'PRF · Policial Rodoviário Federal · 2019 (adaptada)'),
 ce('A Corte Interamericana reconhece a responsabilidade do Estado também pela falta de devida diligência para prevenir violação cometida por particulares.', 'C', 'É o dever de garantir.', C + 'art. 1', P + 'Instituto Rio Branco · 2018 (adaptada)'),
 ce('A Convenção Americana reconhece que a pessoa tem deveres para com a família, a comunidade e a humanidade.', 'C', 'Está no artigo 32.', C + 'art. 32', P + 'DPE-RR · 2013 (adaptada)'),
 ce('Um hospital público pode esterilizar, sem consentimento, uma mulher portadora de HIV, porque a Convenção permite relativizar direitos por motivo de saúde pública.', 'E', 'Não há essa exceção; é violação grave.', C + 'arts. 3, 5 e 11', P + 'PM-AL · 2018 (adaptada)'),
]))

B.append(bloco(
'Direito à vida e pena de morte', 'alta', 'CADH, artigos 3 e 4',
'''Art. 3. Toda pessoa tem direito ao reconhecimento de sua personalidade jurídica.
Art. 4.1. Toda pessoa tem o direito de que se respeite sua vida. Esse direito deve ser protegido pela lei e, em geral, desde o momento da concepção. Ninguém pode ser privado da vida arbitrariamente.
4.3. Não se pode restabelecer a pena de morte nos Estados que a hajam abolido.
4.5. Não se deve impor a pena de morte a pessoa que, no momento da perpetração do delito, for menor de dezoito anos, ou maior de setenta, nem aplicá-la a mulher em estado de gravidez.''',
'**Vida:** protegida por lei, **em geral desde a concepção**.\n\n**Pena de morte:** a Convenção **não a aboliu**, mas cerca:\n- só nos países que **ainda a têm**, para os **delitos mais graves**;\n- quem **aboliu não restabelece**;\n- **nunca** para delito **político** ou comum conexo;\n- **nunca** para quem, no crime, tinha **menos de 18** ou **mais de 70** anos;\n- não se aplica a **grávida**;\n- pode-se pedir **anistia, indulto ou comutação**, e não se executa enquanto o pedido estiver pendente.',
['Em geral, desde a concepção.', 'Abolida não volta.', 'Sem morte por crime político.', 'Menor de 18, maior de 70 e grávida: não.'],
'18, 70 e GRÁVIDA: sem pena capital.',
['Dizer que a Convenção aboliu a pena de morte.', 'Trocar 70 por 60 anos.', 'Dizer que a proteção é sempre desde a concepção, sem o "em geral".'],
[
 ce('Segundo a Convenção Americana, o direito à vida deve ser protegido pela lei e, em geral, desde a concepção.', 'C', 'Artigo 4.1.', C + 'art. 4', P + 'DPE-SE · 2012 (adaptada)'),
 ce('A Convenção Americana aboliu a pena de morte em todos os Estados-Partes.', 'E', 'Restringe e impede o restabelecimento, mas não aboliu.', C + 'art. 4'),
 me('Segundo a Convenção, a pena de morte NÃO pode ser imposta a quem, no momento do delito, for:', ['maior de sessenta anos.', 'menor de vinte e um anos.', 'maior de setenta anos.', 'reincidente.', 'estrangeiro.'], 'C', 'Menores de 18 e maiores de 70.', C + 'art. 4.5'),
 ce('O Estado que aboliu a pena de morte pode restabelecê-la para crimes de extrema gravidade.', 'E', 'Não se pode restabelecer.', C + 'art. 4.3'),
]))

B.append(bloco(
'Integridade pessoal e trabalho forçado', 'alta', 'CADH, artigos 5 e 6',
'''Art. 5.2. Ninguém deve ser submetido a torturas, nem a penas ou tratos cruéis, desumanos ou degradantes. Toda pessoa privada da liberdade deve ser tratada com o respeito devido à dignidade inerente ao ser humano.
5.6. As penas privativas da liberdade devem ter por finalidade essencial a reforma e a readaptação social dos condenados.
Art. 6.1. Ninguém pode ser submetido a escravidão ou a servidão, e tanto estas como o tráfico de escravos e o tráfico de mulheres são proibidos em todas as formas.''',
'**Integridade:** **física, psíquica e moral**. Sem tortura; o preso é tratado com dignidade.\n\n**Regras do preso:**\n- a **pena não passa** da pessoa do condenado;\n- **processados separados** de condenados;\n- **menores separados** de adultos;\n- finalidade essencial da pena: **reforma e readaptação social**.\n\n**Escravidão, servidão e tráfico:** proibidos em **todas as formas**.\n\n**Não é trabalho forçado:** trabalho do preso sob controle público (não entregue a particular), serviço militar ou alternativo, serviço em calamidade e obrigações cívicas.',
['Integridade física, psíquica e moral.', 'Pena tem fim de readaptação.', 'Preso provisório separado.', 'Serviço militar não é trabalho forçado.'],
'Pena serve para REFORMAR e READAPTAR, não para retribuir.',
['Incluir retribuição entre as finalidades essenciais da pena.', 'Dizer que todo trabalho do preso é forçado.', 'Admitir entregar o preso trabalhador a empresa privada.'],
[
 ce('Para a Convenção Americana, a finalidade essencial das penas privativas de liberdade é a retribuição pelo mal causado.', 'E', 'É a reforma e a readaptação social.', C + 'art. 5.6', P + 'PJC-MT · 2017 (adaptada)'),
 ce('Os processados devem ficar separados dos condenados, salvo em circunstâncias excepcionais.', 'C', 'Artigo 5.4.', C + 'art. 5.4'),
 ce('O serviço militar constitui trabalho forçado proibido pela Convenção.', 'E', 'Está entre as exceções do artigo 6.3.', C + 'art. 6.3'),
 ce('O tráfico de mulheres é proibido em todas as suas formas.', 'C', 'Artigo 6.1.', C + 'art. 6.1'),
]))

B.append(bloco(
'Liberdade pessoal', 'alta', 'CADH, artigo 7',
'''Art. 7.4. Toda pessoa detida ou retida deve ser informada das razões da sua detenção e notificada, sem demora, da acusação ou acusações formuladas contra ela.
7.5. Toda pessoa detida ou retida deve ser conduzida, sem demora, à presença de um juiz ou outra autoridade autorizada pela lei a exercer funções judiciais [...].
7.7. Ninguém deve ser detido por dívida. Este princípio não limita os mandados de autoridade judiciária competente expedidos em virtude de inadimplemento de obrigação alimentar.''',
'**O artigo do policial.**\n\n**Prisão só** pelas causas e condições **já previstas** na Constituição ou na lei; nada de prisão **arbitrária**.\n\n**Direitos do detido:**\n- saber os **motivos** e a **acusação**, sem demora;\n- ir **sem demora** ao **juiz** (é a base da **audiência de custódia**);\n- julgamento em **prazo razoável** ou liberdade, que pode ter **garantias**;\n- **recurso** ao juiz sobre a legalidade (**habeas corpus**), que **outra pessoa** também pode apresentar.\n\n**Dívida:** só a de **alimentos** permite prender.',
['Motivos informados sem demora.', 'Juiz sem demora.', 'Qualquer pessoa pode recorrer pelo preso.', 'Dívida: só alimentos.'],
'SEM DEMORA: informar e levar ao juiz.',
['Dizer que o preso só sabe o motivo na audiência.', 'Dizer que o depositário infiel pode ser preso pela Convenção.', 'Dizer que só o próprio preso pode recorrer.'],
[
 ce('Toda pessoa tem direito à liberdade e à segurança pessoais.', 'C', 'Artigo 7.1.', C + 'art. 7.1', P + 'PJC-MT · 2017 (adaptada)'),
 ce('A pessoa detida deve ser conduzida, sem demora, à presença de um juiz ou de autoridade autorizada por lei a exercer funções judiciais.', 'C', 'Artigo 7.5.', C + 'art. 7.5'),
 ce('O recurso sobre a legalidade da prisão só pode ser interposto pelo próprio preso.', 'E', 'Também por outra pessoa.', C + 'art. 7.6'),
 me('Segundo a Convenção, admite-se a detenção em virtude de:', ['qualquer dívida civil.', 'dívida de depositário infiel.', 'inadimplemento de obrigação alimentar, por mandado judicial.', 'dívida tributária.', 'dívida com o Estado.'], 'C', 'Artigo 7.7.', C + 'art. 7.7'),
]))

B.append(bloco(
'Garantias judiciais, legalidade e erro judiciário', 'alta', 'CADH, artigos 8, 9 e 10',
'''Art. 8.2. Toda pessoa acusada de delito tem direito a que se presuma sua inocência enquanto não se comprove legalmente sua culpa. [...] g) direito de não ser obrigado a depor contra si mesma, nem a declarar-se culpada; e h) direito de recorrer da sentença para juiz ou tribunal superior.
8.4. O acusado absolvido por sentença passada em julgado não poderá se submetido a novo processo pelos mesmos fatos.
Art. 9. [...] Se depois da perpetração do delito a lei dispuser a imposição de pena mais leve, o delinqüente será por isso beneficiado.''',
'**Juiz** competente, independente, imparcial e **definido antes** por lei, em **prazo razoável**.\n\n**Garantias mínimas:** tradutor gratuito, saber a acusação, tempo para a defesa, **defensor** (se não houver, o Estado dá), ouvir testemunhas, **não se autoincriminar** e **recorrer**.\n\n**Confissão** só vale **sem coação**.\n\n**Ne bis in idem:** **absolvido** com trânsito em julgado não é processado de novo pelos mesmos fatos.\n\n**Processo público**, salvo interesse da justiça.\n\n**Lei penal:** não retroage para piorar; **retroage a mais leve**.\n\n**Erro judiciário:** direito a **indenização** (art. 10).',
['Presunção de inocência.', 'Direito ao silêncio e ao recurso.', 'Absolvido não volta a ser processado.', 'Lei mais leve retroage.'],
'Ninguém se acusa, todo mundo recorre.',
['Dizer que a Convenção não reconhece o ne bis in idem.', 'Dizer que a lei mais leve não alcança fatos passados.', 'Admitir confissão sob coação leve.'],
[
 ce('A Convenção Americana não reconhece o princípio do ne bis in idem.', 'E', 'Está no artigo 8.4.', C + 'art. 8.4', P + 'DPE-TO · 2013 (adaptada)'),
 ce('A confissão do acusado só é válida se feita sem coação de nenhuma natureza.', 'C', 'Artigo 8.3.', C + 'art. 8.3'),
 ce('Se, depois do delito, a lei passar a prever pena mais leve, o autor será beneficiado.', 'C', 'Artigo 9.', C + 'art. 9'),
 ce('A Convenção assegura o direito de recorrer da sentença para juiz ou tribunal superior.', 'C', 'Artigo 8.2, h.', C + 'art. 8.2'),
]))

B.append(bloco(
'Honra, crença, expressão, reunião e associação', 'media', 'CADH, artigos 11 a 16',
'''Art. 13.2. O exercício do direito previsto no inciso precedente não pode estar sujeito a censura prévia, mas a responsabilidades ulteriores [...].
Art. 15. É reconhecido o direito de reunião pacífica e sem armas. [...]
Art. 16.3. O disposto neste artigo não impede a imposição de restrições legais, e mesmo a privação do exercício do direito de associação, aos membros das forças armadas e da polícia.''',
'**Honra e vida privada (art. 11):** sem ingerência **arbitrária ou abusiva** na vida, na família, na casa ou na correspondência.\n\n**Crença (art. 12):** ter, **mudar** e divulgar a religião.\n\n**Expressão (art. 13):** **sem censura prévia**, com **responsabilidade depois**. Exceção: espetáculos, para proteger **crianças e adolescentes**. Propaganda de guerra e apologia ao ódio são **proibidas**.\n\n**Resposta (art. 14):** retificação ou resposta pelo mesmo veículo.\n\n**Reunião (art. 15):** **pacífica e sem armas**.\n\n**Associação (art. 16):** livre, mas a lei pode **restringir e até retirar** esse direito de **militares e policiais**.',
['Sem censura prévia.', 'Direito de resposta.', 'Reunião pacífica e sem armas.', 'Policial pode ter associação restringida.'],
'Fala primeiro, RESPONDE depois.',
['Dizer que a censura prévia é livre.', 'Dizer que a restrição de associação não alcança a polícia.', 'Esquecer o "sem armas" na reunião.'],
[
 ce('A ingerência arbitrária ou abusiva na vida privada, ainda que de pessoa portadora de doença contagiosa, viola o direito à honra e à dignidade.', 'C', 'Artigo 11, sem exceção.', C + 'art. 11', P + 'PM-AL · 2018 (adaptada)'),
 ce('Todas as pessoas têm o direito de associar-se livremente com fins ideológicos, religiosos, políticos, econômicos, trabalhistas, sociais, culturais e desportivos.', 'C', 'Artigo 16.1.', C + 'art. 16.1', P + 'PJC-MT · 2017 (adaptada)'),
 ce('A Convenção impede qualquer restrição ao direito de associação dos membros da polícia.', 'E', 'Permite restringir e até privar.', C + 'art. 16.3'),
 ce('A liberdade de expressão não se sujeita a censura prévia, mas a responsabilidades posteriores fixadas em lei.', 'C', 'Artigo 13.2.', C + 'art. 13.2'),
]))

B.append(bloco(
'Família, nacionalidade, propriedade e circulação', 'media', 'CADH, artigos 17 a 22',
'''Art. 20.2. Toda pessoa tem direito à nacionalidade do Estado em cujo território houver nascido, se não tiver direito a outra.
Art. 21.2. Nenhuma pessoa pode ser privada de seus bens, salvo mediante o pagamento de indenização justa, por motivo de utilidade pública ou de interesse social e nos casos e na forma estabelecidos pela lei.
Art. 22.9. É proibida a expulsão coletiva de estrangeiros.''',
'**Família (art. 17):** casamento com **livre consentimento**; filhos de dentro e de fora do casamento têm **iguais direitos**.\n\n**Nome (art. 18)** e **proteção da criança (art. 19)**.\n\n**Nacionalidade (art. 20):** quem não tem direito a outra fica com a do **país onde nasceu**.\n\n**Propriedade (art. 21):** perda só com **indenização justa**, por utilidade pública ou interesse social; a **usura** é reprimida.\n\n**Circulação (art. 22):** sair de qualquer país; **nacional não é expulso**; **asilo** por delito **político**; proibida a **expulsão coletiva** e a entrega a país com risco à vida ou à liberdade.',
['Nasceu e não tem outra: nacionalidade do território.', 'Perda de bens exige indenização.', 'Sem expulsão coletiva.', 'Nacional não é expulso.'],
'Expulsão em BLOCO: nunca.',
['Dizer que a desapropriação dispensa indenização.', 'Dizer que a expulsão coletiva é permitida em emergência migratória.', 'Dizer que o asilo da Convenção vale para crime comum sem ligação política.'],
[
 ce('É proibida a expulsão coletiva de estrangeiros.', 'C', 'Artigo 22.9.', C + 'art. 22.9', P + 'PJC-MT · 2017 (adaptada)'),
 ce('Toda pessoa tem direito à nacionalidade do Estado em cujo território nasceu, se não tiver direito a outra.', 'C', 'Artigo 20.2.', C + 'art. 20.2'),
 ce('A pessoa pode ser privada de seus bens sem indenização, desde que por interesse social.', 'E', 'Exige indenização justa.', C + 'art. 21.2'),
 ce('O nacional pode ser expulso do território do seu Estado por decisão fundamentada em lei.', 'E', 'O nacional não pode ser expulso.', C + 'art. 22.5'),
]))

B.append(bloco(
'Direitos políticos, igualdade, recurso e direitos sociais', 'media', 'CADH, artigos 23 a 26',
'''Art. 23.2. A lei pode regular o exercício dos direitos e oportunidades e a que se refere o inciso anterior, exclusivamente por motivos de idade, nacionalidade, residência, idioma, instrução, capacidade civil ou mental, ou condenação, por juiz competente, em processo penal.
Art. 25.1. Toda pessoa tem direito a um recurso simples e rápido ou a qualquer outro recurso efetivo [...] mesmo quando tal violação seja cometida por pessoas que estejam atuando no exercício de suas funções oficiais.
Art. 26. [...] conseguir progressivamente a plena efetividade dos direitos que decorrem das normas econômicas, sociais e sobre educação, ciência e cultura [...].''',
'**Direitos políticos (art. 23):** participar do governo, **votar e ser votado** e acessar funções públicas. A lei só limita por **idade, nacionalidade, residência, idioma, instrução, capacidade civil ou mental** ou **condenação penal por juiz**.\n\n**Igualdade (art. 24)** perante a lei.\n\n**Proteção judicial (art. 25):** **recurso simples e rápido**, mesmo contra quem agiu **em função oficial**.\n\n**Direitos sociais (art. 26):** **desenvolvimento progressivo**, na medida dos recursos.',
['Lista fechada de limites políticos.', 'Recurso simples e rápido.', 'Vale contra agente público.', 'Sociais: progressivamente.'],
'Social é PROGRESSIVO; recurso é RÁPIDO.',
['Dizer que a lei pode limitar o voto por qualquer motivo.', 'Excluir os atos de agentes públicos do recurso.', 'Dizer que os direitos sociais têm efetivação imediata na Convenção.'],
[
 ce('O recurso previsto na Convenção protege mesmo quando a violação é cometida por pessoas no exercício de funções oficiais.', 'C', 'Artigo 25.1.', C + 'art. 25.1'),
 ce('Os direitos econômicos e sociais aparecem na Convenção como compromisso de desenvolvimento progressivo.', 'C', 'Artigo 26.', C + 'art. 26'),
 ce('A lei pode restringir os direitos políticos por motivo de opinião filosófica.', 'E', 'Os motivos são só os do artigo 23.2.', C + 'art. 23.2'),
]))

grava_aula(4, 'Convenção Americana: os direitos protegidos',
'O Pacto de São José no Brasil, as obrigações do Estado e os direitos dos artigos 3 a 26, com o que toca o trabalho policial.',
'Edital PRF 2021, Direitos Humanos, item 3: Convenção Americana sobre Direitos Humanos (Decreto nº 678/1992).',
45,
{'baseadoEm': 'Item expresso do edital, o texto do Decreto 678/1992 e questões de prova reunidas no material de origem.',
 'peso': 'Muito alto: é item do edital, caiu na PRF 2019 (responsabilidade do Estado) e a banca cobra o texto.',
 'pegadinhasClassicas': ['Estado responder só por seus agentes.', 'Pena de morte abolida pela Convenção.', 'Corte reconhecida em 1992.', 'Prisão do depositário infiel.']},
B)
