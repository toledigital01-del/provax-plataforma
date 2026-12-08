import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *
from aula04 import ap

M9 = json.load(open(pathlib.Path(__file__).parent.parent / 'penal-m9.json', encoding='utf-8'))
PRF = 'CESPE/Cebraspe · PRF · Policial Rodoviário Federal · '
CF = 'CESPE/Cebraspe · PRF · Curso de Formação · '


def apx(i, comentario, disp, fonte=None):
    """Questão da apostila mantendo a banca impressa nela (nem todas são Cebraspe)."""
    r = ap(M9[i], comentario, disp)
    r['gabarito'] = r['gabarito'][0]
    banca = M9[i]['src'].split('—')[0].strip()
    if fonte:
        r['fonte']['texto'] = fonte
    elif not banca.upper().startswith('CESPE'):
        r['fonte']['texto'] = r['fonte']['texto'].replace('CESPE/Cebraspe', banca, 1)
    return r


B = []

B.append(bloco(
'Homicídio simples: vida, consumação e tentativa', 'alta', 'CP, art. 121, caput',
'''Art. 121. Matar alguem:
Pena - reclusão, de seis a vinte anos.''',
'Protege a **vida** depois de iniciado o **parto**; antes disso, a morte provocada é **aborto**. A morte se dá com a **encefálica** (critério da Lei nº 9.434/1997). É crime **comum**, **material** e de **forma livre**: pode ser por ação ou por **omissão imprópria** (o **garantidor** do art. 13, § 2º). Admite **tentativa**, punida com a pena do consumado **diminuída de 1/3 a 2/3** (art. 14, parágrafo único). Atos meramente **preparatórios** não configuram tentativa. O homicídio **simples** só é hediondo se praticado em **atividade típica de grupo de extermínio**. Os crimes **dolosos contra a vida** vão ao **Tribunal do Júri**.',
['Antes do parto: aborto. Iniciado o parto: homicídio ou infanticídio.', 'Material, de forma livre, admite omissão imprópria.', 'Tentativa: redução de 1/3 a 2/3.', 'Simples é hediondo só em grupo de extermínio.'],
'Começou o parto, mudou o crime.',
['Chamar de tentativa o que ainda é preparação.', 'Dizer que todo homicídio simples é hediondo.', 'Levar o homicídio culposo ao júri.'],
[
 ce('Considere a seguinte situação hipotética. Joaquim, plenamente capaz, desferiu diversos golpes de facão contra Manoel, com o intuito de matá-lo, mas este, tendo sido socorrido e levado ao hospital, sobreviveu. Nessa situação hipotética, Joaquim responderá pela prática de homicídio tentado, com pena reduzida levando-se em conta a sanção prevista para o homicídio consumado.', 'C', 'A tentativa é punida com a pena do crime consumado diminuída de um a dois terços.', 'CP, art. 14, parágrafo único', PRF + '2013'),
 ce('Vitor, namorado de Ana, motivado por ciúmes, resolveu matar o ex-namorado dela, Bruno. Adquiriu, ilegalmente, uma arma de fogo para executar o crime e a guardou dentro de um armário em seu quarto. Vitor, então, mandou uma mensagem para Bruno pelo celular de Ana, fingindo ser ela e combinou de se encontrarem no dia seguinte. Bruno, pensando estar conversando com Ana, aceitou o convite. Durante a noite, Vitor desistiu de executar o crime. No dia seguinte, foi ao shopping e lá foi preso, pois Bruno havia descoberto o plano e avisado à polícia. Acerca dessa situação hipotética, julgue o seguinte item. A polícia agiu de forma correta ao prender Vitor, que responderá por tentativa de homicídio.', 'E', 'Vitor ficou nos atos preparatórios: a execução do homicídio não começou. Pode haver crime ligado à arma, mas não tentativa de homicídio.', 'CP, art. 14, II', CF + '2019 · 1ª prova'),
 apx(1, 'O incêndio é causa superveniente relativamente independente que, por si só, produziu a morte. João responde só pelo que fez: homicídio tentado.', 'CP, art. 13, § 1º', 'CESPE/Cebraspe · Polícia Federal · Delegado · 2013'),
]))

B.append(bloco(
'Homicídio privilegiado', 'alta', 'CP, art. 121, § 1º',
'''§ 1º Se o agente comete o crime impelido por motivo de relevante valor social ou moral, ou sob o domínio de violenta emoção, logo em seguida a injusta provocação da vítima, o juiz pode reduzir a pena de um sexto a um terço.''',
'O chamado **privilégio** é **causa de diminuição** (1/6 a 1/3). Hipóteses: **relevante valor social** (interesse coletivo), **relevante valor moral** (interesse pessoal nobre, como a compaixão) ou **domínio de violenta emoção, logo em seguida a injusta provocação** da vítima. Note os três requisitos da última: **domínio** (não mera influência, que é só atenuante), **imediatidade** e **provocação injusta**. São circunstâncias **pessoais**: **não se comunicam** a coautores. É possível o **homicídio privilegiado-qualificado** quando a qualificadora é **objetiva** (meio ou modo); nesse caso o crime **não é hediondo**.',
['Redução de 1/6 a 1/3.', 'Valor social, valor moral ou violenta emoção.', 'Não se comunica ao coautor.', 'Compatível com qualificadora objetiva; não é hediondo.'],
'Domínio + logo em seguida + injusta provocação.',
['Aceitar mera influência de emoção como privilégio.', 'Comunicar o motivo nobre ao pistoleiro.', 'Combinar privilégio com motivo torpe ou fútil.'],
[
 apx(2, 'O relevante valor moral é pessoal de Amarildo e não passa a Ronaldo, que matou mediante paga.', 'CP, arts. 30 e 121, §§ 1º e 2º, I'),
 apx(3, 'No erro na execução, responde como se tivesse atingido a vítima visada: homicídio privilegiado.', 'CP, arts. 20, § 3º, 73 e 121, § 1º'),
 ce('É admissível o homicídio privilegiado-qualificado quando a qualificadora for de natureza objetiva, como o emprego de veneno.', 'C', 'O privilégio é subjetivo e convive com qualificadora de meio ou de modo.', 'CP, art. 121, §§ 1º e 2º'),
]))

