import sys, json, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *
from aula04 import ap
from fontes14 import questao, trecho

M = json.load(open(pathlib.Path(__file__).parent.parent / 'penal-m14.json', encoding='utf-8'))


def apx(i, comentario, disp, fonte=None):
    """Questão da apostila (as usadas aqui são todas Cebraspe)."""
    q = dict(M[i])
    q['gab'] = q['gab'].replace('Gabarito oficial:', 'Gabarito:')
    if not q['alts'] and 'Letra' in q['gab']:
        partes = re.split(r'\s[a-eA-E]\)\s', q['stem'])
        q['stem'] = partes[0].strip()
        q['alts'] = [p.strip().rstrip(';.').strip() for p in partes[1:]]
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
PRF19 = C_ + 'PRF · Policial Rodoviário Federal · 2019'
PRF13 = C_ + 'PRF · Policial Rodoviário Federal · 2013'
PRF04 = C_ + 'PRF · Policial Rodoviário Federal · 2004'
CF14 = C_ + 'PRF · Curso de Formação · 2014 · 1ª prova'
CF15 = C_ + 'PRF · Curso de Formação · 2015 · 3ª turma, 1ª prova'
CF15b = C_ + 'PRF · Curso de Formação · 2015 · 2ª turma, 1ª prova'
CF16 = C_ + 'PRF · Curso de Formação · 2016 · 3ª turma, 2ª prova'
CF20 = C_ + 'PRF · Curso de Formação · 2020 · 3ª turma, 1ª prova'
PVH = C_ + 'Prefeitura de Porto Velho · Auditor Fiscal da Receita Municipal · 2026'
TCEMA = C_ + 'TCE-MA · Analista de Controle Externo · Direito · 2026'
CAM = C_ + 'Câmara dos Deputados · Policial Legislativo Federal · 2026'
PF25 = C_ + 'Polícia Federal · Delegado · 2025'


def qc(qid, gab, comentario, disp, fonte, corta=None):
    """Questão Cebraspe lida da página salva (gabarito oficial mostrado na lista do QConcursos)."""
    stem, ops = questao(qid)
    if corta:
        stem = stem.split(corta, 1)[1].strip()
    stem = re.sub(r'[^.]*\bjulgue\b[^.]*\.\s*', ' ', stem)
    stem = re.sub(r'\s+', ' ', stem).strip()
    if ops:
        return me(stem, ops, gab, comentario, disp, fonte)
    return ce(stem, gab, comentario, disp, fonte)


def lei(*partes):
    t = chr(10).join(trecho(a, b) for a, b in partes)
    t = t.replace('> ', '').replace('>', '')
    t = re.sub(r'\s*Descumprimento de medidas protetivas de urgência\s*Art\.\s*338-A\.', chr(10) + 'Art. 338-A.', t)
    t = re.sub(r'urgência:\s*Pena\s*–', 'urgência:' + chr(10) + 'Pena –', t)
    t = re.sub(r'Art\. 350 -\s*\[?\(Vigência\)\]?', 'Art. 350 - (revogado pela Lei nº 13.869/2019)', t)
    t = t.replace('[(Vigência)]', '').replace('(Vigência)', '')
    t = t.replace(': )', ':').replace('trata o' + chr(10) + '§ 1º', 'trata o § 1º')
    t = re.sub(r'; \($', ';', t, flags=re.M)
    t = t.replace('Art. 334. Iludir', 'Art. 334 ## Iludir')
    t = t.replace('13.869/2019) Fuga de pessoa presa ou submetida a medida de segurança', '13.869/2019)')
    # tira a rubrica (nome do crime) que o Planalto cola no fim da linha anterior
    t = re.sub(r'(?m)(?<=[.:;]) [A-ZÁÉÍÓÚÇ][^.:;\n]*$', '', t)
    t = t.replace('Art. 334 ## Iludir', 'Art. 334. Iludir')
    t = re.sub(r'\[([^\]]*)\]', r'\1', t)
    t = re.sub(r'[ \t]{2,}', ' ', t)
    t = re.sub(r'\n\s*\n', chr(10), t)
    return t.strip()


B = []

# 1 ------------------------------------------------------------------------
B.append(bloco(
'Funcionário público para fins penais (art. 327)', 'alta', 'CP, art. 327',
lei(('Art. 327', 'Art. 328')),
'O Título XI do CP protege a **Administração Pública**: o seu bom funcionamento, a **probidade** e o patrimônio público. Ele se divide em crimes **praticados por funcionário público** (arts. 312 a 326, os chamados **crimes funcionais**), crimes **praticados por particular** (arts. 328 a 337-A), contra a **administração pública estrangeira**, em **licitações**, contra a **administração da Justiça** e contra as **finanças públicas**. O conceito de funcionário público do **art. 327** é **amplo**: basta exercer **cargo, emprego ou função pública**, mesmo **transitoriamente** ou **sem remuneração**. Entram o estagiário, o jurado, o mesário e o defensor dativo. Ficam fora quem exerce apenas **múnus público** (tutor, curador, inventariante). O § 1º **equipara** quem trabalha em **entidade paraestatal** e em **empresa contratada ou conveniada** para **atividade típica** da Administração (ex.: médico de hospital particular que atende pelo **SUS**). O § 2º aumenta a pena em **um terço** para quem ocupa **cargo em comissão** ou **função de direção ou assessoramento**. Nos crimes funcionais, a condição de funcionário é **elementar**: ela **se comunica** ao particular que age junto, **desde que ele saiba** dessa condição (art. 30). Duas regras gerais: o STJ **não aplica a insignificância** aos crimes contra a Administração Pública (**Súmula 599**), salvo o descaminho; e a **progressão de regime** de quem cometeu esses crimes depende da **reparação do dano** (art. 33, § 4º).',
['Cargo, emprego ou função, mesmo transitório e sem salário.', 'Equiparado: paraestatal e empresa contratada para atividade típica.', 'Múnus público (tutor, inventariante) não entra.', 'Cargo em comissão ou direção: + 1/3.', 'Sem insignificância (Súmula 599), salvo descaminho.'],
'Exerce função pública, ainda que de graça e por pouco tempo? É funcionário para o CP.',
['Achar que o estagiário ou o jurado não é funcionário público.', 'Incluir tutor e inventariante no art. 327.', 'Dizer que o particular nunca responde por crime funcional.'],
[
 apx(0, 'Quem trabalha em empresa contratada ou conveniada para executar atividade típica da Administração é equiparado a funcionário público (art. 327, § 1º).', 'CP, art. 327, § 1º'),
 apx(1, 'O defensor dativo nomeado pelo juiz exerce função pública. Para o STJ, ele é funcionário público para fins penais e pode cometer corrupção passiva.', 'CP, arts. 317 e 327'),
 apx(2, 'É o texto do art. 327: cargo, emprego ou função pública, mesmo transitoriamente ou sem remuneração.', 'CP, art. 327'),
 apx(3, 'O estagiário exerce função pública. Tutor e inventariante exercem apenas múnus público, e pensionista e dirigente sindical não exercem função pública.', 'CP, art. 327'),
 ce('O particular que, sabendo que o amigo é servidor, o ajuda a desviar dinheiro da repartição responde por peculato junto com ele.', 'C', 'A condição de funcionário é elementar do peculato e se comunica ao particular que a conhece (art. 30).', 'CP, arts. 30 e 312'),
 ce('Segundo súmula do STJ, o princípio da insignificância é inaplicável aos crimes contra a Administração Pública.', 'C', 'É a Súmula 599 do STJ. A exceção aceita pela jurisprudência é o descaminho, de natureza tributária.', 'Súmula 599 do STJ'),
]))

