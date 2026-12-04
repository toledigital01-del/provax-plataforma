import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *
from aula04 import ap, M3

M5 = json.load(open(pathlib.Path(__file__).parent.parent / 'penal-m5.json', encoding='utf-8'))
PRF = 'CESPE/Cebraspe · PRF · Policial Rodoviário Federal · '
CF = 'CESPE/Cebraspe · PRF · Curso de Formação · '

B = []

B.append(bloco(
'Iter criminis: o caminho do crime', 'alta', 'CP, art. 31',
'''Art. 31 - O ajuste, a determinação ou instigação e o auxílio, salvo disposição expressa em contrário, não são puníveis, se o crime não chega, pelo menos, a ser tentado.''',
'O crime doloso percorre fases: **cogitação** (pensar e decidir), **preparação** (reunir meios, estudar o local), **execução** (começar a realizar o tipo) e **consumação**. O **exaurimento** é o que vem depois da consumação e não é fase obrigatória. A **cogitação nunca é punida**. A preparação, em regra, também não, salvo quando o próprio ato preparatório já é **crime autônomo** (associação criminosa, petrechos para falsificação de moeda) ou quando a lei manda punir (a Lei nº 13.260/2016 pune atos preparatórios de terrorismo). O marco entre preparar e executar é o ponto mais discutido: a teoria **objetivo-formal** exige começar a praticar o **verbo** do tipo; outras aceitam atos imediatamente anteriores ligados a ele.',
['Fases: cogitação, preparação, execução e consumação.', 'Exaurimento vem depois da consumação.', 'Cogitação é sempre impunível; preparação, em regra.', 'Ajuste e auxílio sem início de execução não se punem, salvo lei expressa.'],
'CoPrEC: Cogita, Prepara, Executa, Consuma.',
['Chamar a separação dos meios de ato de execução.', 'Punir a cogitação revelada a terceiro.', 'Tratar o exaurimento como requisito da consumação.'],
[
 ce('O iter criminis é composto por fases, entre as quais se inclui a fase de execução, que consiste no ato de separar os meios necessários para a consecução do plano delituoso.', 'E', 'Separar os meios é preparação. Executar é começar a realizar o tipo.', 'CP, art. 14, II', CF + '2020 · 3ª turma, 1ª prova'),
 ce('Considere que Vitor, para matar um desafeto, tenha adquirido ilegalmente uma arma, guardado-a em casa e marcado um encontro com a vítima, mas desistido durante a noite, sendo preso no dia seguinte, em um shopping. Nessa situação, Vitor responderá por tentativa de homicídio.', 'E', 'Não houve início de execução do homicídio: há apenas preparação. Ele pode responder pelo que já é crime em si, como a posse ilegal da arma.', 'CP, arts. 14, II, e 31', CF + '2019 · 1ª prova · adaptada'),
 ap(M5[0], 'A tentativa exige execução iniciada e interrupção alheia à vontade. Planejar e preparar não se pune; meio absolutamente ineficaz é crime impossível; desistir é desistência voluntária.', 'CP, arts. 14, II, 15 e 17'),
 ce('O auxílio prestado a um homicídio que não chega sequer a ser tentado é punível como participação em tentativa.', 'E', 'Sem ao menos o início da execução, a participação não se pune, salvo disposição expressa.', 'CP, art. 31'),
]))