B.append(bloco(
'Homicídio qualificado: motivos, meios, modos e conexão', 'alta', 'CP, art. 121, § 2º, I a V',
'''§ 2° Se o homicídio é cometido:
I - mediante paga ou promessa de recompensa, ou por outro motivo torpe;
II - por motivo futil;
III - com emprego de veneno, fogo, explosivo, asfixia, tortura ou outro meio insidioso ou cruel, ou de que possa resultar perigo comum;
IV - à traição, de emboscada, ou mediante dissimulação ou outro recurso que dificulte ou torne impossivel a defesa do ofendido;
V - para assegurar a execução, a ocultação, a impunidade ou vantagem de outro crime:
Pena - reclusão, de doze a trinta anos.''',
'Separe: **I e II são motivos** (subjetivas): **torpe** é o motivo repugnante (a paga é exemplo); **fútil** é o desproporcional, insignificante. **III é meio**: veneno, fogo, explosivo, asfixia, tortura ou outro meio **insidioso, cruel** ou de **perigo comum**. **IV é modo**: traição, emboscada, dissimulação ou outro recurso que dificulte a defesa. **V é conexão**: para assegurar **execução, ocultação, impunidade ou vantagem** de outro crime. Ato praticado **depois da morte** não torna o meio cruel. **Vingança** e **ciúme** não são automaticamente torpes nem fúteis: depende do caso. Todo homicídio **qualificado** é **hediondo**.',
['I e II: motivos.', 'III: meio. IV: modo. V: conexão.', 'Pena de 12 a 30 anos.', 'Qualificado é hediondo.'],
'Motivo, meio, modo e conexão.',
['Tratar toda vingança como motivo torpe.', 'Ver meio cruel em mutilação de cadáver.', 'Confundir torpe (repugnante) com fútil (desproporcional).'],
[
 apx(5, 'É a qualificadora de conexão. Arma de fogo só qualifica se de uso restrito ou proibido.', 'CP, art. 121, § 2º, V e VIII'),
 apx(6, 'Facadas pelas costas não bastam para emboscada, e a mutilação posterior à morte não é meio cruel.', 'CP, art. 121, § 2º, III e IV'),
 ce('O homicídio praticado mediante promessa de recompensa é qualificado, e o motivo é considerado torpe pela própria lei.', 'C', 'O inciso I cita a paga e a promessa como exemplos de motivo torpe.', 'CP, art. 121, § 2º, I'),
]))

B.append(bloco(
'Homicídio qualificado: agentes de segurança, arma, menor de 14 e escola', 'alta', 'CP, art. 121, § 2º, VII a X',
'''VII – contra:
a) autoridade ou agente descrito nos arts. 142 e 144 da Constituição Federal, integrantes do sistema prisional e da Força Nacional de Segurança Pública, no exercício da função ou em decorrência dela, ou contra seu cônjuge, companheiro ou parente consanguíneo até o terceiro grau, em razão dessa condição;
b) membro do Poder Judiciário, do Ministério Público, da Defensoria Pública ou da Advocacia Pública, ou oficial de justiça, no exercício da função ou em decorrência dela, ou contra seu cônjuge, companheiro ou parente, inclusive por afinidade, até o terceiro grau, em razão dessa condição;
VIII - com emprego de arma de fogo de uso restrito ou proibido;
IX - contra menor de 14 (quatorze) anos;
X - nas dependências de instituição de ensino.''',
'O inciso **VII-a** protege **policiais** (inclusive **PRF**, art. 144 da CF), militares, agentes prisionais e Força Nacional, **na função ou em razão dela**, e seus **cônjuge, companheiro ou parente consanguíneo até o 3º grau**, em razão dessa condição (**primo é 4º grau**: fica fora). A **alínea b** (juízes, promotores, defensores, advogados públicos e oficiais de justiça) alcança também parentes **por afinidade**. **VIII**: só arma de uso **restrito ou proibido**. **IX**: menor de **14**, com aumentos próprios (§ 2º-B). **X**: nas dependências de **instituição de ensino** (Lei nº 15.159/2025). A Lei nº 15.358/2026 ainda criou, no **§ 2º-D**, pena de **20 a 40 anos** para o homicídio doloso de integrante de **organização criminosa ultraviolenta**, grupo paramilitar ou milícia, no contexto dessa atuação.',
['PRF está protegido pelo inciso VII.', 'Parente consanguíneo até o 3º grau, para agentes de segurança.', 'Arma comum não qualifica por si.', 'Menor de 14 e escola qualificam.'],
'Farda e família até tio e sobrinho; primo fica de fora.',
['Incluir primo ou parente por afinidade na alínea a.', 'Qualificar por qualquer arma de fogo.', 'Dispensar o vínculo com a função.'],
[
 ce('Considera-se crime hediondo o homicídio culposo na condução de veículo automotor, quando comprovada a embriaguez do condutor.', 'E', 'O rol de crimes hediondos não inclui o homicídio culposo de trânsito.', 'Lei nº 8.072/1990, art. 1º', PRF + '2013'),
 apx(7, 'Arma de fogo de uso restrito sempre qualifica. Primo é parente de quarto grau, e vingança não é torpe por definição.', 'CP, art. 121, § 2º, VII e VIII'),
 apx(8, 'No homicídio privilegiado-qualificado, a posição consolidada é que o crime não é hediondo.', 'CP, art. 121, §§ 1º e 2º; Lei nº 8.072/1990'),
 ce('Considere que um criminoso mate, em razão da função, um policial rodoviário federal de folga. Nessa situação, o homicídio será qualificado.', 'C', 'A lei alcança o crime no exercício da função ou em decorrência dela.', 'CP, art. 121, § 2º, VII, a'),
]))

