import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *
from aula04 import ap

M6 = json.load(open(pathlib.Path(__file__).parent.parent / 'penal-m6.json', encoding='utf-8'))
PF13 = 'CESPE/Cebraspe · Polícia Federal · Delegado · 2013'


def pf(i, comentario, disp):
    """Questões da Polícia Federal: a fonte na apostila não começa pela banca."""
    q = dict(M6[i], src='CESPE — Polícia Federal, Delegado — 2013')
    r = ap(q, comentario, disp)
    r['fonte']['texto'] = PF13
    return r


M6[23]['src'] = 'CESPE — SEJUS-ES, Agente Penitenciário — 2009'  # ano conferido no QConcursos (Q82188)

B = []

B.append(bloco(
'Punibilidade e as causas de extinção', 'alta', 'CP, arts. 107 e 108',
'''Art. 107 - Extingue-se a punibilidade:
I - pela morte do agente;
II - pela anistia, graça ou indulto;
III - pela retroatividade de lei que não mais considera o fato como criminoso;
IV - pela prescrição, decadência ou perempção;
V - pela renúncia do direito de queixa ou pelo perdão aceito, nos crimes de ação privada;
VI - pela retratação do agente, nos casos em que a lei a admite;
IX - pelo perdão judicial, nos casos previstos em lei.
Art. 108 - A extinção da punibilidade de crime que é pressuposto, elemento constitutivo ou circunstância agravante de outro não se estende a este. Nos crimes conexos, a extinção da punibilidade de um deles não impede, quanto aos outros, a agravação da pena resultante da conexão.''',
'**Punibilidade** é a possibilidade de o Estado **aplicar ou executar a pena**. Extinta a punibilidade, o crime continua tendo acontecido, mas a pena não pode mais ser imposta ou cumprida (a **anistia** e a **abolitio criminis** vão além e apagam o caráter penal do fato). O rol do art. 107 é **exemplificativo**: há outras causas, como a **reparação do dano no peculato culposo** antes da sentença irrecorrível (art. 312, § 3º), o **pagamento** nos crimes tributários (Lei nº 10.684/2003, art. 9º, § 2º), o fim do prazo da **suspensão condicional do processo** sem revogação (Lei nº 9.099/1995, art. 89, § 5º) e o cumprimento do **acordo de não persecução penal** (CPP, art. 28-A, § 13). Não confunda com as **escusas absolutórias** (art. 181): ali o agente já nasce **isento de pena**. O art. 108 trata a extinção como **autônoma**: a prescrição do furto não apaga a receptação da coisa furtada.',
['Punibilidade: poder de aplicar ou executar a pena.', 'Rol do art. 107 é exemplificativo.', 'Extinção do crime pressuposto não se estende ao outro.', 'Nos conexos, a agravação pela conexão permanece.'],
'O que some em um crime não contamina o outro.',
['Dizer que o rol do art. 107 é taxativo.', 'Estender à receptação a extinção da punibilidade do furto anterior.', 'Confundir escusa absolutória com causa de extinção.'],
[
 ap(M6[0], 'A lei diz o contrário: a extinção da punibilidade do crime pressuposto, elemento ou agravante não se estende ao outro.', 'CP, art. 108'),
 ap(M6[1], 'Existem causas pessoais que excluem a punição desde o início e outras que a extinguem depois, e ambas podem ser totais ou parciais.', 'CP, arts. 107 e 181'),
 ce('No peculato culposo, a reparação do dano anterior à sentença irrecorrível extingue a punibilidade; se posterior, reduz de metade a pena imposta.', 'C', 'É o texto do parágrafo. A regra vale só para a modalidade culposa.', 'CP, art. 312, § 3º'),
 ce('As causas de extinção da punibilidade se esgotam no rol do art. 107 do Código Penal.', 'E', 'Há outras na própria Parte Especial e em leis especiais, como o cumprimento do acordo de não persecução penal.', 'CP, arts. 107 e 312, § 3º; CPP, art. 28-A, § 13'),
]))