B.append(bloco(
'Consumação', 'alta', 'CP, art. 14, I',
'''Art. 14 - Diz-se o crime:
I - consumado, quando nele se reúnem todos os elementos de sua definição legal;''',
'**Consumado** é o crime que reuniu **todos os elementos** do tipo. O momento muda conforme a espécie: no **material**, com o resultado; no **formal** e no de **mera conduta**, com a conduta; no **culposo**, com o resultado; no **omissivo próprio**, com a omissão; no **permanente**, desde logo, prolongando-se. Cai muito: **roubo e furto** se consumam com a **inversão da posse**, ainda que por pouco tempo e sem posse tranquila (STJ, Súmula 582 e Tema 934). No **latrocínio**, se a morte se consuma, o crime está consumado mesmo sem a subtração (STF, Súmula 610). A **corrupção ativa** é formal: basta **oferecer ou prometer**, ainda que o funcionário recuse. O **descaminho** também é tratado como formal: não depende da constituição definitiva do tributo.',
['Consumação: todos os elementos do tipo.', 'Furto e roubo: inversão da posse.', 'Latrocínio: morte consumada basta.', 'Corrupção ativa: consuma-se com a oferta ou promessa.'],
'Pegou, consumou. Ofereceu, consumou.',
['Exigir posse mansa e pacífica no furto ou roubo.', 'Dizer que a corrupção ativa depende do aceite.', 'Achar que o latrocínio é tentado quando a vítima morre e nada é levado.'],
[
 ce('Em uma blitz, um condutor oferece dinheiro a um policial rodoviário federal para ser liberado. Se o policial não aceitar, a conduta deve ser punida na modalidade tentada.', 'E', 'A corrupção ativa se consuma com o oferecimento. A recusa não muda nada.', 'CP, art. 333', PRF + '2021 · adaptada'),
 ce('O crime de corrupção ativa é tipicamente bilateral, porquanto não acontece de forma autônoma, sendo exigido para sua consumação que o funcionário público aceite a vantagem indevida.', 'E', 'É autônomo: basta oferecer ou prometer a vantagem.', 'CP, art. 333', CF + '2014 · 1ª prova · adaptada'),
 ce('Considere que um motorista tenha sido flagrado em rodovia federal próxima à fronteira transportando grande quantidade de mercadoria lícita estrangeira sem o pagamento do imposto de importação. A conduta configura descaminho consumado, ainda que não tenha havido constituição definitiva do crédito tributário e efetivo prejuízo ao erário.', 'C', 'O descaminho é crime formal para os tribunais superiores e não se submete à exigência de lançamento definitivo.', 'CP, art. 334', PRF + '2019 · adaptada'),
 ce('Considere que Antônio e João, previamente ajustados, tenham entrado em uma residência para furtar e sido surpreendidos pelo morador; Antônio foi preso e João fugiu levando parte dos objetos. Nessa situação, Antônio responderá por furto tentado e João, por furto consumado.', 'E', 'O crime é um só para os dois. Consumada a subtração por um, os dois respondem por furto consumado.', 'CP, arts. 29 e 155', CF + '2015 · 2ª turma, 1ª prova · adaptada'),
 ce('Considere que Pedro e Marcus tenham sido flagrados subtraindo, mediante ameaça com arma de fogo, o celular e dinheiro da vítima; Pedro, com o celular, foi preso, e Marcus fugiu com o dinheiro. Nessa situação, ambos praticaram roubo tentado.', 'E', 'Houve inversão da posse, e a fuga de um com parte dos bens confirma a consumação, que alcança os dois.', 'CP, arts. 29 e 157; STJ, Súmula 582', PRF + '2013 · adaptada'),
 ce('Há latrocínio consumado quando o homicídio se consuma, ainda que o agente não realize a subtração dos bens da vítima.', 'C', 'É o texto da súmula.', 'STF, Súmula 610'),
]))

B.append(bloco(
'Tentativa: conceito, pena e teoria adotada', 'alta', 'CP, art. 14, II e parágrafo único',
'''Art. 14, II - tentado, quando, iniciada a execução, não se consuma por circunstâncias alheias à vontade do agente.
Parágrafo único - Salvo disposição em contrário, pune-se a tentativa com a pena correspondente ao crime consumado, diminuída de um a dois terços.''',
'A tentativa pede **três coisas**: **início da execução**, **não consumação** por motivo **alheio à vontade** e **dolo** de consumar (o dolo da tentativa é o mesmo do crime consumado). O CP adota a **teoria objetiva**: como o dano é menor, a pena é a do crime consumado **reduzida de 1/3 a 2/3**. A medida da redução depende do **caminho percorrido**: quanto **mais perto** da consumação, **menor** a redução. A exceção (“salvo disposição em contrário”) são os **crimes de atentado ou de empreendimento**, em que tentar e consumar têm a mesma pena, como a **evasão mediante violência** (art. 352). A tentativa é norma de **extensão**: tipicidade mediata.',
['Execução iniciada + não consumação alheia à vontade + dolo.', 'Redução de 1/3 a 2/3.', 'Mais perto de consumar, menos redução.', 'Atentado: tentativa pune igual (art. 352).'],
'Quase lá, desconta pouco.',
['Dizer que o CP adota a teoria subjetiva.', 'Graduar a redução pela periculosidade do agente.', 'Reduzir a pena da tentativa nos crimes de atentado.'],
[
 ce('Considere que Joaquim, plenamente capaz, tenha desferido golpes de facão em Manoel com intenção de matá-lo, tendo a vítima sobrevivido por ter sido socorrida. Nessa situação, Joaquim responderá por homicídio tentado, com pena reduzida em relação à prevista para o homicídio consumado.', 'C', 'A execução foi iniciada e a morte não veio por motivo alheio à vontade dele.', 'CP, arts. 14, parágrafo único, e 121', PRF + '2013 · adaptada'),
 ap(M5[1], 'A regra é objetiva. O crime de evasão com violência é exceção, que confirma a regra em vez de afastá-la.', 'CP, arts. 14, parágrafo único, e 352'),
 ce('A diminuição da pena na tentativa deve considerar o iter criminis percorrido: quanto mais próximo da consumação, menor a redução.', 'C', 'É o critério firme na jurisprudência.', 'CP, art. 14, parágrafo único'),
 ce('Salvo disposição em contrário, pune-se a tentativa com a pena do crime consumado diminuída de um sexto a um terço.', 'E', 'A redução é de um a dois terços.', 'CP, art. 14, parágrafo único'),
]))

