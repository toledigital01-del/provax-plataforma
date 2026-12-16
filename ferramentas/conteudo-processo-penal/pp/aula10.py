"""Aula 10 de Direito Processual Penal: busca e apreensão (edital PRF 2021, item 3.6).
Lido no Planalto em 16/12/2026: CPP (arts. 240 a 250) e Lei 13.869/2019, art. 22.
Conferido em 16/12/2026: STF Tema 280 (tese, portal do STF), Tema 977 (tese, andamento no portal do STF),
HC 208.240 (informativo do STF), RE 1.492.256 sobre fuga para dentro do imóvel (Informativo 884 do STJ),
STJ RHC 158.580 (ementa) e HC 877.943 (Informativo 818).
De memória, conferir se houver dúvida: ônus do Estado sobre o consentimento do morador, arma na boleia
como porte, Lei 8.906 art. 7º (escritório de advogado).
Questões de prova: apostila do dono (aula 02h), com a fonte impressa nela; comentários reescritos."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '

B.append(bloco(
'Busca e apreensão: para que serve e quem manda', 'alta', 'CPP, arts. 240 a 242',
'''CPP, art. 240. A busca será domiciliar ou pessoal.
§ 1º Proceder-se-á à busca domiciliar, quando fundadas razões a autorizarem, para:
a) prender criminosos;
b) apreender coisas achadas ou obtidas por meios criminosos;
c) apreender instrumentos de falsificação ou de contrafação e objetos falsificados ou contrafeitos;
d) apreender armas e munições, instrumentos utilizados na prática de crime ou destinados a fim delituoso;
e) descobrir objetos necessários à prova de infração ou à defesa do réu;
f) apreender cartas, abertas ou não, destinadas ao acusado ou em seu poder [...];
g) apreender pessoas vítimas de crimes;
h) colher qualquer elemento de convicção.

CPP, art. 242. A busca poderá ser determinada de ofício ou a requerimento de qualquer das partes.''',
'**Busca** é procurar; **apreensão** é ficar com o que se achou. Pode haver busca sem apreensão e apreensão sem busca (quando a pessoa entrega).\n\n**Para que serve:** É **meio de obtenção de prova** e também medida **cautelar**. Pode ser feita na **investigação** e no **processo**.\n\n**Duas espécies (art. 240):** **Domiciliar** e **pessoal**.\n\n**Quem determina a domiciliar:** Só o **juiz** (a casa é protegida pela Constituição). Delegado, Ministério Público e **CPI não podem**. A busca pode ser pedida pelas partes, **inclusive pela defesa**, para achar o que prove a inocência.\n\n**Atenção:** O art. 242 e o art. 241 são antigos. Onde o texto sugere que a autoridade policial poderia entrar numa casa por conta própria, **prevalece a Constituição**: sem mandado, só nas exceções do próximo tópico.',
['Busca é domiciliar ou pessoal.', 'Busca domiciliar: só por ordem do juiz.', 'A defesa também pode pedir.', 'Vale como prova e como cautelar, em qualquer fase.'],
'CASA só abre com JUIZ, salvo exceção da Constituição.',
['Dizer que CPI ou delegado expede mandado de busca domiciliar.', 'Dizer que só a acusação pode requerer a busca.', 'Dizer que a carta fechada não pode ser apreendida pelo texto do art. 240.'],
[
 me('Em relação à busca e apreensão, assinale a opção correta.', ['Admite-se a busca domiciliar para apreender cartas destinadas ao acusado, desde que já abertas.', 'Admite-se a busca domiciliar ordenada por CPI.', 'No curso da busca domiciliar, a busca pessoal depende de mandado próprio.', 'A busca domiciliar deve ser feita obrigatoriamente durante o dia, mesmo com consentimento do morador.', 'Havendo fundadas razões, cabe a busca domiciliar necessária à defesa do réu.'], 'E', 'É o art. 240, § 1º, "e". As demais contrariam a alínea "f", a reserva de juiz e os arts. 244 e 245.', 'CPP, arts. 240, 244 e 245', P + 'DPE-AC · Defensor · 2024 (adaptada)'),
 ce('A busca pode ser requerida pela defesa do réu, para descobrir objetos necessários à comprovação da tese defensiva.', 'C', 'Arts. 240, § 1º, "e", e 242.', 'CPP, arts. 240 e 242', P + 'TJ-ES · Analista · 2023 (adaptada)'),
 ce('As buscas e apreensões são consideradas não só meios de prova, mas também providências acautelatórias, podendo ocorrer em qualquer fase da persecução penal.', 'C', 'Várias finalidades do art. 240, § 1º, são cautelares.', 'CPP, art. 240', P + 'PC-BA · Delegado · 2013 (adaptada)'),
 ce('Em regra, a busca e a apreensão dispensam autorização judicial e não podem ocorrer no período noturno.', 'E', 'A domiciliar exige ordem judicial, e pode ocorrer à noite com consentimento do morador.', 'CPP, arts. 241 e 245', P + 'TJ-ES · Analista · 2023 (adaptada)'),
 ce('A comissão parlamentar de inquérito pode expedir mandado de busca domiciliar.', 'E', 'A busca domiciliar é reservada ao juiz.', 'CF, art. 5º, XI'),
]))

B.append(bloco(
'A casa: o que é, horário e abuso de autoridade', 'alta', 'CF, art. 5º, XI; CPP, arts. 245 e 246; Lei 13.869, art. 22',
'''CF, art. 5º, XI: a casa é asilo inviolável do indivíduo, ninguém nela podendo penetrar sem consentimento do morador, salvo em caso de flagrante delito ou desastre, ou para prestar socorro, ou, durante o dia, por determinação judicial.

CPP, art. 246. Aplicar-se-á também o disposto no artigo anterior, quando se tiver de proceder a busca em compartimento habitado ou em aposento ocupado de habitação coletiva ou em compartimento não aberto ao público, onde alguém exercer profissão ou atividade.

Lei 13.869/2019, art. 22, § 1º, III: [incorre na mesma pena quem] cumpre mandado de busca e apreensão domiciliar após as 21h (vinte e uma horas) ou antes das 5h (cinco horas).''',
'**"Casa" é mais do que a residência:**\n- moradia, mesmo improvisada;\n- **quarto de hotel ou pensão ocupado**;\n- **local de trabalho fechado ao público** (escritório, consultório, a parte interna da loja).\n\n**Não são casa:** A parte **aberta ao público** de um comércio, o imóvel **abandonado** sem sinal de moradia e o **veículo** comum.\n\n**Entrar a qualquer hora (sem mandado):** **flagrante**, **desastre** ou **socorro**. Ou com o **consentimento** do morador.\n\n**Com mandado:** Só **durante o dia**, salvo se o morador consentir à noite. A diligência começada de dia pode **prosseguir** depois de escurecer.\n\n**Abuso de autoridade (art. 22):** Cumprir o mandado **depois das 21h ou antes das 5h** é crime, presente a finalidade específica da Lei 13.869. Esse intervalo define o **crime**; não autoriza, por si só, concluir que todo o resto é "dia".',
['Casa inclui quarto de hotel ocupado e local de trabalho fechado ao público.', 'Mandado: de dia, salvo consentimento.', 'Flagrante, desastre e socorro: qualquer hora.', 'Crime de abuso: entre 21h e 5h.'],
'FLAGRANTE, DESASTRE e SOCORRO não olham o relógio.',
['Dizer que o mandado judicial pode ser cumprido à noite sem consentimento.', 'Dizer que o local de trabalho nunca é protegido como casa.', 'Trocar o intervalo de 21h às 5h.'],
[
 ce('O quarto de hotel ocupado recebe a proteção constitucional dada à casa.', 'C', 'É aposento ocupado de habitação coletiva (art. 246).', 'CPP, art. 246; CF, art. 5º, XI'),
 ce('O compartimento não aberto ao público onde alguém exerce profissão está sujeito às regras da busca domiciliar.', 'C', 'Texto do art. 246.', 'CPP, art. 246'),
 ce('Com mandado judicial, o policial pode ingressar na residência a qualquer hora, ainda que sem consentimento do morador.', 'E', 'A ordem judicial se cumpre durante o dia.', 'CF, art. 5º, XI'),
 ce('Em caso de desastre ou para prestar socorro, o ingresso na casa é permitido mesmo à noite e sem mandado.', 'C', 'Exceções da Constituição.', 'CF, art. 5º, XI'),
 ce('Cumprir mandado de busca domiciliar às 22h, presente a finalidade específica da lei, configura crime de abuso de autoridade.', 'C', 'Depois das 21h.', 'Lei 13.869/2019, art. 22, § 1º, III'),
 ce('Em caso de resistência do morador, permite-se o uso da força na busca iniciada de dia e continuada à noite, com exibição do mandado e presença de duas testemunhas.', 'C', 'Art. 245, caput e §§ 3º e 7º.', 'CPP, art. 245', P + 'TJDFT · Oficial de Justiça · 2015 (adaptada)'),
]))

B.append(bloco(
'Entrar sem mandado: fundadas razões, fuga e consentimento', 'alta', 'STF, Tema 280; RE 1.492.256',
'''STF, Tema 280: A entrada forçada em domicílio sem mandado judicial só é lícita, mesmo em período noturno, quando amparada em fundadas razões, devidamente justificadas a posteriori, que indiquem que dentro da casa ocorre situação de flagrante delito, sob pena de responsabilidade disciplinar, civil e penal do agente ou da autoridade, e de nulidade dos atos praticados.''',
'**A regra de ouro (Tema 280):** Para entrar sem mandado, é preciso ter **antes** fundadas razões de que há **flagrante lá dentro**. Achar a droga depois **não** legaliza a entrada.\n\n**Justificar depois:** Você registra, no boletim, o que **viu e sabia antes** de entrar.\n\n**O que pesa:**\n- **denúncia anônima sozinha** é pouco: confirme antes;\n- **fuga para dentro de casa** ao ver a polícia: o **STF** (Plenário, RE 1.492.256) entendeu que evidencia fundadas razões, e o **STJ** passou a seguir. Este ponto **mudou** há pouco; apostilas antigas dizem o contrário.\n\n**Consentimento do morador:** Autoriza a entrada, mas precisa ser **livre**. Cabe ao **Estado provar** que houve, por isso se recomenda registrar por **escrito**, **áudio ou vídeo**, com testemunhas.\n\n**Crimes permanentes** (guardar droga ou arma, cativeiro): o flagrante **dura** enquanto a conduta dura, mas as **fundadas razões continuam necessárias**.',
['Fundadas razões antes de entrar, justificadas depois.', 'O resultado não convalida a entrada.', 'Fuga para o interior: fundadas razões para o STF.', 'Consentimento deve ser livre e provado pelo Estado.'],
'RAZÃO antes, REGISTRO depois.',
['Dizer que encontrar o objeto ilícito torna lícita a entrada.', 'Dizer que o Tema 280 só permite a entrada de dia.', 'Dizer que o crime permanente dispensa fundadas razões.'],
[
 ce('A entrada forçada em domicílio sem mandado é lícita, mesmo à noite, caso esteja ocorrendo dentro da casa situação de flagrante delito nas modalidades próprio, impróprio ou ficto.', 'C', 'A Constituição autoriza a entrada em flagrante a qualquer hora, e a banca não restringiu a modalidade.', 'CF, art. 5º, XI', P + 'PRF · Policial Rodoviário Federal · 2019 (adaptada)'),
 ce('Segundo o STF, a entrada sem mandado se legitima pela apreensão de drogas no interior da casa, ainda que não houvesse fundadas razões antes do ingresso.', 'E', 'As fundadas razões são anteriores; o resultado não convalida.', 'STF, Tema 280'),
 ce('As fundadas razões para o ingresso sem mandado devem ser justificadas posteriormente.', 'C', 'É a tese do Tema 280.', 'STF, Tema 280'),
 ce('Para o STF, a fuga para o interior do imóvel ao perceber a aproximação de policiais em patrulhamento evidencia fundadas razões para a busca domiciliar.', 'C', 'É o entendimento do Plenário, hoje seguido pelo STJ.', 'STF, RE 1.492.256'),
 ce('No crime permanente, o policial pode entrar na casa de qualquer suspeito, sem necessidade de fundadas razões.', 'E', 'O flagrante se prolonga, mas é preciso ter elementos de que ele existe.', 'STF, Tema 280'),
]))

B.append(bloco(
'O mandado e como cumprir', 'media', 'CPP, arts. 243, 245, 247 e 248',
'''CPP, art. 243. O mandado de busca deverá:
I - indicar, o mais precisamente possível, a casa em que será realizada a diligência e o nome do respectivo proprietário ou morador; ou, no caso de busca pessoal, o nome da pessoa que terá de sofrê-la ou os sinais que a identifiquem;
II - mencionar o motivo e os fins da diligência;
III - ser subscrito pelo escrivão e assinado pela autoridade que o fizer expedir.

CPP, art. 245, § 7º. Finda a diligência, os executores lavrarão auto circunstanciado, assinando-o com duas testemunhas presenciais, sem prejuízo do disposto no § 4º.''',
'**O mandado precisa ter:**\n1. **onde** (a casa e o morador) ou **quem** (a pessoa);\n2. **por que** e **para quê**;\n3. assinatura do **juiz** e subscrição do **escrivão**.\n\nMandado **genérico** ou "coletivo", sem indicar o local, não serve.\n\n**Passo a passo (art. 245):**\n1. **mostrar e ler** o mandado;\n2. intimar a **abrir a porta**;\n3. desobedeceu: **arrombar**; resistiu dentro: força **contra coisas**;\n4. **morador ausente:** chamar um **vizinho**;\n5. coisa determinada: o morador é intimado a **mostrá-la**;\n6. achou: **apreende** e guarda;\n7. **auto circunstanciado** com **duas testemunhas**.\n\n**Se a própria autoridade fizer a busca**, declara antes quem é e o que procura.\n\n**Moleste o mínimo** (art. 248). Não achou nada? Os motivos são comunicados a quem sofreu a busca, **se pedir** (art. 247).',
['Mandado: onde, por quê, quem assina.', 'Mostrar, ler e intimar antes de entrar.', 'Ausente o morador, intima-se vizinho.', 'Auto com duas testemunhas.'],
'MOSTRA, LÊ, PEDE; só então FORÇA.',
['Dizer que o mandado dispensa o motivo e os fins.', 'Dizer que sem o morador a busca não pode ser feita.', 'Dizer que o auto é assinado só pelos policiais.'],
[
 ce('No mandado de busca são imprescindíveis apenas a indicação precisa do local da diligência e a assinatura da autoridade que o expedir.', 'E', 'Também são exigidos o motivo e os fins e a subscrição do escrivão.', 'CPP, art. 243', P + 'PF · Escrivão · 2018 (adaptada)'),
 me('Sobre a busca domiciliar, à luz do CPP e da jurisprudência do STJ, assinale a opção correta.', ['O CPP não exige que o mandado indique a casa e o nome do morador.', 'Pode-se negar à defesa o acesso à íntegra dos dados obtidos no cumprimento do mandado.', 'É nula a busca sem mandado em imóvel sem sinais de habitação, havendo fundada suspeita de crime permanente.', 'É inválida a autorização dada por quem, embora já não seja sócio, continua agindo como representante da empresa.', 'Não há exigência legal de que o mandado detalhe o tipo de documento a ser apreendido, ainda que sigiloso.'], 'E', 'Imóvel abandonado não tem proteção de domicílio, e vale a autorização de quem aparenta representar a empresa.', 'CPP, art. 243', P + 'MPE-AM · Promotor · 2023 (adaptada)'),
 ce('Ausente o morador, será intimado a assistir à diligência qualquer vizinho, se houver e estiver presente.', 'C', 'Art. 245, § 4º.', 'CPP, art. 245, § 4º'),
 ce('Finda a diligência, lavra-se auto circunstanciado, assinado com duas testemunhas presenciais.', 'C', 'Art. 245, § 7º.', 'CPP, art. 245, § 7º'),
 ce('Antes de entrar, os executores devem mostrar e ler o mandado ao morador ou a quem o represente.', 'C', 'Art. 245, caput.', 'CPP, art. 245'),
 ce('Havendo desobediência do morador, a diligência deve ser suspensa até nova ordem judicial.', 'E', 'A porta é arrombada e a entrada, forçada.', 'CPP, art. 245, § 2º'),
]))

B.append(bloco(
'Busca pessoal: quando pode revistar', 'alta', 'CPP, arts. 240, § 2º, e 244',
'''CPP, art. 240, § 2º. Proceder-se-á à busca pessoal quando houver fundada suspeita de que alguém oculte consigo arma proibida ou objetos mencionados nas letras b a f e letra h do parágrafo anterior.

CPP, art. 244. A busca pessoal independerá de mandado, no caso de prisão ou quando houver fundada suspeita de que a pessoa esteja na posse de arma proibida ou de objetos ou papéis que constituam corpo de delito, ou quando a medida for determinada no curso de busca domiciliar.''',
'É o ponto mais importante para quem vai trabalhar na rodovia.\n\n**Sem mandado, em três casos (art. 244):**\n1. na **prisão**;\n2. com **fundada suspeita** de **arma proibida** ou de objetos ou papéis que sejam **corpo de delito**;\n3. durante uma **busca domiciliar**.\n\n**Fundada suspeita é objetiva:** Precisa ser um fato que se possa **descrever** e que aponte para **arma ou prova de crime**. "Achei estranho" não descreve nada.\n\n**Não é rotina:** A busca pessoal do CPP não serve para "ver se tem alguma coisa".\n\n**Na bagagem e na mochila** que a pessoa leva, a lógica é a mesma.\n\n**Não confunda:** A **fiscalização de trânsito** (documentos, equipamentos obrigatórios, estado do veículo) é atividade **administrativa**, do CTB. Ela **não** dá, sozinha, direito de revistar a pessoa ou o porta-malas atrás de crime.',
['Sem mandado: prisão, fundada suspeita ou busca domiciliar.', 'A suspeita é de arma proibida ou corpo de delito.', 'Precisa ser descrita com fatos.', 'Fiscalização de trânsito não é busca penal.'],
'PRISÃO, SUSPEITA ou BUSCA na casa.',
['Dizer que a busca pessoal sempre exige mandado.', 'Dizer que pode ser feita de rotina, sem suspeita.', 'Dizer que no curso da busca domiciliar é preciso novo mandado.'],
[
 ce('A busca pessoal independe de mandado quando houver fundada suspeita de que a pessoa esteja na posse de arma proibida ou de objetos que constituam corpo de delito.', 'C', 'Art. 244.', 'CPP, art. 244'),
 me('Acerca das provas no processo penal, assinale a opção correta.', ['O depoimento do policial tem especial valor probatório, pela fé pública.', 'O amigo íntimo da vítima é dispensado do compromisso de dizer a verdade.', 'A busca pessoal exige, além da fundada suspeita, vínculo com arma ou objetos que constituam corpo de delito, não se admitindo buscas meramente exploratórias ou preventivas.', 'O reconhecimento fotográfico dispensa formalidades e pode ser o fundamento exclusivo da condenação.', 'No plenário do Júri pode ser lido documento novo, apresentado na hora.'], 'C', 'É a orientação do STJ no RHC 158.580.', 'CPP, art. 244; STJ, RHC 158.580', P + 'TJDFT · Juiz · 2023 (adaptada)'),
 ce('Durante o cumprimento de mandado de busca domiciliar, a busca pessoal em quem está no imóvel, havendo fundada suspeita de ocultação do objeto procurado, depende de ordem judicial específica.', 'E', 'Independe de mandado.', 'CPP, art. 244'),
 ce('A busca pessoal independe de mandado no caso de prisão.', 'C', 'Art. 244.', 'CPP, art. 244'),
 ce('A fiscalização de rotina dos documentos do veículo autoriza, por si só, a revista pessoal dos ocupantes em busca de crimes.', 'E', 'A revista exige fundada suspeita.', 'CPP, art. 244'),
]))

B.append(bloco(
'O que os tribunais aceitam como fundada suspeita', 'alta', 'STJ, RHC 158.580 e HC 877.943; STF, HC 208.240',
'''STF, HC 208.240, tese: A busca pessoal, independente de mandado judicial, deve estar fundada em elementos indiciários objetivos de que a pessoa esteja na posse de arma proibida ou de objetos ou papéis que constituam corpo de delito, não sendo lícita a realização da medida com base na raça, sexo, orientação sexual, cor da pele ou aparência física.''',
'**Não bastam, sozinhos (STJ, RHC 158.580):**\n- **denúncia anônima** ou informação sem fonte;\n- **"tirocínio policial"**, intuição;\n- **"atitude suspeita"** ou **nervosismo** sem descrição concreta.\n\n**Nunca (STF, HC 208.240):** Revista motivada por **raça, sexo, orientação sexual, cor da pele ou aparência**.\n\n**Pode justificar (STJ, HC 877.943):** **Fugir correndo** de repente ao ver a viatura autoriza a busca pessoal, mas cabe ao **Estado provar** que a fuga aconteceu.\n\n**Achar não conserta:** Se não havia fundada suspeita **antes**, o que for encontrado é **prova ilícita**.\n\n**No boletim, escreva o fato:** O que viu, ouviu ou sentiu o cheiro, onde, quando e por que isso apontava para arma ou crime.',
['Intuição e denúncia anônima sozinhas não bastam.', 'Vedada a revista por cor, raça, sexo ou aparência.', 'Fuga ao avistar a polícia pode justificar.', 'Sem suspeita prévia, a prova é ilícita.'],
'DESCREVA o fato, não a IMPRESSÃO.',
['Dizer que o nervosismo, por si só, autoriza a revista.', 'Dizer que a apreensão posterior legaliza a abordagem.', 'Dizer que a aparência pode ser o motivo da busca.'],
[
 ce('Segundo o STJ, a intuição baseada apenas no tirocínio policial é suficiente para a busca pessoal.', 'E', 'São exigidos elementos objetivos e concretos.', 'STJ, RHC 158.580'),
 ce('Para o STF, é ilícita a busca pessoal motivada pela cor da pele ou pela aparência física.', 'C', 'É a tese do HC 208.240.', 'STF, HC 208.240'),
 ce('A apreensão de droga na revista torna lícita a busca pessoal feita sem fundada suspeita.', 'E', 'A suspeita tem de existir antes.', 'CPP, art. 244; STJ, RHC 158.580'),
 ce('Para o STJ, fugir correndo repentinamente ao avistar uma guarnição policial pode configurar fundada suspeita para a busca pessoal.', 'C', 'É o entendimento da Terceira Seção, com ônus da prova do Estado.', 'STJ, HC 877.943'),
 ce('Denúncia anônima, sem qualquer outro elemento, autoriza a busca pessoal.', 'E', 'Sozinha, não preenche a fundada suspeita.', 'STJ, RHC 158.580'),
 ce('A classificação de uma reação como nervosa, sem descrição concreta, não preenche o padrão de fundada suspeita.', 'C', 'É o que decidiu o STJ.', 'STJ, RHC 158.580'),
]))

B.append(bloco(
'Veículo, busca em mulher e perseguição em outro território', 'alta', 'CPP, arts. 249 e 250',
'''CPP, art. 249. A busca em mulher será feita por outra mulher, se não importar retardamento ou prejuízo da diligência.

CPP, art. 250. A autoridade ou seus agentes poderão penetrar no território de jurisdição alheia, ainda que de outro Estado, quando, para o fim de apreensão, forem no seguimento de pessoa ou coisa, devendo apresentar-se à competente autoridade local, antes da diligência ou após, conforme a urgência desta.''',
'**Veículo:** A **busca veicular** segue a regra da **busca pessoal**: basta a **fundada suspeita**, sem mandado.\n**Exceção:** veículo que **serve de moradia** (motor-home, barco-casa) é protegido como casa.\n\n**Boleia do caminhão:** Não é casa para o porte de arma: arma guardada na cabine, sem autorização, é **porte** ilegal, e não posse.\n\n**Mulher (art. 249):** Revistada **por outra mulher**, **salvo** se isso atrasar ou prejudicar a diligência.\n\n**Perseguição (art. 250):** A polícia pode entrar em **outro território**, até de **outro Estado**, **seguindo** a pessoa ou coisa, e se apresenta à autoridade local **antes ou depois**, conforme a urgência.\n\n**"Em seguimento" é:**\n- seguir **sem interrupção**, mesmo perdendo de vista; ou\n- saber, por informação confiável ou indícios, que está sendo levada em certa direção e **ir ao encalço**.\n\nAs autoridades locais podem pedir prova da legitimidade, **sem frustrar** a diligência.',
['Veículo segue a busca pessoal, salvo se for moradia.', 'Mulher revista mulher, se não atrasar.', 'Pode entrar em outro Estado em seguimento.', 'Apresenta-se antes ou depois, conforme a urgência.'],
'Mulher por MULHER, sem ATRASAR.',
['Dizer que a busca em mulher só pode ser feita por mulher, em qualquer caso.', 'Dizer que é preciso autorização prévia da autoridade do outro Estado.', 'Dizer que toda busca em veículo exige mandado.'],
[
 ce('Na busca pessoal no curso de busca domiciliar, a ausência de policial mulher não impede a revista de moradora suspeita, se a espera retardar a diligência.', 'C', 'Arts. 244 e 249.', 'CPP, arts. 244 e 249', P + 'PF · Escrivão · 2013 (adaptada)'),
 ce('A busca em mulher será feita obrigatoriamente por outra mulher, ainda que isso retarde a diligência.', 'E', 'A regra cede se houver retardamento ou prejuízo.', 'CPP, art. 249'),
 ce('A busca em veículo usado apenas como meio de transporte pode ser feita sem mandado, havendo fundada suspeita.', 'C', 'Segue a regra da busca pessoal.', 'CPP, art. 244'),
 ce('Em seguimento de coisa a ser apreendida, os agentes podem ingressar em outro Estado, apresentando-se à autoridade local antes ou depois, conforme a urgência.', 'C', 'Art. 250.', 'CPP, art. 250'),
 ce('A perseguição deixa de ser "em seguimento" se os agentes perderem a pessoa de vista por um momento.', 'E', 'Basta seguir sem interrupção, ainda que a percam de vista.', 'CPP, art. 250, § 1º, "a"'),
 ce('Para o ingresso em outro Estado em perseguição, exige-se autorização prévia do juiz do local.', 'E', 'O art. 250 não exige.', 'CPP, art. 250'),
]))

B.append(bloco(
'Celular apreendido e escritório de advogado', 'alta', 'STF, Tema 977; CPP, art. 243, § 2º',
'''STF, Tema 977, tese 1: A mera apreensão do aparelho celular, nos termos do art. 6º do CPP ou em flagrante delito, não está sujeita à reserva de jurisdição. [...] 1.2. Em se tratando de aparelho celular apreendido na forma do art. 6º do CPP ou por ocasião da prisão em flagrante, o acesso aos respectivos dados será condicionado ao consentimento expresso e livre do titular dos dados ou de prévia decisão judicial [...].

CPP, art. 243, § 2º. Não será permitida a apreensão de documento em poder do defensor do acusado, salvo quando constituir elemento do corpo de delito.''',
'**Apreender o celular** não precisa de juiz (flagrante ou art. 6º). **Abrir o conteúdo** precisa.\n\n**Tema 977 (junho de 2025):**\n- preso em **flagrante** ou celular apreendido na investigação: acesso aos dados só com **consentimento expresso e livre** do dono ou **ordem judicial**;\n- celular **achado por acaso** (esquecido, abandonado): pode acessar **só** para saber a **autoria** ou de **quem é**, justificando depois;\n- a polícia pode **preservar** os dados enquanto pede a ordem.\n\nA tese vale **dali para frente**.\n\n**Na abordagem:** Não mexa no celular do preso "só para dar uma olhada". Preserve e peça a ordem.\n\n**Advogado:** Documento em poder do **defensor** não se apreende, **salvo** se for o **corpo do delito** (art. 243, § 2º). Busca em escritório de advocacia exige motivo ligado a crime do próprio advogado, decisão específica e acompanhamento da **OAB** (Lei 8.906, art. 7º).',
['Apreender: sem juiz. Acessar: consentimento ou juiz.', 'Celular achado por acaso: acesso limitado à autoria ou ao dono.', 'Preservar os dados é permitido.', 'Documento com o defensor: só se for corpo de delito.'],
'PEGAR pode; ABRIR, só com SIM ou JUIZ.',
['Dizer que o flagrante autoriza o acesso às mensagens.', 'Dizer que a apreensão do celular depende de ordem judicial.', 'Dizer que documento com o defensor nunca pode ser apreendido.'],
[
 ce('Segundo o STF, a apreensão de telefone celular em flagrante não depende de prévia ordem judicial.', 'C', 'É a tese 1 do Tema 977.', 'STF, Tema 977'),
 ce('Preso o suspeito em flagrante, o policial pode acessar livremente as mensagens do celular apreendido.', 'E', 'Exige consentimento expresso e livre ou decisão judicial.', 'STF, Tema 977'),
 ce('No encontro fortuito de um celular, o acesso para identificar o autor do fato ou o dono do aparelho não depende de ordem judicial, desde que justificado depois.', 'C', 'É a tese 1.1.', 'STF, Tema 977'),
 ce('A autoridade policial pode adotar providências para preservar os dados do celular antes da autorização judicial.', 'C', 'É a tese 2.', 'STF, Tema 977'),
 ce('Não se permite a apreensão de documento em poder do defensor do acusado, salvo quando constituir elemento do corpo de delito.', 'C', 'Art. 243, § 2º.', 'CPP, art. 243, § 2º'),
]))

grava_aula(10, 'Busca e apreensão',
 'A busca domiciliar e a pessoal: quem manda, o que é casa, quando entrar sem mandado, a fundada suspeita na abordagem, o veículo e o celular apreendido.',
 'Direito Processual Penal, item 3.6 (busca e apreensão) (edital PRF/Cebraspe 2021).', 100,
 {'baseadoEm': 'Programa do edital, texto da Constituição, do CPP e da Lei 13.869 lidos no Planalto, jurisprudência do STF e do STJ e questões do Cebraspe e de outras provas.',
  'peso': 'É um dos temas mais ligados ao trabalho da PRF: busca pessoal e veicular e entrada em casa. Avaliação do curso, não estatística oficial.',
  'pegadinhasClassicas': ['Dizer que o mandado se cumpre à noite sem consentimento.', 'Dizer que o resultado da busca legaliza a abordagem.', 'Dizer que intuição policial é fundada suspeita.', 'Dizer que o flagrante autoriza abrir o celular.', 'Dizer que a busca em mulher só pode ser feita por mulher, sempre.']},
 B)
