import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *
from aula04 import ap

M8 = json.load(open(pathlib.Path(__file__).parent.parent / 'penal-m8.json', encoding='utf-8'))
PRF = 'CESPE/Cebraspe · PRF · Policial Rodoviário Federal · '
CF = 'CESPE/Cebraspe · PRF · Curso de Formação · '

B = []

B.append(bloco(
'Culpabilidade: conceito, teorias e elementos', 'alta', 'CP, arts. 21, 22, 26 a 28',
'''Art. 21 - O desconhecimento da lei é inescusável. O erro sobre a ilicitude do fato, se inevitável, isenta de pena; se evitável, poderá diminuí-la de um sexto a um terço.
Art. 22 - Se o fato é cometido sob coação irresistível ou em estrita obediência a ordem, não manifestamente ilegal, de superior hierárquico, só é punível o autor da coação ou da ordem.''',
'**Culpabilidade** é o **juízo de reprovação** sobre quem praticou um fato típico e ilícito **podendo agir de outro modo**. Na teoria **tripartida**, é o terceiro elemento do crime. Evoluiu assim: **psicológica** (dolo e culpa estavam nela); **psicológico-normativa** (soma a exigibilidade de conduta diversa); e **normativa pura**, ligada ao **finalismo**, em que dolo e culpa vão para o **fato típico**. Na normativa pura, sobram **três elementos**: **imputabilidade**, **potencial consciência da ilicitude** e **exigibilidade de conduta diversa**. Faltando qualquer um, o agente é **isento de pena**. Quando o Código diz “é isento de pena”, em regra trata de culpabilidade; “não há crime”, de ilicitude.',
['Culpabilidade é reprovação.', 'Teoria normativa pura: dolo e culpa estão no fato típico.', 'Elementos: imputabilidade, potencial consciência da ilicitude e exigibilidade de conduta diversa.', 'Faltou um elemento: isento de pena.'],
'IPE: Imputabilidade, Potencial consciência, Exigibilidade.',
['Colocar dolo e culpa como elementos da culpabilidade no finalismo.', 'Exigir consciência atual da ilicitude (basta a potencial).', 'Confundir isenção de pena com exclusão da ilicitude.'],
[
 ap(M8[1], 'A culpabilidade é o juízo de reprovabilidade. As outras alternativas tratam de conduta, vítima, injusto e ilicitude.', 'CP, arts. 21, 22 e 26'),
 ce('Para a teoria normativa pura da culpabilidade, o dolo e a culpa são elementos da culpabilidade.', 'E', 'No finalismo, dolo e culpa passam ao fato típico. A culpabilidade fica só com elementos normativos.', 'Teoria do crime'),
 ce('São elementos da culpabilidade a imputabilidade, a potencial consciência da ilicitude e a exigibilidade de conduta diversa.', 'C', 'São os três elementos da teoria normativa pura.', 'CP, arts. 21, 22 e 26'),
]))

B.append(bloco(
'Imputabilidade: critérios e menoridade', 'alta', 'CF, art. 228; CP, art. 27',
'''Art. 27 - Os menores de 18 (dezoito) anos são penalmente inimputáveis, ficando sujeitos às normas estabelecidas na legislação especial.''',
'**Imputabilidade** é a capacidade de **entender** o caráter ilícito do fato **e** de **determinar-se** de acordo com esse entendimento. Há três critérios: **biológico** (basta a condição da pessoa), **psicológico** (basta a incapacidade no momento) e **biopsicológico** (exige a causa **e** o efeito). Para a **menoridade**, vale o **biológico**: menor de 18 é inimputável, ainda que entenda tudo, e responde por **ato infracional** pelo **ECA**. A idade se mede no **tempo da ação ou omissão** (art. 4º); em **crime permanente**, quem completa 18 anos enquanto o crime dura responde penalmente. A menoridade se prova por **documento hábil** (**Súmula 74 do STJ**). A maioridade posterior **não** encerra a apuração do ato infracional nem a medida socioeducativa, até os **21 anos** (**Súmula 605 do STJ**).',
['Capacidade de entender e de se determinar.', 'Menoridade: critério biológico.', 'Idade no momento da conduta.', 'Súmulas 74 e 605 do STJ.'],
'Menor: basta a certidão. Doente: precisa da perícia.',
['Aplicar o critério biopsicológico à menoridade.', 'Olhar a idade na data do resultado.', 'Dizer que a emancipação civil torna o menor imputável.'],
[
 ap(M8[2], 'Para a menoridade o critério é o biológico. O biopsicológico vale para doença mental.', 'CP, arts. 26 e 27'),
 ap(M8[5], 'É a definição do art. 26, lida pelo lado positivo: entender e determinar-se.', 'CP, art. 26'),
 ce('Considere que um adolescente atire em alguém na véspera de completar dezoito anos e que a vítima morra uma semana depois. Nessa situação, ele responderá penalmente pelo homicídio, porque o resultado ocorreu quando já era maior.', 'E', 'O tempo do crime é o da ação. Na ação ele era inimputável.', 'CP, arts. 4º e 27'),
 ce('Para efeitos penais, o reconhecimento da menoridade do réu requer prova por documento hábil.', 'C', 'É o texto da súmula.', 'Súmula 74 do STJ'),
]))

