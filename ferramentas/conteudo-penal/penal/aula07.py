import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *
from aula04 import ap

M7 = json.load(open(pathlib.Path(__file__).parent.parent / 'penal-m7.json', encoding='utf-8'))
PRF = 'CESPE/Cebraspe · PRF · Policial Rodoviário Federal · '
CF = 'CESPE/Cebraspe · PRF · Curso de Formação · '


def prf(i, comentario, disp, fonte):
    """Itens do curso de formação: a fonte na apostila vem abreviada."""
    r = ap(M7[i], comentario, disp)
    r['fonte']['texto'] = fonte
    return r


B = []

B.append(bloco(
'Ilicitude: conceito e causas de exclusão', 'alta', 'CP, art. 23',
'''Art. 23 - Não há crime quando o agente pratica o fato:
I - em estado de necessidade;
II - em legítima defesa;
III - em estrito cumprimento de dever legal ou no exercício regular de direito.''',
'**Ilicitude** (antijuridicidade) é a **contrariedade** entre o fato típico e o ordenamento. O fato típico é **indício** de ilicitude (teoria da indiciariedade, a **ratio cognoscendi**): presume-se ilícito, **salvo** se houver uma **justificante**. Ela é **objetiva**: olha o fato, não a capacidade do agente (isso é culpabilidade). As quatro causas **gerais** estão no art. 23. Há causas **especiais** na Parte Especial (aborto necessário, art. 128, I) e uma causa **supralegal**, o **consentimento do ofendido**. Presente a excludente, **não há crime**. Para reconhecê-la, a doutrina majoritária exige também o **elemento subjetivo**: o agente precisa **saber** que age na situação justificante.',
['Fato típico é indício de ilicitude.', 'Art. 23: estado de necessidade, legítima defesa, dever legal e exercício de direito.', 'Há causas especiais e uma supralegal.', 'Excluída a ilicitude, não há crime.'],
'LEEE: Legítima defesa, Estado de necessidade, Estrito dever, Exercício de direito.',
['Dizer que a excludente de ilicitude isenta de pena, mas mantém o crime.', 'Misturar inimputabilidade e embriaguez com excludentes de ilicitude.', 'Chamar a ilicitude de subjetiva.'],
[
 ce('Consideram-se excludentes de antijuridicidade do sujeito ativo o estado de necessidade, a legítima defesa e o estrito cumprimento do dever legal.', 'C', 'As três estão no art. 23. A lista não diz que são as únicas.', 'CP, art. 23', CF + '2015 · 2ª turma, 1ª prova'),
 ce('A conduta de um policial rodoviário federal de, no exercício da função, atirar e causar lesão corporal em alguém poderá não ser considerada crime se ele comprovar alguma causa de exclusão de antijuridicidade.', 'C', 'Presente uma justificante, o fato é típico, mas não é ilícito: não há crime.', 'CP, art. 23', CF + '2020 · 3ª turma, 2ª prova'),
 ap(M7[0], 'A ilicitude é objetiva. A capacidade de entender o caráter criminoso pertence à culpabilidade.', 'CP, arts. 23 e 26'),
 ap(M7[1], 'Só o estado de necessidade está no art. 23. As demais dizem respeito à culpabilidade.', 'CP, art. 23, I'),
]))

