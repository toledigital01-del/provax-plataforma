import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *
from apostila import juntar

B = []

B.append(bloco(
'Legalidade: só a lei cria crime', 'alta', 'CF, art. 5º, XXXIX; CP, art. 1º; CF, art. 62, § 1º, I, b',
'''XXXIX - não há crime sem lei anterior que o defina, nem pena sem prévia cominação legal;

Art. 62, § 1º É vedada a edição de medidas provisórias sobre matéria:
I - relativa a:
b) direito penal, processual penal e processual civil;''',
'Antes de punir alguém, o Estado precisa ter avisado, por **lei**, o que é proibido e qual é a pena. A doutrina resume o princípio em quatro exigências para essa lei: **anterior** ao fato, **escrita** (costume não cria crime), **estrita** (sem analogia contra o réu) e **certa** (clara, sem tipo vago: é a taxatividade). Lei aqui é lei em sentido formal, aprovada pelo Congresso: em regra a lei ordinária; a lei complementar também é lei do Parlamento. **Decreto, resolução, portaria e lei delegada não criam crime.** Sobre medida provisória, a Constituição proíbe o uso em matéria penal desde a EC nº 32/2001. O STF já admitiu medida provisória que beneficiava o réu, em caso anterior a essa emenda; o que ela nunca pôde fazer é criar crime ou piorar a situação de alguém. A **norma penal em branco** (a Lei de Drogas depende de uma portaria que lista as substâncias) é aceita, porque o crime e a pena continuam na lei.',
['Não há crime nem pena sem lei anterior.', 'Lei formal: decreto, portaria e resolução não criam crime.', 'Medida provisória não pode tratar de Direito Penal (CF, art. 62, § 1º, I, b).', 'A lei penal precisa ser clara (taxatividade).', 'Norma penal em branco é compatível com a legalidade.'],
'A lei penal precisa ser A-E-E-C: Anterior, Escrita, Estrita e Certa.',
['“Basta lei em sentido material”: errado, exige-se lei em sentido formal.', 'Medida provisória não agrava pena nem se for convertida em lei depois.', 'Legalidade também alcança a pena, e não só o crime.', 'Dizer que a analogia é totalmente proibida: a que favorece o réu é admitida.'],
[
 ce('O presidente da República, em caso de extrema relevância e urgência, pode editar medida provisória para agravar a pena de determinado crime, desde que a aplicação da pena agravada ocorra somente após a aprovação da medida pelo Congresso Nacional.', 'E', 'Medida provisória não pode tratar de Direito Penal (CF, art. 62, § 1º, I, b), muito menos para agravar pena. Aplicar a pena só depois da aprovação não conserta o vício.', 'CF, art. 62, § 1º, I, b', 'CESPE/Cebraspe · PRF · Policial Rodoviário Federal · 2019'),
 ce('O princípio da legalidade é parâmetro fixador do conteúdo das normas penais incriminadoras, ou seja, os tipos penais de tal natureza somente podem ser criados por meio de lei em sentido estrito.', 'C', 'Norma incriminadora (a que cria crime e pena) depende de lei em sentido estrito. É o núcleo da reserva legal.', 'CF, art. 5º, XXXIX; CP, art. 1º', 'CESPE/Cebraspe · PRF · Policial Rodoviário Federal · 2013'),
 ce('Resolução de órgão de trânsito pode instituir novo tipo penal, desde que trate de conduta praticada na condução de veículo automotor.', 'E', 'Só a lei cria crime. Resolução é ato administrativo: pode, no máximo, complementar uma norma penal em branco.', 'CF, art. 5º, XXXIX'),
 ce('A existência de normas penais em branco, que dependem de complemento previsto em outro ato normativo, viola necessariamente o princípio da reserva legal.', 'E', 'A norma penal em branco é admitida: a conduta proibida e a pena estão na lei, que remete o detalhe a outra norma.', 'CP, art. 1º'),
 ce('A taxatividade, desdobramento da legalidade, exige que a lei descreva a conduta proibida de forma clara e determinada, sendo incompatíveis com ela os tipos penais excessivamente vagos.', 'C', 'Sem descrição precisa, o cidadão não sabe o que é proibido e quem aplica a lei passa a criar o crime.', 'CF, art. 5º, XXXIX'),
 ce('Costumes reiterados em determinada região podem servir de fundamento para a criação de crime e a fixação de pena.', 'E', 'O costume ajuda a interpretar, mas não cria crime nem comina pena: a lei penal precisa ser escrita.', 'CF, art. 5º, XXXIX'),
]))