B.append(bloco(
'Morte, anistia, graça e indulto', 'alta', 'CP, art. 107, I e II; CF, arts. 5º, XLIII, 48, VIII, e 84, XII',
'''CP, art. 107 - Extingue-se a punibilidade: I - pela morte do agente; II - pela anistia, graça ou indulto.
CF, art. 5º, XLIII - a lei considerará crimes inafiançáveis e insuscetíveis de graça ou anistia a prática da tortura, o tráfico ilícito de entorpecentes e drogas afins, o terrorismo e os definidos como crimes hediondos, por eles respondendo os mandantes, os executores e os que, podendo evitá-los, se omitirem.''',
'A **morte** extingue a punibilidade e se prova pela **certidão de óbito**, ouvido o Ministério Público (CPP, art. 62). A pena **não passa** da pessoa do condenado, mas a obrigação de reparar o dano alcança os herdeiros até o limite da herança. A **anistia** é dada por **lei** do **Congresso Nacional**, recai sobre **fatos** (é geral), vale antes ou depois da condenação e **apaga os efeitos penais**, inclusive a reincidência; os civis permanecem. A **graça** (individual) e o **indulto** (coletivo) são do **Presidente da República**, por decreto, e podem ser **delegados** a Ministros de Estado, ao Procurador-Geral da República e ao Advogado-Geral da União. O indulto extingue os efeitos **primários**, mas **não os secundários** (STJ, Súmula 631): o indultado continua podendo ser reincidente. Tortura, tráfico, terrorismo e hediondos **não admitem** anistia, graça nem indulto (Lei nº 8.072/1990, art. 2º, I).',
['Anistia: lei do Congresso, sobre fatos, apaga efeitos penais.', 'Graça e indulto: Presidente, sobre pessoas, delegáveis.', 'Indulto não afasta efeitos secundários (Súmula 631).', 'Tortura, tráfico, terrorismo e hediondos: sem anistia, graça ou indulto.'],
'Anistia apaga o fato; graça e indulto perdoam a pena.',
['Dar a anistia ao Presidente da República.', 'Dizer que o indultado deixa de ser reincidente.', 'Permitir anistia, graça ou indulto a crime hediondo.'],
[
 ap(M6[24], 'O conceito está certo, o dono do ato é que não: a anistia vem de lei do Congresso Nacional.', 'CF, art. 48, VIII'),
 ap(M6[23], 'A anistia é geral e alcança fatos; a graça é individual e alcança pessoas.', 'CP, art. 107, II'),
 ap(M6[25], 'A anistia apaga os efeitos penais, inclusive a reincidência.', 'CP, art. 107, II'),
 ap(M6[21], 'A prescrição atinge a pretensão de punir ou a de executar. Anistia concedida não se revoga, graça e indulto admitem delegação e há crimes que não os aceitam.', 'CP, art. 107; CF, arts. 5º, XLIII, e 84, parágrafo único'),
 ce('O indulto extingue os efeitos primários da condenação, mas não atinge os efeitos secundários, penais ou extrapenais.', 'C', 'É o enunciado da súmula.', 'STJ, Súmula 631'),
]))

B.append(bloco(
'Abolitio criminis, decadência, perempção, renúncia, perdão e retratação', 'media', 'CP, arts. 103 a 107, III a VI',
'''Art. 103 - Salvo disposição expressa em contrário, o ofendido decai do direito de queixa ou de representação se não o exerce dentro do prazo de 6 (seis) meses, contado do dia em que veio a saber quem é o autor do crime.
Art. 106, III - se o querelado o recusa, não produz efeito.
Art. 106, § 2º - Não é admissível o perdão depois que passa em julgado a sentença condenatória.''',
'**Abolitio criminis**: lei nova deixa de considerar o fato crime; cessam a execução e os efeitos **penais**, ficam os **civis**. **Decadência**: perda do direito de **queixa ou representação** em **6 meses** contados do conhecimento da **autoria**; o prazo não se suspende nem se interrompe. **Perempção**: punição à **inércia do querelante** na ação privada (CPP, art. 60), como parar o processo por 30 dias seguidos. **Renúncia**: vem **antes** da ação, expressa ou tácita, e **não depende de aceitação**. **Perdão do ofendido**: vem **depois** de proposta a queixa, **depende de aceitação**, dado a um querelado **aproveita a todos** que aceitarem e só cabe **até o trânsito em julgado**. **Retratação**: só quando a lei permite, como na **calúnia e na difamação** (antes da sentença; **não na injúria**) e no **falso testemunho** (antes da sentença no processo em que se mentiu).',
['Decadência: 6 meses do conhecimento do autor.', 'Renúncia: antes da ação, unilateral.', 'Perdão do ofendido: durante a ação, bilateral, até o trânsito.', 'Retratação: calúnia e difamação, não injúria.'],
'Renuncio antes; perdoo depois, se aceitar.',
['Contar a decadência da data do fato.', 'Dispensar a aceitação no perdão do ofendido.', 'Admitir retratação na injúria.'],
[
 ap(M6[22], 'Somem os efeitos penais. Os efeitos civis permanecem.', 'CP, art. 2º'),
 ce('O perdão do ofendido, concedido a um dos querelados, a todos aproveita, mas não produz efeito em relação àquele que o recusar.', 'C', 'É a combinação dos incisos I e III.', 'CP, art. 106, I e III'),
 ce('A renúncia ao direito de queixa depende da aceitação do autor do fato para extinguir a punibilidade.', 'E', 'A renúncia é unilateral. Quem depende de aceitação é o perdão.', 'CP, arts. 104 e 107, V'),
 ce('O querelado que, antes da sentença, se retrata cabalmente da injúria fica isento de pena.', 'E', 'A retratação do art. 143 alcança só a calúnia e a difamação.', 'CP, art. 143'),
 ce('Salvo disposição em contrário, o prazo decadencial de seis meses para a representação começa na data em que o ofendido vem a saber quem é o autor do crime.', 'C', 'O marco é o conhecimento da autoria, não a data do fato.', 'CP, art. 103'),
]))