B.append(bloco(
'Estado de necessidade: requisitos', 'alta', 'CP, art. 24',
'''Art. 24 - Considera-se em estado de necessidade quem pratica o fato para salvar de perigo atual, que não provocou por sua vontade, nem podia de outro modo evitar, direito próprio ou alheio, cujo sacrifício, nas circunstâncias, não era razoável exigir-se.''',
'No **estado de necessidade**, há **dois interesses legítimos em perigo** e um precisa ser sacrificado. Requisitos: **perigo atual** (a lei não fala em iminente); **não provocado por vontade** do agente (a posição majoritária afasta quem causou **dolosamente**); **inevitável** por outro meio; **direito próprio ou alheio**; e **sacrifício não exigível**, ou seja, proporção entre o que se salva e o que se perde. O perigo pode vir da **natureza**, de um **animal** que ataca sozinho ou de **conduta humana**. Cão que ataca por conta própria gera **estado de necessidade**; cão **atiçado** pelo dono é instrumento de agressão e gera **legítima defesa**.',
['Perigo atual, não provocado pela vontade e inevitável.', 'Salva direito próprio ou alheio.', 'Sacrifício não razoavelmente exigível.', 'Animal que ataca sozinho: necessidade. Atiçado: legítima defesa.'],
'Perigo se evita; agressão se repele.',
['Tratar o ataque espontâneo de animal como legítima defesa.', 'Dispensar a inevitabilidade.', 'Reconhecer a excludente a quem provocou o perigo de propósito.'],
[
 ce('O Código Penal Brasileiro (CPB) não considera crime o policial rodoviário federal infringir a legislação agindo em estado de necessidade ou em estrito cumprimento do dever legal.', 'C', 'Nas duas hipóteses a lei diz que não há crime.', 'CP, art. 23, I e III', CF + '2015 · 2ª turma, 2ª prova'),
 ap(M7[3], 'O cão atacou sozinho: não há agressão humana, há perigo atual. O caso é de estado de necessidade, que exclui a ilicitude.', 'CP, arts. 23, I, e 24'),
 ap(M7[4], 'Sacrificou-se patrimônio para salvar uma vida em risco: estado de necessidade.', 'CP, art. 24'),
 ce('Para a configuração do estado de necessidade, o Código Penal exige perigo atual ou iminente, que o agente não tenha provocado por sua vontade.', 'E', 'O art. 24 fala apenas em perigo atual. “Atual ou iminente” é a fórmula da legítima defesa. Na prova de letra de lei, cuidado com a troca.', 'CP, arts. 24 e 25'),
]))

B.append(bloco(
'Estado de necessidade: dever de enfrentar, redução e classificações', 'media', 'CP, art. 24, §§ 1º e 2º',
'''Art. 24, § 1º - Não pode alegar estado de necessidade quem tinha o dever legal de enfrentar o perigo.
§ 2º - Embora seja razoável exigir-se o sacrifício do direito ameaçado, a pena poderá ser reduzida de um a dois terços.''',
'Quem tem **dever legal** de enfrentar o perigo (bombeiro, policial) **não pode** alegar a excludente enquanto o enfrentamento for possível: a lei não exige heroísmo inútil, mas também não aceita fuga cômoda. O CP adotou a **teoria unitária**: só existe estado de necessidade **justificante** (bem salvo de valor **igual ou maior**). Se era **razoável exigir** o sacrifício do bem ameaçado, não há excludente: há **redução de 1/3 a 2/3**. Classificações: **defensivo** (atinge quem causou o perigo) e **agressivo** (atinge inocente, que pode cobrar indenização no cível); **real** e **putativo**; **próprio** e **de terceiro**. É possível o estado de necessidade **recíproco** (dois náufragos e uma tábua). A excludente do fato **se comunica** aos que participam dele.',
['Dever legal de enfrentar: não pode alegar.', 'Teoria unitária: o CP não prevê a necessidade exculpante.', 'Sacrifício exigível: pena reduzida de 1/3 a 2/3.', 'Recíproco é admitido.'],
'Unitária: ou justifica, ou só reduz.',
['Dizer que o CP adotou a teoria diferenciadora.', 'Negar o estado de necessidade recíproco.', 'Transformar a redução do § 2º em isenção de pena.'],
[
 ap(M7[5], 'A excludente se comunica a quem participa do fato. O recíproco é admitido, a inevitabilidade é requisito e o CP não prevê a modalidade exculpante.', 'CP, arts. 23, I, e 24'),
 ce('Aquele que tinha o dever legal de enfrentar o perigo não pode alegar estado de necessidade.', 'C', 'É o texto da lei.', 'CP, art. 24, § 1º'),
 ce('Quando for razoável exigir-se o sacrifício do direito ameaçado, o agente ficará isento de pena.', 'E', 'Não há isenção: a pena pode ser reduzida de um a dois terços.', 'CP, art. 24, § 2º'),
 ce('No estado de necessidade agressivo, a conduta do agente atinge bem de pessoa que não provocou a situação de perigo.', 'C', 'No defensivo, atinge-se quem causou o perigo; no agressivo, um terceiro inocente.', 'CP, art. 24; Código Civil, arts. 929 e 930'),
]))

