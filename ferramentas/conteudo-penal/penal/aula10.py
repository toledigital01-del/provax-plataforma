import sys, json, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *
from aula04 import ap
from fontes10 import questao, trecho

M = json.load(open(pathlib.Path(__file__).parent.parent / 'penal-m10.json', encoding='utf-8'))
for q in M:
    q['gab'] = q['gab'].replace('Gabarito oficial:', 'Gabarito:')
M[39]['gab'] = 'Gabarito: Letra A.'


def apx(i, comentario, disp, fonte=None):
    """Questão da apostila mantendo a banca impressa nela (nem todas são Cebraspe)."""
    q = M[i]
    if not q['alts']:
        q = {**q, 'gab': q['gab'].upper().replace('GABARITO:', 'Gabarito:')}
    r = ap(q, comentario, disp)
    r['gabarito'] = r['gabarito'].strip()[0]
    banca = q['src'].split('—')[0].strip()
    if fonte:
        r['fonte']['texto'] = fonte
    elif not banca.upper().startswith('CESPE'):
        r['fonte']['texto'] = r['fonte']['texto'].replace('CESPE/Cebraspe', banca, 1)
    return r


C_ = 'CESPE/Cebraspe · '
PRF = C_ + 'PRF · Policial Rodoviário Federal · '
CFP = C_ + 'PRF · Curso de Formação · '


def qc(qid, gab, comentario, disp, fonte, corta=None):
    """Questão Cebraspe lida da página salva: enunciado e alternativas como lá."""
    stem, ops = questao(qid)
    if corta:
        stem = stem.split(corta, 1)[1].strip()
    if ops:
        return me(stem, ops, gab, comentario, disp, fonte)
    return ce(stem, gab, comentario, disp, fonte)


def lei(*partes):
    t = '\n'.join(trecho(a, b) for a, b in partes)
    for rubrica in ['Furto qualificado', 'Receptação qualificada', 'Receptação de animal', 'Cessão de conta laranja', 'Fraude eletrônica', 'Estelionato contra idoso ou vulnerável', 'Aumento de pena']:
        t = re.sub(r'(?<=[.:]) ' + rubrica + r'(?=\n|$)', '', t)
    t = t.replace('art. 155,\n§', 'art. 155, §')
    t = re.sub(r'§ 5º \.\s*I – ;\s*II – ;\s*III – ;\s*IV – \.', '§ 5º (Revogado).', t)
    return t


B = []

B.append(bloco(
'Furto: conduta, consumação e furto de uso', 'alta', 'CP, art. 155, caput e § 3º',
lei(('Art. 155 -', '§ 1º A pena'), ('§ 3º - Equipara-se', 'Furto qualificado')),
'Furto é **subtrair coisa alheia móvel** para si ou para outrem, **sem violência ou grave ameaça**. A pena passou a ser de **1 a 6 anos e multa** (Lei nº 15.397/2026); a pena maior só vale para fatos **a partir da lei**. O **imóvel** não pode ser furtado; **energia elétrica** e outras com valor econômico equiparam-se a coisa móvel. O **“gato”** direto na rede é **furto**; **adulterar o medidor** para marcar menos é **estelionato** (STJ). **Consumação** (STJ, Tema 934): basta a **inversão da posse**, ainda que por pouco tempo e com perseguição, **dispensada a posse mansa e pacífica**. Câmeras ou segurança no local **não tornam o crime impossível** (Súmula 567 do STJ). O **furto de uso** (coisa infungível, usada e logo devolvida intacta) é **atípico**. A **insignificância** exige mínima ofensividade, nenhuma periculosidade social, reduzidíssima reprovabilidade e lesão inexpressiva.',
['Pena: 1 a 6 anos e multa (Lei 15.397/2026).', 'Consuma com a inversão da posse, mesmo breve.', 'Monitoramento não torna o crime impossível.', 'Gato é furto; medidor adulterado é estelionato.', 'Furto de uso é atípico.'],
'Pegou e teve a posse: consumou.',
['Exigir posse mansa e pacífica.', 'Usar a pena antiga (1 a 4 anos).', 'Falar em furto de imóvel.'],
[
 apx(0, 'Só coisa móvel pode ser subtraída; a energia elétrica é equiparada a móvel pelo § 3º.', 'CP, art. 155, caput e § 3º'),
 apx(1, 'A ligação clandestina subtrai a energia, equiparada a coisa móvel.', 'CP, art. 155, § 3º'),
 apx(2, 'O cargo é irrelevante quando o bem é particular e a função não facilitou a subtração: furto.', 'CP, arts. 155 e 312, § 1º'),
 qc('Q3170622', 'C', 'É a tese do Tema 934 do STJ: basta a posse de fato, ainda que breve.', 'CP, art. 155; STJ, Tema 934', C_ + 'TRF 6ª Região · Técnico Judiciário · Agente de Polícia Judicial · 2025'),
 ce('A existência de sistema de vigilância por câmeras em um supermercado torna impossível, por si só, a consumação do furto praticado em seu interior.', 'E', 'Súmula 567 do STJ: o monitoramento, por si só, não torna impossível o crime.', 'CP, art. 17; Súmula 567 do STJ'),
]))

B.append(bloco(
'Repouso noturno e furto privilegiado', 'alta', 'CP, art. 155, §§ 1º e 2º',
lei(('§ 1º A pena aumenta-se de metade', '§ 3º - Equipara-se')),
'No **repouso noturno** a pena aumenta de **metade** (Lei nº 15.397/2026; antes era um terço). Para o STJ (**Tema 1144**), **não importa** se a vítima dormia, nem se o local é residência habitada ou não, comércio, via pública ou veículo: basta o furto no período de repouso. Mas a majorante **não incide no furto qualificado** (**Tema 1087**). O **privilégio** exige **primariedade** e **pequeno valor** da coisa (referência usual: um salário mínimo): o juiz pode trocar reclusão por **detenção**, **diminuir de 1/3 a 2/3** ou aplicar **só multa**. Cabe **furto privilegiado-qualificado** quando a qualificadora é **objetiva** (**Súmula 511** do STJ).',
['Repouso noturno: + 1/2.', 'Vale com ou sem moradores, em loja ou na rua.', 'Não incide no furto qualificado.', 'Privilégio: primário + pequeno valor.', 'Privilégio convive com qualificadora objetiva.'],
'Noite aumenta o simples; privilégio alcança até o qualificado objetivo.',
['Responder que o aumento noturno é de um terço.', 'Somar repouso noturno ao furto qualificado.', 'Negar privilégio no concurso de pessoas.'],
[
 qc('Q2386557', 'E', 'Tema 1144 do STJ: são irrelevantes o tipo de local e a presença de pessoas. Basta o furto durante o repouso noturno.', 'CP, art. 155, § 1º; STJ, Tema 1144', C_ + 'PC-PE · Agente de Polícia · 2024'),
 apx(4, 'Os requisitos legais são apenas primariedade e pequeno valor.', 'CP, art. 155, § 2º'),
 apx(5, 'Não há aumento por ser o autor funcionário público. O repouso noturno aumenta a pena e o concurso de pessoas qualifica.', 'CP, art. 155, §§ 1º e 4º, IV'),
 apx(11, 'Concurso de pessoas é qualificadora objetiva; com agentes primários e coisa de pequeno valor, soma-se o privilégio.', 'CP, art. 155, §§ 2º e 4º, IV; Súmula 511 do STJ'),
 ce('Para fatos praticados sob a redação dada pela Lei nº 15.397/2026, a pena do furto simples cometido durante o repouso noturno é aumentada de metade.', 'C', 'A Lei nº 15.397/2026 elevou o aumento de um terço para metade.', 'CP, art. 155, § 1º'),
]))

