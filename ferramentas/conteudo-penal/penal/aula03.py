import sys, json, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

Q = json.load(open(pathlib.Path(__file__).parent.parent / 'penal-m3.json', encoding='utf-8'))


def ap(i, comentario, disp):
    """Questão da apostila: enunciado, alternativas, gabarito e fonte como estão lá; comentário reescrito."""
    q = Q[i]
    partes = [p.strip() for p in q['src'].replace('(adaptada)', '').split('—')]
    fonte = 'CESPE/Cebraspe · ' + ' · '.join(p.replace('/', ' · ', 1) for p in partes[1:])
    if '(adaptada)' in q['src']:
        fonte += ' · adaptada'
    stem = re.sub(r'^\s*\d+\.\s*', '', q['stem']).strip()
    g = q['gab'].replace('Gabarito:', '').strip(' .')
    if q['alts']:
        ops = [re.sub(r'^[A-E]\)\s*', '', a).strip() for a in q['alts']]
        return me(stem, ops, g.replace('Letra', '').strip(), comentario, disp, fonte)
    return ce(stem, {'CERTO': 'C', 'ERRADO': 'E'}[g], comentario, disp, fonte)


CF21 = 'CESPE/Cebraspe · PRF · Curso de Formação · 2020 · 1ª prova'
CF20 = 'CESPE/Cebraspe · PRF · Curso de Formação · 2020 · 3ª turma, 1ª prova'
CF19 = 'CESPE/Cebraspe · PRF · Curso de Formação · 2019 · 1ª prova'
CF14 = 'CESPE/Cebraspe · PRF · Curso de Formação · 2014 · 1ª prova'
PRF13 = 'CESPE/Cebraspe · PRF · Policial Rodoviário Federal · 2013'

B = []

B.append(bloco(
'Conceito de crime e os elementos do fato típico', 'alta', 'Lei de Introdução ao Código Penal, art. 1º',
'''Art. 1º - Considera-se crime a infração penal a que a lei comina pena de reclusão ou de detenção, quer isoladamente, quer alternativa ou cumulativamente com a pena de multa; contravenção, a infração penal a que a lei comina, isoladamente, pena de prisão simples ou de multa, ou ambas, alternativa ou cumulativamente.''',
'Há três jeitos de definir crime. **Material**: conduta que lesa ou ameaça um bem jurídico importante. **Formal ou legal**: o que a lei pune com reclusão ou detenção (a contravenção leva prisão simples ou multa). **Analítico**: divide o crime em partes. Para a corrente que prevalece (**tripartida**), crime é **fato típico, ilícito e culpável**. O fato típico, que é o assunto desta aula, tem quatro elementos no crime material consumado: **conduta, resultado naturalístico, nexo causal e tipicidade**. Nos crimes formais, nos de mera conduta e na tentativa, nem sempre há resultado e nexo: sobram **conduta e tipicidade**. Quem pratica crime é, em regra, a pessoa física; a **pessoa jurídica** responde por **crimes ambientais** (CF, art. 225, § 3º), e o STF não exige que uma pessoa física seja processada junto (RE 548.181). A **vítima** é o sujeito passivo; o Estado é sujeito passivo constante de todo crime.',
['Analítico (tripartido): fato típico, ilícito e culpável.', 'Fato típico completo: conduta, resultado, nexo e tipicidade.', 'Crime: reclusão ou detenção. Contravenção: prisão simples ou multa.', 'Pessoa jurídica: responde por crime ambiental.'],
'CoReNeTi: Conduta, Resultado, Nexo, Tipicidade.',
['Incluir a culpabilidade como elemento do fato típico.', 'Exigir resultado naturalístico em todo crime.', 'Dizer que dolo e culpa estão na culpabilidade (isso é do causalismo).'],
[
 ap(0, 'Com o finalismo, dolo e culpa saíram da culpabilidade e foram para a conduta, que está no fato típico.', 'CP, art. 18; teoria finalista'),
 ce('São elementos do fato típico nos crimes materiais consumados a conduta, o resultado, o nexo de causalidade e a tipicidade.', 'C', 'É a composição completa, exigida quando o crime depende de um resultado e ele ocorreu.', 'CP, art. 13'),
 ce('Pela legislação brasileira, a infração punida apenas com prisão simples é classificada como crime.', 'E', 'Prisão simples é pena de contravenção. Crime leva reclusão ou detenção.', 'LICP, art. 1º'),
]))