B.append(bloco(
'Doença mental, semi-imputabilidade e medida de segurança', 'alta', 'CP, art. 26',
'''Art. 26 - É isento de pena o agente que, por doença mental ou desenvolvimento mental incompleto ou retardado, era, ao tempo da ação ou da omissão, inteiramente incapaz de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.
Parágrafo único - A pena pode ser reduzida de um a dois terços, se o agente, em virtude de perturbação de saúde mental ou por desenvolvimento mental incompleto ou retardado não era inteiramente capaz de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.''',
'Aqui o critério é **biopsicológico**: precisa da **causa** (doença ou desenvolvimento mental incompleto ou retardado), do **efeito** (incapacidade **inteira** de entender **ou** de se determinar) e do **momento** (ao tempo da conduta). O inimputável recebe **absolvição imprópria**, com **medida de segurança** (arts. 96 a 99). O **semi-imputável** (parágrafo único) é **condenado**, com pena **reduzida de 1/3 a 2/3**, que o juiz pode **substituir** por medida de segurança se houver necessidade de tratamento (art. 98). O **STJ** limita a duração da medida de segurança ao **máximo da pena em abstrato** do crime (**Súmula 527**). Na **Lei de Drogas**, há regra própria para dependência ou efeito de droga por caso fortuito ou força maior (arts. 45 e 46 da Lei nº 11.343/2006).',
['Causa + efeito + momento.', 'Inimputável: absolvição imprópria e medida de segurança.', 'Semi-imputável: condenação com redução de 1/3 a 2/3.', 'Súmula 527: limite é a pena máxima em abstrato.'],
'Inteiramente incapaz: isento. Não inteiramente capaz: reduz.',
['Isentar de pena o semi-imputável.', 'Bastar o diagnóstico, sem ver a capacidade no momento.', 'Dizer que a medida de segurança não tem limite, segundo o STJ.'],
[
 ap(M8[3], 'Doença mental sozinha não basta: é preciso a incapacidade ao tempo do fato.', 'CP, art. 26'),
 ce('O agente que, por perturbação de saúde mental, não era inteiramente capaz de entender o caráter ilícito do fato é isento de pena.', 'E', 'É semi-imputabilidade: há condenação e a pena pode ser reduzida de um a dois terços.', 'CP, art. 26, parágrafo único'),
 ce('Segundo o STJ, o tempo de duração da medida de segurança não deve ultrapassar o limite máximo da pena abstratamente cominada ao delito praticado.', 'C', 'É o texto da súmula.', 'Súmula 527 do STJ'),
]))

