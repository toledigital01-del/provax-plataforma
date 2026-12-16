"""Aula 5 de Direitos Humanos: Convenção Americana, suspensão de garantias, Comissão e Corte (edital 2021, item 3).
Lido no Planalto em 16/12/2026: Decreto 678/1992, arts. 27 a 69 e 78 da Convenção.
De memória ou só do material de origem: medidas cautelares da Comissão (regulamento), momento da exceção de não
esgotamento e possibilidade de renúncia (jurisprudência da Corte), supervisão das sentenças pela própria Corte e
necessidade de denúncia para sair da jurisdição.
Questões de prova: apostila do dono (aulas 03b a 03e), com a fonte impressa nela; comentários reescritos.
Questões sem fonte são inéditas."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *

B = []
P = 'CESPE/Cebraspe · '
C = 'CADH, '

B.append(bloco(
'Suspensão de garantias', 'alta', 'CADH, artigo 27',
'''Art. 27.1. Em caso de guerra, de perigo público, ou de outra emergência que ameace a independência ou segurança do Estado-Parte, este poderá adotar disposições que, na medida e pelo tempo estritamente limitados às exigências da situação, suspendam as obrigações contraídas em virtude desta Convenção [...].
27.2. A disposição precedente não autoriza a suspensão dos direitos determinados nos seguintes artigos: 3, 4, 5, 6, 9, 12, 17, 18, 19, 20 e 23, nem das garantias indispensáveis para a proteção de tais direitos.''',
'**Quando:** **guerra**, **perigo público** ou **emergência** que ameace a independência ou a segurança.\n\n**Como:** só **na medida e pelo tempo** estritamente necessários, **sem discriminação**.\n\n**O que nunca se suspende:**\n- personalidade jurídica, **vida**, **integridade**;\n- proibição de **escravidão**;\n- **legalidade** e retroatividade;\n- **consciência e religião**;\n- família, nome, criança, nacionalidade e **direitos políticos**;\n- as **garantias** indispensáveis para proteger esses direitos.\n\n**Aviso:** o Estado informa **imediatamente** os demais pelo **Secretário-Geral da OEA**.',
['Guerra, perigo público ou emergência.', 'Tempo e medida estritos.', 'Vida e integridade nunca se suspendem.', 'Comunicar pelo Secretário-Geral da OEA.'],
'Vida, corpo, escravidão e lei penal: NEM NA GUERRA.',
['Dizer que a Convenção pode ser suspensa por inteiro.', 'Dizer que a suspensão dispensa comunicação.', 'Incluir a liberdade de locomoção entre os direitos que não se suspendem.'],
[
 ce('A Convenção Americana admite a sua própria suspensão por inteiro em caso de guerra ou de perigo público.', 'E', 'Há direitos que não se suspendem.', C + 'art. 27.2', P + 'DPE-RR · 2012 (adaptada)'),
 ce('A suspensão de garantias prevista na Convenção dispensa qualquer comunicação aos demais Estados-Partes.', 'E', 'Deve ser comunicada imediatamente.', C + 'art. 27.3', P + 'DPE-RR · 2013 (adaptada)'),
 ce('A suspensão de garantias não pode atingir normas de direitos humanos consideradas imperativas (jus cogens).', 'C', 'São inderrogáveis; o art. 27.2 protege o núcleo.', C + 'art. 27', P + 'DPE-RR · 2013 (adaptada)'),
 me('Qual direito NÃO pode ser suspenso, segundo o artigo 27?', ['Liberdade de reunião.', 'Liberdade pessoal.', 'Direito à integridade pessoal.', 'Liberdade de expressão.', 'Direito de circulação.'], 'C', 'A integridade (art. 5) está na lista.', C + 'art. 27.2'),
]))

B.append(bloco(
'Cláusula federal e interpretação', 'media', 'CADH, artigos 28 a 32',
'''Art. 28.2. No tocante às disposições relativas às matérias que correspondem à competência das entidades componentes da federação, o governo nacional deve tomar imediatamente as medidas pertinentes, em conformidade com sua constituição e suas leis, a fim de que as autoridades competentes das referidas entidades possam adotar as disposições cabíveis para o cumprimento desta Convenção.
Art. 29, b) [nenhuma disposição pode ser interpretada no sentido de] limitar o gozo e exercício de qualquer direito ou liberdade que possam ser reconhecidos de acordo com as leis de qualquer dos Estados-Partes ou de acordo com outra convenção em que seja parte um dos referidos Estados.''',
'**Cláusula federal:** o **governo nacional** cumpre o que é da sua competência e **toma medidas** para que **estados e municípios** cumpram o resto. A divisão interna **não é desculpa**.\n\n**Interpretação (art. 29):** a Convenção **nunca** serve para **reduzir** direitos que a lei interna ou outro tratado já garantem. Vale a norma **mais favorável** à pessoa.\n\n**Restrições (art. 30):** só por **lei** de **interesse geral** e para o fim previsto.\n\n**Deveres (art. 32):** com a família, a comunidade e a humanidade.',
['Federação não exime o Estado.', 'Vale a norma mais favorável.', 'Restrição só por lei.', 'Há deveres da pessoa.'],
'A Convenção soma, não SUBTRAI.',
['Dizer que o governo central executa diretamente tudo que é dos estados.', 'Dizer que os estados federados fazem reservas.', 'Usar a Convenção para reduzir direito da lei interna.'],
[
 ce('Em um Estado federal, o governo nacional deve cumprir diretamente todas as disposições da Convenção, mesmo as de competência das unidades federadas.', 'E', 'Quanto a essas, toma medidas para que as unidades cumpram.', C + 'art. 28', P + 'DPE-RR · 2013 (adaptada)'),
 ce('Nos Estados federais, as unidades federativas podem formular reservas à Convenção.', 'E', 'Só o Estado, como sujeito internacional.', C + 'arts. 28 e 75', P + 'DPE-RR · 2013 (adaptada)'),
 ce('A Convenção não pode ser interpretada para limitar direito reconhecido pela lei interna de um Estado-Parte.', 'C', 'Artigo 29, b.', C + 'art. 29'),
 ce('As restrições permitidas pela Convenção podem ser aplicadas sem lei, por simples decisão administrativa.', 'E', 'Só de acordo com leis de interesse geral.', C + 'art. 30'),
]))

B.append(bloco(
'A Comissão: composição e funções', 'alta', 'CADH, artigos 33 a 43',
'''Art. 34. A Comissão Interamericana de Direitos Humanos compor-se-á de sete membros, que deverão ser pessoas de alta autoridade moral e de reconhecido saber em matéria de direitos humanos.
Art. 37.1. Os membros da Comissão serão eleitos por quatro anos e só poderão ser reeleitos uma vez [...]. 37.2. Não pode fazer parte da Comissão mais de um nacional de um mesmo Estado.''',
'**Dois órgãos:** **Comissão** e **Corte**.\n\n**Comissão:**\n- **7 membros**, eleitos a **título pessoal** pela **Assembleia Geral** da OEA;\n- candidatos propostos pelos **governos**;\n- **4 anos**, uma reeleição;\n- **um só** por nacionalidade;\n- representa **todos os membros da OEA**.\n\n**Função principal:** **promover** a observância e a **defesa** dos direitos humanos: recomenda, estuda, pede informações, assessora, recebe petições e apresenta relatório anual.\n\n**Medidas cautelares:** em caso **grave e urgente**, pode pedi-las ao Estado (regulamento).',
['7 membros, 4 anos.', 'Um por nacionalidade.', 'Representa todos da OEA.', 'Promove e defende.'],
'Comissão: 7 por 4. Corte: 7 por 6.',
['Dizer que os membros representam seus governos.', 'Trocar 4 anos por 6.', 'Dizer que a Comissão julga e condena.'],
[
 ce('A Comissão Interamericana representa todos os membros da OEA e não pode ter mais de um nacional de um mesmo Estado.', 'C', 'Artigos 35 e 37.2.', C + 'arts. 35 e 37', P + 'PM-AL · 2018 (adaptada)'),
 ce('Os membros da Comissão são eleitos pela Assembleia Geral a partir de nomes propostos pela própria OEA, sem indicação dos Estados.', 'E', 'A lista é proposta pelos governos.', C + 'art. 36', P + 'DPE-RR · 2013 (adaptada)'),
 ce('A Comissão tem, entre suas atribuições, formular recomendações aos governos dos Estados-Membros.', 'C', 'Artigo 41, b.', C + 'art. 41', P + 'DPU · 2007 (adaptada)'),
 ce('A Comissão expede seu próprio regulamento.', 'C', 'Artigo 39; o estatuto vai à Assembleia Geral.', C + 'art. 39', P + 'DPE-SE · 2012 (adaptada)'),
 ce('A Comissão não pode solicitar a um Estado medidas cautelares para evitar danos irreparáveis.', 'E', 'Pode, em casos graves e urgentes.', 'Regulamento da Comissão', P + 'DPE-SE · 2012 (adaptada)'),
]))

B.append(bloco(
'Petições e admissibilidade', 'alta', 'CADH, artigos 44 a 47',
'''Art. 44. Qualquer pessoa ou grupo de pessoas, ou entidade não governamental legalmente reconhecida em um ou mais Estados-Membros da Organização, pode apresentar à Comissão petições que contenham denúncias ou queixas de violação desta Convenção por um Estado-Parte.
Art. 46.1. [...] a) que hajam sido interpostos e esgotados os recursos da jurisdição interna [...]; b) que seja apresentada dentro do prazo de seis meses [...]; c) que a matéria [...] não esteja pendente de outro processo de solução internacional.''',
'**Quem peticiona:** **qualquer pessoa**, grupo ou **ONG** reconhecida. Vai para a **Comissão**, **não** para a Corte.\n\n**Estado contra Estado:** só se **os dois** tiverem declarado reconhecer essa competência (art. 45).\n\n**Requisitos:**\n- **esgotar os recursos internos**;\n- apresentar em **6 meses** da decisão definitiva;\n- **não** estar em outro processo internacional.\n\n**Dispensa** do esgotamento e do prazo: **sem devido processo**, **acesso impedido** ou **demora injustificada**.\n\n**Inadmissível:** repetição de caso já examinado ou pedido manifestamente infundado.',
['Qualquer pessoa vai à Comissão.', 'Esgotar recursos internos.', 'Prazo de 6 meses.', 'Demora injustificada dispensa.'],
'ESGOTA, 6 meses, sem DUPLICAR.',
['Dizer que o indivíduo leva o caso direto à Corte.', 'Trocar 6 meses por 1 ano.', 'Dizer que o esgotamento nunca é dispensado.'],
[
 ce('Qualquer pessoa, grupo ou entidade não governamental legalmente reconhecida pode apresentar petição à Comissão ou diretamente à Corte Interamericana.', 'E', 'Só à Comissão.', C + 'arts. 44 e 61', P + 'PM-AL · 2018 (adaptada)'),
 ce('A Comissão não está autorizada a receber petições individuais.', 'E', 'Recebe, conforme o artigo 44.', C + 'art. 44', P + 'DPE-RR · 2013 (adaptada)'),
 ce('A demora injustificada nos recursos internos permite o exame da denúncia mesmo sem o esgotamento deles.', 'C', 'Artigo 46.2, c.', C + 'art. 46', P + 'DPE-AC · 2012 (adaptada)'),
 ce('Se a denúncia descreve os mesmos fatos já examinados por outro organismo internacional, a Comissão a declarará inadmissível.', 'C', 'Artigo 47, d.', C + 'art. 47', P + 'PM-AL · 2018 (adaptada)'),
 ce('O Estado não pode renunciar à regra do prévio esgotamento dos recursos internos.', 'E', 'A regra existe em favor do Estado, que pode renunciar.', C + 'art. 46', P + 'DPE-SE · 2012 (adaptada)'),
]))

B.append(bloco(
'O que a Comissão faz com o caso', 'media', 'CADH, artigos 48 a 51',
'''Art. 48.1, f) pôr-se-á à disposição das partes interessadas, a fim de chegar a uma solução amistosa do assunto, fundada no respeito aos direitos humanos reconhecidos nesta Convenção.
Art. 51.1. Se no prazo de três meses, a partir da remessa aos Estados interessados do relatório da Comissão, o assunto não houver sido solucionado ou submetido à decisão da Corte [...].''',
'**Passos:**\n1. **admite** e pede **informações ao Estado**;\n2. examina os fatos e pode **investigar**;\n3. tenta a **solução amistosa** (não precisa de homologação da Corte);\n4. sem acordo, faz **relatório** com **recomendações**, que o Estado **não pode publicar**;\n5. em **3 meses**, o caso se resolve ou vai à **Corte**; senão, a Comissão emite **conclusões** e pode **publicá-las**.',
['Informações do Estado.', 'Solução amistosa.', 'Relatório com recomendações.', '3 meses para resolver ou ir à Corte.'],
'Ouve, concilia, relata e só então aciona.',
['Dizer que a Assembleia Geral investiga a denúncia.', 'Dizer que o acordo depende da Corte.', 'Dizer que o Estado publica o relatório preliminar.'],
[
 ce('Admitida a petição, a Comissão a encaminha à Assembleia Geral da OEA, que investigará os fatos.', 'E', 'A própria Comissão pede informações ao Estado.', C + 'art. 48', P + 'PM-AL · 2018 (adaptada)'),
 ce('A solução amistosa obtida perante a Comissão exige homologação da Corte.', 'E', 'A Comissão faz o relatório, sem homologação.', C + 'art. 49', P + 'DPE-AC · 2012 (adaptada)'),
 ce('O relatório preliminar encaminhado aos Estados interessados não pode ser publicado por eles.', 'C', 'Artigo 50.2.', C + 'art. 50'),
 ce('A Comissão tem, após o relatório, o prazo de um ano para submeter o caso à Corte.', 'E', 'O artigo 51 fala em três meses.', C + 'art. 51'),
]))

B.append(bloco(
'A Corte: composição e competência', 'alta', 'CADH, artigos 52 a 64',
'''Art. 52.1. A Corte compor-se-á de sete juízes, nacionais dos Estados-Membros da Organização, eleitos a título pessoal [...]. 52.2. Não deve haver dois juízes da mesma nacionalidade.
Art. 56. O quorum para as deliberações da Corte é constituído por cinco juízes.
Art. 61.1. Somente os Estados-Partes e a Comissão têm direito de submeter caso à decisão da Corte.''',
'**Composição:**\n- **7 juízes**, a título pessoal;\n- **6 anos**, uma reeleição;\n- **sem** dois da mesma nacionalidade;\n- **quórum:** **5**.\n\n**Quem leva o caso:** **só Estados-Partes e a Comissão**. Antes, passa pela Comissão.\n\n**Competência:**\n- **contenciosa:** julga Estados que **reconheceram** a jurisdição (art. 62);\n- **consultiva:** interpreta a Convenção e **outros tratados** de direitos humanos e diz se **lei interna** é compatível (art. 64).',
['7 juízes, 6 anos, quórum 5.', 'Indivíduo não leva caso à Corte.', 'Jurisdição precisa ser reconhecida.', 'Há função consultiva.'],
'Na Corte só bate à porta ESTADO ou COMISSÃO.',
['Dizer que a vítima ajuíza o caso.', 'Trocar o quórum de 5 por 4.', 'Dizer que a Corte não dá parecer sobre lei interna.'],
[
 ce('Somente os Estados-Partes e a Comissão Interamericana podem submeter caso à decisão da Corte.', 'C', 'Artigo 61.1.', C + 'art. 61', P + 'DPE-RR · 2013 (adaptada)'),
 ce('O quórum para as deliberações da Corte Interamericana é de cinco juízes.', 'C', 'Artigo 56.', C + 'art. 56', P + 'Instituto Rio Branco · 2016 (adaptada)'),
 ce('A Corte pode emitir parecer, a pedido de Estado-Membro da OEA, sobre a compatibilidade de suas leis internas com a Convenção.', 'C', 'Artigo 64.2.', C + 'art. 64', P + 'Instituto Rio Branco · 2017 (adaptada)'),
 ce('Na função consultiva, a Corte interpreta apenas a Convenção Americana.', 'E', 'Também outros tratados de direitos humanos nos Estados americanos.', C + 'art. 64.1', P + 'DPE-ES · 2012 (adaptada)'),
 me('Os juízes da Corte Interamericana são:', ['cinco, com mandato de quatro anos.', 'sete, com mandato de seis anos.', 'sete, com mandato de quatro anos.', 'onze, vitalícios.', 'nove, com mandato de seis anos.'], 'B', 'Artigos 52 e 54.', C + 'arts. 52 e 54'),
]))

B.append(bloco(
'Sentença, medidas provisórias e denúncia', 'alta', 'CADH, artigos 63, 67, 68 e 78',
'''Art. 63.2. Em casos de extrema gravidade e urgência, e quando se fizer necessário evitar danos irreparáveis às pessoas, a Corte, nos assuntos de que estiver conhecendo, poderá tomar as medidas provisórias que considerar pertinentes. Se se tratar de assuntos que ainda não estiverem submetidos ao seu conhecimento, poderá atuar a pedido da Comissão.
Art. 67. A sentença da Corte será definitiva e inapelável. [...]
Art. 68.1. Os Estados-Partes na Convenção comprometem-se a cumprir a decisão da Corte em todo caso em que forem partes.''',
'**Sentença:** fundamentada, **definitiva** e **inapelável**. Cabe só pedido de **interpretação**, em **90 dias**.\n\n**Condenação:** garantir o direito, **reparar** e **indenizar**. A indenização pode ser executada no país pelo processo contra o Estado.\n\n**Medidas provisórias:** extrema gravidade e urgência; em caso **ainda não submetido**, a **pedido da Comissão**.\n\n**Cumprimento:** obrigatório; a Corte informa à Assembleia Geral quem não cumpre.\n\n**Denúncia:** após **5 anos** de vigência, com **aviso prévio de um ano**, sem apagar fatos anteriores.',
['Sentença inapelável.', 'Interpretação em 90 dias.', 'Cumprimento obrigatório.', 'Denúncia: aviso de 1 ano.'],
'Da Corte não se APELA, se CUMPRE.',
['Dizer que cabe recurso à Assembleia Geral.', 'Dizer que medida provisória só existe em caso já submetido.', 'Dizer que a denúncia apaga violações anteriores.'],
[
 ce('Das decisões da Corte Interamericana cabe recurso à Assembleia Geral da OEA.', 'E', 'A sentença é inapelável.', C + 'art. 67', P + 'DPE-AC · 2012 (adaptada)'),
 ce('A Corte só pode determinar medidas provisórias em casos já submetidos ao seu julgamento.', 'E', 'Pode agir também a pedido da Comissão.', C + 'art. 63.2', P + 'DPE-RR · 2013 (adaptada)'),
 ce('Reconhecida a jurisdição da Corte, o Estado só se desliga dela denunciando a Convenção.', 'C', 'É o entendimento da Corte.', C + 'art. 78', P + 'DPE-RR · 2013 (adaptada)'),
 ce('Não se admite que a Corte determine o alcance da sua própria competência.', 'E', 'Todo tribunal decide sobre a própria competência.', C + 'art. 62', P + 'DPE-RR · 2013 (adaptada)'),
 ce('A denúncia da Convenção não desliga o Estado das obrigações quanto a atos anteriores à data em que ela produzir efeito.', 'C', 'Artigo 78.2.', C + 'art. 78'),
]))

grava_aula(5, 'Convenção Americana: Comissão, Corte e suspensão de garantias',
'O que se pode suspender em crise, a cláusula federal, como se faz uma denúncia, o papel da Comissão e o da Corte.',
'Edital PRF 2021, Direitos Humanos, item 3: Convenção Americana sobre Direitos Humanos (Decreto nº 678/1992).',
45,
{'baseadoEm': 'Item expresso do edital, o texto do Decreto 678/1992 e questões de prova reunidas no material de origem.',
 'peso': 'Alto: a banca troca os papéis da Comissão e da Corte e cobra a suspensão de garantias.',
 'pegadinhasClassicas': ['Indivíduo indo direto à Corte.', 'Suspensão total da Convenção.', 'Recurso contra sentença da Corte.', 'Mandatos trocados entre Comissão e Corte.']},
B)