B.append(bloco(
'Conduta e as teorias da ação', 'alta', 'CP, art. 13, caput',
'''Art. 13 - O resultado, de que depende a existência do crime, somente é imputável a quem lhe deu causa. Considera-se causa a ação ou omissão sem a qual o resultado não teria ocorrido.''',
'Sem **conduta** não há crime: ninguém é punido por pensar. Três teorias disputam o conceito. **Causalista (clássica)**: conduta é o movimento corporal voluntário que muda o mundo; o que o agente queria (dolo ou culpa) só é visto na culpabilidade. **Finalista** (Welzel), a que o Código segue na parte geral desde 1984: conduta é a ação ou omissão humana, consciente e voluntária, **dirigida a um fim**. Por isso **dolo e culpa estão no fato típico**, e o dolo é **natural**: é só consciência e vontade; a consciência da ilicitude ficou na culpabilidade. **Social**: conduta é o comportamento com relevância social. A conduta tem duas formas (**ação** e **omissão**) e uma fase interna (escolher o fim e os meios) e outra externa (executar). Cogitação sozinha nunca é punida.',
['Finalismo: conduta dirigida a um fim.', 'Dolo e culpa ficam na conduta, no fato típico.', 'Dolo natural: sem consciência da ilicitude.', 'Pensamento não se pune.'],
'Finalista: toda conduta tem um fim, e o dolo viajou junto com ela.',
['Colocar a consciência atual da ilicitude dentro do dolo finalista.', 'Atribuir ao causalismo a análise do dolo na conduta.'],
[
 ap(1, 'A conduta, para o finalismo, é dirigida a um fim e carrega uma escolha de valor. É a descrição aceita pela banca.', 'Teoria finalista da ação'),
 ap(2, 'No finalismo o dolo é natural. A consciência da ilicitude é potencial e está na culpabilidade.', 'CP, art. 21; teoria finalista'),
 ce('Para a teoria causalista, o dolo e a culpa são analisados na culpabilidade, e não na conduta.', 'C', 'No modelo clássico, a conduta é um processo causal sem conteúdo de vontade dirigida; o psicológico fica na culpabilidade.', 'Teoria causalista'),
 ce('A mera cogitação de praticar um crime, ainda que revelada a um amigo, já constitui conduta punível.', 'E', 'Cogitar é fase interna e não se pune. A lei só pune ajustes e instigações sem execução quando há previsão expressa.', 'CP, art. 31'),
]))

B.append(bloco(
'Quando não há conduta: causas que excluem o fato típico', 'alta', 'CP, art. 22',
'''Art. 22 - Se o fato é cometido sob coação irresistível ou em estrita obediência a ordem, não manifestamente ilegal, de superior hierárquico, só é punível o autor da coação ou da ordem.''',
'Se falta **vontade**, falta conduta, e o fato é **atípico**. As hipóteses clássicas são: **coação física irresistível** (o corpo é usado como objeto: alguém segura sua mão e a força a apertar o gatilho), **caso fortuito e força maior**, **atos reflexos** (reação automática a um choque) e **estados de inconsciência** (sonambulismo, hipnose). A grande armadilha é a **coação moral irresistível** (“assine ou mato seu filho”): ali existe vontade, só que viciada; o fato continua típico e ilícito, e o que cai é a **culpabilidade** (art. 22), punindo-se o coator. A **embriaguez voluntária ou culposa não exclui** a conduta nem a imputabilidade (art. 28, II). E o **erro de tipo** não apaga a conduta, apaga o **dolo** (assunto da próxima aula).',
['Coação física irresistível: exclui a conduta (fato atípico).', 'Coação moral irresistível: exclui a culpabilidade.', 'Reflexo, sonambulismo, hipnose, caso fortuito e força maior: não há conduta.', 'Embriaguez voluntária não exclui.'],
'Física tira o fato; moral tira a culpa.',
['Dizer que a coação física exclui a culpabilidade.', 'Tratar a coação moral como causa de atipicidade.', 'Confundir ato reflexo com ato impulsivo ou explosão emocional, que não excluem a conduta.'],
[
 ce('O caso fortuito, a força maior e a coação física irresistível afastam a tipicidade do fato eventualmente produzido.', 'C', 'Nos três falta conduta voluntária, e sem conduta não há fato típico.', 'CP, arts. 13 e 22', CF14),
 ap(16, 'A coação física elimina a vontade e, com ela, a conduta. Quem exclui a culpabilidade é a coação moral.', 'CP, art. 22'),
 ce('Quem, sob coação moral irresistível, pratica fato previsto como crime realiza fato atípico.', 'E', 'O fato é típico e ilícito. Exclui-se a culpabilidade do coagido e pune-se o coator.', 'CP, art. 22'),
 ce('A lesão causada por um movimento puramente reflexo não configura conduta penalmente relevante.', 'C', 'O reflexo não é comandado pela vontade.', 'CP, art. 13'),
 ce('A embriaguez voluntária completa exclui a conduta, pois o agente não tem controle sobre os próprios atos.', 'E', 'A lei diz que a embriaguez voluntária ou culposa não exclui a imputabilidade.', 'CP, art. 28, II'),
]))

