"""Aula 3 de Direitos Humanos: Declaração Universal dos Direitos Humanos (edital 2021, item 2).
Texto da Declaração lido em 16/12/2026 na página do UNICEF Brasil (unicef.org/brazil/declaracao-universal-dos-direitos-humanos).
De memória, conferir se houver dúvida: Resolução 217 A (III), de 10/12/1948 (também está no material de origem); as duas
correntes sobre a força vinculante (doutrina).
Questões de prova: apostila do dono (aulas 02a, 02b e 02c), com a fonte impressa nela; comentários reescritos.
Questões sem fonte são inéditas."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '
D = 'DUDH, '

B.append(bloco(
'O que é e que força tem a Declaração', 'alta', 'DUDH, 1948 (Resolução 217 A III da ONU)',
'''Declaração Universal dos Direitos Humanos, adotada e proclamada pela Assembleia Geral das Nações Unidas em 10 de dezembro de 1948 (Resolução 217 A III).''',
'**O que é:** uma **resolução** da Assembleia Geral da ONU, aprovada em **10/12/1948**, depois da Segunda Guerra.\n\n**Não é tratado:** não houve assinatura para ratificação nem **decreto** de promulgação no Brasil.\n\n**Força:** há duas posições. Pela forma, seria só uma recomendação; **prevalece** que ela **vincula**, como interpretação da Carta da ONU e costume internacional.\n\n**Sem fiscalização própria:** ela **não cria** comitê, tribunal nem sanção.\n\n**Sistema:** é a base do sistema **global** (ONU), não do interamericano (OEA).',
['Resolução, não tratado.', '1948, Assembleia Geral da ONU.', 'Sem órgão próprio de fiscalização.', 'Prevalece a força vinculante.'],
'Declaração DECLARA: não cria tribunal nem multa.',
['Dizer que é tratado promulgado por decreto.', 'Dizer que ela prevê sanções ou um tribunal.', 'Dizer que foi aprovada pela OEA.'],
[
 ce('A Declaração Universal dos Direitos Humanos, apesar de ter natureza de resolução, não apresenta instrumentos ou órgãos próprios destinados a tornar compulsória sua aplicação.', 'C', 'Os mecanismos vieram com tratados posteriores.', D + 'natureza jurídica', P + 'DPU · 2010 (adaptada)'),
 ce('A Declaração Universal dos Direitos Humanos foi promulgada no Brasil, por decreto, logo após sua assinatura.', 'E', 'É resolução, não tratado; não passou por promulgação.', D + 'natureza jurídica', P + 'MPE-RO · 2010 (adaptada)'),
 ce('A Declaração Universal de 1948 é ato de organização internacional e, por isso, dispensa a incorporação ao direito interno exigida dos tratados.', 'C', 'É resolução da Assembleia Geral.', D + 'natureza jurídica', P + 'MPE-RO · 2010 (adaptada)'),
 ce('A Declaração Universal foi adotada pela Assembleia Geral das Nações Unidas após a Segunda Guerra Mundial.', 'C', 'Em 1948.', D + 'preâmbulo', P + 'TJ-RR · 2012 (adaptada)'),
 ce('Os direitos proclamados na Declaração Universal, embora respeitados pela comunidade internacional, não integram o ordenamento jurídico brasileiro.', 'E', 'Os direitos dela estão positivados na Constituição.', 'CF, art. 5º', P + 'MPE-AM · 2007 (adaptada)'),
]))

B.append(bloco(
'Preâmbulo, estrutura e dimensões', 'media', 'DUDH, preâmbulo e artigo 1',
'''Preâmbulo: Considerando que o reconhecimento da dignidade inerente a todos os membros da família humana e de seus direitos iguais e inalienáveis é o fundamento da liberdade, da justiça e da paz no mundo,
Artigo 1: Todos os seres humanos nascem livres e iguais em dignidade e direitos. São dotados de razão e consciência e devem agir em relação uns aos outros com espírito de fraternidade.''',
'**Estrutura:** **preâmbulo** e **30 artigos**.\n\n**Base:** a **dignidade** inerente a todos.\n\n**Lema no artigo 1:** **liberdade, igualdade e fraternidade**.\n\n**Divisão pela doutrina:**\n- **arts. 1 a 21:** direitos **civis e políticos** (1ª dimensão);\n- **arts. 22 a 27:** direitos **econômicos, sociais e culturais** (2ª dimensão);\n- **arts. 28 a 30:** ordem social, **deveres** e limites.\n\n**Não trata** de **meio ambiente** nem de genoma ou bioética.',
['30 artigos.', 'Dignidade é o fundamento.', 'Civis e políticos, depois sociais.', 'Não fala de meio ambiente.'],
'L-I-F logo no artigo 1.',
['Dizer que a Declaração protege expressamente o meio ambiente.', 'Dizer que ela só traz direitos civis e políticos.', 'Dizer que o genoma humano está nela.'],
[
 ce('Na Declaração Universal encontram-se, além de direitos e garantias individuais, direitos sociais.', 'C', 'Os sociais estão nos artigos 22 a 27.', D + 'arts. 22 a 27', P + 'TRF 1ª Região · 2017 (adaptada)'),
 ce('Para a Declaração Universal, o desprezo e o desrespeito pelos direitos humanos resultaram em atos bárbaros que ultrajaram a consciência da humanidade.', 'C', 'Está no preâmbulo.', D + 'preâmbulo', P + 'MPU · 2015 (adaptada)'),
 ce('A Declaração Universal protege o genoma humano e o reconhece como herança da humanidade.', 'E', 'Isso é de outra declaração, sobre o genoma humano.', D + 'preâmbulo e arts. 1 a 30', P + 'MPE-RO · 2008 (adaptada)'),
 me('Sobre a Declaração Universal, assinale a opção correta:', ['Não trata de direitos econômicos.', 'Trata de direitos de liberdade e de igualdade.', 'Trata o meio ambiente equilibrado como direito de todos.', 'Não faz referência a direitos políticos.', 'Não faz referência a direitos culturais.'], 'B', 'Traz direitos de liberdade e de igualdade, inclusive econômicos, políticos e culturais.', D + 'arts. 1 a 27', P + 'TRF 5ª Região · 2011 (adaptada)'),
]))

B.append(bloco(
'Vida, liberdade, igualdade e integridade', 'alta', 'DUDH, artigos 2 a 7',
'''Artigo 3: Todo ser humano tem direito à vida, à liberdade e à segurança pessoal.
Artigo 4: Ninguém será mantido em escravidão ou servidão; a escravidão e o tráfico de escravos serão proibidos em todas as suas formas.
Artigo 5: Ninguém será submetido à tortura, nem a tratamento ou castigo cruel, desumano ou degradante.
Artigo 6: Todo ser humano tem o direito de ser, em todos os lugares, reconhecido como pessoa perante a lei.
Artigo 7: Todos são iguais perante a lei e têm direito, sem qualquer distinção, a igual proteção da lei.''',
'**Sem distinção (art. 2):** raça, cor, sexo, língua, religião, opinião, origem, riqueza, nascimento ou qualquer outra condição, **nem** pela situação política do território.\n\n**Vida, liberdade e segurança pessoal** (art. 3).\n\n**Proibidos:** **escravidão**, servidão e tráfico de escravos (art. 4); **tortura** e tratamento cruel, desumano ou degradante (art. 5).\n\n**Pessoa perante a lei** em **todos os lugares** (art. 6).\n\n**Igualdade** perante a lei e proteção contra discriminação e contra **incitamento** a ela (art. 7).',
['Vida, liberdade e segurança.', 'Escravidão proibida em todas as formas.', 'Tortura sem exceção.', 'Personalidade jurídica em todo lugar.'],
'Escravidão e tortura: ZERO exceção.',
['Admitir tortura em situação excepcional.', 'Dizer que a lista de discriminações é fechada.', 'Dizer que a Declaração prevê pena de morte.'],
[
 ce('A Declaração Universal proíbe expressamente a manutenção de pessoas em escravidão ou servidão.', 'C', 'Artigo 4.', D + 'art. 4', P + 'MTE · 2013 (adaptada)'),
 ce('Segundo a Declaração Universal, a tortura é admitida em situações excepcionais, desde que autorizada por lei.', 'E', 'A proibição não tem exceção.', D + 'art. 5'),
 ce('Todo ser humano tem o direito de ser, em todos os lugares, reconhecido como pessoa perante a lei.', 'C', 'Artigo 6.', D + 'art. 6'),
 me('Assinale a opção que traz os três direitos do artigo 3 da Declaração:', ['Vida, propriedade e igualdade.', 'Vida, liberdade e segurança pessoal.', 'Liberdade, igualdade e fraternidade.', 'Vida, saúde e educação.', 'Liberdade, trabalho e lazer.'], 'B', 'Artigo 3.', D + 'art. 3'),
]))

B.append(bloco(
'Prisão, julgamento e presunção de inocência', 'alta', 'DUDH, artigos 8 a 11',
'''Artigo 9: Ninguém será arbitrariamente preso, detido ou exilado.
Artigo 10: Todo ser humano tem direito, em plena igualdade, a uma justa e pública audiência por parte de um tribunal independente e imparcial [...].
Artigo 11: 1. Todo ser humano acusado de um ato delituoso tem o direito de ser presumido inocente até que a sua culpabilidade tenha sido provada de acordo com a lei, em julgamento público [...]. 2. Ninguém poderá ser culpado por qualquer ação ou omissão que, no momento, não constituíam delito perante o direito nacional ou internacional. Também não será imposta pena mais forte de que aquela que, no momento da prática, era aplicável ao ato delituoso.''',
'**Este é o trecho do policial.**\n\n**Remédio efetivo** nos tribunais nacionais contra violação de direitos (art. 8).\n\n**Sem prisão arbitrária**, detenção ou exílio (art. 9). A Declaração **não proíbe prender**, proíbe prender **sem base**.\n\n**Julgamento:** audiência **justa e pública**, tribunal **independente e imparcial** (art. 10).\n\n**Presunção de inocência:** até a culpa ser **provada de acordo com a lei** (art. 11).\n\n**Legalidade:** sem crime que não existia na época e sem **pena mais forte** que a da época.',
['Prisão arbitrária é vedada.', 'Audiência justa e pública.', 'Inocente até prova da culpa.', 'Pena não retroage para piorar.'],
'Arbitrária NÃO: prisão com lei, sim.',
['Dizer que a Declaração proíbe toda prisão antes da condenação.', 'Dizer que admite pena mais grave criada depois do fato.', 'Dizer que o julgamento é sigiloso por regra.'],
[
 ce('Segundo a Declaração Universal, ninguém pode ser arbitrariamente preso, detido ou exilado.', 'C', 'Artigo 9.', D + 'art. 9', P + 'SEJUS-ES · 2009 (adaptada)'),
 ce('Segundo a Declaração Universal, o suspeito de um crime não é considerado inocente, ainda que não haja decisão judicial sobre o fato.', 'E', 'Há presunção de inocência até a prova da culpa.', D + 'art. 11', P + 'SEJUS-ES · 2009 (adaptada)'),
 ce('Ninguém poderá ser culpado por ação ou omissão que, no momento da prática, não constituía delito perante o direito nacional ou internacional.', 'C', 'Artigo 11, item 2.', D + 'art. 11', P + 'PC-CE · 2012 (adaptada)'),
 me('Assinale a opção que NÃO corresponde à Declaração Universal:', ['O acusado tem direito de ser presumido inocente.', 'Todo ser humano pode deixar qualquer país, inclusive o próprio.', 'Para reprimir crimes graves, admite-se pena mais forte que a aplicável na época do fato.', 'Ninguém será arbitrariamente privado de sua nacionalidade.', 'Ninguém será arbitrariamente preso.'], 'C', 'O artigo 11 veda a pena mais forte que a da época.', D + 'arts. 9 a 15', 'IBFC · PM-SE · 2018 (adaptada)'),
]))

B.append(bloco(
'Vida privada, circulação, asilo e nacionalidade', 'alta', 'DUDH, artigos 12 a 17',
'''Artigo 13: 1. Todo ser humano tem direito à liberdade de locomoção e residência dentro das fronteiras de cada Estado. 2. Todo ser humano tem o direito de deixar qualquer país, inclusive o próprio e a esse regressar.
Artigo 14: 1. Todo ser humano, vítima de perseguição, tem o direito de procurar e de gozar asilo em outros países. 2. Esse direito não pode ser invocado em caso de perseguição legitimamente motivada por crimes de direito comum ou por atos contrários aos objetivos e princípios das Nações Unidas.
Artigo 15: 1. Todo ser humano tem direito a uma nacionalidade. 2. Ninguém será arbitrariamente privado de sua nacionalidade, nem do direito de mudar de nacionalidade.''',
'**Vida privada (art. 12):** sem interferência na família, no lar e na correspondência, nem ataque à **honra**.\n\n**Locomoção (art. 13):** circular e morar no país; **sair de qualquer país**, inclusive o próprio, e **voltar**.\n\n**Asilo (art. 14):** para o **perseguido**. **Não vale** contra perseguição legítima por **crime comum** ou por ato contrário à ONU.\n\n**Nacionalidade (art. 15):** direito de ter e de **mudar**.\n\n**Família (art. 16):** casamento só com **livre e pleno consentimento**.\n\n**Propriedade (art. 17):** **só ou em sociedade**; ninguém a perde arbitrariamente.',
['Sair e voltar do próprio país.', 'Asilo não protege crime comum.', 'Pode mudar de nacionalidade.', 'Casamento exige consentimento.'],
'Asilo é para PERSEGUIDO, não para FUGITIVO de crime comum.',
['Dizer que o asilo vale para qualquer perseguição.', 'Dizer que a Declaração não trata do casamento.', 'Dizer que o direito de propriedade é absoluto.'],
[
 ce('Toda vítima de perseguição tem direito de gozar asilo em outros países, mesmo em caso de perseguição legitimamente motivada por crime de direito comum.', 'E', 'O artigo 14, item 2, exclui essa hipótese.', D + 'art. 14', P + 'PC-CE · 2012 (adaptada)'),
 ce('A mudança de nacionalidade é direito assegurado pela Declaração Universal.', 'C', 'Artigo 15, item 2.', D + 'art. 15', P + 'DPE-ES · 2012 (adaptada)'),
 ce('A Declaração Universal não trata expressamente do casamento, assegurando-o apenas indiretamente ao proteger a família.', 'E', 'O artigo 16 trata do casamento.', D + 'art. 16', P + 'TJ-RR · 2012 (adaptada)'),
 ce('Ao prever que ninguém será arbitrariamente privado de sua propriedade, a Declaração estabelece que o direito de propriedade é absoluto e não pode ser limitado.', 'E', 'Veda só a privação arbitrária.', D + 'art. 17', P + 'TRF 1ª Região · 2017 (adaptada)'),
]))

B.append(bloco(
'Pensamento, expressão, reunião e voto', 'media', 'DUDH, artigos 18 a 21',
'''Artigo 19: Todo ser humano tem direito à liberdade de opinião e expressão; esse direito inclui a liberdade de, sem interferência, ter opiniões e de procurar, receber e transmitir informações e idéias por quaisquer meios e independentemente de fronteiras.
Artigo 20: 1. Todo ser humano tem direito à liberdade de reunião e associação pacífica. 2. Ninguém pode ser obrigado a fazer parte de uma associação.''',
'**Religião (art. 18):** inclui **mudar** de religião e manifestá-la **em público ou em particular**.\n\n**Expressão (art. 19):** ter opinião e **procurar, receber e transmitir** informações, por **qualquer meio** e **sem fronteiras**.\n\n**Reunião e associação (art. 20):** **pacíficas**; ninguém é obrigado a se associar.\n\n**Participação (art. 21):** governo direto ou por representantes; acesso igual ao serviço público; eleições **periódicas**, **sufrágio universal** e **voto secreto** ou processo equivalente.',
['Pode mudar de religião.', 'Informação sem fronteiras.', 'Reunião pacífica.', 'Voto secreto ou equivalente.'],
'Procurar, Receber e Transmitir: o P-R-T da informação.',
['Restringir a informação ao território nacional.', 'Dizer que alguém pode ser obrigado a se associar.', 'Tirar a palavra "pacífica" da reunião.'],
[
 ce('A liberdade de expressão da Declaração inclui procurar, receber e transmitir informações e ideias por quaisquer meios e independentemente de fronteiras.', 'C', 'Artigo 19.', D + 'art. 19', P + 'PC-CE · 2012 (adaptada)'),
 ce('A Declaração protege o direito de ter opinião, mas não o de procurar informações para formá-la.', 'E', 'O artigo 19 inclui procurar e receber informações.', D + 'art. 19', P + 'DPE-TO · 2013 (adaptada)'),
 ce('Ninguém pode ser obrigado a fazer parte de uma associação.', 'C', 'Artigo 20, item 2.', D + 'art. 20'),
 ce('A Declaração não faz referência ao voto, deixando as eleições a critério de cada Estado.', 'E', 'O artigo 21 prevê eleições periódicas, sufrágio universal e voto secreto ou equivalente.', D + 'art. 21'),
]))

B.append(bloco(
'Trabalho, educação e direitos sociais', 'media', 'DUDH, artigos 22 a 27',
'''Artigo 23: 2. Todo ser humano, sem qualquer distinção, tem direito a igual remuneração por igual trabalho. [...] 4. Todo ser humano tem direito a organizar sindicatos e a neles ingressar para proteção de seus interesses.
Artigo 25: 2. A maternidade e a infância têm direito a cuidados e assistência especiais. Todas as crianças, nascidas dentro ou fora do matrimônio, gozarão da mesma proteção social.
Artigo 26: 1. Todo ser humano tem direito à instrução. A instrução será gratuita, pelo menos nos graus elementares e fundamentais. A instrução elementar será obrigatória. [...] 3. Os pais têm prioridade de direito na escolha do gênero de instrução que será ministrada a seus filhos.''',
'**Trabalho (art. 23):** livre escolha, condições justas, proteção contra o desemprego, **salário igual para trabalho igual** e **sindicato** (sem falar em unicidade).\n\n**Descanso (art. 24):** jornada limitada e **férias remuneradas**.\n\n**Padrão de vida (art. 25):** saúde, alimentação, moradia e proteção à **maternidade e à infância**.\n\n**Educação (art. 26):**\n- **gratuita** pelo menos no elementar e fundamental;\n- **elementar obrigatória**;\n- superior baseada no **mérito**;\n- **pais** têm prioridade na escolha.\n\n**Cultura (art. 27):** participar da vida cultural e proteção do **autor**.',
['Igual salário, igual trabalho.', 'Sindicato sim, unicidade não.', 'Ensino elementar gratuito e obrigatório.', 'Maternidade e infância protegidas.'],
'Na escola: GRÁTIS no começo, MÉRITO no topo.',
['Dizer que a Declaração garante ensino superior gratuito.', 'Dizer que ela impõe sindicato único.', 'Restringir o cuidado especial à infância.'],
[
 ce('A Declaração Universal garante expressamente a gratuidade da instrução, ao menos nos graus elementares e fundamentais.', 'C', 'Artigo 26.', D + 'art. 26', P + 'TJ-RR · 2012 (adaptada)'),
 ce('A Declaração Universal reconhece o princípio da unicidade sindical.', 'E', 'Garante organizar e ingressar em sindicatos, sem unicidade.', D + 'art. 23', P + 'TJ-RR · 2012 (adaptada)'),
 ce('O direito a cuidados e assistência especiais restringe-se à infância, não se estendendo à maternidade.', 'E', 'Alcança as duas.', D + 'art. 25', P + 'SEJC-DF · 2019 (adaptada)'),
 ce('Os pais têm prioridade de direito na escolha do gênero de instrução a ser ministrada aos filhos.', 'C', 'Artigo 26, item 3.', D + 'art. 26', P + 'SEJC-DF · 2019 (adaptada)'),
 ce('Na Declaração Universal não há menção à igual remuneração por igual trabalho.', 'E', 'Está no artigo 23, item 2.', D + 'art. 23', P + 'DPE-RR · 2013 (adaptada)'),
]))

B.append(bloco(
'Deveres e limites dos direitos', 'media', 'DUDH, artigos 28 a 30',
'''Artigo 29: 1. Todo ser humano tem deveres para com a comunidade, na qual o livre e pleno desenvolvimento de sua personalidade é possível. 2. No exercício de seus direitos e liberdades, todo ser humano estará sujeito apenas às limitações determinadas pela lei [...]. 3. Esses direitos e liberdades não podem, em hipótese alguma, ser exercidos contrariamente aos objetivos e princípios das Nações Unidas.
Artigo 30: Nenhuma disposição da presente Declaração pode ser interpretada como o reconhecimento a qualquer Estado, grupo ou pessoa, do direito de exercer qualquer atividade ou praticar qualquer ato destinado à destruição de quaisquer dos direitos e liberdades aqui estabelecidos.''',
'**Há deveres:** todo ser humano tem deveres com a **comunidade**.\n\n**Limites só por lei**, para:\n- respeitar os direitos dos **outros**;\n- atender às justas exigências da **moral**, da **ordem pública** e do **bem-estar** numa sociedade democrática.\n\n**Nunca** contra os objetivos e princípios da **ONU**.\n\n**Art. 30:** ninguém usa a Declaração para **destruir** os próprios direitos que ela traz.',
['Também há deveres.', 'Limite só por lei.', 'Nunca contra a ONU.', 'Direito não serve para destruir direito.'],
'Direito tem LIMITE e vem com DEVER.',
['Dizer que a Declaração não reconhece deveres.', 'Dizer que o limite pode vir de qualquer ato da autoridade.', 'Dizer que os direitos são ilimitados.'],
[
 ce('A Declaração Universal reconhece expressamente que todos têm deveres para com a comunidade.', 'C', 'Artigo 29, item 1.', D + 'art. 29', P + 'TJ-RR · 2012 (adaptada)'),
 me('Sobre a Declaração Universal, assinale a opção correta:', ['Não há menção à igual remuneração.', 'Reconhece a relação entre o desenvolvimento da personalidade e o pertencimento a uma comunidade.', 'Nenhum princípio se sobrepõe ao exercício dos direitos.', 'Trata só da propriedade individual.', 'Não reconhece deveres.'], 'B', 'Artigo 29, item 1.', D + 'art. 29', P + 'DPE-RR · 2013 (adaptada)'),
 ce('As limitações ao exercício dos direitos da Declaração podem ser fixadas por qualquer ato administrativo, independentemente de lei.', 'E', 'Só as determinadas pela lei.', D + 'art. 29'),
]))

grava_aula(3, 'Declaração Universal dos Direitos Humanos',
'Natureza da Declaração, preâmbulo e estrutura, e os direitos dos 30 artigos, com o que mais cai para o policial.',
'Edital PRF 2021, Direitos Humanos, item 2: Declaração Universal dos Direitos Humanos.',
45,
{'baseadoEm': 'Item expresso do edital, o texto da Declaração e questões de prova reunidas no material de origem.',
 'peso': 'Muito alto: é um item inteiro do edital e a banca cobra o texto dos artigos.',
 'pegadinhasClassicas': ['Declaração tratada como tratado.', 'Meio ambiente na Declaração.', 'Asilo para crime comum.', 'Ensino superior gratuito.']},
B)