B.append(bloco(
'Perdão judicial', 'media', 'CP, arts. 107, IX, 120 e 121, § 5º',
'''Art. 120 - A sentença que conceder perdão judicial não será considerada para efeitos de reincidência.
Art. 121, § 5º - Na hipótese de homicídio culposo, o juiz poderá deixar de aplicar a pena, se as conseqüências da infração atingirem o próprio agente de forma tão grave que a sanção penal se torne desnecessária.''',
'No **perdão judicial** é o **juiz** que deixa de aplicar a pena, **só nos casos previstos em lei**, e **não depende de aceitação**. Exemplos centrais: **homicídio culposo** (art. 121, § 5º) e **lesão corporal culposa** (art. 129, § 8º) quando as consequências atingem o próprio agente de forma muito grave. Os tribunais admitem a mesma solução no **homicídio e na lesão culposos de trânsito** do CTB, como o motorista que perde o filho no acidente que causou. A sentença que o concede é **declaratória da extinção da punibilidade**, sem restar efeito condenatório (STJ, Súmula 18), e **não gera reincidência**. Compare: o **perdão do ofendido** é ato da vítima, na ação privada, e precisa ser aceito.',
['Concedido pelo juiz, só nos casos em lei.', 'Não depende de aceitação.', 'Sentença declaratória, sem efeito condenatório (Súmula 18).', 'Não conta para reincidência.'],
'Juiz perdoa sozinho; vítima precisa de “aceito”.',
['Tratar perdão judicial como ato da vítima.', 'Dizer que a sentença de perdão judicial é condenatória.', 'Contar o perdão judicial para reincidência.'],
[
 ap(M6[26], 'A frase descreve o perdão do ofendido. Perdão judicial é o juiz deixando de aplicar a pena nos casos da lei.', 'CP, arts. 105, 107, V e IX'),
 ce('A sentença concessiva do perdão judicial é declaratória da extinção da punibilidade, não subsistindo qualquer efeito condenatório.', 'C', 'É o enunciado da súmula.', 'STJ, Súmula 18'),
 ce('Considere que um motorista, por imprudência em rodovia federal, tenha causado acidente que matou o próprio filho. Nessa situação, o juiz poderá deixar de aplicar a pena se as consequências atingirem o agente de forma tão grave que a sanção se torne desnecessária.', 'C', 'É o perdão judicial, admitido pelos tribunais no homicídio culposo de trânsito.', 'CP, art. 121, § 5º; CTB, art. 302'),
]))