B.append(bloco(
'Homicídio culposo, causas de aumento e perdão judicial', 'alta', 'CP, art. 121, §§ 3º a 6º',
'''§ 3º Se o homicídio é culposo: Pena - detenção, de um a três anos.
§ 4o No homicídio culposo, a pena é aumentada de 1/3 (um terço), se o crime resulta de inobservância de regra técnica de profissão, arte ou ofício, ou se o agente deixa de prestar imediato socorro à vítima, não procura diminuir as conseqüências do seu ato, ou foge para evitar prisão em flagrante. Sendo doloso o homicídio, a pena é aumentada de 1/3 (um terço) se o crime é praticado contra pessoa menor de 14 (quatorze) ou maior de 60 (sessenta) anos.
§ 5º - Na hipótese de homicídio culposo, o juiz poderá deixar de aplicar a pena, se as conseqüências da infração atingirem o próprio agente de forma tão grave que a sanção penal se torne desnecessária.
§ 6o A pena é aumentada de 1/3 (um terço) até a metade se o crime for praticado por milícia privada, sob o pretexto de prestação de serviço de segurança, ou por grupo de extermínio.''',
'**Culposo**: **detenção de 1 a 3 anos**. **Aumento de 1/3** no culposo: inobservância de **regra técnica**, **omissão de socorro imediato**, não procurar diminuir as consequências ou **fugir** do flagrante. No **doloso**, aumenta 1/3 se a vítima é **maior de 60** (para menor de 14, hoje há a qualificadora). **Perdão judicial**: **só no culposo**, quando o próprio agente é atingido de forma tão grave que a pena é desnecessária (Súmula 18 do STJ: a sentença é **declaratória** da extinção da punibilidade). **Milícia** ou **grupo de extermínio**: +1/3 até metade. Homicídio culposo **na direção de veículo** segue o **CTB** (art. 302).',
['Culposo: detenção de 1 a 3 anos.', 'Aumento de 1/3: técnica, socorro, consequências, fuga.', 'Perdão judicial só no culposo.', 'No trânsito, aplica-se o CTB.'],
'Culposo que piora depois: mais um terço.',
['Estender o perdão judicial ao homicídio doloso.', 'Aplicar o CP ao homicídio culposo na direção de veículo.', 'Confundir regra técnica com imperícia de quem não é profissional.'],
[
 ce('Mateus, de quatorze anos de idade, filho de Leandro, policial rodoviário federal, sofria bullying na escola. Um dia, aproveitando-se de um descuido de seu pai, Mateus pegou a arma de fogo, que estava em cima da mesa, e a levou para a escola, com intuito de vingar-se de Pedro, um de seus colegas de sala. Ao chegar à aula, o adolescente ameaçou dar um tiro em Pedro, caso ele não parasse de perturbá-lo. Em seguida, efetuou um disparo fatal. De imediato, a diretora da escola chamou a polícia militar. Mateus empreendeu fuga ao escutar a sirene da viatura. Os policiais militares, então, iniciaram uma perseguição, alcançando Mateus duas quadras depois da escola, prendendo-o em flagrante. A respeito dessa situação hipotética, julgue o item que se segue. Leandro responderá pelo homicídio culposo de Pedro, em razão de omissão culposa, o que viola o dever garantidor em concurso com omissão de cautela.', 'E', 'O descuido com a arma pode configurar omissão de cautela, mas não torna o pai autor do homicídio praticado dolosamente pelo filho.', 'CP, art. 13; Lei nº 10.826/2003, art. 13', CF + '2019 · 1ª prova'),
 apx(9, 'É homicídio culposo com aumento de um terço pela inobservância de regra técnica da profissão.', 'CP, art. 121, §§ 3º e 4º'),
 apx(10, 'O juiz pode deixar de aplicar a pena: é o perdão judicial do homicídio culposo.', 'CP, art. 121, § 5º'),
]))

B.append(bloco(
'Feminicídio e vicaricídio', 'alta', 'CP, arts. 121-A e 121-B',
'''Art. 121-A. Matar mulher por razões da condição do sexo feminino:
Pena – reclusão, de 20 (vinte) a 40 (quarenta) anos.
§ 1º Considera-se que há razões da condição do sexo feminino quando o crime envolve:
I – violência doméstica e familiar;
II – menosprezo ou discriminação à condição de mulher.
Art. 121-B. Matar descendente, ascendente, dependente, enteado ou pessoa sob guarda ou responsabilidade direta da mulher, com o fim específico de causar-lhe sofrimento, punição ou controle, no contexto de violência doméstica e familiar.
Pena – reclusão, de 20 (vinte) a 40 (quarenta) anos.''',
'Desde a **Lei nº 14.994/2024**, o feminicídio é **crime autônomo** (art. 121-A), não mais qualificadora, com pena de **20 a 40 anos**. Não basta a vítima ser mulher: exige **violência doméstica e familiar** ou **menosprezo ou discriminação**. **Aumento de 1/3 até a metade** (§ 2º): gestação ou **3 meses** após o parto, ou vítima mãe ou responsável por criança, adolescente ou pessoa com deficiência; vítima **menor de 14**, **maior de 60**, com deficiência ou doença degenerativa limitante; na presença **física ou virtual** de **descendente ou ascendente** da vítima; em **descumprimento de medida protetiva**; e nas circunstâncias dos incisos III, IV e VIII do art. 121, § 2º. As circunstâncias elementares **comunicam-se** a coautores. A **Lei nº 15.384/2026** criou o **vicaricídio**: matar filho, pai, dependente ou pessoa sob guarda da mulher **para fazê-la sofrer**, puni-la ou controlá-la. Os dois são **hediondos**.',
['Feminicídio é crime próprio no art. 121-A.', 'Pena de 20 a 40 anos.', 'Violência doméstica ou menosprezo.', 'Vicaricídio: mata outro para atingir a mulher.'],
'Mata a mulher: 121-A. Mata para ferir a mulher: 121-B.',
['Chamar o feminicídio de qualificadora no texto atual.', 'Trocar 3 meses por 6 após o parto.', 'Incluir irmão ou parente do autor na majorante da presença.'],
[
 apx(12, 'Nunca bastou a vítima ser mulher: exigem-se razões da condição do sexo feminino. Hoje a regra está no art. 121-A.', 'CP, art. 121-A, § 1º'),
 apx(14, 'Gestação e três meses após o parto aumentam a pena. As outras alternativas trocam a medida protetiva ou a pessoa presente.', 'CP, art. 121-A, § 2º'),
 apx(15, 'Doença degenerativa que acarrete condição limitante aumenta a pena. As outras trocam idades, prazo e parentes.', 'CP, art. 121-A, § 2º, II'),
 apx(11, 'A qualificadora criada em 2015 não retroage. Vale o aumento do homicídio doloso contra maior de 60 anos.', 'CF, art. 5º, XL; CP, art. 121, § 4º'),
 ce('Considere que um homem mate o filho de sua ex-companheira, no contexto de violência doméstica, com o fim específico de fazê-la sofrer. Nessa situação, a conduta se amolda ao vicaricídio.', 'C', 'É o tipo do art. 121-B, criado em 2026.', 'CP, art. 121-B'),
 ce('No Código Penal vigente, o feminicídio é uma qualificadora do crime de homicídio, com pena de 12 a 30 anos.', 'E', 'Desde 2024 é crime autônomo, com pena de 20 a 40 anos.', 'CP, art. 121-A'),
]))