B.append(bloco(
'Anterioridade e irretroatividade: a lei não volta para piorar', 'alta', 'CF, art. 5º, XL; CP, arts. 1º e 2º, parágrafo único',
'''XL - a lei penal não retroagirá, salvo para beneficiar o réu;

CP, art. 2º, parágrafo único - A lei posterior, que de qualquer modo favorecer o agente, aplica-se aos fatos anteriores, ainda que decididos por sentença condenatória transitada em julgado.''',
'A lei que define o crime precisa existir **antes** da conduta. A consequência é a irretroatividade: lei nova que cria crime ou aumenta pena só vale dali para a frente. Já a lei que **de qualquer modo favorece** o agente volta no tempo, mesmo que a condenação já tenha transitado em julgado. A doutrina chama de **extra-atividade** a capacidade da lei de produzir efeitos fora do seu período de vigência: **retroatividade** (a lei nova alcança fato anterior) e **ultratividade** (a lei revogada continua regendo o fato praticado enquanto valia). Nos dois casos, só para beneficiar. A garantia vale para penas e, para a doutrina majoritária, também para as medidas de segurança.',
['Regra: aplica-se a lei do tempo do fato.', 'Lei mais grave não retroage.', 'Lei mais benéfica retroage, mesmo após o trânsito em julgado.', 'Extra-atividade = retroatividade + ultratividade benéficas.'],
'Para o bem, a lei anda para trás e sobrevive; para o mal, só anda para a frente.',
['“A lei penal nunca retroage”: retroage para beneficiar.', 'O benefício não depende de o processo ainda estar em curso.', 'Ultratividade é da lei revogada mais benéfica.'],
[
 ce('A extra-atividade da lei penal constitui exceção à regra geral de aplicação da lei vigente à época dos fatos.', 'C', 'A regra é aplicar a lei vigente quando o fato ocorreu. A retroatividade e a ultratividade benéficas são as exceções.', 'CF, art. 5º, XL; CP, art. 2º', 'CESPE/Cebraspe · PRF · Policial Rodoviário Federal · 2013'),
 ce('A lei penal posterior que reduz a pena de um crime não alcança quem já foi condenado por sentença transitada em julgado, em respeito à coisa julgada.', 'E', 'O parágrafo único do art. 2º manda aplicar a lei favorável ainda que haja sentença condenatória transitada em julgado.', 'CP, art. 2º, parágrafo único'),
 ce('Lei revogada pode continuar sendo aplicada a fato praticado durante a sua vigência, quando for mais favorável ao agente do que a lei que a substituiu.', 'C', 'É a ultratividade da lei penal benéfica.', 'CF, art. 5º, XL'),
 ce('Lei que cria nova causa de aumento de pena aplica-se aos processos em andamento, ainda que o fato seja anterior à sua vigência.', 'E', 'Causa de aumento piora a situação do réu e, portanto, não retroage. O andamento do processo é irrelevante.', 'CF, art. 5º, XL'),
 ce('Pelo princípio da anterioridade, a definição do crime e a previsão da pena devem existir antes da prática da conduta.', 'C', 'Texto do art. 1º: lei anterior para o crime e prévia cominação para a pena.', 'CP, art. 1º'),
]))