B.append(bloco(
'Furto qualificado (art. 155, § 4º)', 'alta', 'CP, art. 155, § 4º',
lei(('§ 4º A pena é de reclusão, de 2', '§ 4º-A')),
'Pena de **2 a 8 anos e multa**. **I – rompimento de obstáculo**: destruir o que protege a coisa, **para** subtraí-la. **II – abuso de confiança** (relação que diminui a vigilância), **fraude** (engana para distrair e **ele próprio subtrai**), **escalada** (entrada anormal que exige esforço) e **destreza** (habilidade para tirar coisa junto ao corpo **sem a vítima perceber**). **III – chave falsa**: qualquer instrumento que abra a fechadura, como mixa ou grampo. **IV – concurso de duas ou mais pessoas**, ainda que uma seja inimputável. **V – bens que comprometam o funcionamento** de órgãos públicos ou de serviços essenciais (Lei nº 15.397/2026). **Súmula 442** do STJ: **não** se aplica ao furto qualificado pelo concurso o aumento do roubo.',
['Pena: 2 a 8 anos e multa.', 'Fraude no furto: distrai e subtrai.', 'Chave falsa: qualquer instrumento que abra.', 'Súmula 442: nada de emprestar a majorante do roubo.', 'Inciso V (2026): bens de serviços essenciais.'],
'Rompeu, confiou, fraudou, escalou, chaveou ou juntou: qualificou.',
['Chamar repouso noturno de qualificadora.', 'Aplicar ao furto a fração do roubo.', 'Qualificar por destreza quando a vítima percebe de pronto.'],
[
 apx(6, 'Abuso de confiança está no inciso II. Repouso noturno apenas aumenta a pena.', 'CP, art. 155, §§ 1º e 4º'),
 apx(7, 'A amizade e a frequência à casa reduziam a vigilância: furto qualificado pelo abuso de confiança.', 'CP, art. 155, § 4º, II'),
 apx(8, 'A encenação serviu para distrair a vendedora; quem subtraiu foi o agente: furto mediante fraude.', 'CP, art. 155, § 4º, II'),
 apx(9, 'Chave falsa é qualquer objeto usado para abrir a fechadura sem a chave verdadeira.', 'CP, art. 155, § 4º, III'),
 apx(10, 'O concurso de pessoas qualifica o furto; no roubo, apenas aumenta a pena.', 'CP, arts. 155, § 4º, IV, e 157, § 2º, II'),
 qc('Q4447900', 'B', 'Tema 1087 do STJ: o repouso noturno não incide no furto qualificado. A Súmula 442 afasta a alternativa A e a Súmula 511 afasta a D. Destreza precisa ser empregada, e o rompimento posterior e sem relação com a subtração não qualifica.', 'CP, art. 155, §§ 1º, 2º e 4º; STJ, Tema 1087', C_ + 'PC-MA · Delegado de Polícia Civil · 2026'),
 qc('Q1968385', 'A', 'A isenção entre ascendente e descendente não alcança vítima com 60 anos ou mais. João responde por furto com rompimento de obstáculo.', 'CP, arts. 155, § 4º, I, 181, II, e 183, III', C_ + 'PC-RO · Delegado de Polícia · 2022'),
]))

B.append(bloco(
'Qualificadoras especiais do furto e furto de coisa comum', 'alta', 'CP, arts. 155, §§ 4º-A a 12, e 156',
lei(('§ 4º-A A pena', '§ 11. Na hipótese'), ('Art. 156 -', 'CAPÍTULO II DO ROUBO')),
'Com **4 a 10 anos**: **explosivo** que cause perigo comum (§ 4º-A, **hediondo**); **fraude por meio eletrônico** (§ 4º-B), com aumentos para **servidor no exterior** e vítima **idosa ou vulnerável**; **veículo** que venha a ser levado a **outro Estado ou ao exterior** (§ 5º); **gado e animal doméstico**, **celular, computador** e semelhantes (§ 6º); **explosivos ou arma de fogo** como objeto (§ 7º); ação de **organização criminosa ultraviolenta, paramilitar ou milícia** (§ 9º); **combustíveis** (§ 10, com aumentos nos §§ 11 e 12). Com **2 a 8 anos**: **fios, cabos** e equipamentos de energia, telefonia, dados e ferroviários (§ 8º), admitido o privilégio. Cuidado: **furto com explosivo** (hediondo) é diferente de **furto de explosivo** (não é). O **furto de coisa comum** (condômino, coerdeiro, sócio) depende de **representação**.',
['Explosivo como meio: § 4º-A, hediondo.', 'Celular e computador: 4 a 10 anos.', 'Furtar arma de fogo ou explosivo: 4 a 10 anos.', 'Fios e cabos: 2 a 8 anos.', 'Coisa comum: representação.'],
'Com explosivo é hediondo; de explosivo, não.',
['Confundir o explosivo como meio com o explosivo como objeto.', 'Aplicar o § 5º quando o veículo não chega a sair do Estado.', 'Tratar furto de celular como furto simples em fatos atuais.'],
[
 qc('Q1742772', 'E', 'É hediondo o furto qualificado pelo **emprego** de explosivo. Subtrair substância explosiva é outra figura e não está no rol.', 'CP, art. 155, §§ 4º-A e 7º, I; Lei nº 8.072/1990, art. 1º, IX', PRF + '2021'),
 ce('Para fatos ocorridos sob a Lei nº 15.397/2026, a subtração de um aparelho de telefone celular, sem violência ou grave ameaça, configura furto qualificado, com pena de reclusão de 4 a 10 anos e multa.', 'C', 'É a hipótese do art. 155, § 6º, II.', 'CP, art. 155, § 6º, II'),
 ce('O furto mediante fraude cometido por meio de dispositivo eletrônico tem a pena aumentada quando praticado contra idoso ou vulnerável.', 'C', 'O aumento vai de um terço ao dobro.', 'CP, art. 155, §§ 4º-B e 4º-C, II'),
 ce('O furto de coisa comum, praticado por sócio contra os demais, é crime de ação penal pública incondicionada.', 'E', 'Somente se procede mediante representação.', 'CP, art. 156, § 1º'),
]))