B.append(bloco(
'Induzimento, instigação ou auxílio a suicídio ou automutilação', 'alta', 'CP, art. 122',
'''Art. 122. Induzir ou instigar alguém a suicidar-se ou a praticar automutilação ou prestar-lhe auxílio material para que o faça:
Pena - reclusão, de 6 (seis) meses a 2 (dois) anos.
§ 1º Se da automutilação ou da tentativa de suicídio resulta lesão corporal de natureza grave ou gravíssima: Pena - reclusão, de 1 (um) a 3 (três) anos.
§ 2º Se o suicídio se consuma ou se da automutilação resulta morte: Pena - reclusão, de 2 (dois) a 6 (seis) anos.''',
'Desde a **Lei nº 13.968/2019**, o crime é **formal**: consuma-se com o induzimento, a instigação ou o auxílio, **mesmo sem lesão**. **Induzir** cria a ideia; **instigar** reforça; **auxiliar** dá meio material. Se quem “ajuda” pratica o **ato que mata** (puxa o gatilho, abre o gás para o outro), é **homicídio**. Pena **duplicada**: motivo egoístico, torpe ou fútil; vítima **menor** ou com resistência diminuída. Internet ou transmissão em tempo real: **até o dobro**; líder ou administrador de grupo: **em dobro**. Vítima **menor de 14** ou sem discernimento: lesão **gravíssima** vira **art. 129, § 2º**; **morte** vira **homicídio**. Pela rede (caput e § 4º), é **hediondo**.',
['Consuma-se sem resultado lesivo.', 'Quem executa o ato letal comete homicídio.', 'Menor de 14 que morre: homicídio.', 'Pela internet: aumento e hediondez.'],
'Convenceu: 122. Executou: 121.',
['Exigir morte ou lesão grave para o crime existir.', 'Tratar como lesão corporal a instigação à automutilação.', 'Aplicar o art. 122 quando a vítima tem menos de 14 anos e morre.'],
[
 apx(16, 'Há tipo específico no art. 122, que inclui a automutilação.', 'CP, art. 122'),
 apx(17, 'Paulo executou atos contra a vida do irmão: homicídio tentado. Roberto apenas induziu: art. 122.', 'CP, arts. 121 e 122'),
 ce('Considere que alguém induza uma criança de doze anos de idade ao suicídio, que se consuma. Nessa situação, o agente responderá por homicídio.', 'C', 'Sendo a vítima menor de 14 anos, a morte é imputada como homicídio.', 'CP, art. 122, § 7º'),
 ce('O crime de induzimento ao suicídio somente se consuma se a vítima morrer ou sofrer lesão corporal grave.', 'E', 'Desde 2019, o caput se consuma sem resultado; lesão grave e morte são formas qualificadas.', 'CP, art. 122'),
]))

B.append(bloco(
'Infanticídio', 'media', 'CP, art. 123',
'''Art. 123 - Matar, sob a influência do estado puerperal, o próprio filho, durante o parto ou logo após:
Pena - detenção, de dois a seis anos.''',
'É crime **próprio** (a mãe) com dois elementos especiais: **estado puerperal** e tempo (**durante o parto ou logo após**). Só **doloso**. Pela comunicação das **elementares** (art. 30), quem **colabora**, sabendo do estado puerperal, também responde por **infanticídio**, segundo a doutrina majoritária. No **erro sobre a pessoa** (mata o filho alheio achando ser o seu), continua **infanticídio**. Antes do parto, o crime seria **aborto**.',
['Mãe, estado puerperal, durante o parto ou logo após.', 'Só dolo.', 'Elementar se comunica ao partícipe.', 'Erro sobre a pessoa não muda o crime.'],
'Puerpério passa para quem ajuda.',
['Admitir infanticídio culposo.', 'Dizer que o coautor responde necessariamente por homicídio.', 'Esquecer o limite “logo após”.'],
[
 apx(20, 'É a descrição legal do crime.', 'CP, art. 123'),
 apx(21, 'No erro sobre a pessoa, consideram-se as qualidades da vítima visada: o próprio filho.', 'CP, arts. 20, § 3º, e 123'),
 apx(22, 'O estado puerperal é elementar e se comunica a quem o conhecia.', 'CP, arts. 30 e 123'),
]))

B.append(bloco(
'Aborto', 'media', 'CP, arts. 124 a 128',
'''Art. 124 - Provocar aborto em si mesma ou consentir que outrem lho provoque: Pena - detenção, de um a três anos.
Art. 125 - Provocar aborto, sem o consentimento da gestante: Pena - reclusão, de três a dez anos.
Art. 126 - Provocar aborto com o consentimento da gestante: Pena - reclusão, de um a quatro anos.
Art. 128 - Não se pune o aborto praticado por médico:
I - se não há outro meio de salvar a vida da gestante;
II - se a gravidez resulta de estupro e o aborto é precedido de consentimento da gestante ou, quando incapaz, de seu representante legal.''',
'Só há aborto **doloso**. **Art. 124**: a gestante (crime de mão própria: admite **participação**, não coautoria, na posição majoritária). **Art. 125**: terceiro **sem** consentimento (o mais grave). **Art. 126**: terceiro **com** consentimento, que não vale se a gestante **não é maior de 14**, é alienada ou débil mental, ou se obtido por fraude, ameaça ou violência. **Art. 127**: nos arts. 125 e 126, pena **aumentada de 1/3** se há lesão **grave** e **duplicada** se há **morte**. **Aborto legal** (por médico): **necessário** e **gravidez de estupro**, sem exigir ordem judicial. O **STF** (ADPF 54) considera **atípica** a interrupção da gestação de feto **anencéfalo**.',
['Não existe aborto culposo.', '125 é mais grave que 126.', 'Legal: risco de vida ou estupro, por médico.', 'Anencéfalo: atípico (ADPF 54).'],
'Médico salva ou gravidez de estupro; sem juiz.',
['Exigir boletim ou autorização judicial no aborto de estupro.', 'Aplicar o art. 127 ao autoaborto.', 'Punir aborto culposo.'],
[
 apx(25, 'Lesão grave aumenta um terço; a morte duplica a pena.', 'CP, art. 127'),
 apx(27, 'A lei não exige autorização judicial nem ocorrência policial.', 'CP, art. 128, II'),
 apx(23, 'As penas são diferentes: o aborto por terceiro sem consentimento é muito mais grave.', 'CP, arts. 124 a 126'),
 apx(24, 'A doutrina majoritária não admite coautoria no autoaborto; admite participação.', 'CP, art. 124'),
 apx(26, 'Sem dolo não há aborto, e o Código não pune a forma culposa.', 'CP, arts. 18, parágrafo único, e 124'),
 apx(28, 'São as duas hipóteses do art. 128: salvar a gestante e gravidez de estupro com consentimento.', 'CP, art. 128'),
]))