B.append(bloco(
'Individualização da pena e intranscendência', 'alta', 'CF, art. 5º, XLV e XLVI',
'''XLV - nenhuma pena passará da pessoa do condenado, podendo a obrigação de reparar o dano e a decretação do perdimento de bens ser, nos termos da lei, estendidas aos sucessores e contra eles executadas, até o limite do valor do patrimônio transferido;

XLVI - a lei regulará a individualização da pena e adotará, entre outras, as seguintes:
a) privação ou restrição da liberdade;
b) perda de bens;
c) multa;
d) prestação social alternativa;
e) suspensão ou interdição de direitos;''',
'**Individualizar** é dar a cada um a pena na medida do que fez, e isso acontece em três momentos: o **legislador** fixa mínimo e máximo; o **juiz** da condenação calibra a pena no caso concreto; o **juiz da execução** acompanha o cumprimento (progressão, remição, livramento). Por isso o STF derrubou o regime integralmente fechado para crimes hediondos (2006) e, depois, a obrigatoriedade de começar no fechado só porque o crime é hediondo. **Intranscendência** é outra coisa: a pena não passa da pessoa do condenado. Se ele morre, extingue-se a punibilidade. Os herdeiros podem responder pela **reparação do dano** e pelo **perdimento de bens**, sempre até o valor do patrimônio recebido. A **multa é pena** e não é cobrada dos herdeiros.',
['Individualização: legislador, juiz da condenação e juiz da execução.', 'Regime integralmente fechado é inconstitucional.', 'Pena não passa da pessoa do condenado.', 'Reparação do dano e perdimento: até o limite da herança.', 'Multa não passa aos herdeiros.'],
'L-J-E: a pena é individualizada na Lei, no Julgamento e na Execução.',
['Confundir individualização (medida da pena) com intranscendência (quem sofre a pena).', 'Herdeiro não paga com patrimônio próprio.', 'A individualização também vincula o legislador, e não só o juiz.'],
[
 ce('Do princípio da individualização da pena decorre a exigência de dosimetria conforme o perfil do condenado, sem qualquer relação com a atividade do legislador que cria os crimes.', 'E', 'A individualização começa na lei, quando o legislador estabelece penas proporcionais, e segue no julgamento e na execução.', 'CF, art. 5º, XLVI'),
 ce('Falecido o condenado, a multa penal que lhe foi imposta poderá ser cobrada dos herdeiros até o limite do patrimônio transferido.', 'E', 'A multa é pena e não passa da pessoa do condenado. Só a reparação do dano e o perdimento de bens alcançam os sucessores, no limite da herança.', 'CF, art. 5º, XLV; CP, art. 107, I'),
 ce('A obrigação de reparar o dano causado pelo crime pode ser estendida aos sucessores do condenado, até o limite do valor do patrimônio que lhes foi transferido.', 'C', 'É a ressalva expressa do inciso XLV.', 'CF, art. 5º, XLV'),
 ce('A imposição legal de cumprimento da pena em regime integralmente fechado ofende o princípio da individualização da pena, segundo o STF.', 'C', 'Ao impedir a progressão, a regra eliminava a individualização na fase de execução.', 'CF, art. 5º, XLVI'),
 me('A regra constitucional segundo a qual nenhuma pena passará da pessoa do condenado expressa o princípio da:', ['individualização da pena', 'intranscendência', 'presunção de inocência', 'adequação social', 'taxatividade'], 'B', 'Intranscendência, também chamada de pessoalidade ou responsabilidade pessoal.', 'CF, art. 5º, XLV'),
]))

B.append(bloco(
'Humanidade: penas proibidas e limite de 40 anos', 'media', 'CF, art. 5º, XLVII e XLVIII; CP, art. 75',
'''XLVII - não haverá penas:
a) de morte, salvo em caso de guerra declarada, nos termos do art. 84, XIX;
b) de caráter perpétuo;
c) de trabalhos forçados;
d) de banimento;
e) cruéis;

XLVIII - a pena será cumprida em estabelecimentos distintos, de acordo com a natureza do delito, a idade e o sexo do apenado;

CP, art. 75. O tempo de cumprimento das penas privativas de liberdade não pode ser superior a 40 (quarenta) anos.''',
'A pena não pode destruir a dignidade de quem a cumpre. A única hipótese de pena de morte é a **guerra declarada**. Como não há pena perpétua, o Código limita o **cumprimento** a **40 anos** (o limite subiu de 30 para 40 com a Lei nº 13.964/2019, que não alcança fatos anteriores). A pessoa pode ser **condenada** a muito mais do que isso: as penas são unificadas para respeitar o teto. Segundo a Súmula 715 do STF, os benefícios da execução, como a progressão, são calculados sobre a pena total aplicada, e não sobre o teto. Trabalho do preso, remunerado e com direito a remição, não se confunde com trabalho forçado.',
['Pena de morte só em guerra declarada.', 'Proibidas: perpétua, trabalhos forçados, banimento e cruéis.', 'Cumprimento máximo: 40 anos (art. 75).', 'Benefícios são calculados sobre a pena total (Súmula 715, STF).'],
'Morte só na guerra. De Pe-Tra-Ba-Cru (perpétua, trabalhos forçados, banimento, cruéis), nunca.',
['O limite de 40 anos é de cumprimento, e não de condenação.', 'O teto antigo era de 30 anos: questão antiga pode trazer esse número.', 'A exceção da guerra vale só para a pena de morte.'],
[
 ce('No ordenamento brasileiro, é admitida a pena de morte em caso de guerra declarada.', 'C', 'Única exceção prevista na alínea a do inciso XLVII.', 'CF, art. 5º, XLVII, a'),
 ce('O Código Penal proíbe que alguém seja condenado a penas cuja soma ultrapasse 40 anos.', 'E', 'A soma das condenações pode ultrapassar 40 anos. O limite é do tempo de cumprimento, o que exige a unificação das penas.', 'CP, art. 75, caput e § 1º'),
 ce('Em caso de guerra declarada, admitem-se penas de trabalhos forçados e de banimento.', 'E', 'A exceção da guerra declarada alcança apenas a pena de morte.', 'CF, art. 5º, XLVII'),
 ce('Para a concessão de progressão de regime, considera-se a pena total aplicada, e não o limite de cumprimento previsto no art. 75 do Código Penal.', 'C', 'É o sentido da Súmula 715 do STF.', 'CP, art. 75; STF, Súmula 715'),
]))