B.append(bloco(
'Roubo próprio e impróprio; consumação', 'alta', 'CP, art. 157, caput, §§ 1º e 1º-A',
lei(('Art. 157 -', '§ 2º A pena aumenta-se')),
'Roubo é **subtrair** com **grave ameaça**, **violência** ou após reduzir a vítima à **impossibilidade de resistência** (violência imprópria, como o sonífero). Pena de **6 a 10 anos e multa** (Lei nº 15.397/2026; antes, 4 a 10). **Próprio**: o meio violento vem **antes ou durante** a subtração. **Impróprio** (§ 1º): **logo depois** de subtraída a coisa, há violência ou ameaça para **garantir a impunidade ou a detenção**; ali **não cabe violência imprópria**. O **§ 1º-A** pune com **6 a 12 anos** o roubo de bens que comprometam órgãos públicos ou serviços essenciais. **Consumação** (**Súmula 582** do STJ): inversão da posse com violência ou ameaça, ainda que breve e com perseguição imediata. **Roubo de uso é crime**, e a **insignificância não se aplica**.',
['Pena: 6 a 10 anos e multa.', 'Próprio: violência antes ou durante.', 'Impróprio: violência logo depois da subtração.', 'Consuma com a inversão da posse.', 'Roubo de uso é punível.'],
'Antes ou durante: próprio. Depois: impróprio.',
['Chamar de furto a subtração seguida de soco para fugir.', 'Dizer que violência só contra a coisa já é roubo.', 'Aceitar roubo de uso como atípico.'],
[
 apx(12, 'É a redação do art. 157, caput.', 'CP, art. 157'),
 apx(13, 'Violência ou ameaça logo após a subtração, para garantir a coisa ou a impunidade, é roubo impróprio.', 'CP, art. 157, § 1º'),
 apx(14, 'O soco veio depois de subtraída a bolsa, para assegurar a fuga: roubo impróprio.', 'CP, art. 157, § 1º'),
 apx(15, 'Amarrar a vítima antes de subtrair é reduzi-la à impossibilidade de resistência: roubo próprio.', 'CP, art. 157, caput'),
 qc('Q1857561', 'E', 'O roubo exige violência ou grave ameaça **contra a pessoa**. Violência só contra a coisa leva ao furto, em regra qualificado.', 'CP, arts. 155, § 4º, I, e 157', CFP + '2021 · 1ª prova'),
 qc('Q3109534', 'C', 'João usou a arma para render o motorista, mas foi impedido antes de obter a posse: tentativa. A agressão posterior na casa não consuma o roubo.', 'CP, arts. 14, II, e 157', C_ + 'TSE · Técnico Judiciário · Agente da Polícia Judicial · 2024'),
 qc('Q2388748', 'E', 'Para o STJ, o roubo de uso é típico: houve a inversão da posse com grave ameaça. Roubo consumado.', 'CP, art. 157; Súmula 582 do STJ', C_ + 'PC-PE · Delegado de Polícia · 2024'),
]))

B.append(bloco(
'Roubo majorado', 'alta', 'CP, art. 157, §§ 2º, 2º-A, 2º-B e 4º',
lei(('§ 2º A pena aumenta-se de 1/3', '§ 3º Se da violência resulta')),
'**§ 2º (de 1/3 até metade)**: concurso de pessoas; vítima em **transporte de valores** (sabendo); veículo levado a outro Estado ou ao exterior; **restrição da liberdade**; explosivos como objeto; **arma branca**; fios e cabos; **celular, computador**; **arma de fogo** como objeto; combustíveis. **§ 2º-A (2/3)**: ameaça ou violência com **arma de fogo**; destruição de obstáculo com **explosivo**. **§ 2º-B (dobro do caput)**: arma de fogo de **uso restrito ou proibido**. **Arma de brinquedo ou simulacro** não majora (a Súmula 174 do STJ foi cancelada), mas basta para a **grave ameaça**. A apreensão e a perícia da arma são **dispensáveis** se outras provas mostrarem o uso. **Súmula 443** do STJ: aumentar acima do mínimo exige **fundamentação concreta**, não basta contar majorantes. São **hediondos** o roubo com **restrição da liberdade** e com **arma de fogo**.',
['§ 2º: 1/3 até metade.', 'Arma de fogo: + 2/3.', 'Uso restrito ou proibido: dobro.', 'Simulacro não majora.', 'Hediondo: restrição da liberdade e arma de fogo.'],
'Branca soma até metade; fogo, dois terços; restrita, dobro.',
['Chamar majorante de qualificadora.', 'Aumentar por arma de brinquedo.', 'Tratar roubo com faca como hediondo.'],
[
 apx(16, 'É a hipótese do art. 157, § 2º, III.', 'CP, art. 157, § 2º, III'),
 apx(17, 'Três patrimônios atingidos no mesmo contexto: três roubos em concurso formal, aumentados pelo concurso de pessoas. O simulacro não majora.', 'CP, arts. 70 e 157, § 2º, II'),
 apx(18, 'Simular estar armado é grave ameaça, mas sem arma não há majorante: roubo simples.', 'CP, art. 157, caput'),
 apx(19, 'Arma de brinquedo não majora. A causa de aumento atua na terceira fase, comunica-se aos coautores e não é aplicada à pena do latrocínio.', 'CP, arts. 30 e 157, §§ 2º-A e 3º'),
 qc('Q3109532', 'C', 'Com arma de uso restrito ou proibido, aplica-se em dobro a pena do caput.', 'CP, art. 157, § 2º-B', C_ + 'TSE · Técnico Judiciário · Agente da Polícia Judicial · 2024'),
 ce('No roubo praticado com arma branca, a pena é aumentada de um terço até metade.', 'C', 'A arma branca voltou ao rol com a Lei nº 13.964/2019.', 'CP, art. 157, § 2º, VII'),
 ce('Todo roubo majorado pelo concurso de duas ou mais pessoas é crime hediondo.', 'E', 'O concurso de pessoas, sozinho, não torna o roubo hediondo.', 'Lei nº 8.072/1990, art. 1º, II'),
]))