B.append(bloco(
'Legítima defesa: requisitos', 'alta', 'CP, art. 25',
'''Art. 25 - Entende-se em legítima defesa quem, usando moderadamente dos meios necessários, repele injusta agressão, atual ou iminente, a direito seu ou de outrem.''',
'Requisitos: **agressão humana injusta**; **atual ou iminente**; a **direito próprio ou de terceiro**; **meios necessários**; **uso moderado**; e a **vontade de se defender**. Agressão **passada** é vingança; agressão **futura** não autoriza. A agressão precisa ser **injusta** (ilícita), mas **não precisa ser culpável**: cabe legítima defesa contra **inimputável**. **Não se exige fuga**: ao contrário do estado de necessidade, a lei não pede que o agredido procure outra saída. **Meio necessário** é o menos lesivo **entre os disponíveis** que seja eficaz; mesmo desproporcional, pode ser necessário se for o único.',
['Agressão injusta, atual ou iminente, a direito seu ou de outrem.', 'Meios necessários usados com moderação.', 'Cabe contra inimputável.', 'Não se exige fuga.'],
'Injusta, agora ou já vindo, com o necessário e sem exagero.',
['Admitir defesa contra agressão passada.', 'Exigir que o agredido fuja.', 'Negar legítima defesa contra inimputável.'],
[
 prf(8, 'São os requisitos do art. 25: moderação, meios necessários e agressão injusta, atual ou iminente.', 'CP, art. 25', CF + '2019'),
 ce('Suponha que determinado policial rodoviário federal, em atuação em rodovia federal, tenha disparado arma de fogo contra determinada pessoa com a alegação de legítima defesa. Nessa situação, para que a legítima defesa seja configurada, a agressão contra o policial deverá ter sido injusta, mas também atual ou iminente.', 'C', 'Os dois requisitos são cumulativos.', 'CP, art. 25', CF + '2021 · 1ª prova'),
 ap(M7[6], 'Agressão injusta e atual, reação para repeli-la: legítima defesa, que exclui a ilicitude.', 'CP, arts. 23, II, e 25'),
 ap(M7[7], 'Basta a agressão ser injusta. Ainda que o agressor não seja culpável, a defesa é legítima.', 'CP, art. 25'),
 ce('Age em legítima defesa quem, dois dias depois de agredido, procura o agressor e o fere para revidar.', 'E', 'A agressão já passou. Revide posterior é vingança.', 'CP, art. 25'),
]))

B.append(bloco(
'Legítima defesa: situações especiais, ofendículos e defesa da honra', 'alta', 'CP, art. 25; STF, ADPF 779',
'''Art. 25 - Entende-se em legítima defesa quem, usando moderadamente dos meios necessários, repele injusta agressão, atual ou iminente, a direito seu ou de outrem.''',
'**Real contra real não existe**: se um se defende legitimamente, a conduta dele não é injusta. **Sucessiva**: o primeiro agressor reage ao **excesso** de quem se defendia, e isso é admitido. **Putativa**: o agente **imagina** a agressão; cabe legítima defesa **real** contra ela, e podem coexistir duas putativas. O erro inevitável na putativa **isenta de pena**; o evitável leva à pena do crime culposo, se previsto (art. 20, § 1º). **Ofendículos** (cacos no muro, cerca elétrica) são aceitos quando visíveis e moderados: exercício regular de direito enquanto instalados e **legítima defesa preordenada** quando funcionam contra o invasor. A tese da **legítima defesa da honra** em feminicídio ou agressão contra a mulher é **inconstitucional** (STF, ADPF 779) e usá-la gera **nulidade**.',
['Não há legítima defesa real recíproca.', 'Sucessiva: contra o excesso.', 'Ofendículos moderados excluem a ilicitude.', 'Defesa da honra é inconstitucional (ADPF 779).'],
'Contra defesa legítima não se defende; contra excesso, sim.',
['Admitir legítima defesa real contra legítima defesa real.', 'Tratar ofendículo como estado de necessidade.', 'Aceitar a tese da honra no Tribunal do Júri.'],
[
 ap(M7[9], 'Quem reage a uma defesa legítima não enfrenta agressão injusta. A sucessiva nasce do excesso, os ofendículos não são estado de necessidade, o excesso culposo também se pune e a putativa segue o art. 20, § 1º.', 'CP, arts. 20, § 1º, 23, parágrafo único, e 25'),
 ap(M7[10], 'Instalados com moderação, os ofendículos ficam do lado das excludentes de ilicitude.', 'CP, arts. 23 e 25'),
 ce('A tese da legítima defesa da honra pode ser invocada pela defesa em plenário do Tribunal do Júri, em razão da plenitude de defesa.', 'E', 'O STF a declarou inconstitucional e proibiu seu uso direto ou indireto, sob pena de nulidade.', 'STF, ADPF 779'),
 ce('É admitida a legítima defesa sucessiva, em que o agressor inicial repele o excesso praticado por quem originalmente se defendia.', 'C', 'O excesso é agressão injusta e pode ser repelido.', 'CP, arts. 23, parágrafo único, e 25'),
 ce('É possível a legítima defesa real contra quem age em legítima defesa putativa.', 'C', 'Quem se imagina agredido sem estar pratica, contra o outro, uma agressão injusta.', 'CP, arts. 20, § 1º, e 25'),
]))