B.append(bloco(
'Espécies de tentativa', 'media', 'CP, art. 14, II',
'''Art. 14, II - tentado, quando, iniciada a execução, não se consuma por circunstâncias alheias à vontade do agente.''',
'Quanto ao **uso dos meios**: **perfeita** ou **acabada** (crime falho) quando o agente faz **tudo** o que planejou e mesmo assim não consuma; **imperfeita** ou **inacabada** quando é interrompido **antes** de esgotar os meios. Quanto ao **objeto**: **branca** ou **incruenta** quando a vítima ou coisa **não é atingida**; **vermelha** ou **cruenta** quando é. Fala-se ainda em tentativa **inidônea**, que é o crime impossível, e não se pune. As classificações se combinam: dar todos os tiros e errar todos é tentativa **perfeita e branca**.',
['Perfeita: esgotou os meios. Imperfeita: foi interrompido.', 'Branca: não atingiu. Cruenta: atingiu.', 'Inidônea: crime impossível.'],
'Perfeita acabou a munição; branca acabou sem sangue.',
['Chamar de perfeita a tentativa em que o agente foi interrompido.', 'Dizer que a tentativa imperfeita não é punível.'],
[
 ap(M5[2], 'Incruenta é a tentativa em que o objeto não é atingido.', 'CP, art. 14, II'),
 ap(M5[11], 'A frase descreve o crime impossível. A tentativa inacabada é punível.', 'CP, arts. 14, II, e 17'),
 ce('Há tentativa perfeita quando o agente pratica todos os atos executórios ao seu alcance, mas o resultado não ocorre por circunstâncias alheias à sua vontade.', 'C', 'É o chamado crime falho.', 'CP, art. 14, II'),
]))

B.append(bloco(
'Crimes que não admitem tentativa', 'alta', 'Lei das Contravenções Penais, art. 4º',
'''Art. 4º - Não é punível a tentativa de contravenção.''',
'Decore o grupo. **Culposos** (não se tenta o que não se quer; a exceção é a **culpa imprópria**). **Preterdolosos** (o resultado mais grave é culposo). **Contravenções** (a tentativa pode existir de fato, mas **não é punível**). **Omissivos próprios** (ou se omite e consuma, ou nada há). **Unissubsistentes** (um só ato, não dá para fracionar, como a injúria verbal). **Habituais** (um ato isolado é irrelevante). **Atentado** (a tentativa já recebe a pena do consumado). Já **admitem**: os **omissivos impróprios**, os **formais** plurissubsistentes e os praticados com **dolo eventual**, na posição que a banca adota.',
['Não admitem: culposos, preterdolosos, omissivos próprios, unissubsistentes, habituais.', 'Contravenção: tentativa não punível.', 'Dolo eventual admite.', 'Culpa imprópria admite.'],
'CCHOUP: Culposos, Contravenções, Habituais, Omissivos próprios, Unissubsistentes, Preterdolosos.',
['Excluir a tentativa no dolo eventual.', 'Confundir omissivo próprio com impróprio.', 'Dizer que todo crime formal não admite tentativa.'],
[
 ap(M5[3], 'Os três estão no grupo dos que não admitem punição por tentativa.', 'CP, art. 14, II; LCP, art. 4º'),
 ap(M3[14], 'Com dolo eventual a tentativa é admitida. Nas demais hipóteses, não há tentativa punível.', 'CP, arts. 14 e 18'),
 ap(M3[15], 'Dolo eventual é compatível com a tentativa.', 'CP, arts. 14 e 18, I'),
 ce('Os crimes omissivos impróprios dolosos admitem tentativa.', 'C', 'O resultado pode deixar de ocorrer por circunstância alheia à vontade do garantidor que se omitiu.', 'CP, arts. 13, § 2º, e 14, II'),
]))

