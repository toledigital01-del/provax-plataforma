import sys, json, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *
from aula04 import ap
from fontes13 import questao, trecho

M = json.load(open(pathlib.Path(__file__).parent.parent / 'penal-m13.json', encoding='utf-8'))


def apx(i, comentario, disp, fonte=None):
    """Questão da apostila (todas desta aula são Cebraspe)."""
    q = M[i]
    q = {**q, 'gab': q['gab'].replace('Gabarito oficial:', 'Gabarito:')}
    if not q['alts']:
        q['gab'] = q['gab'].upper().replace('GABARITO:', 'Gabarito:').replace('CORRETO', 'CERTO')
        q['gab'] = q['gab'].split('.')[0] + '.'
    r = ap(q, comentario, disp)
    r['gabarito'] = r['gabarito'].strip()[0]
    if fonte:
        r['fonte']['texto'] = fonte
    return r


C_ = 'CESPE/Cebraspe · '
PRF21 = C_ + 'PRF · Policial Rodoviário Federal · 2021'
CF14 = C_ + 'PRF · Curso de Formação · 2014 · 1ª prova'
CF20 = C_ + 'PRF · Curso de Formação · 2020 · 3ª turma, 1ª prova'
CF20b = C_ + 'PRF · Curso de Formação · 2020 · 3ª turma, 2ª prova'


def qc(qid, gab, comentario, disp, fonte, corta=None):
    """Questão Cebraspe lida da página salva (gabarito oficial mostrado na página, salvo aviso)."""
    stem, ops = questao(qid)
    if corta:
        stem = stem.split(corta, 1)[1].strip()
    if ops:
        return me(stem, ops, gab, comentario, disp, fonte)
    return ce(stem, gab, comentario, disp, fonte)


def lei(*partes):
    t = chr(10).join(trecho(a, b) for a, b in partes)
    t = t.replace('> ', '').replace('>', '')
    t = re.sub(r'; \($', ';', t, flags=re.M)
    # tira a rubrica (nome do crime) que o Planalto cola no fim da linha anterior
    t = re.sub(r'(?m)(?<=[.:;]) [A-ZÁÉÍÓÚÇ][^.:;\n]*$', '', t)
    t = re.sub(r'\[([^\]]*)\]', r'\1', t)
    t = t.replace('o seu' + chr(10) + '§ 2º', 'o seu § 2º')
    t = re.sub(r'\n\s*\n', chr(10), t)
    return t.strip()


B = []

# 1 ------------------------------------------------------------------------
B.append(bloco(
'Moeda falsa e crimes assimilados (arts. 289 a 292)', 'alta', 'CP, arts. 289 a 292',
lei(('Art. 289', 'Art. 293')),
'Os crimes contra a **fé pública** (arts. 289 a 311-A) protegem a **confiança** que todos depositam em moedas, documentos, sinais e identidades. A vítima principal é a **coletividade** (crime **vago**), e o falso precisa ser capaz de enganar (**imitatio veri**). **Moeda falsa** (art. 289) é **fabricar ou alterar** moeda metálica ou papel-moeda **de curso legal** no Brasil **ou no estrangeiro**: **3 a 12 anos e multa**. É crime **formal**: consuma-se com a falsificação, mesmo que a nota nunca circule. Quem **guarda, compra, vende ou põe em circulação** a moeda falsa tem a mesma pena (§ 1º). Quem a **recebeu de boa-fé** e, **depois de saber** que é falsa, a **repassa**, tem pena bem menor: **6 meses a 2 anos** (§ 2º). Não há forma culposa, e o STF e o STJ **não aplicam a insignificância**, qualquer que seja o valor. **Falsificação grosseira**, que não engana ninguém, **não é moeda falsa**: se usada para obter vantagem, é **estelionato**, da **Justiça Estadual** (Súmula 73 do STJ). A moeda falsa de verdade é julgada pela **Justiça Federal**. Os **petrechos** para falsificar moeda (art. 291) são crime **autônomo**, a título **oneroso ou gratuito**.',
['Fé pública: vítima é a coletividade.', 'Moeda falsa: 3 a 12 anos; crime formal.', 'Recebeu de boa-fé e repassou: 6 meses a 2 anos.', 'Grosseira: estelionato, Justiça Estadual (Súmula 73).', 'Sem insignificância e sem forma culposa.'],
'Engana? Moeda falsa (Federal). Não engana? Estelionato (Estadual).',
['Aplicar insignificância à nota falsa de pequeno valor.', 'Exigir que a moeda circule para consumar.', 'Tratar os petrechos como tentativa de moeda falsa.'],
[
 apx(0, 'A falsificação grosseira não tem aptidão para enganar, então não é moeda falsa. Como o agente obteve vantagem com ela, comete estelionato (Súmula 73 do STJ).', 'CP, arts. 171 e 289; Súmula 73 do STJ'),
 apx(1, 'Não existe moeda falsa culposa, mas a tentativa é possível, porque a falsificação pode ser fracionada. A moeda estrangeira precisa ter curso legal; não cabe arrependimento posterior; o crime se consuma com a falsificação; e os petrechos são crime autônomo (art. 291).', 'CP, arts. 289 e 291'),
 apx(2, 'Há dois erros: a falsificação grosseira não é moeda falsa (pode ser estelionato), e a insignificância não se aplica à moeda falsa, porque o bem protegido é a fé pública.', 'CP, art. 289; Súmula 73 do STJ'),
 qc('Q3169078', 'E', 'Cédula grosseiramente falsificada não é moeda falsa: é estelionato (tentado, no caso), e a competência é da Justiça Estadual (Súmula 73 do STJ).', 'CP, arts. 171 e 289; Súmula 73 do STJ', C_ + 'TRF 6ª Região · Analista Judiciário · Área Judiciária · 2025', corta='julgue o item a seguir de acordo com a jurisprudência dos tribunais superiores.'),
 qc('Q3104279', 'C', 'Os crimes contra a fé pública protegem a coletividade. Não precisa haver vítima certa e determinada.', 'CP, Título X', C_ + 'STJ · Analista Judiciário · Inspetor da Polícia Judicial · 2024', corta='julgue o item seguinte.'),
 ce('Quem recebe de boa-fé uma nota falsa e, depois de descobrir a falsidade, a usa para pagar uma compra comete crime com pena menor que a da moeda falsa.', 'C', 'É a forma privilegiada do art. 289, § 2º: detenção de 6 meses a 2 anos e multa.', 'CP, art. 289, § 2º'),
 ce('Guardar, de graça, máquina especialmente destinada a falsificar moeda é crime, ainda que nenhuma nota tenha sido fabricada.', 'C', 'É o art. 291, crime autônomo, a título oneroso ou gratuito.', 'CP, art. 291'),
]))

