import sys, json, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

RAIZ = pathlib.Path(__file__).parent.parent
M3 = json.load(open(RAIZ / 'penal-m3.json', encoding='utf-8'))
M4 = json.load(open(RAIZ / 'penal-m4.json', encoding='utf-8'))


def ap(q, comentario, disp):
    """Questão da apostila: enunciado, alternativas, gabarito e fonte como estão lá; comentário reescrito."""
    partes = [p.strip() for p in q['src'].replace('(adaptada)', '').split('—')]
    fonte = 'CESPE/Cebraspe · ' + ' · '.join(p.replace('/', ' · ', 1) for p in partes[1:])
    if '(adaptada)' in q['src']:
        fonte = fonte.replace(' (adaptada)', '') + ' · adaptada'
    stem = re.sub(r'^\s*\d+\.\s*', '', q['stem']).strip()
    g = q['gab'].replace('Gabarito:', '').strip(' .')
    if q['alts']:
        ops = [re.sub(r'^[A-E]\)\s*', '', a).strip() for a in q['alts']]
        return me(stem, ops, g.replace('Letra', '').strip(), comentario, disp, fonte)
    return ce(stem, {'CERTO': 'C', 'ERRADO': 'E'}[g], comentario, disp, fonte)


CF21 = 'CESPE/Cebraspe · PRF · Curso de Formação · 2021 · 1ª prova'
CF20 = 'CESPE/Cebraspe · PRF · Curso de Formação · 2020 · 3ª turma, 1ª prova'
CF19 = 'CESPE/Cebraspe · PRF · Curso de Formação · 2019 · 1ª prova'
CF15 = 'CESPE/Cebraspe · PRF · Curso de Formação · 2015 · 3ª turma, 1ª prova'
PRF04 = 'CESPE/Cebraspe · PRF · Policial Rodoviário Federal · 2004 · adaptada'

B = []

B.append(bloco(
'Dolo: conceito, elementos e teorias', 'alta', 'CP, art. 18, I',
'''Art. 18 - Diz-se o crime:
I - doloso, quando o agente quis o resultado ou assumiu o risco de produzi-lo;''',
'**Dolo** é consciência e vontade de realizar o que o tipo descreve. Tem dois elementos: o **cognitivo** (saber o que faz) e o **volitivo** (querer ou aceitar). No finalismo ele é **natural**: não inclui saber que é proibido. O art. 18, I, traz duas teorias. Da **vontade**: age com dolo quem **quer** o resultado (dolo direto). Do **assentimento** (consentimento): também quem **assume o risco** (dolo eventual). A teoria da **representação**, para a qual bastaria prever o resultado, **não foi adotada**: prever, sozinho, não é dolo, porque a culpa consciente também prevê. Como regra, o dolo se verifica **no momento da conduta**: querer o resultado só depois (dolo subsequente) não transforma o fato.',
['Dolo = consciência + vontade.', 'CP adota vontade (dolo direto) e assentimento (dolo eventual).', 'Só prever não basta.', 'Dolo natural: sem consciência da ilicitude.'],
'Quis: vontade. Aceitou: assentimento.',
['Dizer que o CP adotou a teoria da representação.', 'Colocar a consciência da ilicitude como elemento do dolo.', 'Aceitar dolo posterior à conduta.'],
[
 ap(M4[3], 'Quem quer ou assume o risco age com dolo. A frase usa o nome errado.', 'CP, art. 18, I e II'),
 ap(M4[2], 'Imprudência, negligência e imperícia são culpa. E quem age é o sujeito ativo.', 'CP, art. 18, II'),
 ce('O Código Penal adotou a teoria da vontade quanto ao dolo direto e a teoria do assentimento quanto ao dolo eventual.', 'C', 'Querer o resultado e assumir o risco de produzi-lo são as duas fórmulas do inciso I.', 'CP, art. 18, I'),
 ce('Segundo o Código Penal, basta que o agente preveja a possibilidade do resultado para que se configure o dolo eventual.', 'E', 'É preciso assumir o risco. Quem prevê e confia que não ocorrerá age com culpa consciente.', 'CP, art. 18, I'),
]))