B.append(bloco(
'Agente de segurança pública e uso da força', 'alta', 'CP, art. 25, parágrafo único; Lei nº 13.060/2014, art. 2º',
'''CP, art. 25, parágrafo único - Observados os requisitos previstos no caput deste artigo, considera-se também em legítima defesa o agente de segurança pública que repele agressão ou risco de agressão a vítima mantida refém durante a prática de crimes.
Lei nº 13.060/2014, art. 2º, parágrafo único - Não é legítimo o uso de arma de fogo: I - contra pessoa em fuga que esteja desarmada ou que não represente risco imediato de morte ou de lesão aos agentes de segurança pública ou a terceiros; e II - contra veículo que desrespeite bloqueio policial em via pública, exceto quando o ato represente risco de morte ou lesão aos agentes de segurança pública ou a terceiros.''',
'O parágrafo único do art. 25, incluído em **2019**, deixa claro que o agente de segurança que repele agressão **ou risco de agressão** a **refém** age em legítima defesa, **desde que observados os requisitos do caput**: não é licença para atirar. Para o policial rodoviário, a **Lei nº 13.060/2014** manda **priorizar instrumentos de menor potencial ofensivo** (legalidade, necessidade, razoabilidade e proporcionalidade) e diz que **não é legítimo atirar** em **pessoa em fuga desarmada** ou sem risco imediato, nem em **veículo que fura bloqueio**, salvo se o ato trouxer **risco de morte ou lesão**. Havendo ferimentos, é obrigatória a **assistência médica** imediata e a comunicação à família.',
['Refém: legítima defesa, com os requisitos do caput.', 'Não atirar em fugitivo desarmado e sem risco.', 'Não atirar em veículo que fura bloqueio, salvo risco de morte ou lesão.', 'Feriu: socorrer e avisar a família.'],
'Fugiu ou furou o bloqueio sem risco: arma não.',
['Dizer que o parágrafo único dispensa moderação.', 'Considerar sempre legítimo o disparo contra veículo que fura bloqueio.', 'Autorizar disparo contra fugitivo desarmado.'],
[
 ce('Não é legítimo o uso de arma de fogo contra veículo que desrespeite bloqueio policial em via pública, exceto quando o ato represente risco de morte ou lesão aos agentes de segurança pública ou a terceiros.', 'C', 'É o texto da lei.', 'Lei nº 13.060/2014, art. 2º, parágrafo único, II'),
 ce('É legítimo o uso de arma de fogo contra pessoa em fuga desarmada, desde que ela tenha acabado de praticar crime grave.', 'E', 'A gravidade do crime anterior não basta: fugitivo desarmado e sem risco imediato não pode ser alvo.', 'Lei nº 13.060/2014, art. 2º, parágrafo único, I'),
 ce('O agente de segurança pública que repele risco de agressão a vítima mantida refém age em legítima defesa independentemente dos requisitos de moderação e necessidade.', 'E', 'O parágrafo começa por “observados os requisitos previstos no caput”.', 'CP, art. 25, parágrafo único'),
 ce('Considere que um agente de segurança pública, usando moderadamente do meio necessário, atinja sequestrador que está prestes a agredir a pessoa mantida refém. Nessa situação, o agente atua em legítima defesa.', 'C', 'Há risco de agressão a refém e foram respeitados os requisitos.', 'CP, art. 25, caput e parágrafo único'),
]))