B.append(bloco(
'Lesão corporal: leve, grave e gravíssima', 'alta', 'CP, art. 129, §§ 1º e 2º',
'''§ 1º Se resulta: I - Incapacidade para as ocupações habituais, por mais de trinta dias; II - perigo de vida; III - debilidade permanente de membro, sentido ou função; IV - aceleração de parto: Pena - reclusão, de um a cinco anos.
§ 2° Se resulta: I - Incapacidade permanente para o trabalho; II - enfermidade incuravel; III perda ou inutilização do membro, sentido ou função; IV - deformidade permanente; V - aborto: Pena - reclusão, de dois a oito anos.''',
'A **leve** (caput: detenção de 3 meses a 1 ano) é a que não cai nos parágrafos. **Grave** (§ 1º): incapacidade para ocupações habituais por **mais de 30 dias**, **perigo de vida**, **debilidade** permanente e **aceleração de parto**. **Gravíssima** (§ 2º, nome da doutrina): incapacidade **permanente** para o trabalho, enfermidade **incurável**, **perda ou inutilização**, **deformidade permanente** e **aborto**. No aborto como resultado, há dolo de **lesionar** e **culpa** quanto ao aborto. A gravíssima e a seguida de morte contra **agentes de segurança** (e os outros grupos da lei) ou em **escola** são **hediondas**.',
['Grave: PIDA (perigo, incapacidade + de 30 dias, debilidade, aceleração).', 'Gravíssima: PEIDA (permanente para o trabalho, enfermidade, inutilização, deformidade, aborto).', 'Debilidade é grave; perda é gravíssima.', 'Perigo de vida precisa ser real.'],
'Acelerou o parto: grave. Abortou: gravíssima.',
['Dizer que 30 dias exatos já qualificam.', 'Colocar perda de membro como grave.', 'Confundir aceleração de parto com aborto.'],
[
 apx(30, 'Dolo de lesionar e aborto culposo: lesão gravíssima pelo resultado.', 'CP, art. 129, § 2º, V'),
 apx(31, 'O socorro eficaz afasta a tentativa. Ele responde pelo que causou: lesão grave, pelo perigo de vida.', 'CP, arts. 15 e 129, § 1º, II'),
 apx(32, 'Só o item I está certo. Perda ou inutilização é gravíssima.', 'CP, art. 129, §§ 1º e 2º'),
 apx(33, 'Aceleração de parto é lesão grave. As outras opções usam prazos menores ou debilidade temporária.', 'CP, art. 129, § 1º'),
]))

B.append(bloco(
'Lesão: seguida de morte, culposa, privilégio, violência doméstica e ação penal', 'alta', 'CP, art. 129, §§ 3º a 13',
'''§ 3° Se resulta morte e as circunstâncias evidenciam que o agente não quís o resultado, nem assumiu o risco de produzí-lo: Pena - reclusão, de quatro a doze anos.
§ 9º Se a lesão for praticada contra ascendente, descendente, irmão, cônjuge ou companheiro, pessoa com relação de trabalho doméstico ou com quem conviva ou tenha convivido, ou, ainda, prevalecendo-se o agente das relações domésticas, de trabalho doméstico, de coabitação ou de hospitalidade: Pena – reclusão, de 2 (dois) a 5 (cinco) anos.
§ 13. Se a lesão é praticada contra a mulher, por razões da condição do sexo feminino: Pena – reclusão, de 2 (dois) a 5 (cinco) anos.''',
'**Seguida de morte** é **preterdolo**: dolo na lesão, culpa na morte; **não admite tentativa** e **não vai ao júri**. **Privilégio** (§ 4º): como no homicídio. **Substituição por multa** (§ 5º), se a lesão não é grave: caso de privilégio ou **lesões recíprocas**. **Culposa** (§ 6º): sem graus. **Violência doméstica** (§ 9º) e lesão **contra a mulher por razões do sexo feminino** (§ 13): **2 a 5 anos** (o § 9º ganhou o trabalho doméstico em 2026). **§ 12**: aumento contra agentes de segurança, juízes, promotores e outros, e **em escolas**. **Ação penal**: leve e culposa dependem de **representação** (Lei nº 9.099/1995, art. 88); lesão em **violência doméstica contra a mulher** é **pública incondicionada** (Súmula 542 do STJ). Nesse contexto **não** cabe insignificância (Súmula 589).',
['Seguida de morte: preterdolo.', 'Recíprocas não graves: pode virar multa.', 'Leve e culposa: representação.', 'Contra a mulher no lar: incondicionada.'],
'Em casa contra a mulher, o Estado age sozinho.',
['Admitir tentativa de lesão seguida de morte.', 'Exigir representação na lesão doméstica contra a mulher.', 'Aplicar insignificância em violência doméstica.'],
[
 apx(35, 'Lesão dolosa com morte culposa é lesão corporal seguida de morte.', 'CP, art. 129, § 3º'),
 apx(36, 'Alertado do risco, seguiu em frente: dolo eventual de lesionar.', 'CP, arts. 18, I, e 129'),
 apx(38, 'Lesões recíprocas não graves permitem trocar a detenção por multa.', 'CP, art. 129, § 5º, II'),
 ce('A ação penal relativa ao crime de lesão corporal resultante de violência doméstica contra a mulher é pública incondicionada.', 'C', 'É o texto da súmula, no mesmo sentido da decisão do STF na ADI 4424.', 'Súmula 542 do STJ'),
]))

B.append(bloco(
'Periclitação, abandono, omissão de socorro, maus-tratos e rixa', 'alta', 'CP, arts. 130 a 137',
'''Art. 135 - Deixar de prestar assistência, quando possível fazê-lo sem risco pessoal, à criança abandonada ou extraviada, ou à pessoa inválida ou ferida, ao desamparo ou em grave e iminente perigo; ou não pedir, nesses casos, o socorro da autoridade pública: Pena - detenção, de um a seis meses, ou multa.
Parágrafo único - A pena é aumentada de metade, se da omissão resulta lesão corporal de natureza grave, e triplicada, se resulta a morte.''',
'São crimes de **perigo** e **dolosos**. **132**: expor a perigo **direto e iminente** (subsidiário). **133**, abandono de incapaz: pena de **2 a 5 anos**; morte, **8 a 14** (Lei nº 15.163/2025); não há forma culposa. **134**: abandono de recém-nascido **para ocultar desonra própria**. **135**, omissão de socorro: **omissivo próprio**; se não dá para ajudar sem risco, deve **pedir socorro** à autoridade; lesão grave aumenta **metade**, morte **triplica**. **135-A**: exigir cheque-caução ou formulário para atendimento emergencial. **136**, maus-tratos: pessoa sob **autoridade, guarda ou vigilância**, para educação, ensino, tratamento ou custódia (**2 a 5 anos** desde 2025). **137**, rixa: participar de briga generalizada (**três ou mais**), salvo para separar; com morte ou lesão grave, **todos** respondem pela rixa qualificada. No **trânsito**, o condutor envolvido segue o CTB.',
['Crimes de perigo: dolo.', 'Omissão: ajudar ou pedir socorro.', 'Abandono e maus-tratos: penas elevadas em 2025.', 'Rixa pede três ou mais.'],
'Não pode salvar? Chame quem pode.',
['Criar abandono de incapaz culposo.', 'Achar que o risco pessoal libera até de chamar socorro.', 'Punir quem entra na briga só para separar.'],
[
 apx(40, 'O traço comum é o dolo. Há crime condicionado à representação, omissivo e de perigo abstrato no capítulo.', 'CP, arts. 130 a 136'),
 apx(41, 'Não há abandono de incapaz culposo. O esquecimento remete ao homicídio culposo.', 'CP, arts. 121, § 3º, e 133'),
 apx(44, 'É omissivo próprio e instantâneo. A criança abandonada é sujeito passivo expresso.', 'CP, art. 135'),
 apx(42, 'O fim de ocultar desonra leva ao art. 134, na forma qualificada pela morte.', 'CP, art. 134, § 2º'),
 apx(43, 'Colocar o recém-nascido em saco no lixo revela dolo de matar, sob estado puerperal: infanticídio.', 'CP, art. 123'),
]))