B.append(bloco(
'Prescrição: espécies, prazos e imprescritibilidade', 'alta', 'CP, arts. 109 e 114',
'''Art. 109. A prescrição, antes de transitar em julgado a sentença final, salvo o disposto no § 1º do art. 110 deste Código, regula-se pelo máximo da pena privativa de liberdade cominada ao crime, verificando-se:
I - em vinte anos, se o máximo da pena é superior a doze;
II - em dezesseis anos, se o máximo da pena é superior a oito anos e não excede a doze;
III - em doze anos, se o máximo da pena é superior a quatro anos e não excede a oito;
IV - em oito anos, se o máximo da pena é superior a dois anos e não excede a quatro;
V - em quatro anos, se o máximo da pena é igual a um ano ou, sendo superior, não excede a dois;
VI - em 3 (três) anos, se o máximo da pena é inferior a 1 (um) ano.''',
'A **prescrição** é a perda, pelo tempo, do poder de **punir** (pretensão **punitiva**, antes do trânsito em julgado) ou de **executar a pena** (pretensão **executória**, depois). Antes da pena aplicada, entre no art. 109 pelo **máximo da pena em abstrato**: acima de 12, **20 anos**; acima de 8 até 12, **16**; acima de 4 até 8, **12**; acima de 2 até 4, **8**; de 1 até 2, **4**; menos de 1, **3**. As **restritivas de direitos** usam os mesmos prazos. **Multa** sozinha: **2 anos**; junto ou alternativa à prisão: o prazo da prisão. As penas mais leves prescrevem com as mais graves (art. 118). São **imprescritíveis** o **racismo** e a **ação de grupos armados** contra a ordem constitucional e o Estado Democrático (CF, art. 5º, XLII e XLIV); a **injúria racial** também é tratada como racismo. A prescrição também vale para **medidas socioeducativas** (STJ, Súmula 338).',
['Punitiva: antes do trânsito. Executória: depois.', 'Escada: 20, 16, 12, 8, 4 e 3 anos.', 'Multa isolada: 2 anos.', 'Imprescritíveis: racismo e grupos armados.'],
'Máximo até 12/8/4/2/1: prazos 16/12/8/4, com 20 no topo e 3 no chão.',
['Usar a pena mínima para achar o prazo.', 'Dizer que a multa sempre prescreve em 2 anos.', 'Chamar crimes hediondos ou tortura de imprescritíveis.'],
[
 ap(M6[2], 'Máximo de 6 anos: acima de 4 até 8, prazo de 12 anos.', 'CP, art. 109, III'),
 ap(M6[5], 'Dois anos só quando a multa é a única pena. Cumulada ou alternativa, segue o prazo da prisão.', 'CP, art. 114'),
 ce('Considere que o máximo da pena cominada a determinado crime seja de dez meses de detenção. Nessa situação, a prescrição antes do trânsito em julgado ocorrerá em dois anos.', 'E', 'Máximo inferior a um ano prescreve em três.', 'CP, art. 109, VI'),
 ce('Segundo a Constituição Federal, os crimes hediondos e a tortura são imprescritíveis.', 'E', 'Eles são insuscetíveis de graça e anistia. Imprescritíveis são o racismo e a ação de grupos armados.', 'CF, art. 5º, XLII, XLIII e XLIV'),
]))

B.append(bloco(
'Redução dos prazos pela idade', 'alta', 'CP, art. 115 (redação da Lei nº 15.160/2025)',
'''Art. 115. São reduzidos de metade os prazos de prescrição quando o criminoso era, ao tempo do crime, menor de 21 (vinte e um) anos ou, na data da sentença, maior de 70 (setenta) anos, salvo se o crime envolver violência sexual contra a mulher.''',
'Os prazos caem **pela metade** em dois casos: **menor de 21** anos **ao tempo do crime** ou **maior de 70** anos **na data da sentença**. Preste atenção nos dois relógios: a juventude se mede **no fato**; a velhice, **na sentença**. Quem tem **exatamente 21** não é menor de 21, e **60 anos** não dá benefício. A menoridade se prova por **documento** (STJ, Súmula 74). **Atualização importante**: a **Lei nº 15.160/2025** retirou a redução quando o crime envolve **violência sexual contra a mulher**. Como é regra **mais severa**, só vale para fatos praticados **depois** que ela entrou em vigor. A redução atinge todas as espécies de prescrição.',
['Menor de 21 no fato ou maior de 70 na sentença: metade.', 'Violência sexual contra a mulher: sem redução.', 'A mudança de 2025 não retroage.', 'Menoridade exige prova documental.'],
'Jovem no crime, idoso na sentença.',
['Medir os 21 anos na data da sentença.', 'Reduzir para maior de 60 anos.', 'Estudar o art. 115 sem a ressalva de 2025.'],
[
 ap(M6[4], 'A lei exige menos de 21 anos. Quem tem 21 já não é alcançado.', 'CP, art. 115'),
 ap(M6[6], 'João tinha 20 anos (prazo pela metade) e o recebimento da denúncia interrompe a prescrição.', 'CP, arts. 115 e 117, I'),
 ap(M6[14], 'Quem tem 20 anos na sentença necessariamente tinha menos de 21 no fato. Medida de segurança também prescreve, o benefício etário é aos 70 e o acréscimo do concurso não entra no cálculo.', 'CP, arts. 115 e 119'),
 ce('Considere que um homem de vinte anos pratique, na vigência da Lei nº 15.160/2025, crime que envolva violência sexual contra a mulher. Nessa situação, o prazo prescricional não será reduzido de metade em razão da idade.', 'C', 'É a ressalva incluída em 2025.', 'CP, art. 115'),
 ce('A vedação de redução do prazo prescricional nos crimes que envolvam violência sexual contra a mulher, trazida pela Lei nº 15.160/2025, aplica-se também aos fatos anteriores à sua vigência.', 'E', 'É lei penal mais gravosa: não retroage.', 'CF, art. 5º, XL; CP, art. 115'),
]))