# 2 ------------------------------------------------------------------------
B.append(bloco(
'Peculato e suas formas (arts. 312, 313, 313-A e 313-B)', 'alta', 'CP, arts. 312 a 313-B',
lei(('Art. 312', 'Art. 314')),
'**Peculato** é o "furto" ou a "apropriação indébita" do funcionário público. No **peculato-apropriação** (art. 312, 1ª parte), o funcionário **tem a posse** do bem **em razão do cargo** e passa a agir **como dono**. No **peculato-desvio** (2ª parte), ele **dá outro destino** ao bem, em proveito **próprio ou alheio**. O bem pode ser **público ou particular** (ex.: objeto apreendido sob guarda da repartição). Pena: **2 a 12 anos e multa**. No **peculato-furto** (§ 1º), o funcionário **não tem a posse**, mas **subtrai** ou **ajuda alguém a subtrair**, **valendo-se da facilidade** do cargo. O **peculato culposo** (§ 2º) é do funcionário que, por descuido, **permite** que outra pessoa cometa o crime: **3 meses a 1 ano**. Só nele a **reparação do dano** tem efeito especial (§ 3º): **antes da sentença irrecorrível**, **extingue a punibilidade**; **depois**, **reduz a pena pela metade**. No peculato **doloso**, devolver o bem antes da denúncia só dá **arrependimento posterior** (redução de 1/3 a 2/3). O **peculato de uso** (usar e devolver bem infungível) é **atípico** no CP. O **peculato mediante erro de outrem** (art. 313) é ficar com o que **recebeu por engano** de alguém: **1 a 4 anos**. O **peculato eletrônico** (art. 313-A) é o **funcionário autorizado** que **insere dados falsos** ou **altera ou exclui dados corretos** nos sistemas da Administração para obter vantagem ou causar dano: **2 a 12 anos**. Já **modificar o próprio sistema ou programa** sem autorização é o art. 313-B, bem mais leve.',
['Apropriação ou desvio: tinha a posse pelo cargo.', 'Peculato-furto: sem posse, aproveita a facilidade do cargo.', 'Culposo: reparação antes da sentença irrecorrível extingue a punibilidade.', 'Doloso: devolver só reduz (arrependimento posterior).', '313-A: dados falsos no sistema (2 a 12 anos).'],
'Tinha a posse? Apropriação/desvio. Não tinha? Peculato-furto. Recebeu por engano? Art. 313.',
['Estender a extinção pela reparação ao peculato doloso.', 'Exigir que o bem seja público (pode ser particular sob guarda).', 'Confundir 313-A (dados) com 313-B (sistema ou programa).'],
[
 qc('Q1620342', 'E', 'Apropriar-se de dinheiro público de que tem a posse em razão do cargo é peculato (art. 312), não corrupção passiva.', 'CP, art. 312', CF16),
 qc('Q329587', 'C', 'Artur cometeu peculato-furto. Maria não sabia que ele era funcionário público, então a elementar não se comunica a ela (art. 30): responde por furto.', 'CP, arts. 30, 155 e 312, § 1º', PRF13),
 qc('Q179199', 'E', 'O servidor não tinha a posse do toca-fitas, mas usou a facilidade do cargo para subtraí-lo: é peculato-furto (art. 312, § 1º), não furto qualificado.', 'CP, art. 312, § 1º', PRF04, corta='assertiva a ser julgada.'),
 apx(4, 'É o art. 312, caput: o funcionário se apropria de bem de que tem a posse em razão do cargo.', 'CP, art. 312'),
 apx(7, 'O médico de hospital conveniado ao SUS é equiparado a funcionário público (art. 327, § 1º). Por isso, responde por peculato, e não por furto.', 'CP, arts. 312 e 327, § 1º'),
 apx(8, 'Usar o bem e devolvê-lo, sem intenção de ficar com ele, é peculato de uso, atípico no CP.', 'CP, art. 312'),
 apx(9, 'Para o STJ, receber o próprio salário sem trabalhar não é peculato: o valor já pertencia ao servidor. Pode haver falta disciplinar.', 'CP, art. 312'),
 apx(10, 'A condição de funcionário público é elementar e se comunica ao particular que age junto, se ele a conhece (art. 30).', 'CP, arts. 30 e 312'),
 apx(13, 'O peculato já estava consumado. A devolução voluntária antes da denúncia é arrependimento posterior: reduz a pena de 1/3 a 2/3.', 'CP, arts. 16 e 312'),
 apx(16, 'Depois do trânsito em julgado, a reparação no peculato culposo reduz a pena pela metade (art. 312, § 3º).', 'CP, art. 312, § 3º'),
 qc('Q4370374', 'E', 'Depois da sentença irrecorrível, a reparação no peculato culposo só reduz a pena pela metade. A extinção da punibilidade exige reparação antes dela.', 'CP, art. 312, § 3º', C_ + 'SEPLAG-AL · Analista Previdenciário · Jurídica · 2026'),
 qc('Q4023215', 'C', 'Luciana não desviou nada, mas sua falta de cuidado permitiu o crime do subordinado: é o peculato culposo (art. 312, § 2º).', 'CP, art. 312, § 2º', CAM),
 qc('Q4023214', 'E', 'No peculato culposo, a reparação antes da sentença irrecorrível extingue a punibilidade. A redução pela metade é para a reparação posterior.', 'CP, art. 312, § 3º', CAM),
 qc('Q4202900', 'C', 'O servidor recebeu os valores por erro dos contribuintes: é o peculato mediante erro de outrem (art. 313). Foram três apropriações nas mesmas condições, em continuidade delitiva, cada uma consumada quando ele passou a agir como dono.', 'CP, arts. 71 e 313', PVH),
 qc('Q4488197', 'E', 'No peculato-furto, o bem particular precisa estar sob guarda da Administração. A Súmula 599 do STJ nega a insignificância; quem colabora só por culpa responde por peculato culposo, e não em concurso no crime doloso; bem particular sob guarda pode ser objeto de peculato; e aplicar o bem em outra finalidade pública é o art. 315, não peculato-desvio.', 'CP, arts. 312 e 315; Súmula 599 do STJ', TCEMA),
 qc('Q3775647', 'C', 'Funcionário autorizado que insere dados falsos em sistema da Administração para obter vantagem comete o art. 313-A, chamado de peculato eletrônico ou digital.', 'CP, art. 313-A', C_ + 'TJ-RO · Titular de Serviços de Notas e de Registros · 2025'),
]))