# 2 ------------------------------------------------------------------------
B.append(bloco(
'Papéis públicos, selos e sinais públicos (arts. 293 a 296, 303 e 306)', 'baixa', 'CP, arts. 293 a 296, 303 e 306',
lei(('Art. 293', 'Art. 297'), ('Art. 303', 'Art. 304'), ('Art. 306', 'Art. 307')),
'O art. 293 protege os **papéis públicos**: **selo de controle tributário**, papel de crédito público, vale postal, guia de arrecadação, bilhete de transporte público e outros. Falsificá-los dá **2 a 8 anos e multa**, e **usar, guardar ou possuir** o papel falso tem a mesma pena (§ 1º, I). Também responde quem, **no comércio**, mesmo **irregular ou de rua**, vende produto com **selo tributário falso** ou **sem o selo obrigatório** (§ 1º, III, e § 5º). O art. 296 é outra coisa: **selo ou sinal público** usado para **autenticar atos oficiais** da União, dos Estados ou dos Municípios e o **sinal público de tabelião**. Também é crime **alterar ou usar indevidamente** **marcas, logotipos e siglas** de órgãos públicos (§ 1º, III). Se o agente é **funcionário público** e se vale do cargo, a pena sobe **um sexto** (arts. 295 e 296, § 2º). Ficam no mesmo grupo a reprodução de **selo filatélico** de coleção (art. 303) e a falsificação de **marca de contraste de metal precioso** ou de **fiscalização alfandegária** (art. 306).',
['Selo de controle tributário: art. 293 (papel público).', 'Selo para autenticar ato oficial e sinal de tabelião: art. 296.', 'Usar logotipo de órgão público indevidamente: art. 296, § 1º, III.', 'Funcionário que se vale do cargo: + 1/6.', 'Comércio de produto sem selo obrigatório também é crime.'],
'Tributo = 293; autenticação = 296.',
['Chamar de art. 296 o selo de controle tributário.', 'Achar que só o falsificador responde, e não quem vende o produto.', 'Usar o aumento de 1/3 para o funcionário (é 1/6).'],
[
 apx(3, 'Silvio fabricou o sinal público de tabelião: é o art. 296, II. Não há falso reconhecimento de firma (art. 300), que só o próprio tabelião ou funcionário no exercício da função comete.', 'CP, arts. 296, II, e 300'),
 apx(4, 'O selo destinado a controle tributário está no art. 293, I: falsificação de papéis públicos. O art. 296 trata do selo que autentica atos oficiais.', 'CP, arts. 293, I, e 296'),
 qc('Q3530668', 'C', 'Para o STJ, os selos de IPI falsificados para dar aparência de autenticidade aos maços ofendem a fé pública (art. 293, I, do CP), sem configurar, por si sós, crime tributário contra a União.', 'CP, art. 293, I', C_ + 'Polícia Federal · Delegado de Polícia Federal · 2025', corta='na doutrina e na jurisprudência dos tribunais superiores.'),
 ce('Usar indevidamente o logotipo de um órgão público em mensagens para enganar pessoas pode configurar crime contra a fé pública previsto no Código Penal.', 'C', 'É o art. 296, § 1º, III: alterar, falsificar ou fazer uso indevido de marcas, logotipos, siglas ou símbolos de órgãos ou entidades da Administração Pública.', 'CP, art. 296, § 1º, III'),
 ce('O camelô que vende na rua cigarros sem o selo oficial exigido pela legislação tributária pode responder pelo art. 293 do Código Penal.', 'C', 'É o § 1º, III, “b”, e o § 5º equipara a atividade comercial qualquer comércio irregular, inclusive em vias públicas.', 'CP, art. 293, § 1º, III, “b”, e § 5º'),
 ce('Se o funcionário público falsifica papel público prevalecendo-se do cargo, a pena é aumentada de um terço.', 'E', 'O aumento é de um sexto (art. 295).', 'CP, art. 295'),
]))