B.append(bloco(
'Espécies de dolo', 'alta', 'CP, art. 18, I',
'''Art. 18 - Diz-se o crime:
I - doloso, quando o agente quis o resultado ou assumiu o risco de produzi-lo;''',
'**Direto de 1º grau**: o resultado é o próprio objetivo. **Direto de 2º grau** (consequências necessárias): o efeito colateral é **certo** diante do meio escolhido (explodir o avião para matar um passageiro: quanto aos demais, 2º grau). **Eventual**: o resultado é **possível ou provável** e o agente aceita, indiferente (“dê no que der”). **Alternativo**: quer um resultado ou outro (ferir ou matar, tanto faz). **Genérico e específico** hoje se explicam assim: há tipos que pedem uma **finalidade especial**, o **elemento subjetivo especial** (“para si ou para outrem”). **Dolo geral** (erro sucessivo): o agente pensa ter matado, faz outra coisa para ocultar e é esta que mata; responde por **um homicídio doloso consumado**. **Dolo de dano** quer lesar; **de perigo** quer só expor a risco.',
['1º grau: o alvo. 2º grau: efeito colateral certo.', 'Eventual: resultado possível, aceito.', 'Dolo geral: um só crime consumado.', 'Finalidade especial é elemento subjetivo do tipo.'],
'2º grau é certeza; eventual é “tanto faz”.',
['Chamar de eventual o efeito colateral certo.', 'No dolo geral, separar tentativa de homicídio e homicídio culposo.'],
[
 ap(M3[11], 'Oliveira é o alvo (1º grau). As outras mortes são consequência certa do meio escolhido (2º grau).', 'CP, art. 18, I'),
 ce('O agente que, para matar um desafeto, derruba o avião em que ele viaja, sabendo que todos os ocupantes morrerão, age com dolo eventual em relação aos demais passageiros.', 'E', 'A morte dos demais é certa: dolo direto de segundo grau.', 'CP, art. 18, I'),
 ce('Pratica um único homicídio doloso consumado quem, acreditando ter matado a vítima por esganadura, atira o corpo ao rio para ocultá-lo, vindo ela a morrer por afogamento.', 'C', 'É o dolo geral: a vontade de matar cobre todo o desenvolvimento do fato, conforme a doutrina majoritária.', 'CP, arts. 18, I, e 121'),
 ce('No dolo alternativo, o agente dirige a conduta à produção de um ou outro resultado, satisfazendo-se com qualquer deles.', 'C', 'É a definição: a vontade abrange os dois resultados indistintamente.', 'CP, art. 18, I'),
]))