# 3 ------------------------------------------------------------------------
B.append(bloco(
'Concussão, excesso de exação e corrupção passiva (arts. 316 e 317)', 'alta', 'CP, arts. 316 e 317',
lei(('Art. 316', 'Art. 318')),
'Três verbos separam os crimes: **exigir** é **concussão**; **solicitar, receber ou aceitar promessa** é **corrupção passiva**. Na **concussão** (art. 316), o funcionário **impõe** a vantagem indevida, usando o **medo** que o cargo causa, **ainda que fora da função** ou **antes de assumi-la**, mas **em razão dela**. A pena passou a ser de **2 a 12 anos** com a **Lei 13.964/2019** (antes era de 2 a 8). Para fatos anteriores, vale a pena antiga, porque lei mais grave **não retroage**. É crime **formal**: consuma-se com a **exigência**, e o pagamento é só **exaurimento**. Se houver **violência ou grave ameaça**, o crime passa a ser **extorsão**. O **excesso de exação** (§ 1º) envolve **tributo ou contribuição social**: exigir o que **sabe ou deveria saber indevido**, ou cobrar o devido com **meio vexatório ou gravoso**. Multa **não** é tributo. Se o funcionário **desvia** o que recebeu indevidamente para recolher aos cofres públicos, a pena sobe (§ 2º). Na **corrupção passiva** (art. 317), pena de **2 a 12 anos**, não há imposição: o funcionário **pede**, **recebe** ou **aceita a promessa**. Nas formas solicitar e aceitar, é crime **formal**. Se, por causa da vantagem, ele **retarda, deixa de praticar ou pratica com infração do dever** o ato, a pena sobe **1/3** (§ 1º). Na **corrupção passiva privilegiada** (§ 2º), ele **não recebe nada**: apenas **cede a pedido ou influência** de alguém (3 meses a 1 ano).',
['Exigir = concussão; pedir, receber ou aceitar promessa = corrupção passiva.', 'Concussão: 2 a 12 anos desde a Lei 13.964/2019; formal.', 'Excesso de exação: só tributo ou contribuição social.', 'Corrupção passiva: + 1/3 se o funcionário viola o dever.', 'Cedeu a pedido sem vantagem: corrupção passiva privilegiada.'],
'Exige com medo do cargo: concussão. Pede ou aceita: corrupção. Usa violência: extorsão.',
['Dizer que a concussão só se consuma com o pagamento.', 'Chamar de excesso de exação a cobrança vexatória de multa.', 'Aplicar a pena de 2 a 12 anos a concussão cometida antes de 2020.'],
[
 qc('Q329588', 'C', 'Exigir é concussão (art. 316). Solicitar, receber ou aceitar promessa é corrupção passiva (art. 317).', 'CP, arts. 316 e 317', PRF13),
 qc('Q179198', 'E', 'O agente de trânsito exigiu dinheiro em razão da função: é concussão (art. 316). Corrupção ativa é crime do particular que oferece ou promete.', 'CP, arts. 316 e 333', PRF04, corta='assertiva a ser julgada.'),
 qc('Q1619053', 'E', 'Receber vantagem indevida em razão da função já é corrupção passiva. O destino que o servidor dá ao dinheiro, mesmo em favor da repartição, não afasta o crime.', 'CP, art. 317', CF15b),
 apx(19, 'É o texto do art. 316: exigir vantagem indevida, ainda que fora da função, mas em razão dela.', 'CP, art. 316'),
 apx(20, 'A concussão não tem violência nem grave ameaça. Com elas, o crime é extorsão (art. 158).', 'CP, arts. 158 e 316'),
 apx(22, 'Mesmo licenciado, o fiscal exigiu vantagem em razão do cargo. O art. 316 alcança quem está fora da função.', 'CP, art. 316'),
 apx(23, 'A investigadora exigiu o dinheiro: é concussão, consumada no momento da exigência. O traficante, que só pagou, não comete corrupção ativa.', 'CP, arts. 316 e 333'),
 qc('Q4228466', 'A', 'O servidor exigiu a quantia para não lavrar o auto: é concussão, crime formal. O pagamento posterior é só exaurimento.', 'CP, art. 316', C_ + 'Prefeitura de Porto Velho · Assistente de Arrecadação · 2026'),
 qc('Q4202902', 'D', 'É concussão, consumada com a exigência. Como o fato é de 2018, aplica-se a pena antiga (2 a 8 anos): a Lei 13.964/2019 é mais grave e não retroage.', 'CP, art. 316; CF, art. 5º, XL', PVH),
 apx(24, 'O excesso de exação recai sobre tributo ou contribuição social. Multa não é tributo, então a conduta não se encaixa no art. 316, § 1º.', 'CP, art. 316, § 1º'),
 apx(25, 'Exigir tributo que sabe indevido, para recolher aos cofres públicos, é excesso de exação (art. 316, § 1º). Se desviasse o valor, seria o § 2º.', 'CP, art. 316, §§ 1º e 2º'),
 apx(27, 'Nas formas solicitar e aceitar promessa, a corrupção passiva já está consumada. O recebimento é mero exaurimento.', 'CP, art. 317'),
 qc('Q4488198', 'B', 'Na corrupção passiva própria, o ato negociado é ilícito; na imprópria, é lícito, e mesmo assim há crime. As demais trocam os verbos de concussão e corrupção ou afirmam o que não é pacífico.', 'CP, arts. 316 e 317', TCEMA),
]))

# 4 ------------------------------------------------------------------------
B.append(bloco(
'Prevaricação e outros crimes funcionais (arts. 315 e 318 a 326)', 'media', 'CP, arts. 315 e 318 a 326',
lei(('Art. 315', 'Art. 316'), ('Art. 318', 'Art. 327')),
'Aqui ficam os crimes funcionais em que o funcionário **falha no dever**, muitas vezes **sem receber nada**. O **emprego irregular de verbas** (art. 315) é dar à verba pública **destino diferente do previsto em lei**, mas **ainda em favor da Administração**; se o desvio for em proveito próprio ou alheio, é **peculato-desvio**. A **facilitação de contrabando ou descaminho** (art. 318, 3 a 8 anos) é crime **próprio** do funcionário que tem o **dever** de reprimir esses crimes: ele **não** responde como partícipe do descaminho, e sim por este crime autônomo. Na **prevaricação** (art. 319), o funcionário **retarda ou deixa de praticar** o ato, ou o pratica **contra a lei**, para satisfazer **interesse ou sentimento pessoal** (amizade, ódio, preguiça). Não precisa de acordo com ninguém. O art. 319-A pune o **diretor de penitenciária ou agente público** que **não impede** o preso de ter **celular**. Na **condescendência criminosa** (art. 320), o chefe, **por indulgência**, deixa de punir o **subordinado** ou de levar o fato a quem pode punir; se ele **recebe vantagem** para isso, é corrupção passiva. A **advocacia administrativa** (art. 321) é **patrocinar interesse privado** perante a Administração, **valendo-se do cargo**, mesmo que o interesse seja **legítimo**; se for **ilegítimo**, a pena aumenta. A **violação de sigilo funcional** (art. 325) é **expressamente subsidiária** e alcança quem **empresta a senha** ou usa **acesso restrito** indevidamente; se causa **dano**, a pena vai a **2 a 6 anos**.',
['Verba aplicada em outro fim público: art. 315.', 'Funcionário que facilita descaminho: art. 318 (crime próprio).', 'Prevaricação: interesse ou sentimento pessoal.', 'Cedeu a pedido de outrem: corrupção passiva privilegiada.', 'Condescendência: indulgência com o subordinado.'],
'Por amizade, sozinho: prevaricação. A pedido de alguém: corrupção privilegiada. Por pena do subordinado: condescendência.',
['Chamar de prevaricação o ato feito a pedido de terceiro.', 'Dizer que o fiscal que facilita o descaminho é partícipe dele.', 'Achar que advocacia administrativa exige interesse ilegítimo.'],
[
 apx(17, 'O art. 315 só pode ser cometido por quem tem o poder de decidir a aplicação da verba.', 'CP, art. 315'),
 apx(18, 'Aplicação diversa que ainda atende ao interesse público é o art. 315, não peculato-desvio.', 'CP, arts. 312 e 315'),
 apx(28, 'Ceder a pedido de alguém de fora, sem receber nada, e deixar de praticar ato de ofício é a corrupção passiva privilegiada (art. 317, § 2º).', 'CP, art. 317, § 2º'),
 qc('Q4202901', 'C', 'O servidor atendeu a pedido do interessado, sem vantagem, e retardou o processo com infração do dever: é corrupção passiva privilegiada (art. 317, § 2º).', 'CP, art. 317, § 2º', PVH),
 qc('Q4202899', 'D', 'Por amizade e por iniciativa própria, sem vantagem, o auditor deixou de lavrar o auto: é prevaricação (sentimento pessoal).', 'CP, art. 319', PVH),
 qc('Q3860430', 'A', 'É a corrupção passiva privilegiada. Retardar ato por interesse pessoal é prevaricação; ordenar despesa sem lei é o art. 359-D; exigir é concussão; e o aumento de despesa com pessoal nos 180 dias finais é crime (art. 359-G).', 'CP, arts. 317, § 2º, 319 e 359-G', C_ + 'TCE-MG · Analista de Controle Externo · Direito · 2026'),
 apx(29, 'Deixar de punir o servidor por indulgência é condescendência criminosa (art. 320). A prevaricação exige interesse ou sentimento pessoal do próprio agente.', 'CP, arts. 319 e 320'),
 apx(31, 'Quem deixa de comunicar a infração do subordinado porque recebeu vantagem comete corrupção passiva, não condescendência.', 'CP, arts. 317 e 320'),
 apx(33, 'A prevaricação não exige acordo com o beneficiário: basta o funcionário agir por interesse ou sentimento pessoal.', 'CP, art. 319'),
 apx(35, 'É o art. 321: patrocinar interesse privado perante a Administração, valendo-se do cargo, mesmo por pessoa interposta. Interesse lícito não afasta o crime.', 'CP, art. 321'),
 apx(36, 'O art. 325 traz a subsidiariedade expressa: só se aplica se o fato não for crime mais grave.', 'CP, art. 325'),
 apx(37, 'Odair recebeu a mesada (corrupção passiva) e revelou informação sigilosa, causando dano a outrem (sigilo funcional qualificado, art. 325, § 2º).', 'CP, arts. 317 e 325, § 2º'),
]))