# 3 ------------------------------------------------------------------------
B.append(bloco(
'Falsificação de documento público (art. 297)', 'alta', 'CP, art. 297',
lei(('Art. 297', 'Art. 298')),
'Aqui começa a **falsidade documental**. O art. 297 pune a **falsidade material**: **fabricar** um documento público falso (no todo ou em parte) ou **alterar** um documento público **verdadeiro**: **2 a 6 anos e multa**. O que se mexe é a **forma** do papel (rasura, montagem, troca de dados). Documento público é o feito por **funcionário público** no exercício da função. Para efeitos penais, também são **públicos** (§ 2º): o documento de **entidade paraestatal**, o **título ao portador ou transmissível por endosso** (como o **cheque**), as **ações de sociedade comercial**, os **livros mercantis** e o **testamento particular**. Inserir na **folha de pagamento** ou em documento para a **previdência** pessoa que não é segurado obrigatório, ou declaração falsa na **carteira de trabalho**, também é o art. 297 (§§ 3º e 4º). É crime **formal**: consuma-se com a falsificação, **sem** precisar usar o documento ou causar prejuízo. A falsificação precisa **parecer verdadeira** (imitatio veri); a **grosseira** não ofende a fé pública. **Funcionário** que se vale do cargo: **+ 1/6** (§ 1º).',
['Falsidade material: mexe na forma do documento.', 'Pena: 2 a 6 anos e multa; funcionário + 1/6.', 'Equiparados: paraestatal, título ao portador (cheque), ações, livros mercantis, testamento particular.', 'Crime formal: não precisa usar nem causar prejuízo.', 'Falsificação grosseira não é crime de falso.'],
'Cheque, ações, livros, testamento e paraestatal: “públicos” para o Penal.',
['Dizer que cheque falso é documento particular.', 'Exigir uso ou prejuízo para consumar.', 'Esquecer o testamento particular entre os equiparados.'],
[
 qc('Q4228468', 'B', 'O particular alterou materialmente (trocou valor e parcelas) um documento público verdadeiro: art. 297, consumado com a alteração, mesmo sem uso. Não é falsidade ideológica, porque a forma do documento foi mexida.', 'CP, art. 297', C_ + 'Prefeitura de Porto Velho · Assistente de Arrecadação · 2026'),
 qc('Q4174566', 'C', 'Testamento particular, livros mercantis e títulos ao portador ou transmissíveis por endosso são equiparados a documento público (art. 297, § 2º).', 'CP, art. 297, § 2º', C_ + 'PC-DF · Delegado de Polícia · 2026', corta='julgue o item subsequente.'),
 qc('Q3701279', 'D', 'O § 3º, III, manda punir como falsificação de documento público quem insere declaração falsa em documento contábil ligado à previdência. A omissão de dados do segurado também é crime (§ 4º); entidades paraestatais e outros papéis privados são equiparados; o testamento particular é documento público; e o aumento é de um sexto.', 'CP, art. 297, §§ 1º a 4º', C_ + 'TCE-MS · Conselheiro Substituto · 2025'),
 qc('Q3530669', 'C', 'A falsificação precisa ter aptidão para enganar (imitatio veri). Sem ela, a conduta não lesa a fé pública.', 'CP, art. 297', C_ + 'Polícia Federal · Delegado de Polícia Federal · 2025', corta='na doutrina e na jurisprudência dos tribunais superiores.'),
 qc('Q3408806', 'E', 'O cheque é título transmissível por endosso e, por isso, equiparado a documento público (art. 297, § 2º). Sua falsificação é o art. 297.', 'CP, art. 297, § 2º', C_ + 'STM · Técnico Judiciário · Agente de Polícia Judicial · 2025', corta='contra o patrimônio e contra a fé pública.'),
 apx(8, 'É a previsão literal do art. 297, § 3º, I: o legislador tratou como falsificação de documento público inserir, em documento para a previdência, quem não é segurado obrigatório.', 'CP, art. 297, § 3º, I'),
 apx(9, 'O funcionário que se vale do cargo tem a pena aumentada de um sexto (art. 297, § 1º). A pena não é igual.', 'CP, art. 297, § 1º'),
 apx(11, 'O art. 297 se consuma com a falsificação ou alteração. Usar o documento e causar prejuízo não são necessários.', 'CP, art. 297'),
]))

# 4 ------------------------------------------------------------------------
B.append(bloco(
'Documento particular e cartão de crédito ou débito (art. 298)', 'media', 'CP, art. 298',
lei(('Art. 298', 'Art. 299')),
'O art. 298 é a **falsidade material** do **documento particular**: fabricá-lo falso ou alterar um verdadeiro. Pena: **1 a 5 anos e multa**. Documento particular é o feito por **particulares** e que **não** está na lista do art. 297, § 2º: um **contrato** entre pessoas, um **recibo**, uma **declaração** assinada. Desde a Lei nº 12.737/2012, o **cartão de crédito ou de débito** é **equiparado a documento particular** (parágrafo único). Por isso, **clonar ou falsificar cartão** é **falsidade material** de documento particular, e **não** falsidade ideológica. Cuidado com a lista: **cartão** é particular, mas **cheque** e **testamento particular** são equiparados a **público**. Ao contrário do art. 297, **não há** aumento para funcionário público no art. 298.',
['Documento particular: 1 a 5 anos e multa.', 'Cartão de crédito ou débito = documento particular.', 'Clonar cartão: falsidade material, não ideológica.', 'Cheque e testamento particular: equiparados a público.', 'Sem aumento para funcionário no art. 298.'],
'Cartão é particular; cheque é público.',
['Dizer que clonagem de cartão é falsidade ideológica.', 'Colocar o testamento particular no art. 298.', 'Achar que o cartão é documento público.'],
[
 apx(5, 'Só o cartão de crédito ou débito é equiparado a documento particular (art. 298, parágrafo único). Os demais itens estão no art. 297, § 2º, e são equiparados a documento público.', 'CP, arts. 297, § 2º, e 298, parágrafo único'),
 apx(6, 'Falsificar o cartão é mexer na sua forma: falsidade material de documento particular (art. 298, parágrafo único), e não ideológica.', 'CP, art. 298, parágrafo único'),
 apx(7, 'O cartão é documento particular, mas o testamento particular é equiparado a documento público (art. 297, § 2º). Quem o falsifica responde pelo art. 297.', 'CP, arts. 297, § 2º, e 298'),
 qc('Q3113330', 'E', 'Clonar cartão é falsificar sua estrutura: falsidade material de documento particular, por equiparação (art. 298, parágrafo único).', 'CP, art. 298, parágrafo único', C_ + 'TC-DF · Procurador · 2024', corta='considerando, quando couber, o entendimento dos tribunais superiores.'),
 ce('Alterar o valor escrito em um contrato verdadeiro de aluguel firmado entre dois particulares configura falsificação de documento particular.', 'C', 'É alterar documento particular verdadeiro: art. 298.', 'CP, art. 298'),
 ce('O funcionário público que falsifica documento particular prevalecendo-se do cargo tem a pena aumentada de um sexto, por previsão expressa do art. 298.', 'E', 'O art. 298 não tem esse aumento. Ele existe nos arts. 297, § 1º, e 299, parágrafo único.', 'CP, arts. 297, § 1º, 298 e 299'),
]))