B.append(bloco(
'Roubo qualificado pelo resultado e latrocínio', 'alta', 'CP, art. 157, §§ 3º e 5º',
lei(('§ 3º Se da violência resulta', '§ 4º Se a violência')),
'Se da **violência** resulta **lesão grave**: **7 a 18 anos**. Se resulta **morte** (**latrocínio**): **24 a 30 anos** (Lei nº 15.397/2026; antes, 20 a 30), e multa. Ambos são **hediondos**. O resultado pode vir de **dolo ou culpa**. Latrocínio é crime **patrimonial**: julgado pelo **juiz singular**, não pelo júri (**Súmula 603** do STF). Consumação pela **morte**: há latrocínio consumado mesmo **sem a subtração** (**Súmula 610** do STF). Morte **tentada** com subtração consumada ou tentada é **latrocínio tentado**. Se, por **erro na execução**, morre o **comparsa**, ainda há latrocínio. Se o crime é de organização criminosa ultraviolenta e há morte, a pena é de **20 a 40 anos** (§ 5º).',
['Lesão grave: 7 a 18 anos.', 'Latrocínio: 24 a 30 anos.', 'Morte consumada = latrocínio consumado.', 'Competência do juiz singular.', 'Os dois resultados são hediondos.'],
'No latrocínio quem manda é a morte.',
['Levar o latrocínio ao júri.', 'Chamar de tentado quando houve morte e nada foi levado.', 'Aplicar arrependimento posterior a crime com grave ameaça.'],
[
 apx(20, 'A morte decorreu da violência do assalto; o erro na execução não muda o crime, e a Súmula 610 dispensa a subtração: latrocínio consumado.', 'CP, arts. 73 e 157, § 3º, II; Súmula 610 do STF'),
 qc('Q4174553', 'E', 'O arrependimento posterior só vale para crimes **sem violência ou grave ameaça** à pessoa. Houve grave ameaça contra o vigilante.', 'CP, art. 16', C_ + 'PC-DF · Delegado de Polícia · 2026'),
 ce('O latrocínio, por envolver o resultado morte, é julgado pelo Tribunal do Júri.', 'E', 'É crime contra o patrimônio, de competência do juiz singular.', 'Súmula 603 do STF'),
 ce('Se o agente mata a vítima para roubá-la, mas foge sem conseguir levar nenhum bem, responde por latrocínio consumado.', 'C', 'Súmula 610 do STF: há latrocínio quando o homicídio se consuma, ainda que não se realize a subtração.', 'CP, art. 157, § 3º, II; Súmula 610 do STF'),
]))

B.append(bloco(
'Extorsão, sequestro relâmpago e extorsão indireta', 'alta', 'CP, arts. 158 e 160',
lei(('Art. 158 -', 'Extorsão mediante seqüestro Art. 159'), ('Art. 160 -', 'CAPÍTULO III DA USURPAÇÃO')),
'Extorsão é **constranger**, com violência ou grave ameaça, para obter **vantagem econômica indevida**, fazendo a vítima **fazer, tolerar ou deixar de fazer** algo. No **roubo** o agente toma a coisa; na extorsão a **colaboração da vítima é indispensável**. É crime **formal**: consuma-se **sem a obtenção da vantagem** (**Súmula 96** do STJ), mas depende do constrangimento. **§ 1º**: duas ou mais pessoas ou arma, aumento de **1/3 até metade**. **§ 3º** (**sequestro relâmpago**): restrição da liberdade necessária à vantagem, **6 a 12 anos**; com lesão grave ou morte, as penas do art. 159. A forma do § 3º é **hedionda**; a extorsão simples, mesmo armada, não. Funcionário que usa **violência ou grave ameaça** comete **extorsão**, não concussão. A **extorsão indireta** (art. 160) é exigir ou receber, como garantia de dívida e abusando da situação, **documento que possa gerar processo criminal**.',
['Formal: a vantagem é exaurimento.', 'Precisa da colaboração da vítima.', '§ 3º é hediondo.', 'Violência por funcionário: extorsão.', 'Indireta: documento como garantia.'],
'Roubo tira; extorsão faz entregar.',
['Exigir a vantagem para consumar.', 'Chamar de roubo o cheque que a vítima precisa preencher.', 'Dizer que a extorsão armada é hedionda.'],
[
 apx(21, 'A ameaça de revelar o segredo constrangeu a vítima a pagar: extorsão.', 'CP, art. 158'),
 apx(22, 'A extorsão é formal (Súmula 96). Furto de uso é atípico, a morte sem subtração é latrocínio consumado e não há dano culposo.', 'CP, art. 158; Súmula 96 do STJ'),
 apx(23, 'Exigir, como garantia de dívida, escrito que pode gerar processo criminal é extorsão indireta.', 'CP, art. 160'),
 apx(24, 'É a descrição do art. 160.', 'CP, art. 160'),
 qc('Q179200', 'E', 'A vítima precisou **colaborar**, preenchendo e assinando o cheque: o crime é extorsão com emprego de arma, não roubo.', 'CP, art. 158, § 1º', PRF + '2004'),
 qc('Q29692', 'D', 'Na concussão o funcionário exige sem violência ou grave ameaça; havendo uma delas, o caso é de extorsão. As demais contrariam o roubo impróprio, a Súmula 610 do STF, o furto mediante fraude eletrônica e o requisito de facilitar a libertação na delação.', 'CP, arts. 155, § 4º-B, 157, § 1º, 158, 159, § 4º, e 316', PRF + '2008'),
 qc('Q2386900', 'C', 'Houve constrangimento por grave ameaça para obter vantagem indevida no trabalho: extorsão sem qualificadora.', 'CP, art. 158', C_ + 'PC-PE · Escrivão de Polícia · 2024'),
 qc('Q3104195', 'E', 'O item inverteu: o **constrangimento** da vítima integra a consumação; exaurimento é a **obtenção da vantagem** (Súmula 96 do STJ).', 'CP, art. 158; Súmula 96 do STJ', C_ + 'STJ · Analista Judiciário · Área Judiciária · 2024'),
 qc('Q3169069', 'E', 'Não há previsão legal de regime inicial fechado obrigatório para a extorsão com arma, que nem sequer é hedionda nessa forma. O regime segue o art. 33.', 'CP, arts. 33 e 158, § 1º', C_ + 'TRF 6ª Região · Analista Judiciário · Área Judiciária · 2025'),
]))