B.append(bloco(
'Emoção, paixão e embriaguez voluntária ou culposa', 'alta', 'CP, art. 28, I e II',
'''Art. 28 - Não excluem a imputabilidade penal:
I - a emoção ou a paixão;
II - a embriaguez, voluntária ou culposa, pelo álcool ou substância de efeitos análogos.''',
'**Emoção** e **paixão** **não excluem** a imputabilidade. A emoção pode, em certos casos, **reduzir** a pena: é **atenuante** quando se age sob influência de violenta emoção provocada por ato injusto da vítima (art. 65, III, c) e é **privilégio** no homicídio e na lesão quando se age **sob o domínio** de violenta emoção, **logo em seguida** a injusta provocação. A **embriaguez voluntária** (quis beber) ou **culposa** (bebeu demais por descuido) **também não exclui**, mesmo **completa**. A explicação é a **actio libera in causa**: a pessoa era livre quando decidiu beber, e a análise da capacidade recua para esse momento.',
['Emoção e paixão nunca excluem.', 'Embriaguez voluntária ou culposa não exclui, mesmo completa.', 'Actio libera in causa.', 'Violenta emoção pode atenuar ou privilegiar.'],
'Bebeu porque quis, responde.',
['Isentar o embriagado voluntário que ficou totalmente incapaz.', 'Dar redução de pena para embriaguez culposa.', 'Tratar paixão como doença mental.'],
[
 ce('Considere que um condutor de um veículo, após embriagar-se voluntariamente, colocou-se em estado de absoluta incapacidade de determinação e discernimento, dando causa a acidente de trânsito com vítimas fatais. Nessa situação, apesar de típica e antijurídica a conduta, não se verifica culpabilidade do agente em razão da inimputabilidade temporária ao momento do crime.', 'E', 'A embriaguez voluntária não exclui a imputabilidade, ainda que completa.', 'CP, art. 28, II', CF + '2014 · 1ª prova'),
 ap(M8[4], 'Estão certos II (emoção e paixão não excluem) e IV (inteiramente incapaz é inimputável). Menor de 18 é inimputável, e embriaguez culposa não reduz pena.', 'CP, arts. 26 a 28'),
 ap(M8[6], 'Embriaguez culposa não isenta, mesmo completa.', 'CP, art. 28, II'),
 ap(M8[10], 'Só a embriaguez acidental completa exclui. Preordenada, culposa, emoção e paixão não excluem.', 'CP, art. 28'),
]))

B.append(bloco(
'Embriaguez acidental, preordenada e patológica', 'alta', 'CP, art. 28, §§ 1º e 2º',
'''§ 1º - É isento de pena o agente que, por embriaguez completa, proveniente de caso fortuito ou força maior, era, ao tempo da ação ou da omissão, inteiramente incapaz de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.
§ 2º - A pena pode ser reduzida de um a dois terços, se o agente, por embriaguez, proveniente de caso fortuito ou força maior, não possuía, ao tempo da ação ou da omissão, a plena capacidade de entender o caráter ilícito do fato ou de determinar-se de acordo com esse entendimento.''',
'A **embriaguez acidental** vem de **caso fortuito** (a pessoa não sabia o efeito do que ingeria) ou de **força maior** (foi **forçada** a ingerir). Se for **completa** e deixar o agente **inteiramente incapaz**: **isento de pena** (§ 1º). Se ele ficar **sem a plena capacidade**: pena **reduzida de 1/3 a 2/3** (§ 2º). A **preordenada** é a de quem bebe **para** criar coragem e cometer o crime: não exclui e ainda **agrava** a pena (art. 61, II, l). A **patológica** (alcoolismo doentio) é tratada como **doença mental**, pelo art. 26.',
['Acidental completa e incapacidade inteira: isenta.', 'Acidental com capacidade reduzida: diminui de 1/3 a 2/3.', 'Preordenada: agrava.', 'Patológica: art. 26.'],
'Só o acaso ou a força isentam.',
['Dizer que a embriaguez fortuita incompleta isenta.', 'Tratar a preordenada como atenuante.', 'Esquecer que a acidental também precisa tirar a capacidade.'],
[
 ce('Considere que um indivíduo penalmente capaz, em total estado de embriaguez, decorrente de caso fortuito, atropele um pedestre, causando-lhe a morte. Nessa situação, a embriaguez não excluía imputabilidade penal do agente.', 'E', 'Embriaguez completa por caso fortuito, com incapacidade total, isenta de pena.', 'CP, art. 28, § 1º', PRF + '2013'),
 ap(M8[7], 'Embriaguez completa e fortuita é causa de isenção de pena.', 'CP, art. 28, § 1º'),
 ap(M8[8], 'Sendo completa e por caso fortuito, afasta a imputabilidade.', 'CP, art. 28, § 1º'),
 ap(M8[9], 'Só a acidental e completa exclui. A incompleta apenas reduz.', 'CP, art. 28, §§ 1º e 2º'),
 ce('A embriaguez preordenada não exclui a imputabilidade e constitui circunstância agravante.', 'C', 'Quem bebe para delinquir responde e tem a pena agravada.', 'CP, arts. 28, II, e 61, II, l'),
]))