B.append(bloco(
'Estrito cumprimento do dever legal', 'alta', 'CP, art. 23, III; CPP, arts. 284, 292 e 301',
'''CP, art. 23, III - em estrito cumprimento de dever legal ou no exercício regular de direito.
CPP, art. 301 - Qualquer do povo poderá e as autoridades policiais e seus agentes deverão prender quem quer que seja encontrado em flagrante delito.''',
'Há **dever** imposto por **lei em sentido amplo** (inclusive decreto ou regulamento) e o agente **fica nos limites** dele. Beneficia sobretudo o **funcionário público**, mas também o **particular** com dever legal. No **flagrante**, o policial **deve** prender (**flagrante obrigatório**): estrito cumprimento do dever legal. O cidadão **pode** prender (**facultativo**): exercício regular de direito. A força para vencer **resistência** à prisão ou à ordem legal, na medida **indispensável**, está coberta pelo dever (CPP, arts. 284 e 292). Se o resistente **agride** o policial, a reação passa a ser **legítima defesa**. A excludente **não combina com crime culposo** e **não autoriza matar**: o disparo letal só se justifica por legítima defesa.',
['Dever previsto em lei, cumprido nos limites.', 'Flagrante do policial: dever. Do povo: direito.', 'Força contra resistência passiva: dever legal.', 'Não vale em crime culposo nem justifica matar por si.'],
'Polícia deve; povo pode.',
['Classificar a prisão feita pelo policial como exercício de direito.', 'Chamar de legítima defesa a imobilização para efetivar prisão.', 'Justificar crime culposo pelo dever legal.'],
[
 ce('Policiais rodoviários federais abordaram, em ponto de bloqueio, veículo conduzido pelo suposto autor de um homicídio e lhe deram voz de prisão. Quanto ao sujeito ativo da prisão, o flagrante é classificado como obrigatório, hipótese em que a ação de prender e as eventuais consequências físicas dela advindas em razão do uso da força se encontram abrigadas pela excludente de ilicitude denominada exercício regular de direito.', 'E', 'O flagrante é obrigatório para o policial, e por isso a excludente é o estrito cumprimento do dever legal.', 'CP, art. 23, III; CPP, art. 301', PRF + '2019 · adaptada'),
 prf(13, 'Imobilizar quem resiste, para efetivar a prisão, é cumprir o dever legal. Não se descreveu agressão a repelir.', 'CP, art. 23, III; CPP, art. 292', CF + '2020 · 3ª turma, 1ª prova'),
 ce('Durante operação em rodovia federal, uma equipe da PRF abordou Pamela e, ao consultar o sistema, o policial verificou que o veículo era clonado. Ele solicitou que Pamela saísse do veículo, mas ela se negou, e o policial usou de força necessária para fazê-la cumprir a ordem. Julgue: ao usar a força para retirar Pamela, o policial agiu sem excesso, amparado pelo estrito cumprimento do dever legal.', 'C', 'A força necessária para fazer cumprir ordem legal resistida está dentro do dever. O item trata só desse ato.', 'CP, art. 23, III; CPP, art. 292', CF + '2019 · 1ª prova · adaptada'),
 ap(M7[11], 'Nenhuma lei impõe o dever de agir com imprudência, negligência ou imperícia.', 'CP, arts. 18, II, e 23, III'),
 ap(M7[12], 'O dever legal exclui a ilicitude, não a culpabilidade.', 'CP, art. 23, III'),
]))