# 5 ------------------------------------------------------------------------
B.append(bloco(
'Usurpação, resistência, desobediência e desacato (arts. 328 a 331)', 'alta', 'CP, arts. 328 a 331',
lei(('Art. 328', 'Art. 332')),
'São crimes do **particular contra a Administração**, muito presentes na rotina da PRF. A **usurpação de função pública** (art. 328) exige que o agente **pratique atos** da função; só **se apresentar** como funcionário é a contravenção do art. 45 da LCP. Se ele **obtém vantagem**, a pena sobe para **2 a 5 anos**. Na **resistência** (art. 329), o agente **se opõe** à execução de **ato legal** com **violência ou ameaça** ao funcionário **competente** ou a quem o ajuda. Se o ato for **ilegal**, não há resistência. Se, por causa da resistência, o ato **não se executa**, a pena vai a **1 a 3 anos de reclusão** (§ 1º). E o agente responde **também** pela violência, como a lesão corporal (§ 2º). A **oposição passiva**, sem violência nem ameaça (não abrir a porta, deitar no chão), não é resistência: pode ser **desobediência** (art. 330), que é **desobedecer a ordem legal** de funcionário, de qualquer área, não só do juiz. Para o STJ (**Tema 1060**), **desobedecer à ordem de parada** dada por policial em policiamento ostensivo **é crime de desobediência**. O **desacato** (art. 331) é **ofender o funcionário** no exercício da função ou em razão dela. O **STF (ADPF 496)** e o **STJ** decidiram que ele **continua sendo crime** e não viola a liberdade de expressão. A vítima principal é a **Administração**; o funcionário ofendido é vítima secundária.',
['Usurpar exige praticar ato da função.', 'Resistência: ato legal + violência ou ameaça.', 'Ato não executado: reclusão de 1 a 3 anos; soma a violência.', 'Oposição passiva: desobediência.', 'Desacato continua crime (STF, ADPF 496).'],
'Bateu ou ameaçou: resistência. Só não obedeceu: desobediência. Ofendeu: desacato.',
['Chamar de resistência a oposição sem violência.', 'Exigir ordem de juiz para haver desobediência.', 'Dizer que o desacato foi descriminalizado.'],
[
 qc('Q1617771', 'C', 'A resistência exige ato legal. Contra ato ilegal, a oposição não configura o art. 329.', 'CP, art. 329', CF20),
 qc('Q1620177', 'C', 'Sem violência ou ameaça, não há resistência. A oposição passiva pode configurar desobediência.', 'CP, arts. 329 e 330', CF15),
 apx(40, 'Só se apresentar falsamente como funcionário, sem praticar ato da função, não é usurpação: pode ser a contravenção do art. 45 da LCP.', 'CP, art. 328; LCP, art. 45'),
 apx(41, 'Resistência e lesão corporal se somam: o § 2º do art. 329 manda aplicar as penas sem prejuízo das da violência.', 'CP, art. 329, § 2º'),
 apx(42, 'Diego ameaçou e agrediu o oficial de justiça para impedir o ato legal: é resistência.', 'CP, art. 329'),
 apx(44, 'Deixar de atender ordem legal, sem violência ou ameaça, é desobediência, não resistência.', 'CP, arts. 329 e 330'),
 apx(45, 'A oposição meramente passiva é desobediência, com pena (15 dias a 6 meses) menor que a da resistência (2 meses a 2 anos).', 'CP, arts. 329 e 330'),
 apx(46, 'O comerciante impediu o acesso do fiscal sem violência nem ameaça: é desobediência.', 'CP, art. 330'),
 apx(47, 'A desobediência não exige ordem de autoridade judiciária: basta ordem legal de funcionário público competente.', 'CP, art. 330'),
 ce('Para o STJ, o motorista que desobedece à ordem de parada dada por policiais rodoviários durante fiscalização ostensiva comete o crime de desobediência.', 'C', 'É a tese do Tema 1060 do STJ: a desobediência à ordem legal de parada, em policiamento ostensivo, é conduta típica do art. 330.', 'CP, art. 330; STJ, Tema 1060'),
 apx(49, 'O desacato continua sendo crime. O STF (ADPF 496) declarou o art. 331 compatível com a Constituição, e o STJ também mantém a tipificação.', 'CP, art. 331'),
 apx(52, 'Rasgar o mandado e jogá-lo no rosto do oficial gera dois crimes: inutilização de documento e desacato.', 'CP, art. 331'),
 apx(53, 'A vítima principal do desacato é a Administração Pública; o funcionário ofendido é vítima secundária.', 'CP, art. 331'),
]))