B.append(bloco(
'Potencial consciência da ilicitude e erro de proibição', 'alta', 'CP, art. 21',
'''Art. 21 - O desconhecimento da lei é inescusável. O erro sobre a ilicitude do fato, se inevitável, isenta de pena; se evitável, poderá diminuí-la de um sexto a um terço.
Parágrafo único - Considera-se evitável o erro se o agente atua ou se omite sem a consciência da ilicitude do fato, quando lhe era possível, nas circunstâncias, ter ou atingir essa consciência.''',
'No **erro de proibição**, a pessoa **sabe o que faz**, mas acredita que é **permitido**. Não se confunde com **desconhecer a lei**, que é inescusável (e pode ser só atenuante, art. 65, II). **Inevitável** (escusável): **isenta de pena**, pois falta a potencial consciência. **Evitável** (inescusável): há crime e culpabilidade, com **redução de 1/6 a 1/3**. Espécies: **direto** (erra sobre a **norma proibitiva**: acha que a conduta não é proibida), **indireto** ou **de permissão** (sabe que é proibida, mas erra sobre a **existência ou os limites** de uma justificante) e **mandamental** (erra sobre o **dever de agir** nos crimes omissivos). **Delito putativo** é o contrário: a pessoa acha que comete crime e o fato é **irrelevante penal**. No **erro de tipo**, o engano é sobre um **elemento do tipo** e exclui o **dolo**.',
['Inevitável: isenta. Evitável: diminui de 1/6 a 1/3.', 'Direto, indireto e mandamental.', 'Desconhecer a lei não escusa.', 'Erro de proibição não exclui o dolo.'],
'Tipo: não sei o que faço. Proibição: sei, mas acho que pode.',
['Dizer que o erro de proibição exclui o dolo.', 'Trocar a fração (1/6 a 1/3) pela do art. 26 (1/3 a 2/3).', 'Inverter direto e indireto.'],
[
 ap(M8[20], 'No erro de proibição direto, o agente crê lícito o que é proibido. No delito putativo, crê proibido o que é indiferente.', 'CP, art. 21'),
 ap(M8[22], 'Os conceitos estão invertidos: o direto recai sobre a norma proibitiva; o indireto, sobre a causa de justificação.', 'CP, art. 21'),
 ce('O erro sobre a ilicitude do fato, se evitável, exclui o dolo e permite a punição por crime culposo.', 'E', 'Essa é a regra do erro de tipo. No erro de proibição evitável, o crime continua doloso, com pena diminuída de um sexto a um terço.', 'CP, arts. 20 e 21'),
]))