B.append(bloco(
'Crime culposo: elementos e a regra da excepcionalidade', 'alta', 'CP, art. 18, II e parágrafo único',
'''Art. 18, II - culposo, quando o agente deu causa ao resultado por imprudência, negligência ou imperícia.
Parágrafo único - Salvo os casos expressos em lei, ninguém pode ser punido por fato previsto como crime, senão quando o pratica dolosamente.''',
'Na **culpa**, a vontade está na conduta, mas **não no resultado**. O crime culposo reúne: **conduta voluntária**; **violação do dever de cuidado**; **resultado involuntário**; **nexo causal**; **previsibilidade objetiva** (uma pessoa prudente poderia prever) e **tipicidade**. Os tipos culposos costumam ser **abertos**: o juiz completa dizendo qual cuidado faltou. A regra do parágrafo único é a **excepcionalidade**: só há crime culposo **quando a lei diz**. Por isso **não existe furto culposo nem dano culposo** no Código Penal (o prejuízo se resolve na esfera civil). Em regra, o crime culposo **não admite tentativa**, porque ninguém tenta o que não quer.',
['Elementos: conduta, falta de cuidado, resultado involuntário, nexo, previsibilidade e tipicidade.', 'Culpa só com previsão expressa.', 'Dano e furto não têm forma culposa no CP.', 'Em regra, sem tentativa.'],
'Silêncio da lei: só dolo.',
['Punir furto ou dano por culpa.', 'Admitir tentativa em crime culposo comum.', 'Confundir previsibilidade (poder prever) com previsão (ter previsto).'],
[
 ce('Um agente que, por equívoco, pega um relógio de ouro que estava sobre o balcão de uma joalheria, pensando ser o seu, quando pertencia a outro comprador, responderá pelo crime de furto culposo.', 'E', 'Há erro sobre o elemento “coisa alheia”, que exclui o dolo. E não existe furto culposo.', 'CP, arts. 18, parágrafo único, 20 e 155', PRF04),
 ce('Considere que um cidadão habilitado tenha causado, por imprudência, um acidente de trânsito sem vítimas, que danificou uma placa de sinalização e um poste de iluminação pública. Nessa situação, o condutor será responsabilizado civilmente pelo prejuízo, uma vez que o dano ao patrimônio público não é tipificado como crime quando decorre apenas de imprudência.', 'C', 'O crime de dano só existe na forma dolosa. Resta a reparação civil.', 'CP, arts. 18, parágrafo único, e 163', CF15 + ' · adaptada'),
 ce('O crime culposo ocorre quando o agente não quer o resultado, mas assume o risco de produzi-lo, admitindo-se, assim, a forma tentada.', 'E', 'Assumir o risco é dolo eventual. E a culpa, em regra, não admite tentativa.', 'CP, arts. 14, II, e 18', CF20 + ' · adaptada'),
 ce('Pune-se a forma culposa de um crime sempre que a lei não a proibir expressamente.', 'E', 'É o inverso: só com previsão expressa.', 'CP, art. 18, parágrafo único'),
 ce('A previsibilidade objetiva do resultado é elemento do crime culposo.', 'C', 'Resultado que ninguém prudente poderia prever não é imputado a título de culpa.', 'CP, art. 18, II'),
]))

B.append(bloco(
'Imprudência, negligência e imperícia', 'alta', 'CP, art. 18, II',
'''Art. 18, II - culposo, quando o agente deu causa ao resultado por imprudência, negligência ou imperícia.''',
'São três formas de quebrar o dever de cuidado. **Imprudência**: fazer o que não devia, de modo afoito; é **ação** (avançar o sinal, correr na chuva). **Negligência**: deixar de fazer o que devia; é **falta de precaução** (não revisar os freios, deixar a arma ao alcance). **Imperícia**: falta de **aptidão técnica** em arte, ofício ou profissão (o motorista habilitado que não sabe controlar o veículo; o profissional que erra por despreparo). Um mesmo fato pode ter mais de uma. A banca troca os nomes de propósito.',
['Imprudência: ação sem cuidado.', 'Negligência: omissão de cautela.', 'Imperícia: falta de técnica profissional.'],
'Imprudente faz demais, negligente faz de menos, imperito não sabe fazer.',
['Chamar a ação afoita de imperícia.', 'Chamar a falta de técnica de negligência.'],
[
 ce('O crime culposo pode ocorrer por imprudência, negligência ou imperícia, sendo esta última caracterizada pelo comportamento positivo em um ato sem o cuidado necessário, ou seja, uma ação descuidada.', 'E', 'A descrição é de imprudência. Imperícia é falta de aptidão técnica.', 'CP, art. 18, II', CF21),
 ce('A negligência, como modalidade de conduta, é caracterizada quando o agente do delito demonstra inaptidão técnica em profissão ou atividade.', 'E', 'Inaptidão técnica é imperícia. Negligência é deixar de tomar a cautela devida.', 'CP, art. 18, II', CF20),
 ap(M4[4], 'Deixar de tomar precauções por pressa é negligência, não falta de técnica de um cientista renomado.', 'CP, art. 18, II'),
 ce('O motorista que avança o sinal vermelho em alta velocidade e atinge um pedestre, sem querer ou aceitar o resultado, age com imprudência.', 'C', 'É um agir perigoso e sem cautela.', 'CP, art. 18, II'),
]))