B.append(bloco(
'Desistência voluntária e arrependimento eficaz', 'alta', 'CP, art. 15',
'''Art. 15 - O agente que, voluntariamente, desiste de prosseguir na execução ou impede que o resultado se produza, só responde pelos atos já praticados.''',
'É a **ponte de ouro**: quem volta atrás **não responde pela tentativa**, só pelo que já fez (em um homicídio abandonado, a lesão). **Desistência voluntária**: a execução **ainda não terminou** e o agente para (tem balas e deixa de atirar). **Arrependimento eficaz**: a execução **terminou** e ele age para **evitar o resultado** (leva a vítima ao hospital) e **consegue**; se o resultado ocorre, responde pelo consumado. Basta ser **voluntário**; **não precisa ser espontâneo** (pode atender a um pedido). **Fórmula de Frank**: “posso prosseguir, mas **não quero**” é desistência; “quero, mas **não posso**” é tentativa. Valem para crimes **com ou sem violência**.',
['Desistência: para no meio. Arrependimento eficaz: terminou e evitou.', 'Responde só pelos atos já praticados.', 'Voluntário, não precisa ser espontâneo.', 'Se o resultado vier, não há benefício do art. 15.'],
'Posso e não quero: desisti. Quero e não posso: tentei.',
['Punir a tentativa depois da desistência voluntária.', 'Exigir espontaneidade.', 'Vedar o arrependimento eficaz em crimes violentos.'],
[
 ap(M5[4], 'É a consequência do art. 15: só os atos já praticados.', 'CP, art. 15'),
 ap(M5[5], 'Mesma regra: afasta-se a tentativa do crime que se pretendia.', 'CP, art. 15'),
 ap(M5[6], 'A lei pede voluntariedade. A ideia pode partir de outra pessoa.', 'CP, art. 15'),
 ap(M5[7], 'A restrição de violência ou grave ameaça é só do arrependimento posterior.', 'CP, arts. 15 e 16'),
 ce('O agente que, após esgotar os atos executórios, socorre a vítima, que ainda assim morre em razão dos ferimentos, beneficia-se do arrependimento eficaz.', 'E', 'O arrependimento precisa ser eficaz. Com a morte, há homicídio consumado.', 'CP, art. 15'),
]))

B.append(bloco(
'Arrependimento posterior', 'alta', 'CP, art. 16',
'''Art. 16 - Nos crimes cometidos sem violência ou grave ameaça à pessoa, reparado o dano ou restituída a coisa, até o recebimento da denúncia ou da queixa, por ato voluntário do agente, a pena será reduzida de um a dois terços.''',
'Aqui o crime **já se consumou** e o agente conserta o prejuízo. Requisitos, todos juntos: crime **sem violência ou grave ameaça à pessoa**; **reparação do dano ou restituição** da coisa; **até o recebimento** da denúncia ou queixa; ato **voluntário**. Prêmio: **redução de 1/3 a 2/3** (não extingue a punibilidade). Quanto mais rápida e completa a reparação, maior a redução. A violência **culposa** não impede (lesão culposa admite). O benefício é objetivo e, para o STJ, **alcança os coautores**. Depois do recebimento e antes da sentença, resta uma **atenuante** (art. 65, III, b). Casos especiais: **cheque sem fundos** pago **antes** do recebimento da denúncia impede a ação (STF, Súmula 554, lida ao contrário); no **peculato culposo**, reparar antes da sentença irrecorrível **extingue a punibilidade** (art. 312, § 3º).',
['Sem violência ou grave ameaça à pessoa.', 'Até o recebimento da denúncia ou queixa.', 'Reduz de 1/3 a 2/3.', 'Peculato culposo tem regra própria mais favorável.'],
'Devolveu antes do juiz receber: desconto.',
['Estender o prazo até a sentença.', 'Dizer que extingue a punibilidade em regra.', 'Aplicar a crimes com grave ameaça.'],
[
 ap(M5[8], 'O furto já estava consumado: a restituição voluntária e oportuna é arrependimento posterior, e o STJ nega que ela, sozinha, gere insignificância.', 'CP, art. 16'),
 ap(M5[9], 'A violência que impede o benefício é a dolosa. A lesão culposa admite.', 'CP, art. 16'),
 ce('O arrependimento posterior pode ser reconhecido quando o dano é reparado voluntariamente até a prolação da sentença.', 'E', 'O limite é o recebimento da denúncia ou da queixa. Depois, há apenas atenuante.', 'CP, arts. 16 e 65, III, b'),
 ce('No peculato culposo, a reparação do dano anterior à sentença irrecorrível extingue a punibilidade.', 'C', 'Regra especial do crime, mais favorável que a do art. 16.', 'CP, art. 312, § 3º'),
]))