B.append(bloco(
'Crimes contra a honra: calúnia, difamação e exceção da verdade', 'alta', 'CP, arts. 138 e 139',
'''Art. 138 - Caluniar alguém, imputando-lhe falsamente fato definido como crime: Pena - detenção, de seis meses a dois anos, e multa.
Art. 139 - Difamar alguém, imputando-lhe fato ofensivo à sua reputação: Pena - detenção, de três meses a um ano, e multa.
Parágrafo único - A exceção da verdade somente se admite se o ofendido é funcionário público e a ofensa é relativa ao exercício de suas funções.''',
'**Calúnia**: imputar **falsamente** um **fato** definido como **crime**. **Difamação**: imputar **fato** desonroso (inclusive **contravenção**), verdadeiro ou não. **Injúria**: **qualidade** negativa, sem fato. Calúnia e difamação atingem a honra **objetiva** e se consumam quando **terceiro** sabe. Quem **propala** calúnia sabendo falsa também responde; é punível a **calúnia contra os mortos**. **Exceção da verdade**: na **calúnia** é regra, **salvo** (a) crime de ação **privada** sem condenação irrecorrível; (b) contra **Presidente** ou chefe de governo estrangeiro; (c) ofendido **absolvido** por sentença irrecorrível. Na **difamação**, só contra **funcionário público** por ato ligado à função. Na **injúria**, **nunca**.',
['Calúnia: fato criminoso falso.', 'Difamação: fato desonroso.', 'Injúria: xingamento ou qualidade.', 'Exceção da verdade: nunca na injúria.'],
'Crime falso, fama, dignidade: calúnia, difamação, injúria.',
['Chamar de calúnia a imputação de contravenção.', 'Chamar de calúnia um xingamento genérico como “ladrão”.', 'Admitir exceção da verdade na injúria.'],
[
 apx(45, 'Imputou falsamente um fato que é crime: calúnia.', 'CP, art. 138'),
 apx(46, 'Na difamação, a prova da verdade cabe contra funcionário público por fato ligado à função.', 'CP, arts. 138, § 3º, e 139, parágrafo único'),
 apx(47, 'A exceção da verdade não é admitida na injúria.', 'CP, arts. 138 a 140'),
 apx(49, 'Jogo do bicho é contravenção: difamação. “Furtador” é qualidade, sem fato: injúria.', 'CP, arts. 139 e 140'),
 apx(50, 'Adultério não é crime: difamação. E a ofensa não se liga à função pública.', 'CP, art. 139, parágrafo único'),
]))

B.append(bloco(
'Injúria, causas de aumento, retratação e ação penal', 'alta', 'CP, arts. 140 a 145',
'''Art. 140 - Injuriar alguém, ofendendo-lhe a dignidade ou o decoro: Pena - detenção, de um a seis meses, ou multa.
§ 3º Se a injúria consiste na utilização de elementos referentes a religião ou à condição de pessoa idosa ou com deficiência: Pena - reclusão, de 1 (um) a 3 (três) anos, e multa.
Art. 143 - O querelado que, antes da sentença, se retrata cabalmente da calúnia ou da difamação, fica isento de pena.''',
'**Injúria** atinge a honra **subjetiva**. **Perdão judicial**: provocação **reprovável** e direta do ofendido ou **retorsão imediata**. **Injúria real**: violência ou vias de fato aviltantes. **§ 3º**: religião, pessoa idosa ou com deficiência. A injúria por **raça, cor, etnia ou procedência nacional** saiu do CP e hoje é crime da **Lei nº 7.716/1989** (art. 2º-A). **Aumento** (art. 141): **1/3** (Presidente, chefe estrangeiro, funcionário público em razão da função, várias pessoas, criança, adolescente, maior de 60 ou PcD); **dobro** se por paga ou contra a mulher por razões do sexo feminino; **triplo** em **redes sociais**. **Retratação**: só **calúnia e difamação**, **antes da sentença**. **Ação**: em regra **privada** (queixa); exceções: injúria real com lesão, Presidente (requisição do Ministro da Justiça), funcionário público e § 3º (representação). Para o **funcionário público**, o STF admite também a queixa (Súmula 714).',
['Retratação não vale para injúria.', 'Redes sociais: pena em triplo.', 'Racial: Lei nº 7.716/1989.', 'Regra: ação privada.'],
'Quem retrata fato se livra; xingamento não volta.',
['Aplicar a retratação à injúria.', 'Manter a injúria racial no art. 140.', 'Incluir governador no rol de aumento por cargo.'],
[
 apx(48, 'São ofensas sem fato determinado: injúria. A leitura pelos destinatários consumou o crime.', 'CP, art. 140'),
 apx(52, 'Certos I e II. A retorsão imediata é perdão judicial só da injúria.', 'CP, arts. 140, § 1º, e 143'),
 apx(53, 'A provocação reprovável e direta permite o perdão judicial. As demais são exclusões do art. 142.', 'CP, arts. 140, § 1º, e 142'),
 apx(54, 'O art. 141 cita o Presidente e o chefe de governo estrangeiro, não o governador.', 'CP, art. 141'),
 apx(55, 'A calúnia contra os mortos é punível.', 'CP, art. 138, § 2º'),
 ce('Se o crime contra a honra é cometido ou divulgado em quaisquer modalidades das redes sociais, a pena aplica-se em triplo.', 'C', 'É a regra incluída em 2019.', 'CP, art. 141, § 2º'),
]))