B.append(bloco(
'Ação, omissão própria e omissão imprópria', 'alta', 'CP, art. 13, § 2º, e art. 135',
'''Art. 13, § 2º - A omissão é penalmente relevante quando o omitente devia e podia agir para evitar o resultado. O dever de agir incumbe a quem:
a) tenha por lei obrigação de cuidado, proteção ou vigilância;
b) de outra forma, assumiu a responsabilidade de impedir o resultado;
c) com seu comportamento anterior, criou o risco da ocorrência do resultado.

Art. 135 - Deixar de prestar assistência, quando possível fazê-lo sem risco pessoal, à criança abandonada ou extraviada, ou à pessoa inválida ou ferida, ao desamparo ou em grave e iminente perigo; ou não pedir, nesses casos, o socorro da autoridade pública:
Pena - detenção, de um a seis meses, ou multa.''',
'Crime **comissivo** é feito agindo. No **omissivo próprio**, o próprio tipo descreve o “não fazer” (omissão de socorro): qualquer pessoa pode cometer, basta deixar de agir, não depende de resultado e **não admite tentativa**. No **omissivo impróprio** (comissivo por omissão), o tipo descreve uma ação (matar), mas responde por ela quem **devia e podia** evitar o resultado: é o **garantidor**. São só três fontes (rol **taxativo**): **lei** (pais, policial, bombeiro), **assunção** da responsabilidade (babá, salva-vidas contratado, quem se oferece para cuidar) e **ingerência**, ou seja, quem criou o risco (quem empurra o colega na piscina). Atenção ao “**podia**”: se agir era impossível, não há omissão relevante. O garantidor responde pelo **resultado** (homicídio, doloso ou culposo), e não por omissão de socorro. E é preciso que a ação devida, com alta probabilidade, tivesse **evitado** o resultado. Esse crime **admite tentativa** quando doloso. No trânsito, o condutor que se envolve no acidente e não socorre tem regra própria no CTB (arts. 302, § 1º, III, 303 e 304).',
['Omissivo próprio: o tipo já descreve a omissão; qualquer pessoa.', 'Omissivo impróprio: só o garantidor; responde pelo resultado.', 'Garantidor: lei, assunção ou criação do risco.', 'Exige dever e possibilidade de agir.'],
'Garantidor é LAR: Lei, Assumiu, criou o Risco.',
['Dizer que o rol do art. 13, § 2º, é exemplificativo.', 'Fazer o garantidor responder só por omissão de socorro.', 'Esquecer o requisito “podia agir”.'],
[
 ce('Uma pessoa que tenha condições e o dever de agir em determinada situação, mas não o faz, comete crime omissivo impróprio, passando a responder pelo resultado da omissão.', 'C', 'É a figura do garantidor: dever e poder de agir, com imputação do resultado.', 'CP, art. 13, § 2º', CF20),
 ce('Em crimes omissivos impróprios a omissão é penalmente relevante para quem tenha por lei obrigação de cuidado, proteção ou vigilância, o que se aplica ao policial, quando, em serviço, assume a posição de garante.', 'C', 'O policial em serviço está na alínea a: obrigação legal de proteção.', 'CP, art. 13, § 2º, a', CF14),
 ce('Considere que Mateus, de quatorze anos de idade, filho de Leandro, policial rodoviário federal, tenha pegado a arma do pai, deixada sobre a mesa por descuido, levado a arma para a escola e efetuado um disparo fatal contra um colega, com intuito de vingança. Nessa situação, Leandro responderá pelo homicídio culposo da vítima, em razão de omissão culposa, o que viola o dever de garantidor, em concurso com omissão de cautela.', 'E', 'O descuido com a arma é punido como omissão de cautela. A morte veio de ato intencional do filho, e o pai não era garantidor da vítima a ponto de responder pelo homicídio.', 'Lei nº 10.826/2003, art. 13; CP, art. 13', CF19 + ' · adaptada'),
 ap(3, 'No omissivo impróprio o nexo é de evitação: só se imputa o resultado se a ação devida, com alta probabilidade, o teria impedido.', 'CP, art. 13, § 2º'),
 ap(4, 'As três alíneas são as únicas fontes do dever. Ampliar prejudicaria o réu.', 'CP, art. 13, § 2º'),
 ap(5, 'Ação e omissão são as duas formas de conduta que podem preencher um fato típico.', 'CP, art. 13'),
 ce('Quem, podendo fazê-lo sem risco pessoal, deixa de socorrer um desconhecido ferido na rua, sem ter qualquer dever especial de proteção, responde pela morte que sobrevier, por omissão imprópria.', 'E', 'Sem posição de garantidor, a resposta é por omissão de socorro, com a pena triplicada se resulta morte.', 'CP, art. 135, parágrafo único'),
 ce('Os crimes omissivos próprios não admitem tentativa.', 'C', 'Ou o agente deixa de agir quando devia, e o crime está consumado, ou ainda há tempo de agir e não há crime.', 'CP, art. 135'),
]))