B.append(bloco(
'Presunção de inocência', 'alta', 'CF, art. 5º, LVII',
'''LVII - ninguém será considerado culpado até o trânsito em julgado de sentença penal condenatória;''',
'Funciona de dois jeitos. Como **regra de prova**: quem acusa precisa provar, e a dúvida favorece o réu. Como **regra de tratamento**: o acusado não pode ser tratado como culpado antes da hora. A prisão preventiva continua possível, porque é cautelar e exige fundamentação, não é pena antecipada. O STF decidiu em 2019 (ADCs 43, 44 e 54) que a pena não pode ser executada só porque o tribunal de 2º grau confirmou a condenação. A grande exceção atual é o **Tribunal do Júri**: no Tema 1.068 (2024), o STF fixou que a soberania dos veredictos autoriza a **execução imediata** da condenação, **qualquer que seja o total da pena**. O limite de 15 anos escrito no Código de Processo Penal foi afastado. Também vale lembrar: inquéritos e ações em curso não aumentam a pena-base (Súmula 444 do STJ), e a revisão de benefícios por falta grave consistente em crime doloso não exige trânsito em julgado (Súmula 526 do STJ).',
['Culpado só com o trânsito em julgado.', 'Prisão cautelar não viola a presunção.', 'Sem execução da pena só por condenação em 2º grau.', 'Júri: execução imediata, com qualquer quantidade de pena (Tema 1.068).', 'Inquérito e ação em curso não agravam a pena-base.'],
'Júri condenou, pode executar: não importa o tamanho da pena.',
['Material antigo diz que a execução no júri exige 15 anos ou mais: o STF afastou esse limite.', 'Responder a processo, por si só, não elimina candidato de concurso sem previsão legal adequada (STF, Tema 22).', 'Prisão preventiva não é antecipação de pena.'],
[
 ce('Segundo o STF, a soberania dos veredictos do Tribunal do Júri autoriza a imediata execução da condenação apenas quando a pena aplicada for igual ou superior a quinze anos de reclusão.', 'E', 'No Tema 1.068, o STF autorizou a execução imediata independentemente do total da pena e afastou o patamar de 15 anos.', 'STF, Tema 1.068; CPP, art. 492, I, e'),
 ce('A decretação de prisão preventiva, devidamente fundamentada, não ofende o princípio da presunção de inocência.', 'C', 'É medida cautelar, com requisitos próprios, e não cumprimento antecipado de pena.', 'CF, art. 5º, LVII e LXI'),
 ce('Inquéritos policiais e ações penais em curso podem ser usados para aumentar a pena-base.', 'E', 'A Súmula 444 do STJ veda esse uso.', 'STJ, Súmula 444'),
 ce('Conforme o entendimento do STF firmado em 2019, a confirmação da condenação em segunda instância autoriza, por si só, o início do cumprimento da pena.', 'E', 'Nas ADCs 43, 44 e 54, o STF voltou a exigir o trânsito em julgado, sem prejuízo de prisão cautelar fundamentada.', 'CF, art. 5º, LVII; CPP, art. 283'),
 ce('Havendo dúvida razoável sobre a autoria ao final da instrução, o juiz deve absolver o réu, como decorrência da presunção de inocência.', 'C', 'É a dimensão probatória do princípio: in dubio pro reo.', 'CF, art. 5º, LVII; CPP, art. 386, VII'),
]))