B.append(bloco(
'Extorsão mediante sequestro', 'alta', 'CP, art. 159',
lei(('Art. 159 -', 'Extorsão indireta Art. 160')).replace('quinze anos..', 'quinze anos.'),
'**Sequestrar pessoa** para obter **qualquer vantagem** como condição ou preço do resgate: **8 a 15 anos**. Consuma-se com a **privação da liberdade**, sem precisar do pagamento, e é crime **permanente**. Qualificadoras: **§ 1º (12 a 20)** mais de **24 horas**, vítima **menor de 18 ou maior de 60**, ou **bando/quadrilha** (hoje, associação criminosa); **§ 2º (16 a 24)** lesão grave; **§ 3º (24 a 30)** morte. **Todas as formas são hediondas.** A **delação** do **§ 4º** reduz de **1/3 a 2/3** a pena do concorrente que denunciar e **facilitar a libertação** do sequestrado. Organização criminosa ultraviolenta: aumento de **2/3** (§ 5º).',
['Consuma com o sequestro; resgate é exaurimento.', 'Mais de 24 h, menor de 18 ou maior de 60: 12 a 20.', 'Morte: 24 a 30.', 'Delação precisa facilitar a libertação.', 'Hediondo em todas as formas.'],
'Delatar sem libertar não reduz.',
['Falar em 48 horas ou 12 horas.', 'Reduzir a vantagem a resgate em dinheiro sem ler o tipo.', 'Exigir pagamento para consumar.'],
[
 apx(25, 'A vítima tem mais de 60 anos, o que qualifica. A isenção entre parentes não vale em crime com violência nem contra pessoa com 60 anos ou mais.', 'CP, arts. 159, § 1º, e 183, I e III'),
 apx(26, 'É a delação do § 4º. O tipo fala em qualquer vantagem, a morte qualifica no § 3º e o prazo é de 24 horas.', 'CP, art. 159, §§ 1º, 3º e 4º'),
 ce('A extorsão mediante sequestro consuma-se com o pagamento do resgate.', 'E', 'Consuma-se com a privação da liberdade com o fim de obter a vantagem.', 'CP, art. 159'),
]))

B.append(bloco(
'Usurpação e dano', 'media', 'CP, arts. 161 a 167',
lei(('Art. 163 -', 'Introdução ou abandono')) + '\n' + trecho('Art. 167 -', 'CAPÍTULO V DA APROPRIAÇÃO'),
'Na **usurpação** estão a **alteração de limites**, a usurpação de águas e o **esbulho possessório** (invadir terreno ou edifício alheio, com violência, ameaça ou mais de duas pessoas em concurso). **Dano**: destruir, inutilizar ou deteriorar coisa alheia. **Só existe dano doloso**; o culposo é questão cível. É **qualificado** (6 meses a 3 anos de detenção, e multa) por **violência ou grave ameaça**; **substância inflamável ou explosiva**; contra o **patrimônio público**, de entidades da administração indireta ou de **concessionária de serviço público**; por **motivo egoístico** ou com **prejuízo considerável**. **Queixa** no dano simples, no qualificado do inciso IV e na introdução de animais. O STJ tem afastado o dano do **preso que quebra a cela apenas para fugir**, por falta de intenção de causar prejuízo.',
['Não há dano culposo.', 'Patrimônio público qualifica.', 'Dano simples: queixa.', 'Violência qualifica e soma a pena dela.', 'Esbulho: violência, ameaça ou mais de duas pessoas.'],
'Dano sem querer é só indenização.',
['Criar dano culposo.', 'Dizer que o dano simples é de ação pública.', 'Achar que a violência descaracteriza o dano.'],
[
 apx(27, 'O dano só é punido a título de dolo. A batida por descuido gera apenas reparação civil.', 'CP, arts. 18, parágrafo único, e 163'),
 apx(28, 'O patrimônio da União, do Estado e do Município está no inciso III do parágrafo único.', 'CP, art. 163, parágrafo único, III'),
 qc('Q3151556', 'C', 'O dano simples se procede mediante queixa.', 'CP, art. 167', C_ + 'TJ-PE · Titular de Serviços de Notas e de Registros · 2024'),
]))

B.append(bloco(
'Apropriação indébita', 'alta', 'CP, arts. 168 a 170',
lei(('Art. 168 -', 'Apropriação indébita previdenciária')),
'O agente já tem a **posse ou a detenção legítima** (desvigiada) de coisa alheia móvel e **depois** passa a agir como dono. O **dolo é posterior** à posse; se já existia ao receber, com engano, é **estelionato**. Se a posse é **vigiada** e ele leva, é **furto**. Pena de **1 a 4 anos e multa**, aumentada de **1/3** se recebeu em **depósito necessário**; como tutor, curador, inventariante, depositário judicial e semelhantes; ou em razão de **ofício, emprego ou profissão**. Há **apropriação de coisa havida por erro**, de **tesouro** e de **coisa achada** (não restituir ou entregar em **15 dias**). Aplica-se o **privilégio** do furto (art. 170). Funcionário público que se apropria de bem que detém pelo cargo comete **peculato**. **Não há forma culposa**.',
['Posse legítima antes; dolo depois.', 'Dolo desde o início com engano: estelionato.', 'Emprego, ofício ou profissão: + 1/3.', 'Coisa achada: prazo de 15 dias.', 'Admite privilégio.'],
'Recebeu de boa-fé e depois ficou: apropriação.',
['Chamar de furto quem já tinha a posse desvigiada.', 'Admitir apropriação culposa.', 'Esquecer a profissão na causa de aumento.'],
[
 apx(30, 'A posse era legítima pela locação e a intenção de ficar surgiu depois: apropriação indébita.', 'CP, art. 168'),
 apx(31, 'O art. 170 estende o privilégio do furto. Coisa comum é crime (art. 156), extorsão não admite arrependimento posterior e não há dano culposo.', 'CP, arts. 155, § 2º, e 170'),
 apx(32, 'Vale o privilégio. O dolo é posterior, há casos de representação pelo art. 182, não existe forma culposa e a profissão também aumenta a pena.', 'CP, arts. 168, § 1º, III, e 170'),
]))