B.append(bloco(
'Resultado: crimes materiais, formais e de mera conduta', 'alta', 'CP, art. 14, I',
'''Art. 14 - Diz-se o crime:
I - consumado, quando nele se reúnem todos os elementos de sua definição legal;''',
'**Resultado naturalístico** é a mudança no mundo físico causada pela conduta (a morte, o patrimônio perdido). **Resultado jurídico** (ou normativo) é a lesão ou o perigo ao bem protegido: todo crime tem. Pela exigência do resultado naturalístico, os crimes se dividem em três. **Material**: só se consuma com o resultado (homicídio). **Formal** (consumação antecipada): o tipo prevê o resultado, mas não exige que aconteça; a **extorsão** se consuma sem a vantagem (STJ, Súmula 96) e a **corrupção de menores** dispensa prova de que o menor se corrompeu (STJ, Súmula 500). **Mera conduta**: o tipo nem prevê resultado (violação de domicílio, desobediência). Caso à parte: nos crimes **materiais contra a ordem tributária** (Lei nº 8.137/1990, art. 1º, I a IV) não há crime tipificado antes do **lançamento definitivo** do tributo (Súmula Vinculante 24). No formal, o resultado que acontece depois é **exaurimento**.',
['Material: exige o resultado. Formal: prevê, mas dispensa. Mera conduta: nem prevê.', 'Resultado jurídico existe em todo crime.', 'Nexo causal só interessa onde há resultado naturalístico.', 'Extorsão é formal (Súmula 96/STJ).'],
'Material precisa, formal dispensa, mera conduta nem pensa.',
['Chamar extorsão de crime material.', 'Estudar nexo causal em crime de mera conduta.', 'Confundir exaurimento com consumação.'],
[
 ap(12, 'É a diferença exata entre as duas categorias.', 'CP, art. 14, I'),
 ap(13, 'Sem resultado naturalístico não existe elo causal a investigar.', 'CP, art. 13'),
 ce('A extorsão consuma-se somente com a obtenção da vantagem econômica indevida pelo agente.', 'E', 'É crime formal: consuma-se com o constrangimento e o comportamento exigido da vítima, mesmo sem a vantagem.', 'CP, art. 158; STJ, Súmula 96'),
 ce('Não se tipifica crime material contra a ordem tributária, previsto no art. 1º, incisos I a IV, da Lei nº 8.137/1990, antes do lançamento definitivo do tributo.', 'C', 'É o texto da súmula vinculante.', 'STF, Súmula Vinculante 24'),
 ce('Há crimes sem resultado jurídico, como os de mera conduta.', 'E', 'Os de mera conduta não têm resultado naturalístico, mas ofendem ou ameaçam um bem jurídico.', 'Princípio da ofensividade'),
]))