B.append(bloco(
'Ofensividade, alteridade e adequação social', 'alta', 'Princípios implícitos; STJ, Súmula 502; STF, Tema 506',
'''STJ, Súmula 502: Presentes a materialidade e a autoria, afigura-se típica, em relação ao crime previsto no art. 184, § 2º, do CP, a conduta de expor à venda CDs e DVDs piratas.''',
'Três freios que não estão escritos com esse nome na Constituição. **Ofensividade** (ou lesividade): só há crime se a conduta lesa ou coloca em risco um bem jurídico; pensamento, estilo de vida e mera intenção ficam de fora. Crimes de perigo continuam válidos. **Alteridade**: o fato precisa atingir bem de **outra pessoa**; por isso a autolesão e o dano na própria coisa não são crimes. Cuidado: quem se machuca para receber seguro responde por fraude, porque o prejudicado é a seguradora. Sobre drogas, o STF decidiu no Tema 506 (2024) que portar **maconha** para consumo próprio **não é crime**: continua proibido, mas a consequência não é penal, e presume-se usuário quem tem até **40 gramas ou 6 plantas fêmeas**, presunção que admite prova em contrário. A decisão não vale para outras drogas. **Adequação social**: conduta aceita pela sociedade tenderia a não ter relevância penal, mas isso **não revoga lei**: vender CD ou DVD pirata continua crime.',
['Ofensividade: sem lesão ou perigo ao bem jurídico, não há crime.', 'Alteridade: autolesão não é punida.', 'Maconha para consumo próprio: ilícito sem natureza penal (Tema 506).', 'Adequação social não revoga lei.', 'CD e DVD pirata: conduta típica (Súmula 502).'],
'Alter = outro: sem atingir o outro, não há crime.',
['Fraude contra seguro por autolesão é crime (art. 171, § 2º, V).', 'A decisão do STF sobre maconha não liberou o uso nem alcança o tráfico.', 'Tolerância popular não torna lícita a venda de produto pirata.'],
[
 me('Quem destrói um objeto que lhe pertence exclusivamente, sem atingir direito de terceiro, não comete crime de dano. A afirmação decorre diretamente do princípio da:', ['adequação social', 'alteridade', 'anterioridade', 'individualização', 'continuidade'], 'B', 'Pela alteridade, o Direito Penal não pune conduta que não ultrapassa a esfera do próprio autor.', 'CP, art. 163'),
 ce('Segundo o STJ, a exposição à venda de CDs e DVDs piratas é atípica em razão do princípio da adequação social.', 'E', 'A Súmula 502 do STJ afirma justamente que a conduta é típica.', 'STJ, Súmula 502; CP, art. 184, § 2º'),
 ce('De acordo com o STF, o porte de maconha para consumo pessoal não configura infração penal, embora a conduta continue sendo ilícita.', 'C', 'Tese do Tema 506: o ilícito permanece, sem natureza penal.', 'STF, Tema 506; Lei 11.343/2006, art. 28'),
 ce('A pessoa que lesa o próprio corpo para receber indenização de seguro não pratica crime, em razão do princípio da alteridade.', 'E', 'Há fraude para recebimento de seguro: o patrimônio atingido é o da seguradora.', 'CP, art. 171, § 2º, V'),
 ce('O princípio da ofensividade impede a criminalização de pensamentos ou intenções que não se exteriorizem em conduta capaz de lesar ou expor a perigo um bem jurídico.', 'C', 'Sem exteriorização ofensiva não há o que proteger com pena.', 'Princípio da ofensividade'),
]))

B.append(bloco(
'Intervenção mínima, fragmentariedade, subsidiariedade e proporcionalidade', 'alta', 'Princípios implícitos',
'''Intervenção mínima (ultima ratio): o Direito Penal só deve ser acionado quando for indispensável à proteção de bens jurídicos relevantes.''',
'A **intervenção mínima** diz que a pena é o último recurso. Ela se desdobra em dois filtros. **Fragmentariedade**: de tudo o que é ilícito, o Direito Penal escolhe só alguns **fragmentos**, as agressões graves aos bens mais importantes. **Subsidiariedade**: mesmo diante de um bem importante, a pena só entra se **os outros ramos** (civil, administrativo, trânsito) não derem conta. Para a prova: fragmentariedade olha a **importância do bem e a gravidade do ataque**; subsidiariedade olha a **insuficiência dos outros meios**. A **proporcionalidade** tem duas mãos: **proibição do excesso** (pena exagerada) e **proibição da proteção deficiente** (resposta fraca demais a um bem relevante).',
['Intervenção mínima: Direito Penal como ultima ratio.', 'Fragmentariedade: só ofensas graves a bens relevantes.', 'Subsidiariedade: só se os outros ramos falharem.', 'Proporcionalidade: nem excesso nem proteção deficiente.'],
'Fragmentário escolhe o QUE proteger; subsidiário pergunta se outro remédio já resolve.',
['Banca troca a definição de fragmentariedade pela de subsidiariedade.', 'Fragmentariedade não tem relação com “fragmentos” do verbo do tipo.', 'Proporcionalidade também proíbe proteção insuficiente.'],
[
 ce('Pelo princípio da fragmentariedade, o direito penal só deve intervir em ofensas realmente graves aos bens jurídicos mais relevantes.', 'C', 'É a ideia central: de todos os ilícitos, o Direito Penal seleciona uma parte.', 'Princípio da fragmentariedade'),
 ce('Se sanções administrativas forem suficientes para proteger determinado bem jurídico, a subsidiariedade recomenda que a conduta não seja criminalizada.', 'C', 'A pena só se justifica quando os outros meios de controle não bastam.', 'Princípio da subsidiariedade'),
 ce('A proporcionalidade, em matéria penal, limita-se a proibir o excesso, sendo irrelevante a proteção insuficiente do bem jurídico.', 'E', 'Há também a proibição da proteção deficiente.', 'Princípio da proporcionalidade'),
 me('A ideia de que o Direito Penal é o último recurso, a ser utilizado somente quando indispensável, corresponde ao princípio da:', ['anterioridade', 'reserva legal', 'intervenção mínima', 'intranscendência', 'alternatividade'], 'C', 'Ultima ratio é sinônimo de intervenção mínima.', 'Princípio da intervenção mínima'),
]))