B.append(bloco(
'Culpa consciente x dolo eventual', 'alta', 'CP, art. 18; CTB, art. 302, § 3º',
'''Art. 302, § 3º - Se o agente conduz veículo automotor sob a influência de álcool ou de qualquer outra substância psicoativa que determine dependência:
Penas - reclusão, de cinco a oito anos, e suspensão ou proibição do direito de se obter a permissão ou a habilitação para dirigir veículo automotor.''',
'Na **culpa inconsciente**, o agente não prevê o que era previsível. Na **culpa consciente**, ele **prevê**, mas **confia sinceramente que não vai acontecer** (confia na própria habilidade). No **dolo eventual**, ele também prevê, mas **aceita**: o resultado lhe é indiferente. A diferença está na atitude diante do resultado. No trânsito, **não há fórmula automática**: excesso de velocidade ou álcool, sozinhos, não provam dolo eventual; examina-se o conjunto das circunstâncias. A própria lei prevê o **homicídio culposo** de quem dirige sob influência de álcool (CTB, art. 302, § 3º). Disputar “racha” e matar também tem forma qualificada pelo resultado culposo (art. 308, § 2º).',
['Prevê e confia que evita: culpa consciente.', 'Prevê e aceita: dolo eventual.', 'Álcool ou velocidade não geram dolo eventual por si sós.', 'CTB prevê homicídio culposo com embriaguez.'],
'Consciente diz “não vai dar”; eventual diz “se der, deu”.',
['Presumir dolo eventual só pela embriaguez.', 'Dizer que na culpa consciente não há previsão.'],
[
 ce('Cleiton, policial rodoviário federal e instrutor de direção, viajava em alta velocidade sob chuva e, alertado pela namorada, respondeu que nada aconteceria, por ser um excelente profissional. Em uma curva, o veículo derrapou e capotou, e ela morreu. Nessa situação, Cleiton agiu com dolo eventual, devendo responder por homicídio doloso.', 'E', 'Ele previu e confiou na própria habilidade para evitar: culpa consciente.', 'CP, art. 18; CTB, art. 302', CF19 + ' · adaptada'),
 ap(M4[0], 'O caçador confia na pontaria: culpa consciente.', 'CP, art. 18'),
 ap(M4[1], 'Acreditar que vai evitar é a marca da culpa consciente.', 'CP, art. 18'),
 ce('Na culpa inconsciente, o agente não prevê o resultado, embora ele fosse objetivamente previsível.', 'C', 'É o que a separa da culpa consciente, em que há previsão.', 'CP, art. 18, II'),
 ce('A embriaguez do condutor que causa morte no trânsito conduz, obrigatoriamente, à imputação por dolo eventual.', 'E', 'Não há automatismo. O CTB prevê o homicídio culposo qualificado pela embriaguez, e o dolo eventual precisa ser extraído das circunstâncias.', 'CTB, art. 302, § 3º'),
]))

B.append(bloco(
'Crime preterdoloso e o resultado que agrava a pena', 'media', 'CP, art. 19',
'''Art. 19 - Pelo resultado que agrava especialmente a pena, só responde o agente que o houver causado ao menos culposamente.''',
'No **preterdoloso**, há **dolo no antes** e **culpa no depois**: o agente quer um resultado menor e causa, sem querer, um maior. Exemplo clássico: **lesão corporal seguida de morte** (art. 129, § 3º): quis ferir, matou por culpa. Ele é uma espécie de **crime qualificado pelo resultado**, que também pode ter dolo + dolo (latrocínio em que se quer matar). O art. 19 barra a responsabilidade objetiva: o resultado mais grave só é imputado se **houve ao menos culpa**. Se foi **imprevisível**, o agente responde só pelo que quis. O preterdoloso, em regra, **não admite tentativa**, porque o resultado mais grave não foi desejado.',
['Preterdolo: dolo no antecedente, culpa no consequente.', 'Resultado agravador exige ao menos culpa.', 'Resultado imprevisível não é imputado.', 'Lesão seguida de morte é o exemplo típico.'],
'Dolo na ida, culpa na volta.',
['Inverter: culpa antes e dolo depois.', 'Imputar o resultado mais grave mesmo sem previsibilidade.', 'Tratar latrocínio sempre como preterdoloso.'],
[
 ap(M4[8], 'A ordem é a contrária: dolo no antecedente e culpa no resultado agravador.', 'CP, art. 19'),
 ce('Pelo resultado que agrava especialmente a pena, responde o agente ainda que não o tenha causado sequer culposamente.', 'E', 'A lei exige ao menos culpa. Não há responsabilidade objetiva.', 'CP, art. 19'),
 ce('A lesão corporal seguida de morte é exemplo de crime preterdoloso.', 'C', 'O tipo exige que as circunstâncias mostrem que o agente não quis a morte nem assumiu o risco.', 'CP, art. 129, § 3º'),
 ce('Todo crime qualificado pelo resultado é preterdoloso.', 'E', 'Há qualificados pelo resultado com dolo nos dois momentos, como o latrocínio com intenção de matar.', 'CP, arts. 19 e 157, § 3º'),
]))