B.append(bloco(
'Nexo causal e as concausas', 'alta', 'CP, art. 13, caput',
'''Art. 13 - O resultado, de que depende a existência do crime, somente é imputável a quem lhe deu causa. Considera-se causa a ação ou omissão sem a qual o resultado não teria ocorrido.''',
'O Código adota a **equivalência dos antecedentes** (conditio sine qua non): é causa tudo sem o qual o resultado não teria acontecido. O teste é a **eliminação hipotética**: apague a conduta; se o resultado some junto, ela é causa. Para a cadeia não voltar até o fabricante da arma, o filtro é o **dolo ou a culpa**. **Concausa** é outra causa que se soma. Se for **absolutamente independente** (nada tem a ver com a conduta), seja anterior, simultânea ou posterior, o agente **não responde pelo resultado**, só pelo que fez (em regra, **tentativa**): A envenena B, mas B morre antes de um tiro dado por C. Se for **relativamente independente** e **preexistente** ou **concomitante** (a hemofilia da vítima, o susto que causa um colapso durante os tiros), o agente **responde pelo resultado**, desde que haja dolo ou culpa em relação a ele. A superveniente relativamente independente tem regra própria, no próximo tópico.',
['Regra: equivalência dos antecedentes.', 'Teste: eliminação hipotética.', 'Absolutamente independente: não responde pelo resultado.', 'Relativamente independente preexistente ou concomitante: responde.'],
'Absoluta: lavo as mãos do resultado. Relativa de antes ou de agora: o resultado é meu.',
['Dizer que a regra do CP é a causalidade adequada.', 'Tratar equivalência dos antecedentes e causalidade adequada como sinônimos.', 'Aplicar a exclusão do § 1º a concausa preexistente.'],
[
 ap(7, 'O susto veio durante os disparos (concomitante) e só existiu por causa deles (relativamente independente).', 'CP, art. 13, caput'),
 ap(10, 'São teorias diferentes. A regra é a equivalência; a adequação aparece no § 1º.', 'CP, art. 13, caput e § 1º'),
 ce('A deseja matar B e atira, mas a perícia comprova que B morreu exclusivamente por veneno ingerido antes do disparo, ministrado por outra pessoa sem qualquer ajuste com A. Nessa situação, A não responde pelo homicídio consumado.', 'C', 'Causa preexistente absolutamente independente: eliminado o tiro, a morte ocorre do mesmo modo. A responde por tentativa se atingiu pessoa ainda viva.', 'CP, art. 13, caput'),
 ce('Segundo o processo de eliminação hipotética, considera-se causa o antecedente que, suprimido mentalmente, faz desaparecer o resultado como ele ocorreu.', 'C', 'É o método usado pela teoria da equivalência.', 'CP, art. 13, caput'),
 ce('O agente que, com intenção de matar, fere pessoa que sabe ser hemofílica, vindo ela a morrer em razão da doença agravada pelo ferimento, responde apenas por lesão corporal.', 'E', 'Concausa preexistente relativamente independente não rompe o nexo. Querendo matar e sabendo da condição, responde por homicídio consumado.', 'CP, arts. 13 e 121'),
]))

B.append(bloco(
'Concausa superveniente: a regra do § 1º', 'alta', 'CP, art. 13, § 1º',
'''Art. 13, § 1º - A superveniência de causa relativamente independente exclui a imputação quando, por si só, produziu o resultado; os fatos anteriores, entretanto, imputam-se a quem os praticou.''',
'Aqui o Código troca de régua e usa a **causalidade adequada**. A pergunta é: o que veio depois **produziu o resultado por si só**? Se **sim**, rompeu o curso normal: o agente **não responde pelo resultado**, só pelo que já tinha feito (tentativa, se queria matar). Exemplos: a vítima ferida morre no **acidente da ambulância** ou no **incêndio do hospital**. Se **não**, porque o que veio depois é **desdobramento natural** do ferimento, o agente **responde pelo resultado**: **infecção** do ferimento, complicação da **cirurgia** necessária e, para a jurisprudência dominante, a infecção hospitalar. Repare na frase final: os **fatos anteriores continuam imputados**.',
['Superveniente relativa que por si só produz o resultado: exclui a imputação.', 'Desdobramento natural da lesão: responde pelo resultado.', 'Os atos já praticados continuam puníveis.'],
'Ambulância bateu: tentativa. Ferida infeccionou: consumado.',
['Dizer que a superveniente relativamente independente nunca exclui a imputação.', 'Absolver o agente de tudo quando o § 1º se aplica.'],
[
 ap(8, 'A lei diz o oposto: se por si só produziu o resultado, exclui a imputação dele.', 'CP, art. 13, § 1º'),
 ce('Vítima de disparos efetuados com intenção de matar é socorrida e morre em razão de colisão da ambulância que a levava ao hospital. Nesse caso, o autor dos disparos responde por tentativa de homicídio.', 'C', 'A colisão é causa superveniente relativamente independente que, sozinha, produziu a morte.', 'CP, art. 13, § 1º'),
 ce('Se a vítima esfaqueada morre em decorrência de infecção do próprio ferimento, o autor das facadas, que agiu com intenção de matar, responde por homicídio consumado.', 'C', 'A infecção é desdobramento do ferimento e não produziu o resultado por si só.', 'CP, art. 13, § 1º'),
 ce('Excluída a imputação do resultado pela causa superveniente relativamente independente, o agente fica isento de responsabilidade também pelos atos que já havia praticado.', 'E', 'A segunda parte do parágrafo manda imputar os fatos anteriores a quem os praticou.', 'CP, art. 13, § 1º'),
]))