B.append(bloco(
'Insignificância: os quatro requisitos', 'alta', 'STF, HC 84.412; princípio da insignificância',
'''Vetores fixados pelo STF: mínima ofensividade da conduta; nenhuma periculosidade social da ação; reduzidíssimo grau de reprovabilidade do comportamento; inexpressividade da lesão jurídica provocada.''',
'O furto de um item de valor irrisório se encaixa na lei (**tipicidade formal**), mas não machuca o bem jurídico de modo relevante: falta **tipicidade material**. O resultado é a **atipicidade**, e a absolvição. Para isso o STF exige **quatro vetores juntos**. Primariedade e valor abaixo de um salário mínimo **não** são requisitos dessa lista. O STJ costuma usar como referência valor de até cerca de **10% do salário mínimo** da época do fato, mas olha o conjunto. A reincidência pesa muito contra, sem impedir de forma automática. No furto, o STJ fixou (Tema 1.205) que **devolver o bem** na hora e por inteiro **não basta, sozinho**, para aplicar o princípio. Não confunda com a **bagatela imprópria**: nela o fato é crime, mas a pena se mostra desnecessária no caso concreto.',
['Exclui a tipicidade material.', 'Quatro vetores cumulativos do STF.', 'Referência usual: cerca de 10% do salário mínimo.', 'Reincidência não afasta automaticamente.', 'Restituição do bem, sozinha, não garante o benefício (Tema 1.205).'],
'MARI: Mínima ofensividade, Ausência de periculosidade, Reduzida reprovabilidade, Inexpressividade da lesão.',
['A conduta continua formalmente típica; o que falta é a tipicidade material.', 'Não é causa de exclusão da ilicitude nem da culpabilidade.', 'Primariedade não é um dos quatro vetores.', 'Bagatela imprópria: o crime existe, a pena é que se dispensa.'],
[
 ce('A aplicação do princípio da insignificância torna a conduta formal e materialmente atípica.', 'E', 'A tipicidade formal permanece; o que se afasta é a tipicidade material.', 'Princípio da insignificância'),
 me('Constitui um dos vetores exigidos pelo STF para a aplicação do princípio da insignificância:', ['a primariedade do agente', 'o valor do bem inferior a um salário mínimo', 'o reduzidíssimo grau de reprovabilidade do comportamento', 'a ausência de contribuição da vítima', 'a confissão espontânea'], 'C', 'Os quatro vetores são mínima ofensividade, nenhuma periculosidade social, reduzidíssima reprovabilidade e lesão inexpressiva.', 'STF, HC 84.412'),
 ce('Para o STF, a mínima ofensividade da conduta é suficiente, isoladamente, para o reconhecimento da insignificância.', 'E', 'Os vetores são cumulativos.', 'STF, HC 84.412'),
 ce('Segundo o STJ, a restituição imediata e integral do bem furtado não constitui, por si só, motivo suficiente para a incidência do princípio da insignificância.', 'C', 'Tese do Tema 1.205 do STJ.', 'STJ, Tema 1.205; CP, art. 155'),
 ce('Na chamada bagatela imprópria, o fato é típico, ilícito e culpável, mas a aplicação da pena se mostra desnecessária no caso concreto.', 'C', 'Diferente da insignificância, que afasta a própria tipicidade material.', 'CP, art. 59'),
]))