B.append(bloco(
'Crime impossível', 'alta', 'CP, art. 17',
'''Art. 17 - Não se pune a tentativa quando, por ineficácia absoluta do meio ou por absoluta impropriedade do objeto, é impossível consumar-se o crime.''',
'Também chamado **tentativa inidônea** ou **quase crime**: nunca daria certo. Duas causas, sempre **absolutas**: **ineficácia do meio** (tentar matar com arma de brinquedo) e **impropriedade do objeto** (atirar em quem **já estava morto**). Se a ineficácia ou impropriedade for **relativa** (arma que falha às vezes, vítima de colete), há **tentativa** punível. O CP adota a teoria **objetiva temperada**. O fato é **atípico**. Cai muito: **câmeras, vigilância ou segurança** em loja **não tornam** impossível o furto, por si sós (STJ, Súmula 567).',
['Ineficácia absoluta do meio ou impropriedade absoluta do objeto.', 'Se for relativa, há tentativa.', 'Teoria objetiva temperada.', 'Vigilância eletrônica não torna o furto impossível por si só.'],
'Absoluto: impossível. Relativo: tentou.',
['Reconhecer crime impossível por ineficácia relativa.', 'Dizer que o monitoramento torna o furto impossível.', 'Punir com redução o crime impossível.'],
[
 ap(M5[12], 'O sistema dificulta, mas não impede de modo absoluto.', 'STJ, Súmula 567'),
 ce('Quem dispara contra pessoa que já havia morrido horas antes, ignorando esse fato, pratica crime impossível por absoluta impropriedade do objeto.', 'C', 'Não existe vida a ser atingida.', 'CP, art. 17'),
 ce('A ineficácia relativa do meio empregado também afasta a punição da tentativa.', 'E', 'Só a ineficácia absoluta caracteriza o crime impossível.', 'CP, art. 17'),
]))

B.append(bloco(
'Flagrante preparado, esperado e delito putativo', 'alta', 'STF, Súmula 145',
'''Súmula 145 - Não há crime, quando a preparação do flagrante pela polícia torna impossível a sua consumação.''',
'**Flagrante preparado** (provocado): alguém **induz** o agente a praticar o crime e toma providências para que **não se consume**; não há crime. **Flagrante esperado**: a polícia **não provoca**, só **espera**; é **válido**. **Flagrante forjado**: a prova é **inventada** (plantar droga); não há crime do acusado, e quem forja responde. **Flagrante retardado** (ação controlada): autorizado em lei para esperar o melhor momento. No tráfico, atenção: se a conduta de **ter em depósito ou trazer consigo** já existia antes da provocação, o crime estava consumado e a prisão vale por ela. **Delito putativo** é o crime que só existe **na cabeça do agente**: ele pensa que comete um crime e o fato é atípico (cometer incesto, que não é crime no Brasil).',
['Preparado: não há crime (Súmula 145).', 'Esperado: é válido.', 'Forjado: responde quem forjou.', 'Putativo: atípico, embora o agente se ache criminoso.'],
'Provocou e travou: não há crime. Só esperou: vale.',
['Anular o flagrante esperado.', 'Aplicar a Súmula 145 a crime que já estava consumado antes da provocação.', 'Confundir delito putativo com erro de tipo.'],
[
 ap(M5[10], 'O item I erra: impropriedade do objeto e ineficácia do meio são, ambas, crime impossível. II e III estão certos.', 'CP, art. 17; STF, Súmula 145'),
 ce('O flagrante esperado, em que a polícia, sem provocar o agente, aguarda o início da execução para prendê-lo, não se confunde com o flagrante preparado e é admitido.', 'C', 'Sem indução, a vontade e a ação são do próprio agente.', 'STF, Súmula 145'),
 ce('No delito putativo, o agente pratica um fato típico acreditando que sua conduta é lícita.', 'E', 'É o inverso: acredita praticar crime, mas o fato é atípico.', 'Doutrina: delito putativo'),
]))