B.append(bloco(
'Apropriação indébita previdenciária', 'media', 'CP, art. 168-A',
lei(('Art. 168-A.', 'Apropriação de coisa havida')).split('\n§ 4o A faculdade')[0],
'**Deixar de repassar** à previdência as contribuições recolhidas dos contribuintes: **2 a 5 anos e multa**. É crime **omissivo**, de competência federal, e dispensa o fim de ficar com o dinheiro. Para o STJ (**Tema 1166**), a figura do desconto não repassado é **material** e só se consuma com a **constituição definitiva do crédito** na via administrativa. **Extinção da punibilidade** (§ 2º): declarar, confessar, **pagar e informar antes do início da ação fiscal**; legislação especial (Lei nº 10.684/2003) e a jurisprudência admitem também o pagamento integral posterior, então leia se a questão pede o texto do Código. **Perdão ou só multa** (§ 3º): primário e de bons antecedentes que **pague depois da ação fiscal e antes da denúncia**, ou **débito** até o mínimo para execução fiscal. O **devedor contumaz** fica fora da extinção do § 2º (§ 5º).',
['Pena: 2 a 5 anos e multa.', 'Consuma com a constituição definitiva do crédito.', 'Pagamento antes da ação fiscal extingue a punibilidade.', 'Depois, antes da denúncia: perdão ou multa.', 'Devedor contumaz perde a extinção do § 2º.'],
'Antes do fisco: extingue. Antes da denúncia: perdoa ou multa.',
['Dizer que consuma sem o crédito constituído.', 'Chamar a extinção de simples redução de pena.', 'Confundir com sonegação de contribuição.'],
[
 apx(33, 'Pelo § 2º, o pagamento acompanhado da declaração e confissão, antes da ação fiscal, extingue a punibilidade.', 'CP, art. 168-A, § 2º'),
 apx(34, 'É a hipótese do § 3º, I.', 'CP, art. 168-A, § 3º, I'),
 apx(35, 'O § 3º permite deixar de aplicar a pena ou aplicar somente a multa.', 'CP, art. 168-A, § 3º'),
 qc('Q3530710', 'E', '“Prescinde” significa dispensa. Pelo Tema 1166 do STJ, a consumação depende da constituição definitiva do crédito.', 'CP, art. 168-A; STJ, Tema 1166', C_ + 'Polícia Federal · Delegado de Polícia Federal · 2025'),
]))

B.append(bloco(
'Estelionato: elementos e diferenças', 'alta', 'CP, art. 171, caput e § 1º',
lei(('Art. 171 -', '§ 2º - Nas mesmas penas')),
'**Vantagem ilícita + prejuízo alheio**, obtidos **induzindo ou mantendo em erro** por artifício, ardil ou outra fraude. Pena de **1 a 5 anos e multa**. É **material**: exige a vantagem e o prejuízo. No **furto mediante fraude** o engano **distrai** a vítima e o agente **subtrai**; no estelionato a própria vítima, enganada, **entrega**. Fraude incapaz de enganar qualquer pessoa leva a **crime impossível**. **Súmula 17** do STJ: o **falso que se esgota no estelionato** é absorvido. Máquinas de jogo **programadas para lesar** apostadores indiscriminados: **crime contra a economia popular**. Primário e pequeno prejuízo: **privilégio** (§ 1º).',
['Pena: 1 a 5 anos e multa.', 'Material: vantagem e prejuízo.', 'Vítima entrega: estelionato.', 'Falso exaurido é absorvido (Súmula 17).', 'Admite privilégio.'],
'Se a vítima entrega, é estelionato; se o agente tira, é furto.',
['Inverter furto mediante fraude e estelionato.', 'Somar falso e estelionato quando o falso se esgotou.', 'Tratar máquina viciada como estelionato comum.'],
[
 qc('Q329589', 'E', 'O item inverteu os conceitos: no furto mediante fraude o engano reduz a vigilância; no estelionato a vítima entrega voluntariamente.', 'CP, arts. 155, § 4º, II, e 171', PRF + '2013', corta='70 a 74.'),
 qc('Q4228467', 'E', 'A contribuinte, enganada, entregou o dinheiro: estelionato.', 'CP, art. 171', C_ + 'Prefeitura de Porto Velho-RO · Assistente de Arrecadação · 2026'),
 apx(36, 'A vítima entregou as chaves, enganada pelo falso manobrista: estelionato.', 'CP, art. 171'),
 apx(37, 'Paulo mentiu que ainda era funcionário e recebeu o donativo entregue por erro: estelionato.', 'CP, art. 171'),
 apx(38, 'A falsificação da folha de cheque serviu apenas ao golpe e é absorvida.', 'CP, art. 171; Súmula 17 do STJ'),
 apx(39, 'É a Súmula 17, que pressupõe o falso exaurido no estelionato, ponto que o enunciado não detalha.', 'Súmula 17 do STJ'),
 apx(40, 'O cheque falsificado esgotou sua utilidade na compra: responde apenas por estelionato.', 'CP, art. 171; Súmula 17 do STJ'),
 qc('Q1205986', 'E', 'Máquinas programadas para lesar um número indeterminado de apostadores configuram crime contra a economia popular, e não estelionato.', 'Lei nº 1.521/1951, art. 2º, IX', PRF + '2004'),
]))