# 6 ------------------------------------------------------------------------
B.append(bloco(
'Tráfico de influência, corrupção ativa e exploração de prestígio (arts. 332, 333 e 357)', 'alta', 'CP, arts. 332, 333 e 357',
lei(('Art. 332', 'Art. 334'), ('Art. 357', 'Art. 358')),
'A **corrupção ativa** (art. 333) é o crime do **particular** que **oferece ou promete** vantagem indevida a funcionário para que ele **pratique, omita ou retarde ato de ofício**: **2 a 12 anos**. É crime **formal**: consuma-se com a **oferta ou promessa**, mesmo que o funcionário **recuse**. Por isso, **não depende** da corrupção passiva, e a recusa **não** gera tentativa. Se o funcionário, por causa da oferta, **viola o dever**, a pena sobe **1/3**. Atenção: o art. 333 não tem o verbo **dar**. Quem apenas **paga** o que o funcionário **pediu** não comete corrupção ativa; e quem paga porque o funcionário **exigiu** é vítima de **concussão**. No **tráfico de influência** (art. 332), o agente **vende uma influência** que diz ter sobre **qualquer funcionário público**: pede ou recebe vantagem **a pretexto de influir** no ato. A pena aumenta **metade** se ele diz ou insinua que o dinheiro **também vai para o funcionário**. A **exploração de prestígio** (art. 357) é o mesmo golpe, mas o "influenciado" é **juiz, jurado, membro do MP, funcionário de justiça, perito, tradutor, intérprete ou testemunha**: **1 a 5 anos**, com aumento de **1/3** se insinua que o valor também é para eles. Quem paga, enganado, nesses dois crimes, é **vítima**, e não corruptor.',
['Corrupção ativa: oferecer ou prometer; formal.', 'Funcionário recusou? Crime consumado, não tentado.', 'Só pagar o que foi pedido ou exigido não é corrupção ativa.', 'Tráfico de influência: qualquer funcionário (+ metade).', 'Exploração de prestígio: juiz, MP, perito, testemunha... (+ 1/3).'],
'Ofereceu ao policial: corrupção ativa. Vendeu "contato" com o delegado: tráfico de influência. Com o juiz: exploração de prestígio.',
['Dizer que a corrupção ativa exige aceitação do funcionário.', 'Achar que a corrupção ativa depende da passiva.', 'Trocar tráfico de influência por exploração de prestígio.'],
[
 qc('Q1742764', 'C', 'Oferecer dinheiro ao policial para ser liberado é oferecer vantagem indevida para que ele omita ato de ofício: corrupção ativa.', 'CP, art. 333', PRF21),
 qc('Q1742765', 'E', 'A corrupção ativa se consuma com a oferta. Se o policial recusa, o crime já está consumado, e não tentado.', 'CP, art. 333', PRF21),
 qc('Q3961244', 'B', 'João exigiu (concussão), Maria se apropriou de valores que guardava em razão do cargo (peculato) e Pedro ofereceu vantagem (corrupção ativa).', 'CP, arts. 312, 316 e 333', C_ + 'SEFAZ-RN · Auditor Fiscal de Receitas Estaduais · 2026'),
 apx(54, 'Pedro, sem vínculo com a Administração, pediu dinheiro a pretexto de influir no funcionário: é tráfico de influência, aumentado da metade porque disse que parte iria ao servidor.', 'CP, art. 332'),
 apx(55, 'Delegado não está na lista do art. 357. Pedir vantagem a pretexto de influir nele é tráfico de influência.', 'CP, arts. 332 e 357'),
 apx(60, 'A promessa já consuma a corrupção ativa, ainda que o agente de trânsito não aceite.', 'CP, art. 333'),
 apx(61, 'Na concussão o funcionário exige e o particular só cede. Se o particular oferece por conta própria, não houve exigência. Os dois crimes não convivem no mesmo fato.', 'CP, arts. 316 e 333'),
 apx(62, 'O particular pode oferecer (art. 333) e o funcionário recusar (sem art. 317): a corrupção ativa existe sem a passiva.', 'CP, arts. 317 e 333'),
 apx(63, 'O art. 333 só tem os verbos oferecer e prometer. Entregar a vantagem a pedido do funcionário não é corrupção ativa.', 'CP, art. 333'),
 qc('Q4026628', 'E', 'O crime foi cometido em parte no Brasil, onde o servidor recebeu a vantagem. Pela teoria da ubiquidade (art. 6º), a lei brasileira alcança todos os envolvidos, inclusive o estrangeiro.', 'CP, arts. 6º e 333', C_ + 'TCE-RN · Auditor de Controle Externo · Direito · 2026'),
 apx(122, 'A diferença está em quem seria influenciado: qualquer funcionário no tráfico de influência; só as pessoas do art. 357 na exploração de prestígio.', 'CP, arts. 332 e 357'),
 apx(123, 'Dizer que o dinheiro também vai para o juiz não é requisito: é causa de aumento de 1/3.', 'CP, art. 357, parágrafo único'),
 qc('Q3530666', 'E', 'O pretexto foi influir numa decisão judicial: o crime é exploração de prestígio (art. 357), não tráfico de influência. Quem pagou, enganado, não comete crime.', 'CP, arts. 332 e 357', PF25),
]))

# 7 ------------------------------------------------------------------------
B.append(bloco(
'Descaminho, contrabando e sonegação previdenciária (arts. 334, 334-A e 337-A)', 'alta', 'CP, arts. 334, 334-A e 337-A',
lei(('Art. 334', 'Art. 335'), ('Art. 337-A', 'Art. 337-B')),
'Tema de fronteira, muito cobrado da PRF. **Descaminho** (art. 334) é **mercadoria permitida** que entra ou sai **sem pagar o imposto**: **1 a 4 anos**. O bem protegido é a **arrecadação**. É crime **formal**: não depende da constituição definitiva do crédito tributário. Admite **insignificância** quando o tributo iludido não passa do teto usado pela Fazenda para não executar (R$ 20 mil, para o STJ), salvo reiteração. **Contrabando** (art. 334-A) é **mercadoria proibida**: **2 a 5 anos**. Protege também **saúde, segurança e moralidade**, e em regra **não** admite insignificância; o STJ abre exceção para **cigarros**, até **1.000 maços**, sem reiteração (**Tema 1143**). Nos dois crimes, a pena é **dobrada** se o transporte é **aéreo, marítimo ou fluvial**, e **vender ou guardar no comércio**, mesmo **em casa**, é forma equiparada. O **funcionário** que facilita qualquer deles comete o **art. 318**. Quando o **falso** serve só para o descaminho, ele é **absorvido** (Tema 933 do STJ). A **sonegação previdenciária** (art. 337-A, 2 a 5 anos) é suprimir ou reduzir contribuição social previdenciária por omissões na folha e na contabilidade. **Declarar e confessar** espontaneamente **antes da ação fiscal** **extingue a punibilidade**, mesmo sem pagar (§ 1º). Mas, desde a **Lei Complementar 225/2026**, isso **não vale** para o **devedor contumaz** declarado em decisão administrativa definitiva e inscrito no Cadin (§§ 5º e 6º).',
['Descaminho: mercadoria permitida sem imposto; formal.', 'Contrabando: mercadoria proibida; sem insignificância (exceto cigarros até 1.000 maços).', 'Aéreo, marítimo ou fluvial: pena em dobro.', 'Funcionário que facilita: art. 318.', '337-A: confissão antes da ação fiscal extingue a punibilidade, salvo devedor contumaz (LC 225/2026).'],
'Permitida sem imposto: descaminho. Proibida: contrabando.',
['Dizer que contrabando também protege só o fisco.', 'Exigir crédito tributário definitivo para o descaminho.', 'Aplicar aumento de metade ao transporte marítimo (é o dobro).'],
[
 qc('Q965651', 'C', 'O descaminho é formal: consuma-se ao iludir o imposto na entrada da mercadoria, sem depender de crédito tributário definitivo nem de prejuízo efetivo.', 'CP, art. 334', PRF19),
 qc('Q965652', 'E', 'Não existe descaminho qualificado para o servidor. Se participou, ele responde pelo crime próprio de facilitação de contrabando ou descaminho (art. 318).', 'CP, arts. 318 e 334', PRF19),
 qc('Q1617772', 'E', 'Só o descaminho protege principalmente a arrecadação. O contrabando protege também a saúde, a segurança e a moral pública, por envolver mercadoria proibida.', 'CP, arts. 334 e 334-A', CF20),
 apx(65, 'Quando o falso serve só para o descaminho, é absorvido por ele, ainda que tenha pena maior (Tema 933 do STJ).', 'CP, art. 334; STJ, Tema 933'),
 apx(66, 'A jurisprudência aplica a insignificância ao descaminho quando o tributo iludido não passa do teto fixado para execuções fiscais, salvo reiteração.', 'CP, art. 334'),
 apx(67, 'O descaminho é formal e não depende da constituição definitiva do crédito. A Súmula Vinculante 24 vale para os crimes materiais contra a ordem tributária.', 'CP, art. 334'),
 apx(68, 'A exceção do STJ vale só para cigarros, até 1.000 maços (Tema 1143). Gasolina não entra.', 'CP, art. 334-A; STJ, Tema 1143'),
 apx(69, 'No transporte aéreo, marítimo ou fluvial, a pena é aplicada em dobro (art. 334-A, § 3º).', 'CP, art. 334-A, § 3º'),
 apx(70, 'O contrabando saiu do antigo art. 334 para o art. 334-A sem deixar de ser crime: é a continuidade normativo-típica.', 'CP, art. 334-A'),
 apx(72, 'É o art. 337-A, § 1º: declaração e confissão espontâneas antes da ação fiscal extinguem a punibilidade, mesmo sem pagamento.', 'CP, art. 337-A, § 1º'),
 apx(73, 'O benefício do § 1º exige que a confissão venha antes do início da ação fiscal.', 'CP, art. 337-A, § 1º'),
 ce('O empresário declarado devedor contumaz, em decisão administrativa definitiva e inscrito no Cadin, não tem a punibilidade extinta pela confissão espontânea na sonegação previdenciária.', 'C', 'É o § 5º do art. 337-A, incluído pela Lei Complementar 225/2026.', 'CP, art. 337-A, § 5º'),
]))