radar = {
 'baseadoEm': 'Edital PRF 2021 (crime consumado e tentado; crime impossível) e questões Cebraspe do concurso e do curso de formação da PRF e de outras carreiras.',
 'peso': 'Muito alto: corrupção ativa na blitz, furto e roubo com fuga de um dos agentes e os arrependimentos aparecem com frequência.',
 'pegadinhasClassicas': [
  'Oferecer vantagem ao policial já consuma a corrupção ativa.',
  'Furto e roubo: basta a inversão da posse, sem posse tranquila.',
  'Desistência e arrependimento eficaz: só os atos já praticados; nada de tentativa.',
  'Arrependimento posterior: sem violência, até o recebimento da denúncia, reduz 1/3 a 2/3.',
  'Crime impossível exige ineficácia ou impropriedade absoluta.',
  'Câmera e vigilante não tornam o furto impossível.',
 ],
}

for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if '· PRF ·' in q['fonte']['texto'] else 1))

grava_aula(5, 'Consumação, tentativa e crime impossível',
 'O caminho do crime: consumação, tentativa, desistência, arrependimentos, crime impossível e flagrante preparado.',
 'Edital PRF 2021, Direito Penal, item 3 (crime consumado e tentado; crime impossível)', 95, radar, B)

C = [
 ('iter', 1, 'Quais as fases do iter criminis?', 'Cogitação, preparação, execução e consumação.'),
 ('iter', 2, 'Quando se consumam furto e roubo?', 'Com a inversão da posse, ainda que breve (STJ, Súmula 582 e Tema 934).'),
 ('iter', 2, 'Latrocínio com morte e sem subtração?', 'Consumado (STF, Súmula 610).'),
 ('iter', 2, 'Quando se consuma a corrupção ativa?', 'Com o oferecimento ou a promessa da vantagem.'),
 ('tentativa', 3, 'Pena da tentativa?', 'A do consumado, reduzida de 1/3 a 2/3.'),
 ('tentativa', 3, 'Critério para graduar a redução?', 'O caminho percorrido: mais perto de consumar, menor a redução.'),
 ('tentativa', 4, 'Tentativa perfeita e branca?', 'Perfeita: esgotou os meios. Branca: não atingiu o objeto.'),
 ('tentativa', 5, 'Quais crimes não admitem tentativa?', 'Culposos, preterdolosos, contravenções (não punível), omissivos próprios, unissubsistentes, habituais e de atentado (pena igual).'),
 ('arrependimento', 6, 'Desistência voluntária x arrependimento eficaz?', 'Na desistência para antes de terminar; no arrependimento termina e evita o resultado.'),
 ('arrependimento', 6, 'Fórmula de Frank?', '“Posso, mas não quero”: desistência. “Quero, mas não posso”: tentativa.'),
 ('arrependimento', 7, 'Requisitos do arrependimento posterior?', 'Sem violência ou grave ameaça, reparação ou restituição, até o recebimento da denúncia, voluntário.'),
 ('arrependimento', 7, 'Redução no arrependimento posterior?', 'De 1/3 a 2/3.'),
 ('arrependimento', 7, 'Peculato culposo: reparação antes da sentença irrecorrível?', 'Extingue a punibilidade.'),
 ('impossivel', 8, 'Quais as causas do crime impossível?', 'Ineficácia absoluta do meio ou impropriedade absoluta do objeto.'),
 ('impossivel', 8, 'Câmeras na loja tornam o furto impossível?', 'Não, por si sós (STJ, Súmula 567).'),
 ('impossivel', 9, 'Flagrante preparado x esperado?', 'Preparado: não há crime (Súmula 145). Esperado: válido.'),
 ('impossivel', 9, 'O que é delito putativo?', 'O agente pensa praticar crime, mas o fato é atípico.'),
]
CARTOES = [(t, 5, b, p, r) for t, b, p, r in C]
TEMAS = [('iter', 'Iter criminis e consumação'), ('tentativa', 'Tentativa'), ('arrependimento', 'Desistência e arrependimentos'), ('impossivel', 'Crime impossível e flagrante')]