B.append(bloco(
'Estelionato: modalidades, fraude eletrônica, aumentos e ação penal', 'alta', 'CP, art. 171, §§ 2º a 5º',
lei(('VII – cede', '§ 2º-B'), ('§ 3º - A pena aumenta-se de um terço', 'Art. 171-A')),
'O **§ 2º** equipara, entre outros: vender **coisa alheia como própria**; **fraude para receber seguro**; **cheque sem fundos** (exige fraude, Súmula 246 do STF) e, desde 2026, ceder **conta laranja** (VII). **Fraude eletrônica** (§ 2º-A): **4 a 8 anos**, com aumento se o servidor está fora do país. **+ 1/3** contra entidade de direito público, economia popular, assistência social ou beneficência (**Súmula 24** do STJ: vale para o INSS). **+ 1/3 até o dobro** contra **idoso ou vulnerável**. **Ação penal**: a **Lei nº 15.397/2026 revogou o § 5º**, e o estelionato voltou a ser de **ação pública incondicionada**, ressalvado o art. 182; para fatos **anteriores**, a mudança, por ser prejudicial ao acusado, não retroage. O art. 171-A pune a fraude com **ativos virtuais** e valores mobiliários (4 a 8 anos). No **estelionato previdenciário**, o saque de benefício após a morte repete o crime a cada saque, em continuidade.',
['Conta laranja virou modalidade (2026).', 'Fraude eletrônica: 4 a 8 anos.', 'INSS: + 1/3.', 'Idoso ou vulnerável: + 1/3 ao dobro.', 'Ação pública incondicionada desde a Lei 15.397/2026.'],
'Representação no estelionato ficou no passado, para fatos novos.',
['Responder que o estelionato ainda depende de representação para fatos atuais.', 'Extinguir a punibilidade do estelionato só pela devolução.', 'Esquecer o aumento contra entidade pública.'],
[
 apx(41, 'Ocultar coisa própria para receber o seguro é a modalidade do § 2º, V.', 'CP, art. 171, § 2º, V'),
 apx(42, 'O aumento de um terço do § 3º alcança o cheque sem fundos contra entidade de direito público.', 'CP, art. 171, §§ 2º, VI, e 3º'),
 apx(44, 'Quem saca o benefício após a morte do titular obtém nova vantagem a cada saque: não é crime permanente único, e admite continuidade delitiva.', 'CP, arts. 71 e 171, § 3º'),
 apx(45, 'Só o item I está certo: não há insignificância contra a administração; os saques formam continuidade, não concurso material; e a devolução não extingue a punibilidade.', 'CP, arts. 16, 71 e 171, § 3º'),
 qc('Q1964864', 'C', 'O INSS é entidade de direito público.', 'CP, art. 171, § 3º; Súmula 24 do STJ', C_ + 'MPC-SC · Procurador de Contas · 2022'),
 ce('Para fatos praticados após a Lei nº 15.397/2026, a ação penal no estelionato contra pessoa maior e capaz, sem relação de parentesco com o agente, continua condicionada à representação.', 'E', 'O § 5º do art. 171 foi revogado: a ação é pública incondicionada.', 'CP, arts. 100 e 171; Lei nº 15.397/2026, art. 3º'),
 ce('Ceder gratuitamente conta bancária para que nela transitem recursos destinados a financiar atividade criminosa é conduta equiparada ao estelionato.', 'C', 'É a cessão de conta laranja, que alcança a cessão gratuita ou onerosa.', 'CP, art. 171, § 2º, VII'),
]))

B.append(bloco(
'Receptação', 'alta', 'CP, arts. 180 e 180-A',
lei(('Art. 180 -', 'CAPÍTULO VIII')),
'Adquirir, receber, transportar, conduzir ou ocultar **produto de crime** que **sabe** ser tal: **2 a 6 anos e multa** (Lei nº 15.397/2026). **Qualificada** (§ 1º), no **exercício de atividade comercial ou industrial**, inclusive clandestina ou em casa, com o que **deve saber** ser produto de crime: **3 a 8 anos**. **Culposa** (§ 3º): a natureza, o preço desproporcional ou quem oferece deveriam levantar suspeita. É punível **mesmo sem se conhecer ou punir o autor do crime anterior** (§ 4º). A **Lei nº 15.358/2026 revogou o § 5º**: acabaram, para fatos novos, o perdão judicial da culposa e o privilégio da dolosa. Pena em **dobro** para bens públicos e de concessionárias (§ 6º, sobre o caput) e para fios, cabos e cargas ferroviárias (§ 7º). Organização ultraviolenta: **+ 2/3**. **Receptação de animal** (180-A), para produção ou comércio: **3 a 8 anos**. Quem participou do crime anterior não responde pela receptação da mesma coisa.',
['Dolosa: 2 a 6 anos.', 'Comercial: 3 a 8 anos, “deve saber”.', 'Independe de punir o crime anterior.', '§ 5º revogado em 2026.', 'Animal para produção ou comércio: art. 180-A.'],
'Sabia: simples. Comerciante que devia saber: qualificada. Devia desconfiar: culposa.',
['Exigir que o autor do crime anterior seja conhecido.', 'Chamar a receptação comercial de simples.', 'Aplicar perdão judicial na culposa a fato atual.'],
[
 qc('Q1620179', 'E', 'A receptação é punível ainda que desconhecido o autor do crime antecedente.', 'CP, art. 180, § 4º', CFP + '2015 · 3ª turma, 1ª prova'),
 qc('Q1617197', 'E', 'Pamela comprou pelo preço de mercado e não sabia da clonagem; não há, pelos dados, motivo para presumir a origem criminosa. A conclusão de receptação culposa cumulada com os demais crimes não se sustenta.', 'CP, art. 180, § 3º', CFP + '2019 · 1ª prova'),
 qc('Q3408810', 'C', 'Usar no próprio negócio coisa que sabe ser produto de crime é receptação qualificada: quem sabe, com mais razão, está abrangido pelo “deve saber”.', 'CP, art. 180, § 1º', C_ + 'STM · Técnico Judiciário · Agente de Polícia Judicial · 2025'),
 qc('Q2375537', 'E', 'No exercício de atividade comercial ou industrial, a receptação é a qualificada do § 1º.', 'CP, art. 180, § 1º', C_ + 'CGE-RJ · Auditor do Estado · 2024'),
 apx(46, 'O § 4º torna a receptação punível mesmo com autor desconhecido ou isento de pena (I e II erradas); o § 6º dobra a pena do caput para bem da União.', 'CP, art. 180, §§ 4º e 6º'),
 apx(47, 'O preço de um décimo do valor deveria gerar suspeita: receptação culposa.', 'CP, art. 180, § 3º'),
]))

