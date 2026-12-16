"""Aula 2 de Direitos Humanos: a Constituição e os tratados internacionais de direitos humanos (edital 2021, item 1.1).
Lido no Planalto em 16/12/2026: CF arts. 5º, §§ 1º a 3º e LXVII, 49, I, 84, VIII, 102, III, b, 105, III, a; e o quadro
de atos do art. 5º, § 3º (constituicao/quadro_DEC.htm): DLG 186/2008 + Dec. 6.949/2009 (pessoas com deficiência e
Protocolo), DLG 261/2015 + Dec. 9.522/2018 (Marraqueche), DLG 1/2021 + Dec. 10.932/2022 (contra o racismo).
STF: Súmula Vinculante 25 e RE 466.343 (conferidos por busca no portal; o inteiro teor do acórdão não foi lido).
De memória, conferir se houver dúvida: etapas de incorporação (doutrina e ADI 1.480), controle de
convencionalidade e efeito paralisante.
Questões de prova: apostila do dono (aulas 01d e 03b), com a fonte impressa nela; comentários reescritos.
Questões sem fonte são inéditas."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '

B.append(bloco(
'Como um tratado entra no Brasil', 'media', 'CF, arts. 84, VIII, e 49, I',
'''CF, art. 84. Compete privativamente ao Presidente da República: [...] VIII - celebrar tratados, convenções e atos internacionais, sujeitos a referendo do Congresso Nacional;
Art. 49. É da competência exclusiva do Congresso Nacional: I - resolver definitivamente sobre tratados, acordos ou atos internacionais que acarretem encargos ou compromissos gravosos ao patrimônio nacional;''',
'**Quatro passos:**\n1. **celebração** (assinatura): **Presidente da República**;\n2. **aprovação:** **Congresso Nacional**, por **decreto legislativo**;\n3. **ratificação:** o Brasil confirma o compromisso no plano internacional;\n4. **promulgação:** **decreto do Presidente**, que dá efeito **interno**.\n\n**Assinar não basta:** sem o Congresso, o tratado não se incorpora.',
['Presidente celebra.', 'Congresso aprova por decreto legislativo.', 'Decreto presidencial promulga.', 'Assinatura, sozinha, não incorpora.'],
'CE-A-RA-PRO: CElebra, Aprova, RAtifica, PROmulga.',
['Dizer que o Congresso celebra o tratado.', 'Dizer que a assinatura já produz efeito interno.', 'Dizer que o Presidente dispensa o Congresso.'],
[
 ce('Compete privativamente ao Presidente da República celebrar tratados internacionais, sujeitos a referendo do Congresso Nacional.', 'C', 'Art. 84, VIII.', 'CF, art. 84, VIII'),
 ce('Compete ao Congresso Nacional celebrar tratados internacionais, sujeitos a referendo do Presidente da República.', 'E', 'É o inverso: o Presidente celebra, o Congresso referenda.', 'CF, arts. 84, VIII, e 49, I'),
 ce('Os direitos previstos em tratados sobre direitos humanos assumem estatuto de norma constitucional automaticamente, no momento da assinatura pelo Brasil.', 'E', 'Dependem de aprovação e, para status de emenda, do rito do § 3º.', 'CF, art. 5º, § 3º', P + 'TRT 7ª Região · 2017 (adaptada)'),
 me('Qual ato o Congresso Nacional usa para aprovar um tratado internacional?', ['Lei ordinária.', 'Lei complementar.', 'Decreto legislativo.', 'Medida provisória.', 'Decreto do Presidente.'], 'C', 'A aprovação é por decreto legislativo; o decreto presidencial vem depois, na promulgação.', 'CF, art. 49, I'),
]))

B.append(bloco(
'O rito de emenda constitucional', 'alta', 'CF, art. 5º, § 3º',
'''CF, art. 5º, § 3º Os tratados e convenções internacionais sobre direitos humanos que forem aprovados, em cada Casa do Congresso Nacional, em dois turnos, por três quintos dos votos dos respectivos membros, serão equivalentes às emendas constitucionais.''',
'**Duas condições juntas:**\n- **conteúdo:** **direitos humanos**;\n- **forma:** **cada Casa**, **dois turnos**, **três quintos** dos membros.\n\n**Resultado:** **equivale a emenda constitucional**.\n\n**Quem trouxe:** a **Emenda Constitucional nº 45, de 2004**.\n\n**Cuidado:** o tratado **não vira** texto da Constituição; ele **equivale** a emenda.',
['Direitos humanos.', 'Duas Casas, dois turnos.', 'Três quintos dos membros.', 'Equivalente a emenda (EC 45/2004).'],
'2 CASAS, 2 TURNOS, 3/5.',
['Trocar três quintos por dois terços ou maioria absoluta.', 'Dizer "um turno".', 'Dizer que todo tratado vira emenda.'],
[
 ce('Admite-se que tratados sobre direitos humanos tenham força de emenda constitucional, observado o procedimento qualificado.', 'C', 'Art. 5º, § 3º.', 'CF, art. 5º, § 3º', P + 'TRT 7ª Região · 2017 (adaptada)'),
 me('Para equivaler a emenda constitucional, o tratado de direitos humanos deve ser aprovado, em cada Casa do Congresso:', ['em um turno, por maioria absoluta.', 'em dois turnos, por três quintos dos membros.', 'em dois turnos, por dois terços dos membros.', 'em sessão unicameral, por três quintos.', 'em um turno, por três quintos dos presentes.'], 'B', 'Art. 5º, § 3º.', 'CF, art. 5º, § 3º'),
 ce('Todo tratado internacional aprovado em dois turnos por três quintos dos membros de cada Casa equivale a emenda constitucional, seja qual for o assunto.', 'E', 'O § 3º vale só para tratados sobre direitos humanos.', 'CF, art. 5º, § 3º'),
 ce('A regra que permite a equivalência de tratados de direitos humanos a emendas constitucionais foi incluída pela Emenda Constitucional nº 45, de 2004.', 'C', 'É a chamada Reforma do Judiciário.', 'CF, art. 5º, § 3º'),
]))

B.append(bloco(
'Os tratados com força de emenda', 'alta', 'CF, art. 5º, § 3º (atos aprovados)',
'''Atos aprovados na forma do art. 5º, § 3º (quadro oficial do Planalto):
- Convenção sobre os Direitos das Pessoas com Deficiência e seu Protocolo Facultativo (DLG 186/2008; Decreto 6.949/2009);
- Tratado de Marraqueche, sobre acesso a obras por pessoas cegas ou com deficiência visual (DLG 261/2015; Decreto 9.522/2018);
- Convenção Interamericana contra o Racismo, a Discriminação Racial e Formas Correlatas de Intolerância (DLG 1/2021; Decreto 10.932/2022).''',
'**Hoje são três temas:**\n- **pessoas com deficiência** (Convenção de Nova York **e** Protocolo Facultativo);\n- **Marraqueche** (livros acessíveis a pessoas cegas ou com deficiência visual);\n- **racismo** (Convenção Interamericana).\n\n**Fora da lista:** o **Pacto de São José** e os **Pactos de 1966**. Eles **não** têm força de emenda.',
['Pessoas com deficiência.', 'Tratado de Marraqueche.', 'Convenção Interamericana contra o Racismo.', 'Pacto de São José está fora.'],
'DEFICIÊNCIA, MARRAQUECHE e RACISMO.',
['Colocar o Pacto de São José na lista.', 'Colocar a Declaração Universal na lista.', 'Dizer que não há nenhum tratado aprovado pelo § 3º.'],
[
 ce('A Convenção sobre os Direitos das Pessoas com Deficiência equivale a emenda constitucional no Brasil.', 'C', 'Aprovada pelo rito do § 3º (DLG 186/2008).', 'CF, art. 5º, § 3º'),
 ce('O Pacto de São José da Costa Rica foi aprovado pelo rito do § 3º do art. 5º e, por isso, equivale a emenda constitucional.', 'E', 'É anterior à EC 45/2004 e não passou por esse rito.', 'CF, art. 5º, § 3º; Decreto 678/1992'),
 me('Assinale o tratado que tem força de emenda constitucional:', ['Convenção Americana sobre Direitos Humanos.', 'Pacto Internacional sobre Direitos Civis e Políticos.', 'Declaração Universal dos Direitos Humanos.', 'Tratado de Marraqueche.', 'Pacto Internacional sobre Direitos Econômicos, Sociais e Culturais.'], 'D', 'Marraqueche foi aprovado pelo rito do § 3º.', 'CF, art. 5º, § 3º'),
 ce('A Convenção Interamericana contra o Racismo, a Discriminação Racial e Formas Correlatas de Intolerância foi aprovada pelo rito do art. 5º, § 3º.', 'C', 'DLG 1/2021 e Decreto 10.932/2022.', 'CF, art. 5º, § 3º'),
]))

B.append(bloco(
'Status supralegal e a hierarquia', 'alta', 'STF, RE 466.343',
'''CF, art. 5º, § 2º Os direitos e garantias expressos nesta Constituição não excluem outros decorrentes do regime e dos princípios por ela adotados, ou dos tratados internacionais em que a República Federativa do Brasil seja parte.
Entendimento do STF (RE 466.343, 2008): tratado de direitos humanos não aprovado pelo rito do § 3º tem status supralegal.''',
'**Três níveis (posição do STF):**\n- tratado de **direitos humanos** aprovado pelo **§ 3º**: **emenda constitucional**;\n- tratado de **direitos humanos** **sem** esse rito: **supralegal** (acima das leis, abaixo da Constituição);\n- tratado sobre **outros temas**: em regra, **força de lei**.\n\n**Efeito do supralegal:** não revoga a Constituição, mas **paralisa** a lei contrária, anterior ou posterior.\n\n**Divergência:** parte da doutrina defende status constitucional pelo § 2º, mas **não é** a posição do STF.',
['Emenda, supralegal, lei.', 'Supralegal: acima da lei, abaixo da CF.', 'Pacto de São José é supralegal.', 'O STF não adotou o status constitucional pelo § 2º.'],
'Com 3/5 SOBE para a CF; sem 3/5 fica ENTRE a CF e a lei.',
['Dizer que supralegal está acima da Constituição.', 'Dizer que todo tratado de direitos humanos é constitucional.', 'Dizer que o supralegal equivale a lei ordinária.'],
[
 ce('Segundo o STF, os tratados de direitos humanos não aprovados pelo rito do art. 5º, § 3º, têm status supralegal.', 'C', 'Posição firmada no RE 466.343.', 'STF, RE 466.343'),
 ce('Tratado com status supralegal está hierarquicamente acima da Constituição Federal.', 'E', 'Fica abaixo da Constituição e acima das leis.', 'STF, RE 466.343'),
 me('Um tratado de direitos humanos aprovado pelo Congresso por maioria simples, em um turno, tem, segundo o STF:', ['força de emenda constitucional.', 'status supralegal.', 'status de lei complementar.', 'status de decreto.', 'nenhum valor interno.'], 'B', 'Sem o rito do § 3º, o status é supralegal.', 'STF, RE 466.343'),
 ce('Tratado internacional que não verse sobre direitos humanos tem, em regra, força de lei.', 'C', 'Não se aplica a ele o § 3º nem a supralegalidade.', 'CF, arts. 102, III, b, e 105, III, a'),
]))

B.append(bloco(
'Prisão civil e depositário infiel', 'alta', 'CF, art. 5º, LXVII, e Súmula Vinculante 25',
'''CF, art. 5º, LXVII - não haverá prisão civil por dívida, salvo a do responsável pelo inadimplemento voluntário e inescusável de obrigação alimentícia e a do depositário infiel;
STF, Súmula Vinculante 25: É ilícita a prisão civil de depositário infiel, qualquer que seja a modalidade do depósito.''',
'**A Constituição prevê dois casos:** devedor de **alimentos** e **depositário infiel**.\n\n**O Pacto de São José só admite um:** o de **alimentos**.\n\n**Solução do STF:** como o Pacto é **supralegal**, a lei que regulava a prisão do depositário ficou **paralisada**.\n\n**Resultado:** hoje só se prende o **devedor de alimentos** (inadimplemento **voluntário e inescusável**).\n\n**Atenção:** o texto da Constituição **não mudou**.',
['CF: alimentos e depositário.', 'Pacto: só alimentos.', 'SV 25: depositário infiel não é preso.', 'O texto da CF continua o mesmo.'],
'Preso por dívida: só quem deve PENSÃO.',
['Dizer que o inciso LXVII foi revogado.', 'Dizer que o depositário infiel ainda pode ser preso em certas modalidades de depósito.', 'Dizer que qualquer atraso de alimentos prende, mesmo justificado.'],
[
 ce('Como regra, não se admite a privação da liberdade de locomoção em razão de dívidas.', 'C', 'A exceção hoje aplicada é a do devedor de alimentos.', 'CF, art. 5º, LXVII', P + 'STJ · 2015 (adaptada)'),
 ce('Salvo exceções, a Constituição proíbe a prisão civil por dívidas.', 'C', 'Art. 5º, LXVII.', 'CF, art. 5º, LXVII', P + 'MPE-AM · 2007 (adaptada)'),
 ce('É ilícita a prisão civil de depositário infiel, qualquer que seja a modalidade do depósito.', 'C', 'Texto da Súmula Vinculante 25.', 'STF, Súmula Vinculante 25'),
 ce('O Pacto de São José revogou o inciso da Constituição que prevê a prisão civil do depositário infiel.', 'E', 'Tratado supralegal não revoga a Constituição; paralisa a lei que a regulamenta.', 'CF, art. 5º, LXVII'),
 ce('No Brasil, admite-se a prisão civil do devedor de alimentos quando o inadimplemento é voluntário e inescusável.', 'C', 'Art. 5º, LXVII.', 'CF, art. 5º, LXVII'),
]))

B.append(bloco(
'Controle de constitucionalidade e de convencionalidade', 'media', 'CF, arts. 102, III, b, e 105, III, a',
'''CF, art. 102. Compete ao Supremo Tribunal Federal [...] III - julgar, mediante recurso extraordinário [...] quando a decisão recorrida: [...] b) declarar a inconstitucionalidade de tratado ou lei federal;
Art. 105. Compete ao Superior Tribunal de Justiça: [...] III - julgar, em recurso especial [...] quando a decisão recorrida: a) contrariar tratado ou lei federal, ou negar-lhes vigência;''',
'**Controle de constitucionalidade:** compara a norma com a **Constituição**. O tratado com força de emenda **entra** nesse parâmetro (bloco de constitucionalidade).\n\n**Controle de convencionalidade:** compara a lei com os **tratados de direitos humanos**.\n\n**O tratado também pode ser controlado:** pode ser declarado **inconstitucional**.\n\n**Recursos:** contra decisão que declara o tratado inconstitucional, recurso **extraordinário** (STF); que o contraria ou nega vigência, recurso **especial** (STJ).',
['Constitucionalidade: parâmetro é a CF.', 'Convencionalidade: parâmetro é o tratado.', 'Tratado pode ser declarado inconstitucional.', 'Contrariar tratado: recurso especial.'],
'Inconstitucionalidade vai ao STF; contrariar tratado vai ao STJ.',
['Dizer que tratado nunca pode ser declarado inconstitucional.', 'Trocar STF por STJ.', 'Confundir convencionalidade com constitucionalidade.'],
[
 ce('O controle de convencionalidade verifica a compatibilidade das leis internas com os tratados de direitos humanos.', 'C', 'O parâmetro é o tratado.', 'CF, art. 5º, §§ 2º e 3º'),
 ce('Tratado internacional não pode ser declarado inconstitucional no Brasil.', 'E', 'A própria CF prevê a hipótese.', 'CF, art. 102, III, b'),
 me('Decisão que contraria tratado ou nega-lhe vigência pode ser atacada, preenchidos os requisitos, por:', ['recurso extraordinário ao STF.', 'recurso especial ao STJ.', 'reclamação ao Senado.', 'recurso ordinário ao TSE.', 'mandado de injunção.'], 'B', 'Art. 105, III, a.', 'CF, art. 105, III, a'),
 ce('Cabe recurso extraordinário quando a decisão recorrida declarar a inconstitucionalidade de tratado.', 'C', 'Art. 102, III, b.', 'CF, art. 102, III, b'),
]))

grava_aula(2, 'A Constituição e os tratados internacionais de direitos humanos',
'Como o tratado entra no Brasil, o rito de emenda, os tratados com essa força, o status supralegal, a prisão civil e o controle de convencionalidade.',
'Edital PRF 2021, Direitos Humanos, item 1.1: a Constituição Federal e os tratados internacionais de direitos humanos.',
35,
{'baseadoEm': 'Item expresso do edital, o texto da Constituição, o quadro oficial de tratados aprovados e a posição do STF.',
 'peso': 'Muito alto: é o item 1.1 do edital e a hierarquia dos tratados é cobrança clássica.',
 'pegadinhasClassicas': ['Pacto de São José com força de emenda.', 'Dois terços no lugar de três quintos.', 'Supralegal acima da Constituição.', 'Depositário infiel ainda preso.']},
B)