B.append(bloco(
'Erro de tipo essencial', 'alta', 'CP, art. 20, caput',
'''Art. 20 - O erro sobre elemento constitutivo do tipo legal de crime exclui o dolo, mas permite a punição por crime culposo, se previsto em lei.''',
'No **erro de tipo**, o agente **não sabe o que está fazendo**: engana-se sobre um elemento do tipo (leva a mala alheia pensando ser a sua; atira em uma pessoa achando que é um animal). Como falta consciência, **o dolo cai sempre**. O resto depende do erro: **inevitável** (invencível, escusável), qualquer pessoa cuidadosa erraria: caem **dolo e culpa**, e o fato é **atípico**; **evitável** (vencível, inescusável): cai o dolo, mas cabe **punição por culpa, se houver tipo culposo**. Não confunda com o **erro de proibição** (art. 21): ali o agente sabe o que faz, mas pensa que é permitido; mexe na **culpabilidade** (isenta de pena se inevitável; diminui de 1/6 a 1/3 se evitável).',
['Erro de tipo sempre exclui o dolo.', 'Inevitável: exclui dolo e culpa.', 'Evitável: pune por culpa, se prevista.', 'Erro de proibição: culpabilidade.'],
'Tipo: não sei o que faço. Proibição: sei, mas acho que pode.',
['Aplicar a redução de 1/6 a 1/3 ao erro de tipo.', 'Dizer que o erro de tipo exclui sempre a culpa.', 'Proibir a punição culposa no erro evitável.'],
[
 ap(M4[9], 'Exclui sempre o dolo. A culpa só cai se o erro for inevitável.', 'CP, art. 20'),
 ap(M4[10], 'A redução de 1/6 a 1/3 é do erro de proibição.', 'CP, arts. 20 e 21'),
 ap(M3[17], 'Se o erro era evitável e há tipo culposo, a lei permite punir por culpa.', 'CP, art. 20'),
 ce('O erro de tipo inevitável exclui o dolo e a culpa, tornando o fato atípico.', 'C', 'Sem dolo e sem culpa não sobra conduta típica.', 'CP, art. 20'),
 ce('Quem leva para casa a mochila de um colega, idêntica à sua, acreditando de boa-fé ser a própria, comete erro sobre a ilicitude do fato.', 'E', 'O engano é sobre o elemento “alheia”: erro de tipo.', 'CP, arts. 20 e 155'),
]))