B.append(bloco(
'Descriminantes putativas e teorias da culpabilidade', 'media', 'CP, art. 20, § 1º',
'''§ 1º - É isento de pena quem, por erro plenamente justificado pelas circunstâncias, supõe situação de fato que, se existisse, tornaria a ação legítima. Não há isenção de pena quando o erro deriva de culpa e o fato é punível como crime culposo.''',
'**Descriminante putativa** é a justificante **imaginada**. O erro pode recair sobre: os **pressupostos de fato** (achou que seria agredido), a **existência** de uma justificante ou os seus **limites**. Os dois últimos são **erro de proibição indireto** (art. 21). O primeiro divide as teorias: para a **extremada** da culpabilidade, também é erro de proibição; para a **limitada**, adotada pela **Exposição de Motivos** e pela posição majoritária, é **erro de tipo permissivo**: se inevitável, isenta; se evitável, pune-se o **crime culposo**, se previsto (art. 20, § 1º).',
['Putativa: justificante só na cabeça do agente.', 'Erro sobre fatos: art. 20, § 1º.', 'Erro sobre existência ou limites: art. 21.', 'O CP segue a teoria limitada.'],
'Errou o fato: tipo. Errou o direito: proibição.',
['Atribuir ao CP a teoria extremada.', 'Excluir a ilicitude quando a defesa é só imaginada.', 'Tratar o erro sobre os limites como erro de tipo.'],
[
 ap(M8[0], 'A teoria limitada separa o erro sobre os fatos (tipo permissivo) do erro sobre a norma permissiva (proibição indireto).', 'CP, arts. 20, § 1º, e 21'),
 ap(M8[21], 'Erro sobre a norma permissiva é erro de proibição indireto, com os mesmos efeitos do direto.', 'CP, art. 21'),
 ce('Considere que alguém, acreditando que a lei autoriza matar o cônjuge flagrado em adultério, pratique o homicídio. Nessa situação, há erro de tipo permissivo.', 'E', 'O erro é sobre a existência de uma justificante: erro de proibição indireto, em regra evitável.', 'CP, art. 21'),
]))

B.append(bloco(
'Coação irresistível: moral e física', 'alta', 'CP, art. 22',
'''Art. 22 - Se o fato é cometido sob coação irresistível ou em estrita obediência a ordem, não manifestamente ilegal, de superior hierárquico, só é punível o autor da coação ou da ordem.''',
'Na **coação moral irresistível** há **grave ameaça**: a pessoa age com vontade, mas **viciada**. O fato é **típico e ilícito**, porém **não culpável** (inexigibilidade de conduta diversa); responde o **coator**, como **autor mediato**. Na **coação física irresistível** não há **vontade** nenhuma (a mão é conduzida à força): falta **conduta**, e o fato é **atípico**. Se a coação moral for **resistível**, os dois respondem: o coagido com **atenuante** (art. 65, III, c) e o coator com **agravante** (art. 62, II).',
['Moral irresistível: exclui a culpabilidade.', 'Física irresistível: exclui a conduta e a tipicidade.', 'Só o coator é punido.', 'Resistível: atenuante para o coagido.'],
'Moral mexe na culpa; física apaga a conduta.',
['Dizer que a coação física exclui a culpabilidade.', 'Isentar quem sofreu coação resistível.', 'Tratar a coação moral como excludente de ilicitude.'],
[
 ce('Considere que um homem, fisicamente muito mais forte, segure a mão de um escrivão e o force a assinar um documento falso. Nessa situação, o escrivão pratica fato típico e ilícito, mas não culpável.', 'E', 'É coação física irresistível: não há vontade nem conduta do escrivão, e o fato é atípico em relação a ele.', 'CP, arts. 13 e 22'),
 ap(M8[11], 'O gerente teve a vontade viciada por ameaça e tortura: coação moral irresistível, que afasta a culpabilidade.', 'CP, art. 22'),
 ap(M8[12], 'Só a coação moral deixa o fato típico e ilícito sem culpabilidade. A física afasta a própria conduta.', 'CP, art. 22'),
 ap(M8[14], 'A coação física absoluta exclui o fato típico, não a culpabilidade.', 'CP, art. 22'),
 ap(M8[15], 'A coação moral irresistível é caso de inexigibilidade de conduta diversa.', 'CP, art. 22'),
]))