# 5 ------------------------------------------------------------------------
B.append(bloco(
'Falsidade ideológica (art. 299)', 'alta', 'CP, art. 299',
lei(('Art. 299', 'Art. 300')),
'Na **falsidade ideológica** o documento é **materialmente verdadeiro**: papel, carimbo e assinatura são autênticos, mas o **conteúdo é mentiroso**. As condutas são **omitir** declaração que devia constar, **inserir** declaração falsa ou **fazer inserir** (levar outra pessoa, como o escrivão, a escrever a mentira). Vale para documento **público** (**1 a 5 anos**) e **particular** (**1 a 3 anos**): as penas são **diferentes**. Exige **dolo específico**: o fim de **prejudicar direito, criar obrigação ou alterar a verdade sobre fato juridicamente relevante**; sem ele, não há crime. É crime **formal**: não precisa haver dano. Aumenta **um sexto** se o agente é **funcionário** que se vale do cargo ou se o falso é em **registro civil**, seja o documento público ou particular. Exemplos de prova: registrar **boletim de ocorrência** falso de **perda de CNH** para se precaver numa fiscalização (falsidade ideológica, porque perder a CNH não é crime) e a servidora que declara endereço falso para dar vaga em creche. Já mentir na declaração do **imposto de renda** para pagar menos é **crime tributário** (Lei nº 8.137/1990), não o art. 299. Para o STJ, informação falsa no **currículo Lattes** é **atípica**.',
['Documento verdadeiro na forma, mentiroso no conteúdo.', 'Omitir, inserir ou fazer inserir.', 'Público: 1 a 5; particular: 1 a 3 anos.', 'Exige fim de prejudicar direito, criar obrigação ou alterar a verdade.', 'Funcionário ou registro civil: + 1/6.'],
'Material mexe no papel; ideológica mexe na ideia.',
['Dizer que a falsidade ideológica exige alterar a forma do documento.', 'Achar que só vale para documento público.', 'Exigir dano efetivo para consumar.'],
[
 qc('Q1617777', 'E', 'A falsidade ideológica vale para documento público e particular; só a pena muda (1 a 5 anos ou 1 a 3 anos).', 'CP, art. 299', CF20, corta='julgue o item seguinte.'),
 apx(13, 'É crime formal: consuma-se com a omissão ou a inserção, feita com o fim exigido, sem precisar de dano efetivo.', 'CP, art. 299'),
 apx(15, 'Perder a CNH não é crime, então não há comunicação falsa de crime (art. 340). Lauro fez inserir no boletim de ocorrência, documento público, uma informação falsa sobre fato juridicamente relevante: falsidade ideológica.', 'CP, arts. 299 e 340'),
 apx(14, 'O STJ entendeu que o currículo Lattes não é documento para fins penais: é um cadastro preenchido pelo próprio interessado, cujas informações precisam ser conferidas por quem as usa. A conduta é atípica.', 'CP, art. 299 (jurisprudência do STJ)'),
 qc('Q3775846', 'A', 'Joana inseriu declaração falsa em documento oficial, que é público, para alterar a verdade sobre fato relevante: falsidade ideológica de documento público, com aumento de um sexto por ser funcionária que se valeu do cargo.', 'CP, art. 299 e parágrafo único', C_ + 'TJ-RR · Titular de Serviços de Notas e de Registros · 2025'),
 qc('Q3109536', 'C', 'Documento público: 1 a 5 anos e multa; particular: 1 a 3 anos e multa.', 'CP, art. 299', C_ + 'TSE · Técnico Judiciário · Agente da Polícia Judicial · 2024', corta='de acordo com o Código Penal.'),
 qc('Q2316029', 'C', 'O aumento de um sexto do parágrafo único vale para o funcionário que se vale do cargo, seja o documento público ou particular. A falsidade ideológica não mexe na forma; exige fim específico, mas não só o de prejudicar terceiros; a omissão também é crime; e as penas variam conforme o documento.', 'CP, art. 299', C_ + 'TCE-MS · Procurador de Contas · 2023'),
 qc('Q2501725', 'D', 'Sem o fim específico (prejudicar direito, criar obrigação ou alterar a verdade sobre fato juridicamente relevante), não há falsidade ideológica. Cartão é documento particular, não moeda; corrupção não exige pagamento; e livros mercantis são equiparados a documento público.', 'CP, arts. 297, § 2º, 298 e 299', C_ + 'SEFAZ-SE · Auditor Técnico de Tributos · 2022'),
 qc('Q3530121', 'E', 'Declarar falsamente ou omitir rendas para não pagar imposto de renda é crime contra a ordem tributária (Lei nº 8.137/1990), lei especial que prevalece sobre o art. 299.', 'Lei nº 8.137/1990, arts. 1º e 2º; CP, art. 299', C_ + 'Polícia Federal · Perito Criminal Federal · Área 1 · 2025', corta='julgue o item a seguir.'),
]))