B.append(bloco(
'Descriminantes putativas, culpa imprópria e erro provocado', 'alta', 'CP, art. 20, §§ 1º e 2º',
'''Art. 20, § 1º - É isento de pena quem, por erro plenamente justificado pelas circunstâncias, supõe situação de fato que, se existisse, tornaria a ação legítima. Não há isenção de pena quando o erro deriva de culpa e o fato é punível como crime culposo.
§ 2º - Responde pelo crime o terceiro que determina o erro.''',
'**Putativo** é o imaginário. O agente supõe uma situação que, se fosse real, justificaria o ato: vê o desafeto levar a mão ao bolso, acha que é arma e atira, mas era um celular (**legítima defesa putativa**). Se o erro é **plenamente justificado**, fica **isento de pena**. Se vem de descuido, responde **por culpa**, se houver o tipo culposo. É a **culpa imprópria**: o ato foi querido, mas a lei manda punir como culposo por causa do erro; por isso a doutrina admite **tentativa** nela. Para a **teoria limitada da culpabilidade** (a da exposição de motivos), o erro sobre a **situação de fato** é **erro de tipo permissivo**; o erro sobre a **existência ou o limite** da excludente é **erro de proibição**. No **erro determinado por terceiro**, quem enganou responde, a título de dolo ou culpa (o médico que manda a enfermeira, sem ela saber, aplicar veneno).',
['Erro justificado sobre situação de fato: isenta de pena.', 'Erro culposo: pune como crime culposo (culpa imprópria).', 'Teoria limitada: erro sobre fato é erro de tipo permissivo.', 'Quem provoca o erro responde pelo crime.'],
'Errou o fato: tipo permissivo. Errou a regra: proibição.',
['Tratar o erro sobre os fatos como erro de proibição, segundo a teoria limitada.', 'Isentar quem errou por descuido.', 'Punir o enganado sem culpa em vez de quem enganou.'],
[
 ap(M4[5], 'Descrição da culpa imprópria: conduta querida, punida como culpa por causa do erro evitável.', 'CP, art. 20, § 1º'),
 ap(M4[6], 'É a mesma figura, nascida de descriminante putativa com erro evitável.', 'CP, art. 20, § 1º'),
 ap(M4[11], 'Na teoria limitada, o erro sobre os pressupostos de fato segue o regime do erro de tipo.', 'CP, art. 20, § 1º'),
 ce('Responde pelo crime o terceiro que, dolosamente, induz outra pessoa em erro sobre elemento do tipo para que ela pratique o fato.', 'C', 'É a regra do erro determinado por terceiro.', 'CP, art. 20, § 2º'),
 ce('Quem, por erro plenamente justificado pelas circunstâncias, supõe estar diante de agressão iminente e reage, responde pelo crime doloso com pena diminuída.', 'E', 'O erro plenamente justificado isenta de pena.', 'CP, art. 20, § 1º'),
]))

B.append(bloco(
'Erro acidental: objeto e pessoa', 'alta', 'CP, art. 20, § 3º',
'''Art. 20, § 3º - O erro quanto à pessoa contra a qual o crime é praticado não isenta de pena. Não se consideram, neste caso, as condições ou qualidades da vítima, senão as da pessoa contra quem o agente queria praticar o crime.''',
'O **erro acidental** recai sobre um dado secundário: o agente **sabe que comete crime**, e por isso **não exclui o dolo**. **Erro sobre o objeto**: quer furtar ouro e leva bijuteria; responde por furto. **Erro sobre a pessoa**: **confunde** a vítima (quer matar o próprio pai e mata um sósia). Responde como se tivesse atingido **quem queria**, com as **condições e qualidades da vítima visada** (a vítima virtual): a agravante de crime contra ascendente incide, mesmo que o pai nem tenha sido tocado. A execução é perfeita; o engano é só na identificação.',
['Erro acidental não exclui dolo nem isenta de pena.', 'Erro sobre a pessoa: confusão na identificação.', 'Valem as qualidades da vítima pretendida.'],
'Matou o sósia, responde como se fosse o alvo.',
['Considerar as qualidades da vítima efetivamente atingida.', 'Dizer que o erro sobre a pessoa exclui o dolo.'],
[
 ce('O agente que, pretendendo matar o próprio pai, mata por engano um estranho muito parecido com ele responde como se tivesse matado o pai.', 'C', 'Valem as condições da pessoa que se queria atingir.', 'CP, arts. 20, § 3º, e 61, II, e'),
 ce('O erro quanto à pessoa contra a qual o crime é praticado isenta o agente de pena, se for inevitável.', 'E', 'Não isenta em nenhuma hipótese.', 'CP, art. 20, § 3º'),
 ce('Quem, querendo subtrair um relógio valioso, leva por engano uma imitação sem grande valor, tem excluído o dolo do furto.', 'E', 'Erro sobre o objeto é acidental: o agente quis subtrair coisa alheia.', 'CP, art. 155'),
]))