B.append(bloco(
'Termo inicial e concurso de crimes', 'alta', 'CP, arts. 111 e 119',
'''Art. 111 - A prescrição, antes de transitar em julgado a sentença final, começa a correr:
I - do dia em que o crime se consumou;
II - no caso de tentativa, do dia em que cessou a atividade criminosa;
III - nos crimes permanentes, do dia em que cessou a permanência;
IV - nos de bigamia e nos de falsificação ou alteração de assentamento do registro civil, da data em que o fato se tornou conhecido;
V - nos crimes contra a dignidade sexual ou que envolvam violência contra a criança e o adolescente, previstos neste Código ou em legislação especial, da data em que a vítima completar 18 (dezoito) anos, salvo se a esse tempo já houver sido proposta a ação penal.
Art. 119 - No caso de concurso de crimes, a extinção da punibilidade incidirá sobre a pena de cada um, isoladamente.''',
'Antes do trânsito em julgado, o relógio começa: na **consumação**; na **tentativa**, quando **cessa a atividade**; no **permanente**, quando **cessa a permanência**; na **bigamia** e nas **falsificações de registro civil**, quando o fato fica **conhecido**; nos crimes **sexuais ou violentos contra criança e adolescente**, quando a vítima faz **18 anos**, salvo se a ação já tiver sido proposta. Nos crimes **materiais contra a ordem tributária** (Lei nº 8.137/1990, art. 1º, I a IV) só há tipicidade com o **lançamento definitivo** (Súmula Vinculante 24), e é daí que a prescrição corre. Em **qualquer concurso de crimes**, calcule **um por um** (art. 119), sem o aumento do concurso formal ou do crime continuado (STF, Súmula 497).',
['Consumado: consumação. Tentado: último ato.', 'Permanente: fim da permanência.', 'Vítima criança em crime sexual ou violento: 18 anos, salvo ação já proposta.', 'Concurso: cada pena isolada, sem o acréscimo.'],
'Concurso soma na pena, não no prazo.',
['Contar a prescrição do permanente desde o início.', 'Esquecer a ressalva da ação penal já proposta.', 'Calcular o prazo sobre a pena somada.'],
[
 ap(M6[3], 'Se a ação já foi proposta antes dos 18 anos, a data especial não se aplica.', 'CP, art. 111, V'),
 ap(M6[17 + 1], 'Sai o aumento do concurso: 3 anos e 6 meses geram 8 anos, reduzidos à metade pela idade.', 'CP, arts. 109, IV, 115 e 119'),
 ap(M6[19], 'Cada crime tem seu prazo: corrupção passiva, máximo 12, 16 anos; prevaricação, máximo 1, 4 anos.', 'CP, arts. 109, II e V, e 119'),
 ap(M6[20], 'Em concurso formal, material ou continuado, o prazo é de cada delito, sem acréscimo.', 'CP, art. 119; STF, Súmula 497'),
 ce('Nos crimes permanentes, a prescrição da pretensão punitiva começa a correr do dia em que se iniciou a conduta.', 'E', 'Começa quando cessa a permanência.', 'CP, art. 111, III'),
]))