# 6 ------------------------------------------------------------------------
B.append(bloco(
'Firma, certidões e atestado médico falsos (arts. 300 a 302)', 'baixa', 'CP, arts. 300 a 302',
lei(('Art. 300', 'Art. 303')),
'O **falso reconhecimento de firma ou letra** (art. 300) é crime **próprio**: só o comete quem tem **função pública** de reconhecer firmas, como o **tabelião**, ao reconhecer como verdadeira uma assinatura que **sabe** ser falsa. A vítima é o **Estado** e, também, quem for prejudicado. Não há forma culposa. A **certidão ou atestado ideologicamente falso** (art. 301) é o **funcionário** que atesta, **em razão da função**, fato falso para alguém obter **cargo público, isenção ou outra vantagem**: pena **baixa**, de **2 meses a 1 ano**. Se alguém **falsifica materialmente** um atestado ou certidão com esse fim, é o § 1º (**3 meses a 2 anos**); com **fim de lucro**, soma-se **multa** (§ 2º). Para o STJ, usar **certidão negativa de débito falsa** para averbar obra no cartório se enquadra nesse tipo. A **falsidade de atestado médico** (art. 302) é crime **próprio do médico** que, no exercício da profissão, dá **atestado falso**: **1 mês a 1 ano**, mais multa se houver lucro. Quem **não é médico** e preenche atestado em nome de um não comete o art. 302, e sim outro falso.',
['Falso reconhecimento de firma: só quem tem a função (tabelião).', 'Certidão ideologicamente falsa: funcionário, 2 meses a 1 ano.', 'Atestado ou certidão materialmente falsos: § 1º.', 'Atestado médico falso: só o médico (art. 302).', 'Fim de lucro: soma multa.'],
'Art. 302 é do médico; quem não é médico cai em outro falso.',
['Dizer que qualquer pessoa comete o art. 300.', 'Enquadrar no art. 302 o enfermeiro que falsifica atestado.', 'Confundir a certidão do art. 301 com a falsificação de documento público.'],
[
 apx(18, 'O sujeito passivo é o Estado e, também, quem foi prejudicado. O crime é próprio (exige a função pública), não tem forma culposa, admite omissão imprópria e, para a doutrina majoritária, admite tentativa.', 'CP, art. 300'),
 apx(19, 'Certificar falsamente, em razão de função pública, fato que habilita alguém a obter cargo é o tipo específico do art. 301, caput, e não o art. 297.', 'CP, art. 301'),
 qc('Q3151555', 'C', 'Para o STJ, usar certidão negativa de débito falsa para averbar obra no registro de imóveis se enquadra na falsidade material de atestado ou certidão (art. 301, § 1º), tipo específico.', 'CP, art. 301, § 1º', C_ + 'TJ-PE · Titular de Serviços de Notas e de Registros · 2024'),
 qc('Q3104280', 'E', 'A falsidade de atestado médico (art. 302) é crime próprio do médico. O enfermeiro que usa formulários carimbados de um médico para emitir atestados falsos responde por outro crime de falso, e não pelo art. 302.', 'CP, art. 302', C_ + 'STJ · Analista Judiciário · Inspetor da Polícia Judicial · 2024', corta='julgue o item seguinte.'),
 ce('O médico que, no exercício da profissão, fornece atestado falso a um paciente para justificar falta ao trabalho, cobrando por isso, responde pelo art. 302 com pena de detenção e multa.', 'C', 'O art. 302 pune o médico com detenção de 1 mês a 1 ano; com fim de lucro, aplica-se também multa.', 'CP, art. 302 e parágrafo único'),
]))

# 7 ------------------------------------------------------------------------
B.append(bloco(
'Uso de documento falso e supressão de documento (arts. 304 e 305)', 'alta', 'CP, arts. 304 e 305',
lei(('Art. 304', 'Art. 306')),
'**Usar** qualquer dos papéis falsos dos arts. 297 a 302 é crime (art. 304), com a **mesma pena** da falsificação correspondente: CNH falsa usa a pena do documento público; atestado médico falso, a do art. 302. É crime **instantâneo** e de **mera conduta**: consuma-se com a apresentação, **sem** precisar obter vantagem. Vale **mesmo quando o documento é exigido** pelo policial numa abordagem: mostrar CNH falsa quando o PRF pede os documentos é uso de documento falso. Também não há **autodefesa** que torne atípico usar documento falso para esconder a situação irregular. Quem **falsifica e depois usa** responde só por **um** crime (o uso é exaurimento do falso). Para o STJ, a competência no uso é definida pelo **órgão a quem o documento foi apresentado** (Súmula 546). Se o falso serve só para um estelionato e se esgota nele, é absorvido (Súmula 17, vista na aula 10). A **supressão de documento** (art. 305) é **destruir, suprimir ou ocultar** documento **verdadeiro** de que **não podia dispor**, em benefício próprio ou de outro ou em prejuízo alheio.',
['Uso de documento falso: mesma pena do falso usado.', 'Consuma com a apresentação, mesmo exigida pelo policial.', 'Sem autodefesa para usar documento falso.', 'Falsificou e usou: um crime só.', 'Supressão: destruir ou ocultar documento verdadeiro.'],
'Pediu e ele mostrou o falso: já é crime.',
['Achar que o uso exige vantagem obtida.', 'Achar atípico mostrar CNH falsa porque o policial pediu.', 'Somar falsificação e uso para o mesmo agente.'],
[
 ce('Documento falso e documento falsificado são conceitos distintos: no primeiro, o suporte no qual estão inseridas as informações não é autêntico; no segundo, o suporte é autêntico, mas materialmente adulterado.', 'C', 'O documento falso é fabricado do zero (suporte não autêntico); o falsificado é um documento verdadeiro alterado. Os dois são falsidade material (arts. 297 e 298).', 'CP, arts. 297 e 298', CF20b),
 apx(10, 'Tatiana não falsificou: usou documento falsificado por outra pessoa (art. 304). O crime é instantâneo e de mera conduta, consuma-se com a apresentação e não exige proveito. Não é falsidade grosseira, pois enganou de início os funcionários do cartório.', 'CP, art. 304'),
 ce('Celso, maior e capaz, foi abordado por policiais que lhe pediram os documentos do veículo e a carteira de habilitação, e apresentou uma habilitação falsa. Nessa situação, a conduta de Celso é atípica, pois a apresentação do documento falso decorreu de circunstância alheia à sua vontade.', 'E', 'Há uso de documento falso (art. 304) mesmo quando o documento é exigido pela autoridade.', 'CP, art. 304', C_ + 'PC-BA · Investigador de Polícia · 2013'),
 qc('Q3113329', 'E', 'Usar documento falso para esconder a situação irregular não é autodefesa: a conduta é típica (art. 304).', 'CP, art. 304', C_ + 'TC-DF · Procurador · 2024', corta='considerando, quando couber, o entendimento dos tribunais superiores.'),
 ce('Para o STJ, a competência para julgar o uso de documento falso é definida pela entidade ou órgão ao qual o documento foi apresentado, e não pelo órgão que o expediu.', 'C', 'É a Súmula 546 do STJ.', 'CP, art. 304; Súmula 546 do STJ'),
 ce('Quem rasga, para prejudicar o vendedor, o único recibo verdadeiro de um negócio do qual não podia dispor comete supressão de documento.', 'C', 'É o art. 305: destruir documento verdadeiro de que não podia dispor, em prejuízo alheio.', 'CP, art. 305'),
]))