B.append(bloco(
'Erro na execução, resultado diverso e erro sobre o nexo', 'alta', 'CP, arts. 73 e 74',
'''Art. 73 - Quando, por acidente ou erro no uso dos meios de execução, o agente, ao invés de atingir a pessoa que pretendia ofender, atinge pessoa diversa, responde como se tivesse praticado o crime contra aquela, atendendo-se ao disposto no § 3º do art. 20 deste Código. No caso de ser também atingida a pessoa que o agente pretendia ofender, aplica-se a regra do art. 70 deste Código.

Art. 74 - Fora dos casos do artigo anterior, quando, por acidente ou erro na execução do crime, sobrevém resultado diverso do pretendido, o agente responde por culpa, se o fato é previsto como crime culposo; se ocorre também o resultado pretendido, aplica-se a regra do art. 70 deste Código.''',
'**Aberratio ictus** (art. 73): o agente identifica bem a vítima, mas **erra a pontaria** e acerta **outra pessoa**. Responde como se tivesse atingido a pretendida, com as qualidades **dela**. Se acertar **as duas**, **concurso formal** (art. 70). **Aberratio criminis** ou delicti (art. 74): o erro leva a um **resultado de outra natureza**: joga a pedra na vitrine (coisa) e fere alguém (pessoa). Responde pelo resultado produzido **por culpa**, se houver o tipo; se também quebrar a vitrine, concurso formal. Atenção: no sentido contrário (queria ferir a pessoa e só quebrou a vitrine), não há dano culposo; resta a tentativa contra a pessoa. **Aberratio causae**: erra sobre o **caminho causal** (empurra da ponte para afogar, e a vítima morre batendo na pilastra). Responde pelo crime consumado; é construção da **doutrina**, sem artigo próprio.',
['Ictus: pessoa por pessoa.', 'Criminis: coisa por pessoa ou resultado de outra natureza.', 'Dois resultados: concurso formal.', 'Aberratio causae: sem previsão legal; responde pelo resultado.'],
'Ictus erra o tiro; criminis erra o crime; causae erra o caminho.',
['Chamar de aberratio ictus o erro que atinge bem de natureza diferente.', 'Dizer que o CP regula a aberratio causae.', 'Confundir erro na execução (pontaria) com erro sobre a pessoa (confusão).'],
[
 ap(M4[12], 'A responsabilização pelo resultado vem da doutrina. O Código não tem regra sobre o erro no nexo causal.', 'Aberratio causae (doutrina)'),
 ap(M4[13], 'Bem de natureza diferente é resultado diverso do pretendido (art. 74). Aberratio ictus é pessoa por pessoa.', 'CP, arts. 73 e 74'),
 ap(M4[14], 'O art. 73 manda aplicar o § 3º do art. 20: valem as qualidades de quem se queria atingir.', 'CP, arts. 20, § 3º, e 73'),
 ap(M4[15], 'Só contam as condições da vítima pretendida.', 'CP, art. 73'),
 ce('Se, por erro na pontaria, o agente atinge a pessoa que pretendia matar e também um terceiro, aplica-se a regra do concurso formal de crimes.', 'C', 'É a parte final do art. 73.', 'CP, arts. 70 e 73'),
 ce('O agente que arremessa uma pedra para quebrar uma vitrine e, por erro, atinge apenas um pedestre responde por lesão corporal dolosa.', 'E', 'Sobreveio resultado diverso do pretendido: responde por lesão culposa.', 'CP, art. 74'),
]))

radar = {
 'baseadoEm': 'Edital PRF 2021 (crime doloso e culposo; erro de tipo) e questões Cebraspe do concurso e do curso de formação da PRF e de outras carreiras.',
 'peso': 'Muito alto: culpa consciente x dolo eventual e as três modalidades de culpa aparecem em casos de trânsito.',
 'pegadinhasClassicas': [
  'Confiou que evitaria: culpa consciente. Aceitou: dolo eventual.',
  'Imperícia é falta de técnica; ação afoita é imprudência.',
  'Erro de tipo sempre exclui o dolo; a culpa só se o erro for inevitável.',
  'Redução de 1/6 a 1/3 é do erro de proibição, não do erro de tipo.',
  'Erro sobre a pessoa e na execução: valem as qualidades da vítima pretendida.',
  'Não existe compensação de culpas no Direito Penal.',
 ],
}

