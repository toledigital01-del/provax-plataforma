"""Aula 1 de Direitos Humanos: a Constituição de 1988 e os direitos humanos (edital PRF 2021, item 1).
Edital lido em 16/12/2026 no PDF do Cebraspe (ED_1_PRF_2021_ABERTURA): 1 Direitos humanos na CF; 1.1 A CF e os
tratados internacionais de direitos humanos; 2 Declaração Universal; 3 Convenção Americana (Decreto 678/1992).
Lido no Planalto em 16/12/2026: CF arts. 1º a 5º (com §§ 1º a 4º), 60, § 4º, e 109, V-A e § 5º.
De memória, conferir se houver dúvida: classificação em gerações (doutrina), eficácia horizontal, ADPF/RE
citados não são usados.
Questões de prova: apostila do dono (aulas 00a, 01b, 01c e 01d), com a fonte impressa nela; comentários reescritos.
Questões sem fonte são inéditas."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '

B.append(bloco(
'Direitos humanos e direitos fundamentais', 'alta', 'CF, art. 1º, III, e art. 5º, § 2º (teoria geral)',
'''CF, art. 1º A República Federativa do Brasil [...] constitui-se em Estado Democrático de Direito e tem como fundamentos: [...] III - a dignidade da pessoa humana;
Art. 5º, § 2º Os direitos e garantias expressos nesta Constituição não excluem outros decorrentes do regime e dos princípios por ela adotados, ou dos tratados internacionais em que a República Federativa do Brasil seja parte.''',
'**Direitos humanos:** os direitos que protegem a **dignidade** de toda pessoa, reconhecidos na ordem **internacional**.\n\n**Direitos fundamentais:** os mesmos valores **positivados na ordem interna**, na Constituição de um Estado.\n\n**A diferença** é de **onde** o direito está escrito, não de conteúdo.\n\n**Características que a banca cobra:**\n- **universalidade:** todos são titulares;\n- **historicidade:** conquistados ao longo do tempo;\n- **inalienabilidade e irrenunciabilidade:** não se vendem nem se renunciam;\n- **imprescritibilidade:** não se perdem pela falta de uso;\n- **indivisibilidade e interdependência:** civis, políticos e sociais andam juntos;\n- **vedação do retrocesso:** o que se conquistou não pode ser simplesmente suprimido.',
['Humanos: plano internacional. Fundamentais: plano interno.', 'Base: dignidade da pessoa humana.', 'Não nasceram todos de uma vez.', 'Vedação do retrocesso: efeito catraca.'],
'HUMANOS no mundo, FUNDAMENTAIS na casa.',
['Dizer que todos os direitos humanos surgiram num único momento.', 'Dizer que eles nasceram com a Declaração de 1948.', 'Dizer que a soberania limita a proteção ao âmbito de cada país.'],
[
 ce('Todos os direitos humanos foram afirmados em um único momento histórico.', 'E', 'A afirmação foi gradual (historicidade).', 'Teoria geral dos direitos humanos', P + 'PRF · Policial Rodoviário Federal · 2019 (adaptada)'),
 ce('Embora seja objeto de tratados, a proteção dos direitos humanos limita-se ao âmbito de cada nação, em razão da soberania.', 'E', 'Ao assinar tratados, o Estado exerce a soberania e assume compromissos internacionais.', 'CF, art. 4º, II', P + 'PM-AL · 2018 (adaptada)'),
 ce('O princípio da proibição do retrocesso social protege o cidadão contra o legislador que pretenda desconstituir direitos fundamentais já alcançados.', 'C', 'É a vedação do retrocesso.', 'Teoria geral dos direitos humanos', P + 'DPE · Defensor · 2011 (adaptada)'),
 ce('A distinção entre direitos humanos e direitos fundamentais está, em regra, no plano de positivação: internacional para os primeiros, interno para os segundos.', 'C', 'O conteúdo é o mesmo; muda o plano.', 'Teoria geral dos direitos humanos', 'MPE-SC · 2016 (adaptada)'),
 me('A eficácia horizontal dos direitos humanos é a que se aplica nas relações entre:', ['particulares.', 'poderes públicos.', 'Estados soberanos.', 'organizações internacionais.', 'o Estado e o particular.'], 'A', 'A vertical é Estado e particular; a horizontal, particular e particular.', 'Teoria geral dos direitos humanos', 'FEPESE · SAP-SC · 2019 (adaptada)'),
]))

B.append(bloco(
'Fundamentos da República', 'alta', 'CF, art. 1º',
'''CF, art. 1º A República Federativa do Brasil, formada pela união indissolúvel dos Estados e Municípios e do Distrito Federal, constitui-se em Estado Democrático de Direito e tem como fundamentos: I - a soberania; II - a cidadania; III - a dignidade da pessoa humana; IV - os valores sociais do trabalho e da livre iniciativa; V - o pluralismo político.
Parágrafo único. Todo o poder emana do povo, que o exerce por meio de representantes eleitos ou diretamente, nos termos desta Constituição.''',
'**Os cinco fundamentos (SO-CI-DI-VA-PLU):**\n- **so**berania;\n- **ci**dadania;\n- **di**gnidade da pessoa humana;\n- **va**lores sociais do trabalho e da livre iniciativa;\n- **plu**ralismo político.\n\n**Dignidade** é o centro: é dela que irradiam os direitos.\n\n**Poder do povo:** por **representantes** **ou diretamente** (plebiscito, referendo e iniciativa popular).\n\n**Formas:** de Estado, **Federação**; de governo, **República**. A união dos entes é **indissolúvel**.',
['Cinco fundamentos: SO-CI-DI-VA-PLU.', 'Dignidade é fundamento.', 'Povo exerce poder direta ou indiretamente.', 'Federação indissolúvel.'],
'SO-CI-DI-VA-PLU.',
['Chamar a dignidade de objetivo.', 'Dizer que o poder só se exerce por representantes.', 'Trocar pluralismo político por pluripartidarismo.'],
[
 ce('A dignidade da pessoa humana é um fundamento da República Federativa do Brasil.', 'C', 'Art. 1º, III.', 'CF, art. 1º, III', P + 'PC-CE · 2012 (adaptada)'),
 ce('A soberania é um dos fundamentos da República Federativa do Brasil.', 'C', 'Art. 1º, I.', 'CF, art. 1º, I', P + 'CGM de João Pessoa · 2018 (adaptada)'),
 ce('O poder emana do povo e é exercido somente por meio de representantes eleitos.', 'E', 'Também se exerce diretamente.', 'CF, art. 1º, parágrafo único', P + 'CGM de João Pessoa · 2018 (adaptada)'),
 me('Assinale a opção que traz, nessa ordem, a forma de Estado e a forma de governo do Brasil:', ['Federação e República.', 'Federação e presidencialismo.', 'presidencialismo e República.', 'República e Federação.', 'República e presidencialismo.'], 'A', 'Presidencialismo é o sistema de governo.', 'CF, art. 1º', P + 'TCE-PB · 2018 (adaptada)'),
 ce('A livre iniciativa é princípio que subordina as normas de regulação do mercado e de defesa do consumidor.', 'E', 'A livre iniciativa não é absoluta: cede à regulação e à defesa do consumidor.', 'CF, arts. 1º, IV, e 170', P + '2015 (adaptada)'),
]))

B.append(bloco(
'Poderes e objetivos fundamentais', 'media', 'CF, arts. 2º e 3º',
'''CF, art. 2º São Poderes da União, independentes e harmônicos entre si, o Legislativo, o Executivo e o Judiciário.
Art. 3º Constituem objetivos fundamentais da República Federativa do Brasil: I - construir uma sociedade livre, justa e solidária; II - garantir o desenvolvimento nacional; III - erradicar a pobreza e a marginalização e reduzir as desigualdades sociais e regionais; IV - promover o bem de todos, sem preconceitos de origem, raça, sexo, cor, idade e quaisquer outras formas de discriminação.''',
'**Poderes:** Legislativo, Executivo e Judiciário, **independentes e harmônicos**.\n\n**Fundamento x objetivo:**\n- **fundamento** é a **base** (o que o Estado já é);\n- **objetivo** é a **meta** (o que quer alcançar) e começa com **verbo**.\n\n**Os quatro objetivos (CON-GA-ERRA-PRO):**\n- **con**struir uma sociedade livre, justa e solidária;\n- **ga**rantir o desenvolvimento nacional;\n- **erra**dicar a pobreza e a marginalização e reduzir desigualdades;\n- **pro**mover o bem de todos, sem preconceitos.',
['Objetivo começa com verbo.', 'CON-GA-ERRA-PRO.', 'Erradicar a pobreza; reduzir desigualdades.', 'Poderes independentes e harmônicos.'],
'Se começa com VERBO, é OBJETIVO.',
['Dizer que se erradicam as desigualdades (elas se reduzem).', 'Misturar fundamento com objetivo.', 'Misturar objetivo com princípio de relação internacional.'],
[
 ce('Erradicar a pobreza e a marginalização e reduzir as desigualdades sociais e regionais são objetivos da República expressos na Constituição.', 'C', 'Art. 3º, III.', 'CF, art. 3º, III', P + 'CGM de João Pessoa · 2018 (adaptada)'),
 ce('A garantia da dignidade da pessoa humana é um objetivo fundamental da República.', 'E', 'É fundamento, não objetivo.', 'CF, arts. 1º, III, e 3º', P + 'TCE-PE · 2017 (adaptada)'),
 ce('Garantir o desenvolvimento nacional é um dos objetivos fundamentais da República.', 'C', 'Art. 3º, II.', 'CF, art. 3º, II'),
 ce('São Poderes da União, independentes e harmônicos entre si, o Legislativo, o Executivo, o Judiciário e o Ministério Público.', 'E', 'O Ministério Público não é um quarto Poder.', 'CF, art. 2º'),
]))

B.append(bloco(
'Os princípios nas relações internacionais', 'alta', 'CF, art. 4º',
'''CF, art. 4º A República Federativa do Brasil rege-se nas suas relações internacionais pelos seguintes princípios: I - independência nacional; II - prevalência dos direitos humanos; III - autodeterminação dos povos; IV - não-intervenção; V - igualdade entre os Estados; VI - defesa da paz; VII - solução pacífica dos conflitos; VIII - repúdio ao terrorismo e ao racismo; IX - cooperação entre os povos para o progresso da humanidade; X - concessão de asilo político.
Parágrafo único. A República Federativa do Brasil buscará a integração econômica, política, social e cultural dos povos da América Latina, visando à formação de uma comunidade latino-americana de nações.''',
'**O mais importante para a matéria:** a **prevalência dos direitos humanos** (inciso II). Proteger pessoas deixou de ser assunto só interno.\n\n**Os dez princípios** regem as relações **com outros países**: independência, prevalência dos direitos humanos, autodeterminação, não intervenção, igualdade, paz, solução pacífica, repúdio ao terrorismo e ao racismo, cooperação e asilo político.\n\n**Integração latino-americana:** está no **parágrafo único**, como meta.\n\n**Atenção:** defender direitos humanos **não** autoriza intervenção militar em outro país.',
['Prevalência dos direitos humanos: art. 4º, II.', 'Não intervenção e solução pacífica.', 'Asilo político é princípio.', 'América Latina: parágrafo único.'],
'Art. 1º é a BASE, art. 3º é a META, art. 4º é o MUNDO.',
['Trocar não intervenção por intervenção humanitária.', 'Trocar concessão por negativa de asilo.', 'Colocar a dignidade entre os princípios do art. 4º.'],
[
 ce('Nas relações internacionais, o Brasil rege-se, entre outros, pelo repúdio ao racismo.', 'C', 'Art. 4º, VIII.', 'CF, art. 4º, VIII', P + 'DPE-BA · Defensor · 2010 (adaptada)'),
 ce('A concessão de asilo político é um dos princípios que regem as relações internacionais do Brasil.', 'C', 'Art. 4º, X.', 'CF, art. 4º, X', P + '2015 (adaptada)'),
 me('Um professor defendeu que o Brasil fizesse uma intervenção militar humanitária em outro país; outro disse que a Constituição não permite. Com razão:', ['o primeiro, pois a intervenção humanitária é princípio constitucional.', 'o segundo, pois a não intervenção e a solução pacífica dos conflitos orientam as relações internacionais.', 'o primeiro, pois a dignidade autoriza a intervenção.', 'o segundo, pois a defesa da paz não é princípio.', 'o primeiro, pois basta ato do Presidente.'], 'B', 'Art. 4º, IV e VII.', 'CF, art. 4º', P + 'TRE-TO · 2017 (adaptada)'),
 ce('A concessão de asilo político compete aos governadores dos estados.', 'E', 'É ato de soberania do Estado brasileiro, exercido no plano federal.', 'CF, art. 4º, X', P + 'CGM de João Pessoa · 2018 (adaptada)'),
 ce('A prevalência dos direitos humanos é princípio que rege o Brasil em suas relações internacionais.', 'C', 'Art. 4º, II.', 'CF, art. 4º, II'),
]))

B.append(bloco(
'Os direitos fundamentais na Constituição', 'alta', 'CF, Título II e art. 5º, §§ 1º e 2º',
'''CF, art. 5º, § 1º As normas definidoras dos direitos e garantias fundamentais têm aplicação imediata.
§ 2º Os direitos e garantias expressos nesta Constituição não excluem outros decorrentes do regime e dos princípios por ela adotados, ou dos tratados internacionais em que a República Federativa do Brasil seja parte.''',
'**O Título II** reúne: direitos **individuais e coletivos** (art. 5º), **sociais**, de **nacionalidade**, **políticos** e **partidos políticos** (arts. 5º a 17).\n\n**As gerações (dimensões), pela doutrina:**\n- **1ª, liberdade:** direitos civis e políticos;\n- **2ª, igualdade:** sociais, econômicos e culturais;\n- **3ª, fraternidade:** meio ambiente, paz, desenvolvimento.\nUma geração **não substitui** a outra.\n\n**Aplicação imediata (§ 1º):** não precisa esperar para valer. Mas **não** quer dizer que toda norma tenha **eficácia plena**.\n\n**Catálogo aberto (§ 2º):** a lista **não é fechada**; há direitos fora do art. 5º, decorrentes dos princípios e dos **tratados**.',
['Aplicação imediata.', 'Rol aberto, não taxativo.', '1ª liberdade, 2ª igualdade, 3ª fraternidade.', 'Há direitos fundamentais fora do art. 5º.'],
'L-I-F: Liberdade, Igualdade, Fraternidade.',
['Dizer que o rol do art. 5º é exaustivo.', 'Confundir aplicação imediata com eficácia plena.', 'Dizer que a segunda geração revogou a primeira.'],
[
 ce('A Constituição prevê os direitos fundamentais de forma exaustiva, desconsiderando outros previstos em tratados de que o Brasil seja parte.', 'E', 'O rol é aberto.', 'CF, art. 5º, § 2º', P + 'TRF 1ª Região · 2017 (adaptada)'),
 ce('O catálogo de direitos fundamentais inclui, além dos expressos, outros decorrentes do regime, dos princípios ou de tratados de que o Brasil seja parte.', 'C', 'Texto do § 2º.', 'CF, art. 5º, § 2º', P + 'Instituto Rio Branco · 2014 (adaptada)'),
 ce('Em razão da máxima efetividade, todas as normas definidoras de direitos fundamentais têm eficácia plena.', 'E', 'A aplicação é imediata, mas a eficácia nem sempre é plena.', 'CF, art. 5º, § 1º', P + 'TRT 7ª Região · 2017 (adaptada)'),
 ce('Os direitos sociais integram o Título dos direitos e garantias fundamentais.', 'C', 'Capítulo II do Título II.', 'CF, art. 6º'),
 ce('Na classificação em gerações, os direitos civis e políticos são de primeira geração, ligados à liberdade.', 'C', 'É a classificação corrente.', 'Teoria geral dos direitos humanos'),
]))

B.append(bloco(
'Cláusulas pétreas e restrições', 'media', 'CF, art. 60, § 4º, IV',
'''CF, art. 60, § 4º Não será objeto de deliberação a proposta de emenda tendente a abolir: [...] IV - os direitos e garantias individuais.''',
'**Cláusula pétrea:** emenda que tenda a **abolir** direitos e garantias **individuais** nem é votada.\n\n**Pode mudar** o texto, desde que não seja para abolir o direito.\n\n**Alcance:** a letra fala em **individuais**; a doutrina majoritária estende a proteção a **todos** os direitos fundamentais.\n\n**Nenhum direito é absoluto:** pode sofrer limite pela própria **Constituição** ou por **lei** que ela autorize, e os direitos se **equilibram** quando se chocam.',
['Emenda não pode abolir direitos individuais.', 'Alterar é possível; abolir, não.', 'Direitos fundamentais não são absolutos.', 'Restrição: pela CF ou lei autorizada.'],
'PÉTREA não é intocável: é INABOLÍVEL.',
['Dizer que direitos individuais nunca podem ser alterados.', 'Dizer que direitos fundamentais são absolutos.', 'Dizer que só a Constituição pode restringir.'],
[
 ce('Os direitos fundamentais, restritos pela Constituição aos direitos individuais, são cláusulas pétreas e não podem ser alterados por emenda.', 'E', 'Os fundamentais vão além dos individuais, e a vedação é a de abolir.', 'CF, art. 60, § 4º, IV', P + 'DPE-MA · Defensor · 2011 (adaptada)'),
 ce('Os direitos fundamentais podem ser restringidos por disposição constitucional ou por norma infraconstitucional com fundamento na Constituição.', 'C', 'Não são absolutos.', 'CF, art. 5º', P + 'DPE-MA · Defensor · 2011 (adaptada)'),
 ce('Não será objeto de deliberação a proposta de emenda tendente a abolir os direitos e garantias individuais.', 'C', 'Art. 60, § 4º, IV.', 'CF, art. 60, § 4º, IV'),
]))

B.append(bloco(
'Tribunal Penal Internacional e federalização', 'alta', 'CF, art. 5º, § 4º, e art. 109, V-A e § 5º',
'''CF, art. 5º, § 4º O Brasil se submete à jurisdição de Tribunal Penal Internacional a cuja criação tenha manifestado adesão.
Art. 109, § 5º Nas hipóteses de grave violação de direitos humanos, o Procurador-Geral da República, com a finalidade de assegurar o cumprimento de obrigações decorrentes de tratados internacionais de direitos humanos dos quais o Brasil seja parte, poderá suscitar, perante o Superior Tribunal de Justiça, em qualquer fase do inquérito ou processo, incidente de deslocamento de competência para a Justiça Federal.''',
'**TPI:** o Brasil **se submete** ao tribunal a cuja criação **aderiu**.\n\n**Incidente de deslocamento (federalização):**\n- **quando:** **grave violação** de direitos humanos;\n- **para quê:** cumprir obrigações de **tratados**;\n- **quem pede:** só o **Procurador-Geral da República**;\n- **a quem:** ao **STJ**;\n- **quando no processo:** em **qualquer fase** do inquérito ou do processo;\n- **para onde vai:** **Justiça Federal**.',
['Brasil se submete ao TPI.', 'PGR pede ao STJ.', 'Grave violação de direitos humanos.', 'Qualquer fase do inquérito ou processo.'],
'PGR pede ao STJ: o caso vai para a FEDERAL.',
['Dizer que o pedido é feito ao STF.', 'Dizer que qualquer membro do MP pode pedir.', 'Dizer que só cabe depois da denúncia.'],
[
 ce('O Brasil não se submete à jurisdição do Tribunal Penal Internacional.', 'E', 'Submete-se ao tribunal a cuja criação aderiu.', 'CF, art. 5º, § 4º', P + '2015 (adaptada)'),
 ce('A República reconhece a jurisdição de tribunal penal internacional, desde que tenha aderido à sua criação.', 'C', 'Art. 5º, § 4º.', 'CF, art. 5º, § 4º', P + 'MPE-AM · 2007 (adaptada)'),
 me('Em caso de grave violação de direitos humanos, o incidente de deslocamento de competência para a Justiça Federal é suscitado:', ['pelo Advogado-Geral da União, perante o STF.', 'por qualquer promotor, perante o tribunal local.', 'pelo Procurador-Geral da República, perante o STJ.', 'pelo Ministro da Justiça, perante o STJ.', 'pelo Procurador-Geral da República, perante o STF.'], 'C', 'Art. 109, § 5º.', 'CF, art. 109, § 5º'),
 ce('O deslocamento de competência só pode ser pedido depois do recebimento da denúncia.', 'E', 'Cabe em qualquer fase do inquérito ou processo.', 'CF, art. 109, § 5º'),
]))

grava_aula(1, 'A Constituição de 1988 e os direitos humanos',
'O que são direitos humanos, os fundamentos, os objetivos e as relações internacionais, os direitos fundamentais, as cláusulas pétreas, o TPI e a federalização.',
'Edital PRF 2021, Direitos Humanos, item 1: direitos humanos na Constituição Federal.',
40,
{'baseadoEm': 'Questões de prova sobre o tema reunidas no material de origem e o texto da Constituição.',
 'peso': 'Alto: fundamentos, objetivos e princípios do art. 4º são trocados entre si nas alternativas.',
 'pegadinhasClassicas': ['Dignidade como objetivo.', 'Rol de direitos tratado como fechado.', 'Intervenção militar em nome dos direitos humanos.', 'Federalização pedida ao STF.']},
B)