# 8 ------------------------------------------------------------------------
B.append(bloco(
'Falsa identidade e documento de identidade alheio (arts. 307 a 310)', 'alta', 'CP, arts. 307 a 310',
lei(('Art. 307', 'Art. 311.')),
'**Falsa identidade** (art. 307) é **atribuir-se** ou **atribuir a outra pessoa** identidade falsa (nome, idade, filiação, profissão) **para obter vantagem** ou **causar dano**: **3 meses a 1 ano, ou multa**. É **subsidiário**: só se aplica se o fato **não** for crime mais grave. Aqui não há documento: é a **mentira verbal** sobre quem se é. A **Súmula 522 do STJ** fecha a questão: dar nome falso à **polícia**, mesmo para **fugir da prisão** ou esconder antecedentes, é **crime**, e **não** autodefesa. O art. 308 é diferente: **usar como próprio** documento de identidade **verdadeiro de outra pessoa** (passaporte, título de eleitor, reservista, RG) ou **ceder** o seu para alguém usar: **4 meses a 2 anos e multa**, também subsidiário. Se o documento for **falso**, é o art. 304. O estrangeiro que usa **nome que não é o seu** para **entrar ou ficar** no Brasil comete o art. 309, e o “**laranja**” que figura como dono de bens que a lei proíbe ao estrangeiro, o art. 310.',
['Falsa identidade: mentir quem é, sem documento.', 'Súmula 522 do STJ: nome falso à polícia é crime.', 'Documento verdadeiro de outro como próprio: art. 308.', 'Documento falso: art. 304.', 'Arts. 307 e 308 são subsidiários.'],
'Mentiu o nome: 307; usou o RG do irmão: 308; RG falso: 304.',
['Achar que mentir o nome à polícia é autodefesa.', 'Chamar de falsa identidade o uso de RG verdadeiro de outro.', 'Esquecer que o art. 307 é subsidiário.'],
[
 apx(20, 'Súmula 522 do STJ: atribuir-se falsa identidade perante a autoridade policial é típico, ainda que em alegada autodefesa.', 'CP, art. 307; Súmula 522 do STJ'),
 apx(21, 'Mentir sobre a própria identidade à polícia para evitar a prisão não é autodefesa: Juan responde pela falsa identidade (Súmula 522 do STJ).', 'CP, art. 307; Súmula 522 do STJ'),
 qc('Q2116104', 'C', 'É a Súmula 522 do STJ: a conduta é típica, mesmo para não se incriminar.', 'CP, art. 307; Súmula 522 do STJ', C_ + 'TJ-ES · Oficial de Justiça Avaliador · 2023', corta='julgue o próximo item.'),
 ce('Apresentar à polícia, como se fosse sua, a carteira de identidade verdadeira do irmão configura o crime do art. 308 do Código Penal.', 'C', 'Usar como próprio documento de identidade alheio é o art. 308. Se o documento fosse falso, seria o art. 304.', 'CP, art. 308'),
 ce('A falsa identidade é crime subsidiário: só se aplica se o fato não constituir elemento de crime mais grave.', 'C', 'Está na própria pena do art. 307.', 'CP, art. 307'),
 ce('O estrangeiro que usa nome que não é o seu para permanecer no Brasil comete crime previsto no Código Penal.', 'C', 'É o art. 309: detenção de 1 a 3 anos e multa.', 'CP, art. 309'),
]))