# concorrência de culpas entra no tópico das modalidades
B[3]['explicacao'] += ' Se duas pessoas agem com culpa e causam o resultado, há **concorrência de culpas**: cada uma responde pela sua. **Não existe compensação**: a culpa da vítima não apaga a do agente (só a culpa **exclusiva** dela afasta a responsabilidade).'
B[3]['resumo'].append('Concorrência de culpas existe; compensação, não.')
B[3]['pegadinhas'].append('Admitir compensação de culpas.')
B[3]['questoes'].append(ap(M4[7], 'Cada um responde pela própria culpa. A culpa de um não compensa a do outro.', 'CP, art. 18, II'))

for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if '· PRF ·' in q['fonte']['texto'] else 1))

grava_aula(4, 'Dolo, culpa e erro de tipo',
 'O elemento subjetivo do crime: espécies de dolo, crime culposo, preterdolo e os erros que a banca mais cobra.',
 'Edital PRF 2021, Direito Penal, item 3 (crime doloso e culposo; erro de tipo)', 100, radar, B)

C = [
 ('dolo', 1, 'Quais teorias do dolo o CP adotou?', 'Vontade (dolo direto) e assentimento (dolo eventual).'),
 ('dolo', 2, 'Dolo direto de 2º grau x dolo eventual?', 'No 2º grau o efeito colateral é certo; no eventual é possível e aceito.'),
 ('dolo', 2, 'O que é dolo geral e como se responde?', 'Pensa ter consumado, age de novo e só então mata: um homicídio doloso consumado.'),
 ('culpa', 3, 'Elementos do crime culposo?', 'Conduta voluntária, falta de cuidado, resultado involuntário, nexo, previsibilidade e tipicidade.'),
 ('culpa', 3, 'Existe furto ou dano culposo no Código Penal?', 'Não. Culpa só com previsão expressa (art. 18, parágrafo único).'),
 ('culpa', 4, 'Imprudência, negligência e imperícia?', 'Ação afoita; falta de cautela; falta de aptidão técnica.'),
 ('culpa', 4, 'Há compensação de culpas?', 'Não. Há concorrência: cada um responde pela sua.'),
 ('culpa', 5, 'Culpa consciente x dolo eventual?', 'Prevê e confia que evita; prevê e aceita.'),
 ('culpa', 5, 'Embriaguez no trânsito significa dolo eventual?', 'Não automaticamente. Há homicídio culposo com embriaguez (CTB, art. 302, § 3º).'),
 ('culpa', 6, 'O que é crime preterdoloso?', 'Dolo no antecedente e culpa no resultado mais grave.'),
 ('culpa', 6, 'Quando o resultado agravador é imputado?', 'Se causado ao menos culposamente (art. 19).'),
 ('erro', 7, 'Erro de tipo inevitável e evitável?', 'Inevitável exclui dolo e culpa; evitável exclui o dolo e permite punir por culpa, se prevista.'),
 ('erro', 7, 'Erro de tipo x erro de proibição?', 'No tipo não sabe o que faz; na proibição sabe, mas acha permitido.'),
 ('erro', 8, 'O que é culpa imprópria?', 'Ato querido, por erro evitável sobre excludente, punido como culposo (art. 20, § 1º).'),
 ('erro', 8, 'Quem responde no erro determinado por terceiro?', 'O terceiro que determina o erro.'),
 ('erro', 9, 'Erro sobre a pessoa: quais qualidades valem?', 'As da vítima pretendida.'),
 ('erro', 10, 'Aberratio ictus x aberratio criminis?', 'Ictus: acerta outra pessoa. Criminis: produz resultado de outra natureza.'),
 ('erro', 10, 'Erro na execução com dois resultados: qual regra?', 'Concurso formal (art. 70).'),
]
CARTOES = [(t, 4, b, p, r) for t, b, p, r in C]
TEMAS = [('dolo', 'Dolo'), ('culpa', 'Culpa e preterdolo'), ('erro', 'Erro de tipo e erros acidentais')]