B.append(bloco(
'Insignificância: onde entra e onde não entra', 'alta', 'STJ, Súmulas 589, 599 e 606; Temas 1.143 e 1.218',
'''STJ, Súmula 589: É inaplicável o princípio da insignificância nos crimes ou contravenções penais praticados contra a mulher no âmbito das relações domésticas.
STJ, Súmula 599: O princípio da insignificância é inaplicável aos crimes contra a administração pública.
STJ, Súmula 606: Não se aplica o princípio da insignificância a casos de transmissão clandestina de sinal de internet via radiofrequência, que caracteriza o fato típico previsto no art. 183 da Lei n. 9.472/1997.''',
'Em regra **não se aplica**: crimes com violência ou grave ameaça (roubo), violência doméstica contra a mulher, crimes contra a administração pública, moeda falsa, tráfico de drogas e contrabando. O STF, em casos concretos, já admitiu o princípio em crime contra a administração, mas a súmula do STJ é a resposta usual em prova que cita o STJ. Dois temas são a cara da PRF. **Descaminho** (iludir o imposto de mercadoria permitida): aplica-se até **R$ 20.000,00** em tributos, mas a **reiteração** impede, independentemente do valor, salvo se o caso concreto mostrar que a medida é socialmente recomendável (Tema 1.218 do STJ). **Contrabando** (mercadoria proibida): em regra não se aplica; para **cigarros**, o STJ admite quando a apreensão **não passa de 1.000 maços**, salvo reiteração (Tema 1.143).',
['Violência ou grave ameaça afasta o princípio.', 'Violência doméstica contra a mulher: não (Súmula 589).', 'Administração pública: não, para o STJ (Súmula 599).', 'Descaminho: até R$ 20 mil, salvo reiteração.', 'Contrabando de cigarros: até 1.000 maços, salvo reiteração.'],
'Na fronteira: descaminho 20 mil; cigarro 1.000 maços. Repetiu, perdeu.',
['Descaminho é imposto iludido; contrabando é mercadoria proibida.', 'O limite de 1.000 maços é só para cigarros.', 'Súmula 599 é do STJ: leia qual tribunal o enunciado cita.'],
[
 ce('Segundo o STJ, o princípio da insignificância é aplicável aos crimes contra a administração pública quando o prejuízo for inferior a um salário mínimo.', 'E', 'A Súmula 599 afirma que o princípio é inaplicável a esses crimes, sem faixa de valor.', 'STJ, Súmula 599'),
 ce('Em abordagem rodoviária, foram apreendidos 600 maços de cigarros contrabandeados com pessoa sem histórico de condutas semelhantes. Segundo o entendimento do STJ, é possível, nessa situação, a aplicação do princípio da insignificância.', 'C', 'A quantidade não ultrapassa 1.000 maços e não há reiteração.', 'STJ, Tema 1.143; CP, art. 334-A'),
 ce('A reiteração delitiva é irrelevante para a aplicação da insignificância ao descaminho quando o tributo iludido for inferior a R$ 20.000,00.', 'E', 'Pelo Tema 1.218, a reiteração obsta o princípio independentemente do valor, ressalvado o caso em que a medida se mostre socialmente recomendável.', 'STJ, Tema 1.218; CP, art. 334'),
 ce('É inaplicável o princípio da insignificância às contravenções penais praticadas contra a mulher no âmbito das relações domésticas.', 'C', 'Texto da Súmula 589 do STJ, que alcança crimes e contravenções.', 'STJ, Súmula 589'),
 ce('O princípio da insignificância pode ser aplicado ao roubo quando o valor do bem subtraído for ínfimo.', 'E', 'A violência ou grave ameaça à pessoa afasta o princípio, qualquer que seja o valor.', 'CP, art. 157'),
]))