B.append(bloco(
'Teoria da imputação objetiva', 'media', 'Construção doutrinária (Roxin), lida junto com o art. 13 do CP',
'''Não há artigo próprio no Código Penal. A teoria completa o nexo físico do art. 13 com critérios de valoração do risco.''',
'A equivalência dos antecedentes é larga demais. A **imputação objetiva** acrescenta um filtro, antes mesmo de olhar dolo ou culpa. Na formulação de Roxin, o resultado só é atribuído quando a conduta: **1)** cria ou aumenta um **risco**; **2)** esse risco é **proibido**; **3)** o risco **se realiza no resultado**, dentro do que a norma quer evitar. Não há imputação quando o agente **diminui o risco** (empurra a pessoa e a salva de um golpe pior, ainda que a machuque), age dentro do **risco permitido** (dirigir respeitando as regras) ou quando o resultado fica **fora do alcance** da norma. A **autocolocação da vítima em perigo**, de forma livre e consciente, também afasta a imputação. Jakobs acrescenta ideias como **confiança** (posso esperar que os outros cumpram seu papel) e **proibição de regresso** (quem age no seu papel normal não responde pelo desvio alheio). A teoria **não substitui** o texto do art. 13: complementa.',
['Exige risco proibido criado ou aumentado e realizado no resultado.', 'Diminuir risco ou agir no risco permitido: não há imputação.', 'Autocolocação da vítima em perigo afasta.', 'É um filtro sobre o nexo físico.'],
'Risco criado, proibido e realizado.',
['Dizer que a teoria amplia a responsabilidade penal.', 'Dizer que está expressa no Código Penal.', 'Bastar o nexo físico para imputar o resultado.'],
[
 ap(9, 'Risco permitido e diminuição do risco são as saídas clássicas da teoria.', 'Teoria da imputação objetiva'),
 ce('Para a teoria da imputação objetiva, basta a comprovação do nexo físico de causalidade para que o resultado seja atribuído ao agente.', 'E', 'O nexo físico é o ponto de partida. Faltam o risco proibido e a sua realização no resultado.', 'Teoria da imputação objetiva'),
 ce('Não há imputação objetiva do resultado quando o agente, para evitar que a vítima seja atingida na cabeça por um objeto, a empurra e lhe causa escoriações no braço.', 'C', 'Ele diminuiu o risco ao bem jurídico.', 'Teoria da imputação objetiva'),
 ce('Motorista que trafega observando todas as regras de circulação e atinge pedestre que se atira repentinamente à frente do veículo atua dentro do risco permitido, o que afasta a imputação do resultado.', 'C', 'O risco inerente ao trânsito regular é tolerado, e a própria vítima criou o perigo que se realizou.', 'Teoria da imputação objetiva'),
]))

B.append(bloco(
'Tipicidade: formal, material e adequação ao tipo', 'alta', 'CP, art. 14, II; art. 29',
'''Art. 14, II - tentado, quando, iniciada a execução, não se consuma por circunstâncias alheias à vontade do agente.

Art. 29 - Quem, de qualquer modo, concorre para o crime incide nas penas a este cominadas, na medida de sua culpabilidade.''',
'**Tipo** é o modelo escrito na lei; **tipicidade** é o encaixe do fato nele. A **formal** é o encaixe no texto. A **material** exige lesão ou perigo **relevante** ao bem protegido: é ela que falta na **insignificância**. Para Zaffaroni, há ainda a **tipicidade conglobante**: não é típico o que outra norma do ordenamento manda ou fomenta. A adequação pode ser **imediata** (direta: matar encaixa no art. 121) ou **mediata**, quando precisa de uma **norma de extensão**: **tentativa** (art. 14, II), **participação** (art. 29) e **omissão do garantidor** (art. 13, § 2º). O tipo tem elementos **objetivos** (descrevem algo que se percebe: “matar alguém”), **normativos** (pedem juízo de valor: “coisa alheia”, “sem justa causa”) e **subjetivos** (intenção especial: “para si ou para outrem”). Pela teoria da **indiciariedade** (ratio cognoscendi), a que prevalece, o fato típico **presume** a ilicitude, que pode ser afastada por uma excludente. Por isso pode haver **tipicidade sem ilicitude** (legítima defesa) e **ilicitude sem culpabilidade** (menor de idade, coação moral).',
['Formal: encaixe no texto. Material: ofensa relevante.', 'Adequação mediata: tentativa, participação e omissão imprópria.', 'Elementos objetivos, normativos e subjetivos.', 'Tipicidade é indício de ilicitude.'],
'Mediata precisa de ponte: art. 14, II; art. 29; art. 13, § 2º.',
['Dizer que todo fato típico é ilícito.', 'Classificar a consumação direta como adequação mediata.', 'Confundir elemento normativo com subjetivo.'],
[
 ce('O ordenamento jurídico brasileiro prevê a possibilidade de ocorrência de tipicidade sem antijuridicidade, assim como de antijuridicidade sem culpabilidade.', 'C', 'Legítima defesa: fato típico e lícito. Inimputável: fato típico e ilícito, sem culpabilidade.', 'CP, arts. 23, 26 e 27', PRF13),
 ce('A tentativa é exemplo de adequação típica de subordinação mediata, pois depende da conjugação do tipo penal com uma norma de extensão.', 'C', 'O art. 14, II, estende o tipo ao crime que não se consumou.', 'CP, art. 14, II'),
 ce('O princípio da insignificância, quando aplicável, afasta a tipicidade formal da conduta.', 'E', 'A conduta continua encaixada no texto. O que se afasta é a tipicidade material.', 'STF, HC 84.412'),
 ce('Pela teoria da indiciariedade, a prática de um fato típico faz presumir de modo absoluto a sua ilicitude.', 'E', 'A presunção é relativa: cede diante de uma excludente de ilicitude.', 'CP, art. 23'),
 ce('No crime de furto, a expressão “alheia”, que qualifica a coisa subtraída, é elemento normativo do tipo.', 'C', 'Saber se a coisa é alheia exige um juízo jurídico.', 'CP, art. 155'),
]))