B.append(bloco(
'Constrangimento, ameaça, perseguição, violência psicológica e bullying', 'alta', 'CP, arts. 146 a 147-C',
'''Art. 147 - Ameaçar alguém, por palavra, escrito ou gesto, ou qualquer outro meio simbólico, de causar-lhe mal injusto e grave: Pena - detenção, de um a seis meses, ou multa.
§ 1º Se o crime é cometido contra a mulher por razões da condição do sexo feminino, aplica-se a pena em dobro.
§ 2º Somente se procede mediante representação, exceto na hipótese prevista no § 1º deste artigo.
Art. 147-A. Perseguir alguém, reiteradamente e por qualquer meio, ameaçando-lhe a integridade física ou psicológica, restringindo-lhe a capacidade de locomoção ou, de qualquer forma, invadindo ou perturbando sua esfera de liberdade ou privacidade.''',
'**Constrangimento ilegal** (146): violência ou grave ameaça para obrigar a **fazer ou não fazer**; é **material**. Pena em dobro e cumulativa com mais de três pessoas ou **armas**. Não é crime a intervenção médica por iminente perigo de vida nem impedir **suicídio**. **Ameaça** (147): prometer mal **injusto e grave** a pessoa **determinada**; é **formal**; contra a mulher por razões do sexo, pena em **dobro** e ação **incondicionada**. **Perseguição** (147-A): exige **reiteração**; aumento de metade contra criança, adolescente, idoso, mulher por razões do sexo, concurso ou arma; **representação**. **Violência psicológica contra a mulher** (147-B): exige **dano emocional**. **Bullying** (146-A): sistemático; o **virtual** tem reclusão. A Lei nº 15.358/2026 criou a ameaça no contexto de **organização criminosa** (147-C).',
['Quer obrigar: constrangimento. Quer intimidar: ameaça.', 'Perseguição exige repetição.', 'Ameaça contra mulher: dobro e incondicionada.', 'Violência psicológica: dano emocional.'],
'Uma vez ameaça; muitas vezes persegue.',
['Tratar como ameaça a violência usada para obrigar alguém a algo.', 'Ver perseguição em um único ato.', 'Exigir representação na ameaça contra a mulher por razões do sexo.'],
[
 apx(56, 'A grave ameaça serviu para obrigar a vítima: constrangimento ilegal, que pede o resultado.', 'CP, art. 146'),
 apx(57, 'A ameaça exige vítima determinada.', 'CP, art. 147'),
 apx(58, 'Antes do art. 147-A, a conduta se enquadrava na contravenção de molestar ou perturbar.', 'CP, art. 147-A'),
 apx(59, 'Uma única ligação, sem dano emocional demonstrado, não configura perseguição nem violência psicológica; a contravenção de perturbação foi revogada.', 'CP, arts. 147-A e 147-B'),
]))

B.append(bloco(
'Sequestro, trabalho análogo ao de escravo e tráfico de pessoas', 'alta', 'CP, arts. 148 a 149-A',
'''Art. 148 - Privar alguém de sua liberdade, mediante seqüestro ou cárcere privado: Pena - reclusão, de um a três anos.
Art. 149-A. Agenciar, aliciar, recrutar, transportar, transferir, comprar, alojar ou acolher pessoa, mediante grave ameaça, violência, coação, fraude ou abuso, com a finalidade de: I - remover-lhe órgãos, tecidos ou partes do corpo; II - submetê-la a trabalho em condições análogas à de escravo; III - submetê-la a qualquer tipo de servidão; IV - adoção ilegal; ou V - exploração sexual.
Pena - reclusão, de 4 (quatro) a 8 (oito) anos, e multa.''',
'**Sequestro e cárcere privado**: crime **permanente** (flagrante enquanto durar). **Qualificado** (2 a 5): vítima ascendente, descendente, cônjuge, companheiro ou **maior de 60**; **internação** em casa de saúde; mais de **15 dias**; contra **menor de 18**; **fins libidinosos**. Contra menor de 18 é **hediondo**. **Redução a condição análoga à de escravo** (149): trabalho forçado, **jornada exaustiva**, condições **degradantes** ou restrição por **dívida**; não exige prender a pessoa. **Tráfico de pessoas** (149-A): verbo + **meio** (ameaça, violência, coação, fraude ou abuso) + **finalidade**; consuma-se sem a exploração. Aumento de **1/3 até metade**: funcionário público, vítima **criança, adolescente, idosa ou PcD**, relações de parentesco ou autoridade, **retirada do território nacional**. Primário que não integra organização criminosa: redução de **1/3 a 2/3**. Contra **criança ou adolescente**, é hediondo.',
['Sequestro é permanente.', 'Tráfico exige meio e finalidade específica.', 'Consuma-se sem a exploração.', 'Vítima adolescente aumenta a pena.'],
'Tráfico: verbo, meio e fim.',
['Exigir a efetiva exploração para consumar o tráfico.', 'Exigir cerceamento de liberdade no art. 149 em todas as formas.', 'Esquecer o aumento por vítima adolescente.'],
[
 ce('Abordado determinado veículo em região de fronteira internacional, os policiais rodoviários federais suspeitaram da conduta do motorista: ele conduzia duas adolescentes com as quais não tinha nenhum grau de parentesco. Ao ser questionado, o condutor do veículo confessou que fora pago para conduzi-las a um país vizinho, onde seriam exploradas sexualmente. As adolescentes informaram que estavam sendo transportadas sob grave ameaça e que não haviam consentido com a realização da viagem e muito menos com seus propósitos finais. Considerando a situação hipotética apresentada, julgue o item a seguir. A conduta do motorista do veículo se amolda ao tipo penal do tráfico de pessoas, em sua forma consumada, incidindo, nesse caso, causa de aumento de pena, em razão de as vítimas serem adolescentes.', 'C', 'O transporte sob grave ameaça, para exploração sexual, já consuma o crime, com aumento pela idade das vítimas.', 'CP, art. 149-A, V e § 1º, II', PRF + '2019'),
 apx(60, 'É sequestro ou cárcere privado qualificado: vítima ascendente e internação em casa de saúde.', 'CP, art. 148, § 1º, I e II'),
 ce('O crime de redução a condição análoga à de escravo pode se configurar pela submissão do trabalhador a jornada exaustiva, ainda que ele não seja impedido de ir e vir.', 'C', 'Jornada exaustiva e condições degradantes são formas autônomas do tipo.', 'CP, art. 149'),
]))

B.append(bloco(
'Domicílio, correspondência, segredos e dispositivo informático', 'media', 'CP, arts. 150 a 154-B',
'''Art. 150 - Entrar ou permanecer, clandestina ou astuciosamente, ou contra a vontade expressa ou tácita de quem de direito, em casa alheia ou em suas dependências: Pena - detenção, de um a três meses, ou multa.
§ 4º - A expressão "casa" compreende: I - qualquer compartimento habitado; II - aposento ocupado de habitação coletiva; III - compartimento não aberto ao público, onde alguém exerce profissão ou atividade.''',
'**Violação de domicílio**: **entrar** ou **permanecer** contra a vontade; é de **mera conduta**. **Casa** inclui quarto ocupado de hotel e **escritório** ou consultório fechado ao público; não inclui bar, hospedaria aberta ou casa de jogo. Qualificada: noite, lugar ermo, violência, arma ou duas ou mais pessoas. Não há crime na entrada amparada pela **Constituição** (art. 5º, XI): **flagrante**, desastre, socorro ou, **durante o dia**, ordem judicial. Seguem: violação de **correspondência** (151) e **comercial** (152), divulgação de **segredo** (153) e violação de **segredo profissional** (154). **Invasão de dispositivo** (154-A): **1 a 4 anos**, **com ou sem** conexão à internet; **2 a 5** se obtém comunicações privadas, segredos ou controle remoto. Ação por **representação**, salvo contra a **administração pública** ou concessionárias.',
['Casa inclui escritório fechado ao público.', 'Bar aberto não é casa.', 'Flagrante autoriza entrar a qualquer hora.', 'Invasão de dispositivo: em regra, representação.'],
'Fechado ao público e usado por alguém: é casa.',
['Tratar bar ou recepção aberta como casa.', 'Exigir mandado em situação de flagrante.', 'Exigir internet para a invasão de dispositivo.'],
[
 apx(61, 'Só o consultório, compartimento não aberto ao público, é casa para o Código.', 'CP, art. 150, §§ 4º e 5º'),
 ce('A invasão de dispositivo informático de uso alheio somente configura crime se o aparelho estiver conectado à rede de computadores.', 'E', 'A lei diz “conectado ou não à rede de computadores”.', 'CP, art. 154-A'),
 ce('Não constitui crime a entrada em casa alheia, a qualquer hora, quando algum crime está sendo ali praticado.', 'C', 'É causa que exclui o crime, em linha com a exceção constitucional do flagrante.', 'CP, art. 150, § 3º, II; CF, art. 5º, XI'),
]))