# 8 ------------------------------------------------------------------------
B.append(bloco(
'Administração pública estrangeira e licitações (arts. 337-B a 337-P)', 'baixa', 'CP, arts. 337-B a 337-P',
lei(('Art. 337-B', 'Art. 338')),
'Os arts. 337-B a 337-D punem a **corrupção ativa** e o **tráfico de influência** em **transação comercial internacional**, envolvendo **funcionário público estrangeiro**, conceito definido no art. 337-D. Note que, aqui, a corrupção ativa tem também o verbo **dar**. Os **crimes em licitações** saíram da Lei 8.666/1993 e foram para o CP pela **Lei 14.133/2021** (arts. 337-E a 337-P). Como as condutas continuaram crime, houve **continuidade normativo-típica**, e não abolitio criminis. Os mais cobrados: **contratação direta ilegal** (337-E) e **frustração do caráter competitivo** (337-F), ambas de **4 a 8 anos**; **violação de sigilo em licitação** (337-J), punida com **detenção de 2 a 3 anos**; **afastamento de licitante** (337-K), crime **de atentado**, em que **tentar afastar** já consuma; **fraude em licitação ou contrato** (337-L), como entregar mercadoria **falsificada ou vencida**; e **contratação inidônea** (337-M), que pune quem **admite** o inidôneo à licitação, quem **contrata** com ele e o próprio **inidôneo** que participa ou contrata. A **multa** desses crimes **não pode ser inferior a 2%** do valor do contrato (337-P).',
['Corrupção em transação internacional: inclui "dar".', 'Lei 14.133/2021: continuidade normativo-típica.', '337-E e 337-F: 4 a 8 anos.', '337-K: tentar afastar licitante já consuma.', 'Multa mínima: 2% do contrato.'],
'Licitação agora é CP, 337-E a 337-P; multa nunca abaixo de 2%.',
['Dizer que a Lei 14.133 descriminalizou a contratação direta ilegal.', 'Achar que o inidôneo só responde se vencer.', 'Trocar o piso da multa (2%) por outro valor.'],
[
 apx(137, 'É o piso do art. 337-P: a multa não pode ser inferior a 2% do valor do contrato.', 'CP, art. 337-P'),
 apx(139, 'O art. 337-J exige só o dolo de devassar o sigilo ou permitir que outro o faça, sem finalidade especial.', 'CP, art. 337-J'),
 apx(142, 'O art. 337-J é punido com detenção de 2 a 3 anos; a pena mínima impede a suspensão condicional do processo. As outras alternativas contrariam os arts. 337-K, 337-M, 337-P e 337-L.', 'CP, arts. 337-J a 337-P'),
 apx(143, 'O inidôneo que participa de licitação tem a pena do caput do art. 337-M (1 a 3 anos), mesmo sem contratar.', 'CP, art. 337-M, § 2º'),
 apx(144, 'Participar da licitação depois de declarado inidôneo é crime (art. 337-M, § 2º).', 'CP, art. 337-M, § 2º'),
 ce('A contratação direta fora das hipóteses legais, que era crime na Lei 8.666/1993, continua sendo crime, agora no Código Penal.', 'C', 'Houve continuidade normativo-típica: a conduta passou para o art. 337-E, com pena de 4 a 8 anos.', 'CP, art. 337-E'),
 ce('Quem apenas tenta afastar um licitante, oferecendo-lhe vantagem, responde pelo crime de afastamento de licitante na forma tentada.', 'E', 'O art. 337-K pune "afastar ou tentar afastar". É crime de atentado: a tentativa já é o crime consumado.', 'CP, art. 337-K'),
 ce('Dar vantagem indevida a funcionário público estrangeiro para obter vantagem em transação comercial internacional é crime previsto no Código Penal.', 'C', 'É a corrupção ativa em transação comercial internacional (art. 337-B), que inclui os verbos prometer, oferecer ou dar.', 'CP, art. 337-B'),
]))