B.append(bloco(
'Exercício regular de direito e consentimento do ofendido', 'media', 'CP, art. 23, III',
'''Art. 23, III - em estrito cumprimento de dever legal ou no exercício regular de direito.''',
'No **exercício regular de direito**, a ordem jurídica **faculta** a conduta: **prisão em flagrante pelo particular**, **esportes** dentro das regras, **intervenção médica** consentida, correção moderada dos pais sem violência, retenção por benfeitorias. O abuso retira a justificante. O **consentimento do ofendido** é causa **supralegal**: exige bem **disponível**, ofendido **capaz** e titular do bem, consentimento **livre** e dado **antes ou durante** o fato. Quando o **não consentimento** faz parte do tipo (violação de domicílio, estupro de pessoa maior e capaz), o consentimento **exclui a própria tipicidade**. A **vida** é indisponível: o consentimento não afasta o homicídio.',
['Direito exercido dentro dos limites.', 'Consentimento: supralegal.', 'Bem disponível, ofendido capaz, consentimento livre, prévio ou simultâneo.', 'Dissenso no tipo: consentimento exclui a tipicidade.'],
'Disponível, capaz, livre e antes do fim.',
['Aceitar consentimento posterior ao fato.', 'Admitir consentimento sobre a vida.', 'Dizer que o consentimento do ofendido está no art. 23.'],
[
 ce('Considere que um particular prenda em flagrante o autor de um furto, empregando apenas a força indispensável. Nessa situação, ele age em exercício regular de direito.', 'C', 'Para o particular, prender em flagrante é faculdade.', 'CP, art. 23, III; CPP, art. 301'),
 ce('O consentimento do ofendido é causa de exclusão da ilicitude expressamente prevista no art. 23 do Código Penal.', 'E', 'É causa supralegal. O art. 23 não o menciona.', 'CP, art. 23'),
 ce('Para excluir a ilicitude, o consentimento pode ser manifestado depois da lesão ao bem jurídico, desde que seja livre.', 'E', 'Precisa ser anterior ou simultâneo à conduta.', 'Doutrina: consentimento do ofendido'),
 ce('Quando o dissentimento da vítima integra o tipo penal, como na violação de domicílio, o consentimento válido afasta a própria tipicidade.', 'C', 'Se a entrada é permitida, falta elemento do tipo.', 'CP, art. 150'),
]))

B.append(bloco(
'Excesso punível', 'alta', 'CP, art. 23, parágrafo único',
'''Art. 23, parágrafo único - O agente, em qualquer das hipóteses deste artigo, responderá pelo excesso doloso ou culposo.''',
'Há **excesso** quando o agente começa **amparado** e **ultrapassa os limites**. Vale para as **quatro** excludentes. **Doloso**: continua porque **quer** (depois de dominar o agressor, segue batendo); responde pelo crime doloso. **Culposo**: excede por **falta de cuidado** ou erro evitável sobre os limites; responde por culpa, se houver o tipo culposo. O excesso **sem dolo nem culpa** não se pune. A doutrina fala ainda em excesso **exculpante**, por medo ou perturbação invencível, que não está no CP e afastaria a culpabilidade. Excesso **intensivo** é no **meio ou na intensidade**; **extensivo**, no **tempo** (continuar depois de cessada a agressão). O que foi feito **antes** do excesso **continua justificado**.',
['Vale para todas as excludentes do art. 23.', 'Pune-se o excesso doloso e o culposo.', 'Intensivo: no grau. Extensivo: no tempo.', 'A parte anterior ao excesso segue justificada.'],
'Passou do ponto, responde pelo que passou.',
['Punir só o excesso doloso.', 'Limitar o excesso à legítima defesa.', 'Perder toda a justificante por causa do excesso final.'],
[
 ap(M7[2], 'Todas as quatro excluem a ilicitude e em todas se pune o excesso doloso ou culposo. O dever legal não é exclusivo de servidor.', 'CP, art. 23 e parágrafo único'),
 ce('O excesso punível aplica-se exclusivamente à legítima defesa.', 'E', 'A lei diz “em qualquer das hipóteses deste artigo”.', 'CP, art. 23, parágrafo único'),
 ce('Considere que um policial, após dominar e algemar o agressor, continue a golpeá-lo deliberadamente. Nessa situação, o policial responderá pelo excesso doloso.', 'C', 'Cessada a agressão, o que vem depois é excesso, e aqui é querido.', 'CP, art. 23, parágrafo único'),
]))