B.append(bloco(
'Classificação dos crimes que a banca mistura', 'alta', 'CTB, arts. 306 e 309',
'''Art. 306. Conduzir veículo automotor com capacidade psicomotora alterada em razão da influência de álcool ou de outra substância psicoativa que determine dependência:

Art. 309. Dirigir veículo automotor, em via pública, sem a devida Permissão para Dirigir ou Habilitação ou, ainda, se cassado o direito de dirigir, gerando perigo de dano:''',
'**Quem pode praticar**: **comum** (qualquer pessoa), **próprio** (exige qualidade especial, como funcionário público; admite coautoria) e **de mão própria** (só a pessoa em si, como o falso testemunho). **Ofensa**: **de dano** (lesa o bem) ou **de perigo**; o perigo é **concreto** quando precisa ser demonstrado (art. 309 do CTB, “gerando perigo de dano”; STF, Súmula 720) e **abstrato** quando a lei o presume (art. 306; e art. 310, STJ, Súmula 575). **Tempo**: **instantâneo** (consuma-se num momento), **permanente** (a consumação dura enquanto o agente quiser: sequestro; cabe flagrante a qualquer tempo) e **instantâneo de efeitos permanentes** (o efeito fica sem depender do agente: homicídio). **Atos**: **unissubsistente** (um só ato, sem tentativa) e **plurissubsistente** (vários, com tentativa possível). **Pessoas**: **unissubjetivo** (um basta) e **plurissubjetivo** (exige vários: associação criminosa). **Habitual**: só existe com a repetição (exercício ilegal da medicina).',
['Próprio admite coautoria; mão própria, em regra, só participação.', 'CTB 309: perigo concreto. CTB 306 e 310: perigo abstrato.', 'Permanente: consumação se prolonga por vontade do agente.', 'Unissubsistente e habitual não admitem tentativa.'],
'309 tem que mostrar o perigo; 306 e 310 o perigo já vem de fábrica.',
['Exigir perigo concreto no art. 310 do CTB.', 'Dizer que homicídio é crime permanente.', 'Confundir crime próprio com crime de mão própria.'],
[
 ce('O crime de permitir, confiar ou entregar a direção de veículo automotor a pessoa não habilitada exige a ocorrência de lesão ou de perigo de dano concreto na condução do veículo.', 'E', 'Basta entregar a direção: o perigo é presumido.', 'CTB, art. 310; STJ, Súmula 575'),
 ce('O crime de dirigir veículo automotor em via pública sem habilitação, previsto no CTB, exige que a conduta gere perigo de dano.', 'C', 'O próprio tipo traz a exigência: sem o perigo, há só a infração administrativa.', 'CTB, art. 309; STF, Súmula 720'),
 ce('O sequestro é crime permanente, de modo que o agente pode ser preso em flagrante enquanto a vítima estiver privada de sua liberdade.', 'C', 'A consumação se renova durante toda a privação.', 'CP, art. 148; CPP, art. 303'),
 ce('Crime próprio e crime de mão própria são expressões sinônimas.', 'E', 'O próprio exige qualidade especial, mas aceita coautoria. O de mão própria só pode ser executado pessoalmente.', 'Classificação doutrinária'),
]))