# 9 ------------------------------------------------------------------------
B.append(bloco(
'Administração da Justiça I: reingresso, medidas protetivas, denunciação caluniosa e falso testemunho (arts. 338 a 344)', 'media', 'CP, arts. 338 a 344',
lei(('Art. 338', 'Art. 345')),
'O **reingresso de estrangeiro expulso** (art. 338) exige que ele **saia e volte**; quem **nunca saiu** não comete esse crime. O novo **art. 338-A**, incluído pela **Lei 15.280/2025**, pune quem **descumpre decisão judicial que defere medidas protetivas de urgência**: **reclusão de 2 a 5 anos e multa**. Não importa se o juiz que deu a medida é **cível ou criminal**, e, no flagrante, **só o juiz** pode conceder **fiança**. A **denunciação caluniosa** (art. 339, redação da Lei 14.110/2020) é **dar causa** a inquérito, PIC, processo judicial, PAD, inquérito civil ou ação de improbidade contra alguém, imputando **crime, infração ético-disciplinar ou ato ímprobo** de que **sabe que é inocente**. Exige **dolo direto**. Anonimato ou nome falso aumenta **1/6**; se a imputação é de **contravenção**, a pena cai **pela metade**. Se o agente **não aponta ninguém**, só comunica um crime que não ocorreu, é **comunicação falsa** (art. 340). Quem **se acusa** de crime inexistente ou de outra pessoa comete **autoacusação falsa** (art. 341), mesmo por motivo nobre. O **falso testemunho** (art. 342) é **mentir, negar ou calar** a verdade em processo judicial, administrativo, inquérito ou juízo arbitral. É crime de **mão própria**, mas admite **participação** de quem induz (ex.: advogado). Não exige compromisso e consuma-se com o depoimento. A **retratação antes da sentença** do processo em que mentiu **extingue a punibilidade**. **Subornar** a testemunha é crime próprio (art. 343), e a **coação no curso do processo** (art. 344) tem aumento de **1/3 até a metade** se o processo envolve **crime contra a dignidade sexual** (Lei 14.245/2021).',
['Reingresso exige sair e voltar.', '338-A: descumprir medida protetiva (2 a 5 anos); fiança só pelo juiz.', 'Denunciação caluniosa: aponta inocente; dolo direto.', 'Comunicação falsa: não aponta ninguém.', 'Falso testemunho: retratação antes da sentença extingue a punibilidade.'],
'Apontou um inocente: denunciação. Inventou o crime sem autor: comunicação falsa. Assumiu a culpa: autoacusação.',
['Admitir denunciação caluniosa culposa.', 'Exigir compromisso para o falso testemunho.', 'Pôr a retratação até o trânsito em julgado.'],
[
 apx(75, 'O art. 338 exige que o expulso saia do Brasil e retorne. Permanecer no país não é reingresso.', 'CP, art. 338'),
 ce('Descumprir decisão judicial que deferiu medida protetiva de urgência só é crime se a medida tiver sido dada por juiz criminal.', 'E', 'O art. 338-A, § 1º, diz que o crime independe da competência civil ou criminal do juiz.', 'CP, art. 338-A, § 1º'),
 ce('Preso em flagrante pelo descumprimento de medida protetiva de urgência, o agente não pode receber fiança do delegado.', 'C', 'Pelo art. 338-A, § 2º, só a autoridade judicial pode conceder fiança nesse caso.', 'CP, art. 338-A, § 2º'),
 apx(78, 'O aumento por anonimato ou nome suposto (1/6) está no art. 339, § 1º.', 'CP, art. 339, § 1º'),
 apx(79, 'Atribuir o furto a alguém que sabia inocente, dando causa ao inquérito, é denunciação caluniosa.', 'CP, art. 339'),
 apx(81, 'Imputar mera infração administrativa não basta. O art. 339 exige crime, infração ético-disciplinar ou ato ímprobo.', 'CP, art. 339'),
 qc('Q3530667', 'E', 'A denunciação caluniosa exige dolo direto em todos os seus elementos. Não existe forma culposa.', 'CP, arts. 18, parágrafo único, e 339', PF25),
 apx(82, 'Carlos ficou com o notebook (peculato-desvio) e comunicou um furto que não aconteceu, sem apontar ninguém (comunicação falsa, art. 340).', 'CP, arts. 312 e 340'),
 apx(83, 'Assumir crime praticado pelo filho é autoacusação falsa. O motivo nobre não afasta o crime.', 'CP, art. 341'),
 apx(86, 'Comunicar contravenção que sabe não ter ocorrido também é o art. 340, crime contra a administração da Justiça.', 'CP, art. 340'),
 apx(87, 'O falso testemunho é de mão própria, mas o advogado que induz a testemunha responde como partícipe.', 'CP, arts. 29 e 342'),
 apx(89, 'Para o STJ, o compromisso de dizer a verdade não é requisito do falso testemunho.', 'CP, art. 342'),
 apx(92, 'A retratação antes da sentença extingue a punibilidade. Não é só causa de diminuição.', 'CP, art. 342, § 2º'),
 apx(94, 'Calar a verdade é uma das condutas do art. 342.', 'CP, art. 342'),
 apx(96, 'Prometer vantagem ao contador para falsear a perícia é o crime do art. 343, não coautoria no art. 342.', 'CP, arts. 342 e 343'),
 apx(98, 'O art. 344 alcança o perito e o juízo arbitral.', 'CP, art. 344'),
 apx(100, 'O suborno de testemunha é formal: consuma-se ao dar, oferecer ou prometer, mesmo que o depoimento falso não aconteça.', 'CP, art. 343'),
 ce('A pena da coação no curso do processo aumenta de 1/3 até a metade se o processo envolver crime contra a dignidade sexual.', 'C', 'É o parágrafo único do art. 344, incluído pela Lei 14.245/2021.', 'CP, art. 344, parágrafo único'),
]))

# 10 -----------------------------------------------------------------------
B.append(bloco(
'Administração da Justiça II e finanças públicas (arts. 345 a 359-H)', 'media', 'CP, arts. 345 a 359-H',
lei(('Art. 345', 'Art. 359-H')),
'O **exercício arbitrário das próprias razões** (art. 345) é **fazer justiça com as próprias mãos**, mesmo com **pretensão legítima**. É crime **formal**. **Sem violência**, a ação é **privada**. Tirar ou danificar **coisa própria** que está com terceiro **por ordem judicial** é o art. 346. A **fraude processual** (art. 347) é **inovar artificiosamente** o estado de lugar, coisa ou pessoa para **enganar o juiz ou o perito** em processo **civil ou administrativo**; se for para processo **penal**, mesmo não iniciado, a pena é **dobrada**. É crime **comum** e **formal**. O **favorecimento pessoal** (art. 348) é ajudar o **autor do crime a fugir** da autoridade; **ascendente, descendente, cônjuge ou irmão** ficam **isentos de pena**. O **favorecimento real** (art. 349) é ajudar a **garantir o proveito** do crime, depois dele e **sem ajuste prévio**; aqui **não há isenção** para parentes. Quem ajuda **antes** do crime é **partícipe**. Levar **celular** para dentro de presídio é o art. 349-A. O art. 350 foi **revogado** pela Lei de Abuso de Autoridade (13.869/2019). Na **evasão** (art. 352), o preso precisa usar **violência contra a pessoa**. A **exploração de prestígio** (art. 357) foi vista com o tráfico de influência. Os **crimes contra as finanças públicas** (arts. 359-A a 359-H, Lei 10.028/2000) punem o gestor que faz **operação de crédito sem autorização**, **inscreve em restos a pagar** despesa **não empenhada**, assume obrigação nos **dois últimos quadrimestres** do mandato sem caixa ou aumenta despesa com pessoal nos **180 dias finais**. A maioria é **formal**.',
['Justiça com as próprias mãos: crime, mesmo com razão.', 'Fraude processual para processo penal: pena em dobro.', 'Favorecimento pessoal: parente próximo isento; real: sem isenção.', 'Evasão exige violência contra a pessoa.', 'Finanças públicas: arts. 359-A a 359-H, crimes formais.'],
'Ajudou o criminoso a fugir: pessoal. Ajudou a guardar o lucro: real.',
['Dar isenção de pena ao parente no favorecimento real.', 'Exigir que o juiz seja enganado para a fraude processual.', 'Chamar de favorecimento o auxílio combinado antes do crime.'],
[
 apx(101, 'Alterar as feições por cirurgia para escapar da responsabilização pode ser fraude processual: inovação artificiosa do estado de pessoa.', 'CP, art. 347'),
 apx(102, 'O exercício arbitrário é formal: os atos para satisfazer a pretensão já o consumam, mesmo sem êxito.', 'CP, art. 345'),
 apx(103, 'Pedro tirou do pátio coisa própria que estava ali por ordem judicial: é o art. 346.', 'CP, art. 346'),
 apx(105, 'O art. 347 fala em processo civil, administrativo ou penal. O juízo arbitral não está no tipo.', 'CP, art. 347'),
 apx(106, 'A fraude processual é crime comum e formal: basta a inovação capaz de enganar, praticada por qualquer pessoa.', 'CP, art. 347'),
 apx(107, 'A mãe ajudou a garantir o proveito do crime: é favorecimento real, que não tem isenção para parentes.', 'CP, arts. 348, § 2º, e 349'),
 apx(108, 'Guardar o objeto furtado depois do crime, sem ajuste prévio, é favorecimento real.', 'CP, art. 349'),
 apx(109, 'O irmão que presta favorecimento pessoal fica isento de pena, e não com pena reduzida.', 'CP, art. 348, § 2º'),
 apx(111, 'É a escusa do art. 348, § 2º, para ascendente, descendente, cônjuge ou irmão.', 'CP, art. 348, § 2º'),
 apx(113, 'O empréstimo da moto foi anterior ao furto: há participação no furto, e não favorecimento.', 'CP, arts. 29 e 348'),
 apx(115, 'Facilitar a entrada de celular em presídio é o art. 349-A, crime contra a administração da Justiça.', 'CP, art. 349-A'),
 apx(118, 'Na forma "deixar de restituir", o crime se consuma quando o advogado intimado não devolve os autos no prazo.', 'CP, art. 356'),
 apx(124, 'É o art. 359-A, caput: operação de crédito sem prévia autorização legislativa.', 'CP, art. 359-A'),
 apx(129, 'O art. 359-C é formal: consuma-se com a ordem ou autorização, ainda que a despesa não se concretize.', 'CP, art. 359-C'),
 qc('Q3775044', 'B', 'A pena é de até 2 anos e a reincidência não foi no mesmo crime: a substituição por restritivas de direitos é possível se socialmente recomendável (art. 44, § 3º).', 'CP, arts. 44, § 3º, e 359-A', C_ + 'TJ-RO · Titular de Serviços de Notas e de Registros · 2025'),
 qc('Q4488199', 'E', 'O art. 359-D pune quem ordena a despesa, e não quem só a executa. As outras erram no sujeito ativo ou nos requisitos dos tipos: o art. 359-C exige despesas dos dois últimos quadrimestres, e o art. 359-D não exige fim de causar prejuízo.', 'CP, arts. 359-A a 359-D', TCEMA),
 ce('O art. 350 do Código Penal, que tratava do exercício arbitrário ou abuso de poder, continua em vigor ao lado da Lei de Abuso de Autoridade.', 'E', 'O art. 350 foi revogado pela Lei 13.869/2019, a nova Lei de Abuso de Autoridade.', 'CP, art. 350; Lei 13.869/2019'),
]))