# 9 ------------------------------------------------------------------------
B.append(bloco(
'Adulteração de sinal identificador de veículo (art. 311)', 'alta', 'CP, art. 311',
lei(('Art. 311.', 'Art. 311-A')),
'É o crime da fé pública que mais aparece na **rotina da PRF**. O art. 311 pune quem **adultera, remarca ou suprime** número de **chassi, monobloco, motor, placa** ou **qualquer sinal identificador** de veículo, **sem autorização** do órgão competente: **3 a 6 anos e multa**. A **Lei nº 14.562/2023** estendeu o crime a veículo **elétrico, híbrido, reboque, semirreboque** e suas **partes e componentes**, e criou figuras novas no § 2º: o **funcionário** que ajuda a licenciar o veículo adulterado (I); quem lida com **aparelhos** para adulterar (II); e quem **adquire, transporta, conduz, oculta, vende** ou **usa** veículo com sinal adulterado **que devesse saber** estar adulterado (III). Feito no **comércio**, mesmo **clandestino ou em casa**, a pena sobe para **4 a 8 anos** (§§ 3º e 4º). O crime é **formal**: a placa alterada com **fita isolante**, ainda que de modo **temporário**, configura o art. 311 (STJ, inclusive em 2026). A adulteração **grosseira** não torna o crime impossível. **Remarcar o chassi** e **falsificar o documento** do veículo são **crimes diferentes** (arts. 311 e 297). No exercício da **função pública**, **+ 1/3** (§ 1º).',
['Chassi, motor, placa ou qualquer sinal: 3 a 6 anos e multa.', 'Fita isolante na placa já é crime (formal).', 'Lei 14.562/2023: conduzir veículo adulterado que devia saber.', 'No comércio, mesmo clandestino: 4 a 8 anos.', 'Remarcar chassi + falsificar CRV: dois crimes.'],
'Mexeu no sinal do veículo: 311; conduziu sabendo (ou devendo saber): também.',
['Achar que a fita isolante é só infração de trânsito.', 'Chamar de crime impossível a adulteração grosseira.', 'Juntar remarcação de chassi e documento falso num crime só.'],
[
 qc('Q1617876', 'C', 'Trocar os caracteres da placa com fita isolante é adulterar sinal identificador de veículo (art. 311), além da infração de trânsito. O STJ entende que o crime é formal e se configura mesmo com adulteração temporária.', 'CP, art. 311', CF14, corta='julgue o próximo item.'),
 qc('Q1742766', 'C', 'O art. 311 é crime formal: basta adulterar o sinal identificador. A alegação de adulteração grosseira não torna o crime impossível.', 'CP, arts. 17 e 311', PRF21),
 qc('Q1742762', 'E', 'Remarcar o chassi é o art. 311; falsificar o certificado de registro do veículo é falsificação de documento público (art. 297). São crimes distintos, em concurso, e não crime único.', 'CP, arts. 297 e 311', PRF21),
 ce('Depois da Lei nº 14.562/2023, quem conduz veículo com placa que devia saber estar adulterada responde pelas mesmas penas do art. 311 do Código Penal.', 'C', 'É o § 2º, III, que inclui o verbo “conduz” e o elemento “devesse saber”.', 'CP, art. 311, § 2º, III'),
 ce('Quem, numa oficina clandestina montada em casa, vende peças de veículos com o número do motor remarcado tem a pena aumentada para 4 a 8 anos de reclusão.', 'C', 'É o § 3º, e o § 4º equipara a atividade comercial o comércio irregular ou clandestino, inclusive em residência.', 'CP, art. 311, §§ 2º, III, 3º e 4º'),
 ce('O art. 311 do Código Penal protege apenas os sinais identificadores de veículos automotores a combustão, não alcançando reboques.', 'E', 'Desde a Lei nº 14.562/2023 o tipo alcança veículo automotor, elétrico, híbrido, reboque, semirreboque, suas combinações e componentes.', 'CP, art. 311'),
 ce('O funcionário do órgão de trânsito que fornece indevidamente informação oficial para licenciar veículo com chassi remarcado incorre nas penas do art. 311.', 'C', 'É o § 2º, I.', 'CP, art. 311, § 2º, I'),
]))

# 10 -----------------------------------------------------------------------
B.append(bloco(
'Fraudes em certames de interesse público (art. 311-A)', 'media', 'CP, art. 311-A',
lei(('Art. 311-A', 'TÍTULO XI')),
'O art. 311-A, criado pela Lei nº 12.550/2011, pune quem **utiliza ou divulga, indevidamente**, **conteúdo sigiloso** de **concurso público**, **avaliação ou exame públicos**, **vestibular** (processo seletivo para o ensino superior, inclusive de universidade **particular**) ou **exame previsto em lei** (como o da OAB e o Enem), com o fim de **beneficiar** a si ou a outro ou de **comprometer a credibilidade** do certame: **1 a 4 anos e multa**. É crime **formal**: não precisa que alguém seja aprovado ou que haja prejuízo. Também responde quem **permite ou facilita** o acesso de pessoas não autorizadas ao conteúdo sigiloso (§ 1º). Se resulta **dano à administração pública** (como anular a prova e refazê-la), a pena é de **2 a 6 anos** (§ 2º). Se o agente é **funcionário público**, **+ 1/3** (§ 3º). Está no título dos crimes contra a **fé pública**, e não contra a Administração.',
['Divulgar ou usar conteúdo sigiloso de concurso, vestibular ou exame legal.', 'Pena: 1 a 4 anos e multa; crime formal.', 'Facilitar o acesso: mesma pena (§ 1º).', 'Dano à Administração: 2 a 6 anos.', 'Funcionário: + 1/3.'],
'Vazou a prova: 311-A, mesmo sem ninguém ser aprovado.',
['Achar que só vale para concurso de órgão público, e não vestibular particular.', 'Exigir vantagem obtida.', 'Colocar o art. 311-A entre os crimes contra a Administração.'],
[
 apx(23, 'O art. 311-A está no título dos crimes contra a fé pública e alcança concurso público (inciso I) e processo seletivo para o ensino superior, inclusive vestibular de universidade particular (inciso III).', 'CP, art. 311-A, I e III'),
 ce('O crime de fraude em certame de interesse público só se consuma se o candidato beneficiado for aprovado.', 'E', 'É crime formal: basta usar ou divulgar indevidamente o conteúdo sigiloso com o fim previsto.', 'CP, art. 311-A'),
 ce('O servidor da banca que permite que pessoas não autorizadas acessem o gabarito antes da prova responde pelo art. 311-A, com a pena aumentada de um terço.', 'C', 'Facilitar o acesso está no § 1º, e o § 3º aumenta a pena de 1/3 para o funcionário público.', 'CP, art. 311-A, §§ 1º e 3º'),
 ce('Se o vazamento da prova obriga a Administração a anular e refazer o concurso, a pena passa a ser de reclusão de 2 a 6 anos e multa.', 'C', 'É o § 2º: resultado de dano à administração pública.', 'CP, art. 311-A, § 2º'),
]))

# PRF primeiro, inéditas por último
for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if 'PRF ·' in q['fonte']['texto'] else 1))

radar = {'baseadoEm': 'Questões da apostila e provas reais da Cebraspe (gabarito oficial nas que vieram das listas do QConcursos), com o art. 311 já na redação da Lei nº 14.562/2023 e as Súmulas 73, 522 e 546 do STJ.',
 'peso': 'Médio a alto: cai quase sempre falsidade material x ideológica, documentos equiparados, uso de documento falso, falsa identidade e adulteração de sinal de veículo, tema da rotina da PRF.',
 'pegadinhasClassicas': ['Nota grosseira não é moeda falsa: é estelionato, na Justiça Estadual.', 'Cheque e testamento particular são documento público; cartão é particular.', 'Falsidade ideológica: forma verdadeira, conteúdo falso; exige fim específico.', 'Mostrar CNH falsa a pedido do policial já é uso de documento falso.', 'Nome falso à polícia é crime (Súmula 522); fita isolante na placa é art. 311.']}