radar = {
 'baseadoEm': 'Edital PRF 2021 (crimes contra a pessoa), texto atual do Código Penal e questões de prova da PRF e de outras carreiras.',
 'peso': 'Muito alto e extenso: homicídio, feminicídio, lesão, omissão de socorro, honra e liberdade pessoal. Muitas mudanças de lei em 2024, 2025 e 2026.',
 'pegadinhasClassicas': [
  'Feminicídio agora é crime autônomo (art. 121-A), de 20 a 40 anos.',
  'Policial: parente consanguíneo até 3º grau; primo fica de fora.',
  'Homicídio privilegiado-qualificado não é hediondo.',
  'Induzimento ao suicídio se consuma sem lesão; menor de 14 morto é homicídio.',
  'Lesão doméstica contra a mulher: ação pública incondicionada.',
  'Retratação só em calúnia e difamação.',
  'Tráfico de pessoas se consuma sem a exploração.',
 ],
}

for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if '· PRF ·' in q['fonte']['texto'] else 1))

grava_aula(9, 'Crimes contra a pessoa',
 'Homicídio, feminicídio, suicídio, aborto, lesão corporal, perigo, honra, liberdade pessoal, domicílio e dispositivo informático, com as leis de 2024 a 2026.',
 'Edital PRF 2021, Direito Penal, item 6 (crimes contra a pessoa)', 190, radar, B)

C = [
 ('homicidio', 1, 'Quando o homicídio simples é hediondo?', 'Quando praticado em atividade típica de grupo de extermínio.'),
 ('homicidio', 2, 'Hipóteses do homicídio privilegiado?', 'Relevante valor social ou moral, ou domínio de violenta emoção logo após injusta provocação.'),
 ('homicidio', 2, 'Redução do homicídio privilegiado?', 'De 1/6 a 1/3.'),
 ('homicidio', 3, 'Quais qualificadoras do art. 121 são motivos?', 'Torpe (inclusive paga) e fútil.'),
 ('homicidio', 4, 'Parentes de policial alcançados pela qualificadora?', 'Cônjuge, companheiro e parente consanguíneo até o 3º grau, em razão da condição.'),
 ('homicidio', 4, 'Que arma de fogo qualifica o homicídio?', 'A de uso restrito ou proibido.'),
 ('homicidio', 5, 'Em qual homicídio cabe perdão judicial?', 'No culposo.'),
 ('femin', 6, 'Pena e artigo do feminicídio?', 'Art. 121-A, reclusão de 20 a 40 anos.'),
 ('femin', 6, 'O que é vicaricídio?', 'Matar descendente, ascendente, dependente ou pessoa sob guarda da mulher para fazê-la sofrer, puni-la ou controlá-la (art. 121-B).'),
 ('femin', 7, 'Suicídio consumado de menor de 14 induzido por alguém?', 'O agente responde por homicídio.'),
 ('femin', 8, 'Elementos do infanticídio?', 'Mãe, estado puerperal, próprio filho, durante o parto ou logo após.'),
 ('femin', 9, 'Hipóteses de aborto legal?', 'Risco de vida da gestante e gravidez resultante de estupro, por médico; anencefalia (ADPF 54).'),
 ('lesao', 10, 'Lesão grave (§ 1º)?', 'Incapacidade por mais de 30 dias, perigo de vida, debilidade permanente, aceleração de parto.'),
 ('lesao', 10, 'Lesão gravíssima (§ 2º)?', 'Incapacidade permanente para o trabalho, enfermidade incurável, perda ou inutilização, deformidade permanente, aborto.'),
 ('lesao', 11, 'Ação penal na lesão doméstica contra a mulher?', 'Pública incondicionada (Súmula 542 do STJ).'),
 ('lesao', 12, 'Aumentos da omissão de socorro?', 'Metade se resulta lesão grave; triplo se resulta morte.'),
 ('lesao', 12, 'Quem não responde pela rixa?', 'Quem entra só para separar.'),
 ('honra', 13, 'Calúnia x difamação x injúria?', 'Fato criminoso falso; fato desonroso; ofensa à dignidade sem fato.'),
 ('honra', 13, 'Exceção da verdade na difamação?', 'Só contra funcionário público, por ofensa ligada à função.'),
 ('honra', 14, 'Em quais crimes contra a honra cabe retratação?', 'Calúnia e difamação, antes da sentença.'),
 ('honra', 14, 'Pena quando o crime contra a honra é em rede social?', 'Em triplo.'),
 ('liberdade', 15, 'Perseguição exige o quê?', 'Reiteração; a ação depende de representação.'),
 ('liberdade', 15, 'Ameaça contra mulher por razões do sexo feminino?', 'Pena em dobro e ação pública incondicionada.'),
 ('liberdade', 16, 'Finalidades do tráfico de pessoas?', 'Remover órgãos, trabalho análogo a escravo, servidão, adoção ilegal ou exploração sexual.'),
 ('liberdade', 16, 'Sequestro é qualificado em quais casos?', 'Parentes ou maior de 60, internação, mais de 15 dias, menor de 18, fins libidinosos.'),
 ('liberdade', 17, 'Escritório fechado ao público é “casa”?', 'Sim.'),
 ('liberdade', 17, 'Ação penal na invasão de dispositivo?', 'Representação, salvo contra a administração pública ou concessionárias.'),
]
CARTOES = [(t, 9, b, p, r) for t, b, p, r in C]
TEMAS = [('homicidio', 'Homicídio'), ('femin', 'Feminicídio, suicídio, infanticídio e aborto'), ('lesao', 'Lesão e perigo'), ('honra', 'Crimes contra a honra'), ('liberdade', 'Liberdade pessoal e domicílio')]