# PRF primeiro, inéditas por último
for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if 'PRF ·' in q['fonte']['texto'] else 1))

C = [
 ('apfunc', 1, 'Quem é funcionário público para o CP?', 'Quem exerce cargo, emprego ou função pública, mesmo transitoriamente ou sem remuneração.'),
 ('apfunc', 1, 'Tutor e inventariante são funcionários públicos?', 'Não: exercem múnus público.'),
 ('apfunc', 1, 'Insignificância nos crimes contra a Administração?', 'Não se aplica (Súmula 599 do STJ), salvo descaminho.'),
 ('appecul', 2, 'Peculato-furto?', 'Funcionário sem a posse subtrai, valendo-se da facilidade do cargo (art. 312, § 1º).'),
 ('appecul', 2, 'Reparação no peculato culposo?', 'Antes da sentença irrecorrível extingue a punibilidade; depois, reduz a pena pela metade.'),
 ('appecul', 2, 'Devolver o bem no peculato doloso?', 'Só arrependimento posterior (1/3 a 2/3), se antes da denúncia.'),
 ('appecul', 2, 'O que é o art. 313-A?', 'Peculato eletrônico: inserir dado falso ou alterar dado correto no sistema (2 a 12 anos).'),
 ('apconcus', 3, 'Concussão x corrupção passiva?', 'Concussão: exigir. Corrupção passiva: solicitar, receber ou aceitar promessa.'),
 ('apconcus', 3, 'Pena da concussão hoje?', '2 a 12 anos (Lei 13.964/2019), sem retroagir.'),
 ('apconcus', 3, 'Excesso de exação vale para multa?', 'Não: só tributo ou contribuição social.'),
 ('apconcus', 3, 'Corrupção passiva privilegiada?', 'Cede a pedido ou influência de outrem, sem vantagem (3 meses a 1 ano).'),
 ('apprevar', 4, 'O que move a prevaricação?', 'Interesse ou sentimento pessoal do funcionário.'),
 ('apprevar', 4, 'Condescendência criminosa?', 'Chefe que, por indulgência, não pune nem comunica a falta do subordinado.'),
 ('apprevar', 4, 'Fiscal que facilita descaminho?', 'Art. 318 (3 a 8 anos), crime próprio.'),
 ('apresist', 5, 'Resistência exige o quê?', 'Ato legal e violência ou ameaça ao funcionário.'),
 ('apresist', 5, 'Oposição passiva ao ato legal?', 'Desobediência (art. 330).'),
 ('apresist', 5, 'Desobedecer à ordem de parada da PRF?', 'É desobediência (STJ, Tema 1060).'),
 ('apresist', 5, 'Desacato ainda é crime?', 'Sim (STF, ADPF 496).'),
 ('apcorrup', 6, 'Policial recusou o dinheiro: corrupção ativa tentada?', 'Não: consumada com a oferta (crime formal).'),
 ('apcorrup', 6, 'Pagar o que o funcionário pediu é corrupção ativa?', 'Não: o art. 333 só tem oferecer e prometer.'),
 ('apcorrup', 6, 'Tráfico de influência x exploração de prestígio?', 'Qualquer funcionário x juiz, jurado, MP, funcionário de justiça, perito, tradutor, intérprete ou testemunha.'),
 ('apdescam', 7, 'Descaminho x contrabando?', 'Permitida sem imposto (1 a 4 anos) x proibida (2 a 5 anos).'),
 ('apdescam', 7, 'Transporte aéreo, marítimo ou fluvial?', 'Pena em dobro.'),
 ('apdescam', 7, 'Insignificância no contrabando de cigarros?', 'Até 1.000 maços, sem reiteração (STJ, Tema 1143).'),
 ('apdescam', 7, 'Confissão na sonegação previdenciária?', 'Antes da ação fiscal extingue a punibilidade, salvo devedor contumaz (LC 225/2026).'),
 ('aplicit', 8, 'Multa mínima nos crimes de licitação?', '2% do valor do contrato (art. 337-P).'),
 ('aplicit', 8, 'Tentar afastar licitante?', 'Crime consumado: o art. 337-K é de atentado.'),
 ('apjust1', 9, 'Descumprir medida protetiva de urgência?', 'Art. 338-A (Lei 15.280/2025): 2 a 5 anos; fiança só pelo juiz.'),
 ('apjust1', 9, 'Denunciação caluniosa x comunicação falsa?', 'Aponta inocente x só comunica crime que não ocorreu.'),
 ('apjust1', 9, 'Retratação no falso testemunho?', 'Antes da sentença do processo, extingue a punibilidade.'),
 ('apjust2', 10, 'Favorecimento pessoal x real?', 'Ajuda a fugir (parente isento) x ajuda a garantir o proveito (sem isenção).'),
 ('apjust2', 10, 'Fraude processual para processo penal?', 'Pena em dobro, mesmo antes do processo.'),
]
CARTOES = [(t, 14, b, p, r) for t, b, p, r in C]
TEMAS = [('apfunc', 'Funcionário público'), ('appecul', 'Peculato'), ('apconcus', 'Concussão e corrupção passiva'), ('apprevar', 'Prevaricação e crimes funcionais'), ('apresist', 'Resistência, desobediência e desacato'), ('apcorrup', 'Corrupção ativa e tráfico de influência'), ('apdescam', 'Descaminho e contrabando'), ('aplicit', 'Licitações'), ('apjust1', 'Denunciação caluniosa e falso testemunho'), ('apjust2', 'Favorecimento e finanças públicas')]

radar = {'baseadoEm': 'Questões da apostila e provas reais da Cebraspe (gabarito oficial nas que vieram das listas do QConcursos, inclusive 14 da PRF), com o CP já atualizado pela Lei 15.280/2025 (art. 338-A) e pela Lei Complementar 225/2026 (art. 337-A, § 5º).',
 'peso': 'Alto: é o tema da Parte Especial que mais aparece na PRF, sempre com cenas de blitz, corrupção, descaminho na fronteira, resistência e desobediência.',
 'pegadinhasClassicas': ['Policial recusou o dinheiro: a corrupção ativa já está consumada.', 'Exigir é concussão; pedir é corrupção passiva.', 'Funcionário que facilita descaminho comete o art. 318.', 'Oposição sem violência é desobediência, não resistência.', 'Só no peculato culposo a reparação extingue a punibilidade.']}

grava_aula(14, 'Crimes contra a Administração Pública',
 'Funcionário público, peculato, concussão, corrupção passiva e ativa, prevaricação, resistência, desobediência, desacato, descaminho e contrabando, licitações, crimes contra a administração da Justiça e contra as finanças públicas.',
 'Edital PRF 2021, Direito Penal, item 6 (crimes contra a Administração Pública)', 240, radar, B)