B.append(bloco(
'Obediência hierárquica', 'alta', 'CP, art. 22',
'''Art. 22 - Se o fato é cometido sob coação irresistível ou em estrita obediência a ordem, não manifestamente ilegal, de superior hierárquico, só é punível o autor da coação ou da ordem.''',
'Requisitos: **ordem de superior hierárquico**; relação de **direito público** (não vale entre patrão e empregado, pai e filho ou líder religioso e fiel); ordem **não manifestamente ilegal**; e **estrito** cumprimento dela. Preenchidos, o subordinado é **isento de pena** e responde só quem **mandou**. Se a ordem for **manifestamente ilegal**, os **dois** respondem, e o subordinado pode ter a **atenuante** do art. 65, III, c. Se a ordem for **legal**, não há problema de culpabilidade: quem a cumpre age em **estrito cumprimento do dever legal**.',
['Hierarquia de direito público.', 'Ordem não manifestamente ilegal.', 'Cumprimento estrito.', 'Só o superior é punido.'],
'Ordem legal: não há crime. Ilegal disfarçada: não há culpa. Escancarada: os dois respondem.',
['Aplicar a obediência hierárquica a empregado de empresa privada.', 'Isentar quem cumpre ordem manifestamente ilegal.', 'Chamar a obediência hierárquica de excludente de ilicitude.'],
[
 ce('Considere que um PRF, obedecendo ordem de superior hierárquico, não manifestamente ilegal, tenha cometido um crime. Nessa situação, apesar de ser imputável e de ter potencial consciência da ilicitude de sua conduta, o policial não deverá ser apenado, haja vista a ausência de um dos elementos da culpabilidade.', 'C', 'Falta a exigibilidade de conduta diversa; só o autor da ordem é punível.', 'CP, art. 22', CF + '2014 · 1ª prova'),
 ap(M8[19], 'No erro sobre a pessoa não há isenção e valem as qualidades da vítima visada. A obediência só isenta se a ordem não for manifestamente ilegal.', 'CP, arts. 20, § 3º, e 22'),
 ce('Considere que o empregado de uma empresa privada pratique um crime cumprindo ordem do gerente. Nessa situação, ele será isento de pena por obediência hierárquica.', 'E', 'A excludente pressupõe hierarquia de direito público.', 'CP, art. 22'),
 ce('Se a ordem do superior for manifestamente ilegal, respondem pelo crime tanto quem a deu quanto quem a cumpriu.', 'C', 'Sem o requisito legal, não há isenção; o subordinado pode ter a atenuante.', 'CP, arts. 22 e 65, III, c'),
]))

B.append(bloco(
'Inexigibilidade de conduta diversa e causas supralegais', 'media', 'CP, art. 22',
'''Art. 22 - Se o fato é cometido sob coação irresistível ou em estrita obediência a ordem, não manifestamente ilegal, de superior hierárquico, só é punível o autor da coação ou da ordem.''',
'Só é reprovável quem **podia ter agido de outro modo**. As causas **legais** de inexigibilidade são a **coação moral irresistível** e a **obediência hierárquica**. Além delas, a doutrina majoritária admite causas **supralegais**, quando as circunstâncias tornam desumano exigir outra conduta; o exemplo mais citado é o do empresário em **crise financeira grave e comprovada** que deixa de repassar contribuições previdenciárias. Não confunda com as excludentes de **ilicitude** (art. 23), em que **não há crime**. Resumo das causas que afastam a culpabilidade: **inimputabilidade** (arts. 26, 27 e 28, § 1º), **erro de proibição inevitável** (art. 21) e **inexigibilidade** (art. 22 e supralegais).',
['Legais: coação moral irresistível e obediência hierárquica.', 'A doutrina admite causas supralegais.', 'Três caminhos: imputabilidade, consciência e exigibilidade.', 'Culpabilidade: isenta de pena.'],
'Se não dava para exigir outra coisa, não dá para reprovar.',
['Dizer que estado de necessidade exclui a culpabilidade no CP comum.', 'Negar qualquer causa supralegal.', 'Misturar consentimento do ofendido com inexigibilidade.'],
[
 ap(M8[13], 'As demais alternativas excluem a ilicitude.', 'CP, arts. 22 e 23'),
 ce('A doutrina admite a inexigibilidade de conduta diversa como causa supralegal de exclusão da culpabilidade.', 'C', 'É a posição majoritária, para além das hipóteses do art. 22.', 'CP, art. 22'),
 ce('O erro de proibição inevitável, a coação moral irresistível e a embriaguez voluntária completa são causas de exclusão da culpabilidade.', 'E', 'A embriaguez voluntária não exclui a imputabilidade.', 'CP, arts. 21, 22 e 28, II'),
]))