grava_aula(13, 'Crimes contra a fé pública',
 'Moeda falsa, papéis e selos públicos, falsidade material e ideológica, certidões e atestados, uso de documento falso, falsa identidade, adulteração de sinal de veículo e fraude em concursos.',
 'Edital PRF 2021, Direito Penal, item 6 (crimes contra a fé pública)', 200, radar, B)

C = [
 ('fpmoeda', 1, 'Moeda falsa: pena e consumação?', 'Reclusão de 3 a 12 anos e multa; consuma com a falsificação, sem circular.'),
 ('fpmoeda', 1, 'Nota grosseiramente falsificada usada numa compra?', 'Estelionato, da Justiça Estadual (Súmula 73 do STJ).'),
 ('fpmoeda', 1, 'Recebeu nota falsa de boa-fé e repassou depois de saber?', 'Forma privilegiada: 6 meses a 2 anos e multa (art. 289, § 2º).'),
 ('fpmoeda', 1, 'Cabe insignificância na moeda falsa?', 'Não. O bem protegido é a fé pública.'),
 ('fppapeis', 2, 'Selo de controle tributário falsificado?', 'Falsificação de papéis públicos (art. 293, I).'),
 ('fppapeis', 2, 'Sinal público de tabelião falsificado?', 'Art. 296, II.'),
 ('fppapeis', 2, 'Aumento para funcionário nos arts. 293 a 297?', 'Um sexto, se se vale do cargo.'),
 ('fpdocpub', 3, 'O que se equipara a documento público (art. 297, § 2º)?', 'Paraestatal, título ao portador ou endossável (cheque), ações, livros mercantis e testamento particular.'),
 ('fpdocpub', 3, 'Falsificação de documento público exige uso ou prejuízo?', 'Não. É crime formal; consuma com a falsificação.'),
 ('fpdocpub', 3, 'Pena do art. 297?', 'Reclusão de 2 a 6 anos e multa.'),
 ('fpdocpart', 4, 'Cartão de crédito ou débito é que documento?', 'Particular, por equiparação (art. 298, parágrafo único).'),
 ('fpdocpart', 4, 'Clonar cartão é falsidade ideológica?', 'Não. É falsidade material de documento particular.'),
 ('fpideol', 5, 'Material x ideológica?', 'Material mexe na forma; ideológica tem forma verdadeira e conteúdo falso.'),
 ('fpideol', 5, 'Penas da falsidade ideológica?', 'Documento público: 1 a 5 anos; particular: 1 a 3 anos (e multa).'),
 ('fpideol', 5, 'Qual o fim exigido no art. 299?', 'Prejudicar direito, criar obrigação ou alterar a verdade sobre fato juridicamente relevante.'),
 ('fpideol', 5, 'BO falso de perda de CNH?', 'Falsidade ideológica (perder a CNH não é crime).'),
 ('fpcertid', 6, 'Quem comete falso reconhecimento de firma?', 'Só quem tem a função pública de reconhecer firmas (crime próprio).'),
 ('fpcertid', 6, 'Quem comete falsidade de atestado médico?', 'Só o médico, no exercício da profissão (art. 302).'),
 ('fpuso', 7, 'Pena do uso de documento falso?', 'A mesma do falso usado (art. 304).'),
 ('fpuso', 7, 'Mostrar CNH falsa porque o policial pediu?', 'É uso de documento falso; consuma com a apresentação.'),
 ('fpuso', 7, 'Quem falsifica e usa responde por quantos crimes?', 'Um só: o uso é exaurimento da falsificação.'),
 ('fpuso', 7, 'Competência no uso de documento falso?', 'Do órgão a quem foi apresentado (Súmula 546 do STJ).'),
 ('fpident', 8, 'Nome falso à polícia para fugir da prisão?', 'Falsa identidade: é crime, sem autodefesa (Súmula 522 do STJ).'),
 ('fpident', 8, 'RG verdadeiro do irmão usado como próprio?', 'Art. 308.'),
 ('fpident', 8, 'Falsa identidade é subsidiária?', 'Sim: só se não for elemento de crime mais grave.'),
 ('fpveiculo', 9, 'Pena da adulteração de sinal identificador?', 'Reclusão de 3 a 6 anos e multa; no comércio, 4 a 8 anos.'),
 ('fpveiculo', 9, 'Placa alterada com fita isolante?', 'Art. 311: crime formal, mesmo temporário.'),
 ('fpveiculo', 9, 'O que a Lei 14.562/2023 trouxe ao art. 311?', 'Elétricos, híbridos e reboques; quem conduz ou usa veículo que devia saber adulterado; comércio clandestino.'),
 ('fpveiculo', 9, 'Remarcar chassi e falsificar o CRV?', 'Dois crimes: arts. 311 e 297.'),
 ('fpcertame', 10, 'Vazar o gabarito de vestibular particular?', 'Art. 311-A, III: 1 a 4 anos e multa; crime formal.'),
]
CARTOES = [(t, 13, b, p, r) for t, b, p, r in C]
TEMAS = [('fpmoeda', 'Moeda falsa'), ('fppapeis', 'Papéis, selos e sinais públicos'), ('fpdocpub', 'Documento público'), ('fpdocpart', 'Documento particular e cartão'), ('fpideol', 'Falsidade ideológica'), ('fpcertid', 'Firma, certidões e atestados'), ('fpuso', 'Uso de documento falso'), ('fpident', 'Falsa identidade'), ('fpveiculo', 'Adulteração de sinal de veículo'), ('fpcertame', 'Fraude em concursos')]