B.append(bloco(
'Causas que suspendem e que interrompem a prescrição', 'alta', 'CP, arts. 116 e 117',
'''Art. 117 - O curso da prescrição interrompe-se:
I - pelo recebimento da denúncia ou da queixa;
II - pela pronúncia;
III - pela decisão confirmatória da pronúncia;
IV - pela publicação da sentença ou acórdão condenatórios recorríveis;
V - pelo início ou continuação do cumprimento da pena;
VI - pela reincidência.
§ 1º - Excetuados os casos dos incisos V e VI deste artigo, a interrupção da prescrição produz efeitos relativamente a todos os autores do crime.''',
'**Suspender** é pausar: o prazo volta **de onde parou**. **Interromper** é zerar: o prazo **recomeça inteiro** (salvo no cumprimento da pena, em que conta o resto). **Suspendem** (art. 116): questão prejudicial em outro processo; agente cumprindo pena **no exterior**; embargos de declaração ou recursos aos tribunais superiores **inadmissíveis**; **acordo de não persecução** pendente; depois do trânsito, o condenado **preso por outro motivo**. Fora do CP: citação por edital com réu ausente (CPP, art. 366), limitada ao prazo da pena máxima (STJ, Súmula 415), e a suspensão condicional do processo. **Interrompem** (art. 117): recebimento da denúncia ou queixa; **pronúncia** (mesmo que o júri desclassifique, STJ, Súmula 191) e sua confirmação; publicação da sentença ou **acórdão condenatório**, inclusive o **confirmatório** (STF, HC 176.473); início ou continuação da pena; **reincidência**, que só interrompe a **executória** (e não aumenta o prazo da punitiva, STJ, Súmula 220). A interrupção atinge **todos os autores**, **menos** nos incisos V e VI.',
['Suspende: pausa. Interrompe: recomeça.', 'Acórdão que confirma a condenação interrompe.', 'Reincidência interrompe só a executória.', 'Início da pena e reincidência não alcançam os coautores.'],
'RPPAIR: Recebimento, Pronúncia, confirmação da Pronúncia, Acórdão ou sentença, Início da pena, Reincidência.',
['Dizer que a reincidência interrompe a prescrição punitiva.', 'Contar a interrupção da sentença pela data da imprensa oficial quando ela já estava publicada em cartório.', 'Estender a todos os coautores a interrupção pelo início da pena.'],
[
 ap(M6[7], 'A reincidência interrompe apenas a prescrição da pretensão executória.', 'CP, art. 117, VI; STJ, Súmula 220'),
 pf(8, 'A sentença se publica quando é entregue ao escrivão em cartório (CPP, art. 389): a interrupção foi em 13/8/2011.', 'CP, art. 117, IV; CPP, art. 389'),
 pf(17, 'O início ou a continuação da pena é causa pessoal: não alcança os outros condenados.', 'CP, art. 117, V e § 1º'),
 ce('O acórdão que confirma a sentença condenatória interrompe a prescrição, ainda que mantenha ou reduza a pena.', 'C', 'Tese fixada pelo Plenário do STF.', 'CP, art. 117, IV; STF, HC 176.473'),
 ce('Enquanto não cumprido ou não rescindido o acordo de não persecução penal, a prescrição é interrompida e recomeça do zero ao final.', 'E', 'É causa suspensiva: o prazo fica parado e depois continua.', 'CP, art. 116, IV'),
 ce('A pronúncia é causa interruptiva da prescrição, ainda que o Tribunal do Júri venha a desclassificar o crime.', 'C', 'É o enunciado da súmula.', 'STJ, Súmula 191'),
]))