radar = {
 'baseadoEm': 'Edital PRF 2021 (culpabilidade: elementos, causas de exclusão, imputabilidade e erro de proibição) e questões Cebraspe do concurso e do curso de formação da PRF e de outras carreiras.',
 'peso': 'Muito alto: embriaguez, coação, obediência hierárquica e erro de proibição são cobrados com casos práticos.',
 'pegadinhasClassicas': [
  'Embriaguez voluntária ou culposa não isenta, mesmo completa.',
  'Embriaguez acidental completa isenta; incompleta reduz de 1/3 a 2/3.',
  'Coação moral irresistível exclui a culpabilidade; a física exclui a tipicidade.',
  'Obediência hierárquica só com ordem não manifestamente ilegal e hierarquia pública.',
  'Erro de proibição evitável reduz de 1/6 a 1/3; não exclui o dolo.',
  'Menoridade segue o critério biológico; doença mental, o biopsicológico.',
 ],
}

for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if '· PRF ·' in q['fonte']['texto'] else 1))

grava_aula(8, 'Culpabilidade, imputabilidade e erro de proibição',
 'Elementos da culpabilidade, menoridade, doença mental, embriaguez, erro de proibição, coação e obediência hierárquica.',
 'Edital PRF 2021, Direito Penal, item 5 (culpabilidade: elementos e causas de exclusão; imputabilidade penal; erro de proibição)', 115, radar, B)

C = [
 ('reprov', 1, 'Elementos da culpabilidade?', 'Imputabilidade, potencial consciência da ilicitude e exigibilidade de conduta diversa.'),
 ('reprov', 1, 'Onde ficam dolo e culpa no finalismo?', 'No fato típico.'),
 ('imputa', 2, 'Critério para a menoridade penal?', 'Biológico.'),
 ('imputa', 2, 'O que diz a Súmula 605 do STJ?', 'A maioridade penal não impede a apuração do ato infracional nem a medida socioeducativa em curso, até os 21 anos.'),
 ('imputa', 3, 'Critério para doença mental?', 'Biopsicológico: causa, incapacidade e momento da conduta.'),
 ('imputa', 3, 'Consequência da semi-imputabilidade?', 'Condenação com pena reduzida de 1/3 a 2/3, substituível por medida de segurança.'),
 ('imputa', 3, 'Limite da medida de segurança para o STJ?', 'O máximo da pena abstratamente cominada (Súmula 527).'),
 ('embriaguez', 4, 'Emoção e paixão excluem a imputabilidade?', 'Não.'),
 ('embriaguez', 4, 'Teoria que pune o embriagado voluntário?', 'Actio libera in causa.'),
 ('embriaguez', 5, 'Embriaguez completa por caso fortuito ou força maior?', 'Com incapacidade inteira, isenta de pena.'),
 ('embriaguez', 5, 'Embriaguez preordenada?', 'Não exclui e agrava a pena.'),
 ('errop', 6, 'Efeitos do erro de proibição?', 'Inevitável: isenta de pena. Evitável: diminui de 1/6 a 1/3.'),
 ('errop', 6, 'Erro de proibição direto x indireto?', 'Direto: sobre a norma proibitiva. Indireto: sobre a existência ou os limites de uma justificante.'),
 ('errop', 7, 'Teoria limitada: erro sobre os fatos de uma justificante?', 'É erro de tipo permissivo.'),
 ('inexig', 8, 'Coação moral x física irresistível?', 'Moral: exclui a culpabilidade. Física: exclui a conduta e a tipicidade.'),
 ('inexig', 9, 'Requisitos da obediência hierárquica?', 'Ordem de superior de direito público, não manifestamente ilegal, cumprida estritamente.'),
 ('inexig', 10, 'Causas legais de inexigibilidade de conduta diversa?', 'Coação moral irresistível e obediência hierárquica.'),
]
CARTOES = [(t, 8, b, p, r) for t, b, p, r in C]
TEMAS = [('reprov', 'Culpabilidade'), ('imputa', 'Imputabilidade'), ('embriaguez', 'Emoção e embriaguez'), ('errop', 'Erro de proibição'), ('inexig', 'Coação e obediência')]