B.append(bloco(
'Crimes que a Constituição já endurece, júri e menoridade', 'media', 'CF, art. 5º, XXXVIII e XLII a XLIV; art. 22, I; art. 228',
'''XLII - a prática do racismo constitui crime inafiançável e imprescritível, sujeito à pena de reclusão, nos termos da lei;

XLIII - a lei considerará crimes inafiançáveis e insuscetíveis de graça ou anistia a prática da tortura, o tráfico ilícito de entorpecentes e drogas afins, o terrorismo e os definidos como crimes hediondos, por eles respondendo os mandantes, os executores e os que, podendo evitá-los, se omitirem;

XLIV - constitui crime inafiançável e imprescritível a ação de grupos armados, civis ou militares, contra a ordem constitucional e o Estado Democrático;

Art. 228. São penalmente inimputáveis os menores de dezoito anos, sujeitos às normas da legislação especial.''',
'São dois grupos. **Imprescritíveis e inafiançáveis**: racismo e ação de grupos armados contra a ordem constitucional e o Estado Democrático. **Inafiançáveis e sem graça nem anistia**: tortura, tráfico, terrorismo e hediondos. Todos são inafiançáveis. O STF considera que a **injúria racial** é forma de racismo (hoje ela está na Lei nº 7.716/1989) e enquadrou a **homofobia e a transfobia** nessa lei até que o Congresso legisle. A vedação de graça alcança o **indulto**. Só a **União** legisla sobre Direito Penal; lei complementar pode autorizar os Estados a tratar de questões específicas. O **Júri** julga os crimes **dolosos contra a vida**; **latrocínio** não vai a júri (Súmula 603 do STF), nem a lesão corporal seguida de morte. **Menores de 18 anos** são inimputáveis.',
['Racismo e grupos armados: inafiançáveis e imprescritíveis.', 'Tortura, tráfico, terrorismo e hediondos: inafiançáveis, sem graça ou anistia.', 'Competência para legislar: União.', 'Júri: dolosos contra a vida; latrocínio fica fora.', 'Menor de 18: inimputável.'],
'RAÇÃO não prescreve (RAcismo e AÇÃO de grupos armados). TTTH não ganha graça (Tortura, Tráfico, Terrorismo, Hediondos).',
['Tortura e tráfico são prescritíveis pela Constituição.', 'Ação de grupos armados: a Constituição fala em imprescritível e inafiançável, não em graça ou anistia.', 'Latrocínio é crime contra o patrimônio.'],
[
 ce('A Constituição Federal considera imprescritíveis a tortura e o tráfico ilícito de entorpecentes.', 'E', 'São inafiançáveis e insuscetíveis de graça ou anistia. Imprescritíveis são o racismo e a ação de grupos armados.', 'CF, art. 5º, XLII a XLIV'),
 ce('A ação de grupos armados, civis ou militares, contra a ordem constitucional e o Estado Democrático constitui crime inafiançável e imprescritível.', 'C', 'Texto do inciso XLIV.', 'CF, art. 5º, XLIV'),
 ce('O latrocínio, por resultar em morte, é julgado pelo Tribunal do Júri.', 'E', 'É crime contra o patrimônio e compete ao juiz singular.', 'STF, Súmula 603; CP, art. 157, § 3º'),
 ce('Lei complementar pode autorizar os Estados a legislar sobre questões específicas de Direito Penal.', 'C', 'A competência é privativa da União, com a possibilidade de delegação do parágrafo único do art. 22.', 'CF, art. 22, I e parágrafo único'),
 ce('Pessoa com dezessete anos que pratica conduta descrita como crime responde criminalmente, com redução de pena.', 'E', 'É inimputável e responde por ato infracional, conforme o Estatuto da Criança e do Adolescente.', 'CF, art. 228; CP, art. 27'),
]))

B = juntar(1, B, tirar=[
 'Do princípio da individualização', 'Pelo princípio da fragmentariedade', 'A ideia de que o Direito Penal é o último',
 'A aplicação do princípio da insignificância torna', 'Segundo o STJ, a exposição à venda', 'Para o STF, a mínima ofensividade',
 'Segundo o STJ, o princípio da insignificância é aplicável aos crimes contra a administração'])

grava_aula(1, 'Princípios do Direito Penal',
 'Legalidade, irretroatividade, garantias da pena, presunção de inocência, princípios implícitos, insignificância e as regras penais da Constituição.',
 'Direito Penal, item 1: Princípios básicos (edital PRF/Cebraspe 2021).', 90,
 {'baseadoEm': 'Programa do edital, texto da Constituição e do Código Penal e entendimentos do STF e do STJ conferidos em dezembro de 2026.',
  'peso': 'É a porta de entrada da matéria. Insignificância, legalidade e lei no tempo concentram boa parte das questões de princípios. Avaliação do curso, não estatística oficial.',
  'pegadinhasClassicas': ['Trocar fragmentariedade por subsidiariedade.', 'Dizer que medida provisória pode agravar pena.', 'Exigir 15 anos de pena para execução imediata no júri.', 'Chamar a insignificância de causa de exclusão da ilicitude.', 'Trocar a lista de crimes imprescritíveis pela dos insuscetíveis de graça.']},
 B)