B.append(bloco(
'Prescrição pela pena aplicada: retroativa, superveniente e virtual', 'alta', 'CP, art. 110, § 1º',
'''Art. 110, § 1º - A prescrição, depois da sentença condenatória com trânsito em julgado para a acusação ou depois de improvido seu recurso, regula-se pela pena aplicada, não podendo, em nenhuma hipótese, ter por termo inicial data anterior à da denúncia ou queixa.''',
'Quando a **acusação já não pode aumentar a pena**, o prazo passa a ser medido pela **pena aplicada** na sentença (STF, Súmula 146). **Retroativa**: olha **para trás**, do **recebimento da denúncia até a sentença** (ou, no júri, entre os outros marcos). **Superveniente** ou intercorrente: olha **para a frente**, da sentença até o trânsito em julgado. As duas são prescrição da pretensão **punitiva** e apagam a condenação. **Atenção à Lei nº 12.234/2010**: para fatos **depois** dela, a retroativa **não** alcança o período **entre o fato e o recebimento da denúncia**; para fatos **anteriores**, a regra antiga, mais benéfica, continua. A **prescrição virtual** (em perspectiva, pela pena que se imagina) **não é admitida** (STJ, Súmula 438).',
['Pena aplicada vale depois do trânsito para a acusação.', 'Retroativa: para trás. Superveniente: para a frente.', 'Depois de 2010, não conta o tempo entre fato e denúncia.', 'Prescrição virtual: não.'],
'Retroativa volta no máximo até a denúncia (fatos após 2010).',
['Admitir prescrição pela pena hipotética.', 'Aplicar a Lei nº 12.234/2010 a fato anterior.', 'Tratar a retroativa como prescrição executória.'],
[
 ap(M6[9], 'Para fatos de 2016 vale a Lei nº 12.234/2010: o termo inicial não pode ser anterior à denúncia ou queixa.', 'CP, art. 110, § 1º'),
 ap(M6[10], 'A frase segue a lei: pena aplicada e nada de termo inicial anterior à denúncia ou queixa.', 'CP, art. 110, § 1º'),
 ap(M6[11], 'Pena de 1 ano e 2 meses prescreve em 4 anos. O fato é de 2005, antes da Lei nº 12.234/2010, e mais de 4 anos passaram até o recebimento da denúncia.', 'CP, arts. 109, V, e 110'),
 ap(M6[12], 'O prazo pela pena aplicada é de 4 anos, e entre o recebimento da denúncia (2007) e a sentença (2012) passaram mais.', 'CP, arts. 109, V, e 110, § 1º'),
 ce('É admissível a extinção da punibilidade pela prescrição da pretensão punitiva com fundamento em pena hipotética.', 'E', 'A súmula rejeita a prescrição em perspectiva.', 'STJ, Súmula 438'),
]))

B.append(bloco(
'Prescrição da pretensão executória', 'media', 'CP, arts. 110, 112 e 113',
'''Art. 110 - A prescrição depois de transitar em julgado a sentença condenatória regula-se pela pena aplicada e verifica-se nos prazos fixados no artigo anterior, os quais se aumentam de um terço, se o condenado é reincidente.
Art. 113 - No caso de evadir-se o condenado ou de revogar-se o livramento condicional, a prescrição é regulada pelo tempo que resta da pena.''',
'Depois do trânsito em julgado, o Estado tem prazo para **executar** a pena **aplicada**. Para o **reincidente**, o prazo **aumenta 1/3** (só aqui: STJ, Súmula 220). O art. 112, I, fala em trânsito **para a acusação**, mas o **STF (Tema 788)** decidiu que o prazo só começa com o trânsito em julgado **para ambas as partes**; a tese vale quando a acusação deixou de recorrer **depois de 12/11/2020** e a pena ainda não tinha sido declarada prescrita. Em caso de **fuga** ou **revogação do livramento condicional**, o prazo se mede pelo **tempo que falta** cumprir. Essa prescrição apaga **a pena**, mas **não a condenação**: continuam a reincidência e a obrigação de indenizar.',
['Executória: pena aplicada.', 'Reincidente: prazo + 1/3.', 'Termo inicial: trânsito para ambas as partes (Tema 788).', 'Fuga: conta o resto da pena.'],
'Fugiu, mede pelo que falta.',
['Aplicar o aumento de 1/3 à prescrição punitiva.', 'Ler o art. 112, I, sem o Tema 788.', 'Dizer que a prescrição executória apaga a reincidência.'],
[
 ap(M6[13], 'Pena de 1 ano e 6 meses: 4 anos, pela metade por ter 20 anos. Conta do trânsito para ambas as partes, 24/1/2023: consuma-se em 23/1/2025.', 'CP, arts. 109, V, e 115; STF, Tema 788'),
 ap(M6[15], 'É o texto da lei. O aumento do reincidente vale para a pretensão executória.', 'CP, art. 110; STJ, Súmula 220'),
 ap(M6[16], 'Na fuga e na revogação do livramento, conta o que resta da pena.', 'CP, art. 113'),
 ce('A reincidência aumenta de um terço o prazo da prescrição da pretensão punitiva.', 'E', 'A súmula afasta essa influência: o aumento é da pretensão executória.', 'CP, art. 110; STJ, Súmula 220'),
]))