radar = {
 'baseadoEm': 'Edital PRF 2021 (Tipicidade) e questões Cebraspe do concurso e do curso de formação da PRF e de outras carreiras policiais e jurídicas.',
 'peso': 'Alto: omissão, concausas e causas que excluem a conduta aparecem com frequência, muitas vezes em historinha com policial.',
 'pegadinhasClassicas': [
  'Coação física exclui o fato típico; coação moral exclui a culpabilidade.',
  'O dever de agir do garantidor tem rol taxativo e exige que ele pudesse agir.',
  'Causa superveniente só exclui o resultado quando, por si só, o produziu.',
  'Equivalência dos antecedentes é a regra; causalidade adequada, a exceção do § 1º.',
  'Insignificância atinge a tipicidade material, não a formal.',
  'CTB: art. 309 é perigo concreto; arts. 306 e 310, perigo abstrato.',
 ],
}

for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if '· PRF ·' in q['fonte']['texto'] else 1))

grava_aula(3, 'Fato típico e tipicidade',
 'Os quatro elementos do fato típico: conduta, resultado, nexo causal e tipicidade, com omissão, concausas e classificação dos crimes.',
 'Edital PRF 2021, Direito Penal, item 3 (Tipicidade)', 95, radar, B)

C = [
 ('fato', 1, 'Quais os elementos do fato típico no crime material consumado?', 'Conduta, resultado, nexo causal e tipicidade.'),
 ('fato', 2, 'Onde ficam o dolo e a culpa no finalismo?', 'Na conduta, dentro do fato típico.'),
 ('fato', 3, 'Coação física x coação moral irresistível?', 'Física exclui a conduta (fato atípico). Moral exclui a culpabilidade.'),
 ('fato', 3, 'Cite causas que excluem a conduta.', 'Coação física irresistível, caso fortuito, força maior, ato reflexo e inconsciência.'),
 ('omissao', 4, 'Quais as três fontes do dever de garantidor?', 'Obrigação legal, assunção da responsabilidade e criação do risco.'),
 ('omissao', 4, 'Omissivo próprio admite tentativa?', 'Não.'),
 ('omissao', 4, 'Pelo que responde o garantidor que se omite?', 'Pelo próprio resultado (por exemplo, homicídio), doloso ou culposo.'),
 ('resultado', 5, 'Material, formal e mera conduta: a diferença?', 'Material exige o resultado; formal prevê e dispensa; mera conduta nem prevê.'),
 ('resultado', 5, 'A extorsão depende da obtenção da vantagem?', 'Não (STJ, Súmula 96).'),
 ('nexo', 6, 'Qual a teoria do nexo causal adotada como regra?', 'Equivalência dos antecedentes (conditio sine qua non).'),
 ('nexo', 6, 'Concausa absolutamente independente: o agente responde pelo resultado?', 'Não. Responde pelo que fez, em regra por tentativa.'),
 ('nexo', 7, 'Quando a causa superveniente relativamente independente exclui a imputação?', 'Quando, por si só, produziu o resultado.'),
 ('nexo', 7, 'Acidente da ambulância e infecção do ferimento: o que muda?', 'Acidente: tentativa. Infecção: resultado consumado.'),
 ('nexo', 8, 'Quais os três passos da imputação objetiva?', 'Criar ou aumentar risco, risco proibido e realização do risco no resultado.'),
 ('tipicidade', 9, 'Quais as normas de extensão da adequação típica mediata?', 'Tentativa (art. 14, II), participação (art. 29) e omissão do garantidor (art. 13, § 2º).'),
 ('tipicidade', 9, 'O que é tipicidade material?', 'Lesão ou perigo relevante ao bem jurídico.'),
 ('classificacao', 10, 'CTB 309 e 310: perigo concreto ou abstrato?', '309 concreto (STF, Súmula 720); 310 abstrato (STJ, Súmula 575).'),
 ('classificacao', 10, 'Crime próprio x de mão própria?', 'Próprio exige qualidade e admite coautoria; mão própria só se executa pessoalmente.'),
 ('classificacao', 10, 'Permanente x instantâneo de efeitos permanentes?', 'No permanente a consumação dura pela vontade do agente; no outro só o efeito permanece.'),
]
CARTOES = [(t, 3, b, p, r) for t, b, p, r in C]
TEMAS = [('fato', 'Fato típico e conduta'), ('omissao', 'Omissão'), ('resultado', 'Resultado'), ('nexo', 'Nexo causal'), ('tipicidade', 'Tipicidade'), ('classificacao', 'Classificação dos crimes')]