B.append(bloco(
'Imunidades e disposições gerais', 'alta', 'CP, arts. 181 a 183-A',
lei(('Art. 181 -', 'TÍTULO III')).replace(' CAPÍTULO VIII DISPOSIÇÕES GERAIS', ''),
'**Isenção de pena** (art. 181) nos crimes patrimoniais contra **cônjuge** na constância da sociedade conjugal ou contra **ascendente ou descendente**, inclusive por adoção. **Representação** (art. 182) contra cônjuge **separado**, **irmão**, ou **tio/sobrinho com quem o agente coabita**. As duas regras **não valem** (art. 183): no **roubo**, na **extorsão** ou com **violência ou grave ameaça**; para o **estranho** que participa; e quando a vítima tem **60 anos ou mais**. O **art. 183-A** aumenta de **1/3 até o dobro** as penas dos crimes patrimoniais contra **instituições financeiras** e prestadores de segurança privada.',
['Cônjuge, ascendente e descendente: isenção.', 'Separado, irmão, tio ou sobrinho coabitante: representação.', 'Violência ou grave ameaça afasta tudo.', 'Estranho não aproveita.', 'Vítima com 60 anos ou mais: sem imunidade.'],
'Linha reta isenta; lado pede representação; violência e 60+ derrubam.',
['Estender a isenção a irmão.', 'Aplicar imunidade em roubo contra o pai.', 'Esquecer que o coautor estranho responde.'],
[
 apx(43, 'A idade já aumenta o estelionato de forma específica, sem agravar de novo. A figura do semovente é qualificadora, e a vítima idosa afasta a isenção. A prova é anterior às mudanças de 2026.', 'CP, arts. 61, II, “h”, 155, § 6º, 171, § 4º, e 183, III'),
 apx(48, 'A mãe, de 50 anos, entregou a procuração enganada. A filha adotiva é descendente e fica isenta de pena.', 'CP, arts. 171, 181, II, e 183, III'),
 apx(49, 'Contra o pai de 58 anos há isenção. Contra o tio de 61 anos não há imunidade nem exigência de representação: um furto, de ação pública.', 'CP, arts. 181, II, 182, III, e 183, III'),
 qc('Q2476394', 'C', 'O furto qualificado não envolve violência à pessoa: há isenção contra o pai com menos de 60 anos.', 'CP, arts. 181, II, e 183, I e III', C_ + 'DPE-AC · Defensor Público · 2024'),
 qc('Q2059107', 'A', 'Contra irmão, procede-se mediante representação. Roubo e extorsão afastam as regras, o tio com 62 anos também, e entre cônjuges há isenção.', 'CP, arts. 181 a 183', C_ + 'DPE-RO · Defensor Público Substituto · 2023'),
]))

# PRF primeiro, inéditas por último
for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if 'PRF ·' in q['fonte']['texto'] else 1))

radar = {'baseadoEm': 'Questões da apostila e provas reais da Cebraspe, com a PRF em primeiro lugar, atualizadas pelas Leis nº 15.358, 15.397 e 15.517/2026.',
 'peso': 'Muito alto: é o grupo de crimes que mais aparece nas provas policiais.',
 'pegadinhasClassicas': ['Furto mediante fraude x estelionato.', 'Roubo x extorsão.', 'Latrocínio com morte e sem subtração é consumado.', 'Penas de furto, roubo, estelionato e receptação mudaram em 2026.', 'Imunidade não vale com violência nem contra pessoa de 60 anos ou mais.']}

grava_aula(10, 'Crimes contra o patrimônio',
 'Furto, roubo, latrocínio, extorsão, dano, apropriação indébita, estelionato, receptação e imunidades, com as leis de 2026.',
 'Edital PRF 2021, Direito Penal, item 6 (crimes contra o patrimônio)', 200, radar, B)

C = [
 ('furto', 1, 'Quando o furto se consuma?', 'Com a inversão da posse, ainda que breve e com perseguição (STJ, Tema 934).'),
 ('furto', 1, 'Pena do furto simples desde a Lei 15.397/2026?', 'Reclusão de 1 a 6 anos e multa.'),
 ('furto', 2, 'Aumento do repouso noturno?', 'Metade; não incide no furto qualificado (Tema 1087).'),
 ('furto', 2, 'Requisitos do furto privilegiado?', 'Primariedade e pequeno valor da coisa.'),
 ('furto', 3, 'O que diz a Súmula 442 do STJ?', 'Não se aplica ao furto qualificado pelo concurso a majorante do roubo.'),
 ('furto', 4, 'Furto de explosivo é hediondo?', 'Não. Hediondo é o furto com emprego de explosivo (§ 4º-A).'),
 ('furto', 4, 'Pena do furto de celular (2026)?', '4 a 10 anos e multa.'),
 ('roubo', 5, 'Diferença entre roubo próprio e impróprio?', 'No impróprio a violência vem logo depois da subtração, para garantir a coisa ou a impunidade.'),
 ('roubo', 5, 'Pena do roubo simples desde 2026?', '6 a 10 anos e multa.'),
 ('roubo', 6, 'Aumento por arma de fogo?', '2/3; dobro do caput se de uso restrito ou proibido.'),
 ('roubo', 6, 'Arma de brinquedo majora o roubo?', 'Não, mas configura grave ameaça.'),
 ('roubo', 7, 'Pena do latrocínio?', '24 a 30 anos e multa.'),
 ('roubo', 7, 'Morte sem subtração?', 'Latrocínio consumado (Súmula 610 do STF).'),
 ('extorsao', 8, 'Extorsão exige a vantagem para consumar?', 'Não (Súmula 96 do STJ).'),
 ('extorsao', 8, 'O que é extorsão indireta?', 'Exigir ou receber, como garantia de dívida, documento que pode gerar processo criminal.'),
 ('extorsao', 9, 'Qualificadoras do § 1º do art. 159?', 'Mais de 24 horas, menor de 18 ou maior de 60, bando ou quadrilha.'),
 ('danoaprop', 10, 'Existe dano culposo no Código Penal?', 'Não.'),
 ('danoaprop', 10, 'Ação penal no dano simples?', 'Privada, mediante queixa.'),
 ('danoaprop', 11, 'Quando nasce o dolo na apropriação indébita?', 'Depois de obtida a posse legítima.'),
 ('danoaprop', 12, 'Pagamento antes da ação fiscal no art. 168-A?', 'Com declaração e confissão, extingue a punibilidade.'),
 ('estelio', 13, 'Furto mediante fraude x estelionato?', 'No furto o agente subtrai; no estelionato a vítima entrega.'),
 ('estelio', 13, 'Súmula 17 do STJ?', 'O falso que se exaure no estelionato é por ele absorvido.'),
 ('estelio', 14, 'Ação penal no estelionato após a Lei 15.397/2026?', 'Pública incondicionada, ressalvado o art. 182.'),
 ('estelio', 14, 'Pena da fraude eletrônica?', '4 a 8 anos e multa.'),
 ('recept', 15, 'Pena da receptação simples dolosa (2026)?', '2 a 6 anos e multa.'),
 ('recept', 15, 'Receptação depende de punir o crime anterior?', 'Não.'),
 ('recept', 16, 'Contra quem há isenção de pena?', 'Cônjuge na constância do casamento, ascendente ou descendente.'),
 ('recept', 16, 'Quando as imunidades não se aplicam?', 'Violência ou grave ameaça, estranho participante e vítima com 60 anos ou mais.'),
]
CARTOES = [(t, 10, b, p, r) for t, b, p, r in C]
TEMAS = [('furto', 'Furto'), ('roubo', 'Roubo e latrocínio'), ('extorsao', 'Extorsão'), ('danoaprop', 'Dano e apropriação'), ('estelio', 'Estelionato'), ('recept', 'Receptação e imunidades')]