radar = {
 'baseadoEm': 'Edital PRF 2021 (punibilidade e causas de extinção) e questões Cebraspe de carreiras policiais, tribunais e procuradorias reunidas na apostila. Nas páginas de questões da PRF consultadas não apareceu item sobre este tema.',
 'peso': 'Alto: cálculo do prazo pela pena, redução pela idade, causas interruptivas e a diferença entre anistia, graça e indulto.',
 'pegadinhasClassicas': [
  'Extinção da punibilidade do crime pressuposto não se estende ao outro.',
  'Anistia é lei do Congresso; graça e indulto são do Presidente.',
  'Redução pela metade: menor de 21 no fato ou maior de 70 na sentença, salvo violência sexual contra a mulher.',
  'Concurso de crimes: prescrição calculada para cada um.',
  'Reincidência: só interrompe e só aumenta a prescrição executória.',
  'Prescrição pela pena hipotética não é admitida.',
 ],
}

for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if '· PRF ·' in q['fonte']['texto'] else 1))

grava_aula(6, 'Punibilidade e sua extinção',
 'Causas de extinção da punibilidade, anistia, graça e indulto, perdão, decadência e a prescrição do começo ao fim.',
 'Edital PRF 2021, Direito Penal, item 3 (punibilidade e causas de extinção)', 110, radar, B)

C = [
 ('extincao', 1, 'O rol do art. 107 é taxativo?', 'Não. Há outras causas, como a reparação no peculato culposo e o cumprimento do ANPP.'),
 ('extincao', 1, 'Extinção da punibilidade do furto alcança a receptação?', 'Não. A do crime pressuposto não se estende ao outro (art. 108).'),
 ('extincao', 2, 'Quem concede anistia, graça e indulto?', 'Anistia: Congresso, por lei. Graça e indulto: Presidente, por decreto, com delegação possível.'),
 ('extincao', 2, 'Indulto afasta os efeitos secundários da condenação?', 'Não (STJ, Súmula 631).'),
 ('extincao', 2, 'Quais crimes não admitem anistia, graça ou indulto?', 'Tortura, tráfico, terrorismo e hediondos.'),
 ('extincao', 3, 'Prazo decadencial da queixa e da representação?', 'Seis meses a partir do conhecimento da autoria.'),
 ('extincao', 3, 'Renúncia x perdão do ofendido?', 'Renúncia: antes da ação e unilateral. Perdão: durante a ação, precisa ser aceito, até o trânsito em julgado.'),
 ('extincao', 4, 'Natureza da sentença de perdão judicial?', 'Declaratória da extinção da punibilidade, sem efeito condenatório (STJ, Súmula 18).'),
 ('prescricao', 5, 'Prazos do art. 109?', '20, 16, 12, 8, 4 e 3 anos, conforme o máximo da pena.'),
 ('prescricao', 5, 'Prescrição da multa isolada?', 'Dois anos.'),
 ('prescricao', 5, 'Quais crimes a Constituição declara imprescritíveis?', 'Racismo e ação de grupos armados contra a ordem constitucional e o Estado Democrático.'),
 ('prescricao', 6, 'Quando o prazo prescricional cai pela metade?', 'Menor de 21 no fato ou maior de 70 na sentença, salvo violência sexual contra a mulher.'),
 ('prescricao', 7, 'Termo inicial no crime permanente e na tentativa?', 'Fim da permanência; dia em que cessou a atividade.'),
 ('prescricao', 7, 'Prescrição no concurso de crimes?', 'Cada pena isoladamente, sem o acréscimo.'),
 ('marcos', 8, 'Quais as causas interruptivas do art. 117?', 'Recebimento da denúncia ou queixa, pronúncia e sua confirmação, sentença ou acórdão condenatório, início ou continuação da pena e reincidência.'),
 ('marcos', 8, 'Diferença entre suspender e interromper?', 'Suspender pausa; interromper faz o prazo recomeçar.'),
 ('marcos', 9, 'Prescrição retroativa para fatos após 2010?', 'Pela pena aplicada, sem termo inicial anterior à denúncia ou queixa.'),
 ('marcos', 9, 'Prescrição virtual é admitida?', 'Não (STJ, Súmula 438).'),
 ('marcos', 10, 'Termo inicial da prescrição executória segundo o STF?', 'Trânsito em julgado para ambas as partes (Tema 788, com modulação).'),
 ('marcos', 10, 'Efeito da reincidência na prescrição executória?', 'Aumenta o prazo em um terço e interrompe.'),
]
CARTOES = [(t, 6, b, p, r) for t, b, p, r in C]
TEMAS = [('extincao', 'Extinção da punibilidade'), ('prescricao', 'Prescrição: prazos'), ('marcos', 'Prescrição: marcos e espécies')]