radar = {
 'baseadoEm': 'Edital PRF 2021 (ilicitude: causas de exclusão e excesso punível) e questões Cebraspe do concurso e do curso de formação da PRF e de outras carreiras.',
 'peso': 'Muito alto: é o tema que a banca mais liga à abordagem policial (prisão, resistência, uso da força e disparo).',
 'pegadinhasClassicas': [
  'Prisão em flagrante pelo policial é estrito cumprimento do dever legal; pelo particular, exercício regular de direito.',
  'Imobilizar quem resiste à prisão não é, por si, legítima defesa.',
  'Estado de necessidade pede perigo atual; legítima defesa, agressão atual ou iminente.',
  'Não existe legítima defesa real contra legítima defesa real.',
  'Excesso é punível, doloso ou culposo, em qualquer excludente.',
  'Veículo que fura bloqueio: arma só com risco de morte ou lesão.',
 ],
}

for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if '· PRF ·' in q['fonte']['texto'] else 1))

grava_aula(7, 'Ilicitude e suas excludentes',
 'Estado de necessidade, legítima defesa, dever legal, exercício de direito, consentimento e excesso, com foco na atividade policial.',
 'Edital PRF 2021, Direito Penal, item 4 (ilicitude: causas de exclusão e excesso punível)', 105, radar, B)

C = [
 ('ilicitude', 1, 'Quais as excludentes do art. 23?', 'Estado de necessidade, legítima defesa, estrito cumprimento do dever legal e exercício regular de direito.'),
 ('ilicitude', 1, 'Relação entre fato típico e ilicitude?', 'O fato típico é indício de ilicitude (ratio cognoscendi).'),
 ('necessidade', 2, 'Requisitos do estado de necessidade?', 'Perigo atual, não provocado pela vontade, inevitável, direito próprio ou alheio e sacrifício não exigível.'),
 ('necessidade', 2, 'Cão ataca sozinho x cão atiçado pelo dono?', 'Sozinho: estado de necessidade. Atiçado: legítima defesa.'),
 ('necessidade', 3, 'Quem não pode alegar estado de necessidade?', 'Quem tinha o dever legal de enfrentar o perigo.'),
 ('necessidade', 3, 'Se era exigível o sacrifício do bem ameaçado?', 'Não há excludente; a pena pode ser reduzida de 1/3 a 2/3.'),
 ('legdefesa', 4, 'Requisitos da legítima defesa?', 'Agressão injusta, atual ou iminente, a direito próprio ou de outrem, repelida com os meios necessários usados moderadamente.'),
 ('legdefesa', 4, 'Cabe legítima defesa contra inimputável?', 'Sim. A agressão precisa ser injusta, não culpável.'),
 ('legdefesa', 5, 'Existe legítima defesa real recíproca?', 'Não. Existe a sucessiva, contra o excesso.'),
 ('legdefesa', 5, 'Legítima defesa da honra em feminicídio?', 'Inconstitucional (STF, ADPF 779).'),
 ('legdefesa', 6, 'O que diz o parágrafo único do art. 25?', 'É legítima defesa o agente de segurança que repele agressão ou risco de agressão a refém, observados os requisitos do caput.'),
 ('legdefesa', 6, 'Arma de fogo contra veículo que fura bloqueio?', 'Não é legítima, salvo risco de morte ou lesão (Lei nº 13.060/2014).'),
 ('justificantes', 7, 'Prisão em flagrante pelo policial e pelo particular?', 'Policial: estrito cumprimento do dever legal. Particular: exercício regular de direito.'),
 ('justificantes', 7, 'Dever legal justifica crime culposo?', 'Não.'),
 ('justificantes', 8, 'Requisitos do consentimento do ofendido?', 'Bem disponível, ofendido capaz, consentimento livre, anterior ou simultâneo ao fato.'),
 ('justificantes', 9, 'Qual excesso é punível?', 'O doloso e o culposo, em qualquer excludente.'),
 ('justificantes', 9, 'Excesso intensivo x extensivo?', 'Intensivo: no meio ou na intensidade. Extensivo: no tempo, depois de cessada a situação.'),
]
CARTOES = [(t, 7, b, p, r) for t, b, p, r in C]
TEMAS = [('ilicitude', 'Ilicitude'), ('necessidade', 'Estado de necessidade'), ('legdefesa', 'Legítima defesa'), ('justificantes', 'Dever legal, direito, consentimento e excesso')]
