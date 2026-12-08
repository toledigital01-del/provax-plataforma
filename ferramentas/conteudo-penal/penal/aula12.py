import sys, json, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import *
from aula04 import ap
from fontes12 import questao, trecho

M = json.load(open(pathlib.Path(__file__).parent.parent / 'penal-m12.json', encoding='utf-8'))


def apx(i, comentario, disp, fonte=None):
    """Questão da apostila mantendo a banca impressa nela (nem todas são Cebraspe)."""
    q = M[i]
    q = {**q, 'gab': q['gab'].replace('Gabarito oficial:', 'Gabarito:')}
    if not q['alts']:
        q['gab'] = q['gab'].upper().replace('GABARITO:', 'Gabarito:').replace('CORRETO', 'CERTO')
    r = ap(q, comentario, disp)
    r['gabarito'] = r['gabarito'].strip()[0]
    banca = q['src'].split('—')[0].strip()
    if fonte:
        r['fonte']['texto'] = fonte
    elif not banca.upper().startswith('CESPE'):
        r['fonte']['texto'] = r['fonte']['texto'].replace('CESPE/Cebraspe', banca, 1)
    return r


C_ = 'CESPE/Cebraspe · '


def qc(qid, gab, comentario, disp, fonte, corta=None):
    """Questão Cebraspe lida da página salva (gabarito oficial mostrado na página)."""
    stem, ops = questao(qid)
    if corta:
        stem = stem.split(corta, 1)[1].strip()
    if ops:
        return me(stem, ops, gab, comentario, disp, fonte)
    return ce(stem, gab, comentario, disp, fonte)


def lei(*partes):
    t = chr(10).join(trecho(a, b) for a, b in partes)
    t = t.replace('> ', '').replace('>', '')
    t = t.replace(',' + chr(10) + '§ 3º, aumentada', ', § 3º, aumentada')
    t = re.sub(r'; \($', ';', t, flags=re.M)
    # tira a rubrica (nome do crime) que o Planalto cola no fim da linha anterior
    t = re.sub(r'(?m)(?<=[.:;]) [A-ZÁÉÍÓÚÇ][^.:;\n]*$', '', t)
    t = re.sub(r'(?m)^Art\. (279|281)\b.*$', '', t)
    t = re.sub(r'\[([^\]]*)\]', r'\1', t)
    t = re.sub(r'\n\s*\n', chr(10), t)
    return t.strip()


B = []

# 1 ------------------------------------------------------------------------
B.append(bloco(
'Incêndio (art. 250)', 'alta', 'CP, art. 250',
lei(('Art. 250', 'Art. 251')),
'Os crimes contra a **incolumidade pública** (arts. 250 a 285) protegem a **segurança de todos**, e não de uma pessoa certa. Por isso a vítima é a **coletividade** (crime **vago**) e o centro do tipo é o **perigo comum**, que atinge um número **indeterminado** de pessoas ou bens. O **incêndio** é causar fogo **expondo a perigo** a vida, a integridade física ou o patrimônio **de outrem**. É crime de **perigo concreto**: precisa provar que o fogo criou risco real; fogo numa casa em ruínas, isolada e vazia, sem risco para ninguém, não é incêndio do art. 250 (pode ser dano). Queimar **bem próprio** também é crime, se o fogo expõe outras pessoas ou bens a perigo. Basta o **dolo de perigo**: não se exige finalidade especial. A **vantagem pecuniária** (como receber o seguro) e o **lugar** do fogo (casa habitada, edifício público, transporte coletivo, fábrica, oficina, depósito de combustível, lavoura, mata) **aumentam a pena de um terço**. Há forma **culposa** (§ 2º). Pena: **3 a 6 anos e multa**.',
['Perigo comum: vítima é a coletividade.', 'Incêndio: perigo concreto, 3 a 6 anos e multa.', 'Bem próprio também, se expõe outros a perigo.', 'Vantagem pecuniária ou lugar especial: + 1/3.', 'Tem forma culposa: 6 meses a 2 anos.'],
'Fogo sem perigo para ninguém não é incêndio; fogo com perigo, mesmo no que é seu, é.',
['Exigir finalidade de lucro ou de causar dano para haver incêndio.', 'Achar que pôr fogo no próprio bem nunca é crime.', 'Dizer que o incêndio não tem forma culposa.'],
[
 apx(0, 'É o art. 250, § 1º, II, “e”: incêndio em estaleiro, fábrica ou oficina aumenta a pena de um terço. Explosivos, violência doméstica, canteiro de obras e motivo fútil não estão nessa lista.', 'CP, art. 250, § 1º, II, “e”'),
 qc('Q3583099', 'C', 'O fogo começou no galpão de Rogério, mas se espalhou e pôs em perigo vidas e bens de vizinhos. O incêndio pune o perigo para outras pessoas; queimar o que é seu não afasta o crime quando há esse perigo.', 'CP, art. 250', C_ + 'TJ-PA · Oficial de Justiça Avaliador · 2025'),
 qc('Q3407469', 'E', 'Basta causar o incêndio com dolo de perigo. A intenção de obter vantagem pecuniária não é elementar: é causa de aumento (§ 1º, I).', 'CP, art. 250, caput e § 1º, I', C_ + 'STM · Analista Judiciário · Área Judiciária · 2025'),
 qc('Q874035', 'C', 'Os dois têm forma culposa: incêndio no art. 250, § 2º, e desabamento no art. 256, parágrafo único.', 'CP, arts. 250, § 2º, e 256, parágrafo único', C_ + 'ABIN · Agente de Inteligência · 2018'),
 ce('O incêndio é crime de perigo concreto: é preciso que o fogo exponha a perigo a vida, a integridade física ou o patrimônio de outrem.', 'C', 'O próprio tipo exige “expondo a perigo”. Sem perigo real para outras pessoas ou bens, não há incêndio.', 'CP, art. 250'),
 ce('Quem põe fogo em lavoura alheia, expondo a perigo o patrimônio de outrem, tem a pena aumentada de um terço.', 'C', 'Lavoura, pastagem, mata ou floresta estão no § 1º, II, “h”.', 'CP, art. 250, § 1º, II, “h”'),
 ce('Nos crimes contra a incolumidade pública, o sujeito passivo é sempre uma pessoa determinada.', 'E', 'O bem protegido é a segurança de todos. O sujeito passivo é a coletividade, e o perigo atinge número indeterminado de pessoas.', 'CP, Título VIII'),
]))

# 2 ------------------------------------------------------------------------
B.append(bloco(
'Explosão, gás tóxico e explosivos sem licença (arts. 251 a 253)', 'media', 'CP, arts. 251 a 253',
lei(('Art. 251', 'Art. 254')),
'**Explosão** é expor a perigo a vida, a integridade física ou o patrimônio de outrem mediante **explosão**, **arremesso** ou **simples colocação** de **dinamite** ou substância de efeitos análogos: **3 a 6 anos e multa**. Se a substância **não é dinamite** nem de efeito análogo, a pena é **menor**: **1 a 4 anos** (§ 1º). Os aumentos do incêndio valem aqui (§ 2º), e há forma **culposa** (§ 3º). Como no incêndio, é crime de **perigo**, e não de dano: protege a segurança coletiva. O **uso de gás tóxico ou asfixiante** que expõe outros a perigo é o art. 252 (1 a 4 anos), também com forma culposa. O art. 253 vai antes do perigo: **fabricar, fornecer, adquirir, possuir ou transportar**, **sem licença**, substância ou engenho explosivo, gás tóxico ou asfixiante ou material para fabricá-los. É crime de **perigo abstrato**: não precisa montar o artefato nem chegar perto de explodir. Atenção: **artefato** explosivo ou incendiário sem autorização cai no **Estatuto do Desarmamento** (Lei nº 10.826/2003, art. 16), que é lei especial.',
['Explosão com dinamite: 3 a 6 anos e multa.', 'Outra substância: 1 a 4 anos (§ 1º).', 'Gás tóxico ou asfixiante: art. 252.', 'Ter explosivo sem licença: art. 253, perigo abstrato.', 'Todos protegem a segurança coletiva (perigo, não dano).'],
'Dinamite pesa mais; sem licença já é crime.',
['Chamar a explosão de crime de dano.', 'Achar que adquirir explosivo sem licença é ato preparatório impune.', 'Esquecer que a explosão tem forma culposa.'],
[
 apx(2, 'A explosão veio de falta de manutenção (imprudência), e houve perigo para outros. É explosão culposa, prevista no art. 251, § 3º.', 'CP, art. 251, § 3º'),
 qc('Q41105', 'A', 'É o § 1º do art. 251: se a substância não é dinamite nem de efeito análogo, a pena cai para 1 a 4 anos. O incêndio culposo é punido; o incêndio se consuma com o perigo, sem lesão; e a inundação exige perigo.', 'CP, arts. 250, 251, § 1º, e 254', C_ + 'MPE-SE · Promotor de Justiça · 2010'),
 qc('Q874031', 'E', 'A explosão é crime de perigo comum: protege a incolumidade pública, e não só bens materiais. Não é crime de dano.', 'CP, art. 251', C_ + 'ABIN · Agente de Inteligência · 2018'),
 qc('Q41751', 'C', 'Arremessar dinamite expondo a perigo a vida de pessoas é explosão (art. 251), e esse crime tem forma culposa (§ 3º).', 'CP, art. 251, caput e § 3º', C_ + 'ABIN · Agente de Inteligência · 2008'),
 qc('Q874397', 'E', 'Adquirir substância explosiva sem licença já é o crime do art. 253, de perigo abstrato. Não é preciso montar o artefato.', 'CP, art. 253', C_ + 'ABIN · Oficial de Inteligência · Área 1 · 2018'),
 ce('Expor a perigo a integridade física de outras pessoas usando gás asfixiante é crime previsto no Código Penal, inclusive na forma culposa.', 'C', 'É o art. 252, que tem modalidade culposa no parágrafo único.', 'CP, art. 252'),
 ce('Na explosão, a simples colocação do engenho de dinamite, expondo a perigo a vida de outrem, já pode configurar o crime.', 'C', 'O art. 251 fala em explosão, arremesso ou simples colocação do engenho.', 'CP, art. 251'),
]))

# 3 ------------------------------------------------------------------------
B.append(bloco(
'Inundação, desabamento e outros perigos comuns (arts. 254 a 257 e 259)', 'baixa', 'CP, arts. 254 a 257 e 259',
lei(('Art. 254', 'Art. 258'), ('Art. 259', 'Art. 260')),
'**Inundação** é causar alagamento expondo a perigo vida, integridade ou patrimônio de outrem: **3 a 6 anos** se dolosa, **6 meses a 2 anos** se culposa, no **próprio caput**. **Perigo de inundação** (art. 255) é remover, destruir ou inutilizar **obstáculo ou obra que impede inundação** (um dique, uma barragem), criando o perigo, mesmo **sem** haver inundação. **Desabamento ou desmoronamento** (art. 256) é fazer cair construção ou terra expondo outros a perigo, com forma culposa. O art. 257 pune quem, **durante incêndio, inundação, naufrágio ou outra calamidade**, **subtrai, esconde ou inutiliza** material de socorro ou salvamento, ou **impede ou dificulta** esse serviço: **2 a 5 anos e multa**. A **difusão de doença ou praga** (art. 259) protege floresta, plantação e **animais de utilidade econômica**; não é epidemia, que atinge pessoas. Boa parte da doutrina entende que o art. 259 foi alcançado pelo **art. 61 da Lei nº 9.605/1998** (crimes ambientais).',
['Inundação dolosa 3 a 6; culposa 6 meses a 2 anos.', 'Perigo de inundação: mexer na obra que impede a inundação.', 'Desabamento: tem forma culposa.', 'Art. 257: atrapalhar o socorro na calamidade.', 'Doença ou praga em plantas e animais: art. 259, não epidemia.'],
'Dique destruído sem alagar: perigo de inundação; alagou: inundação.',
['Achar que o perigo de inundação exige a inundação.', 'Tratar praga em plantação como epidemia.', 'Dizer que o desabamento só existe na forma dolosa.'],
[
 ce('Quem destrói dique que protege uma cidade contra cheias, expondo moradores a perigo, comete crime ainda que a água não chegue a invadir a cidade.', 'C', 'É o perigo de inundação do art. 255: basta destruir a obra e criar o perigo.', 'CP, art. 255'),
 ce('A inundação culposa não é punida pelo Código Penal.', 'E', 'O próprio art. 254 traz a pena da forma culposa: detenção de 6 meses a 2 anos.', 'CP, art. 254'),
 ce('Durante um incêndio, esconder o extintor e a mangueira do prédio para atrapalhar o combate ao fogo é crime previsto no Código Penal.', 'C', 'É o art. 257: ocultar material de combate ao perigo por ocasião de incêndio.', 'CP, art. 257'),
 ce('Difundir praga que pode destruir uma plantação configura o crime de epidemia.', 'E', 'Epidemia é propagar germes que atingem pessoas. Praga em plantação é o art. 259 (ou a lei ambiental).', 'CP, arts. 259 e 267'),
 ce('O desabamento de construção causado por culpa, expondo a perigo a vida de pessoas, é crime.', 'C', 'O art. 256 tem forma culposa no parágrafo único: detenção de 6 meses a 1 ano.', 'CP, art. 256, parágrafo único'),
]))

# 4 ------------------------------------------------------------------------
B.append(bloco(
'Lesão ou morte nos crimes de perigo comum (arts. 258, 263 e 285)', 'alta', 'CP, arts. 258, 263 e 285',
lei(('Art. 258', 'Art. 259')),
'Quando um crime de perigo comum **resulta em lesão ou morte**, o agente **não** responde por homicídio ou lesão em concurso: aplica-se o **art. 258**, que trata o resultado como **qualificadora** do próprio crime de perigo. Na forma **dolosa**: **lesão grave** aumenta a pena **de metade**; **morte**, a pena é aplicada **em dobro**. Na forma **culposa**: **lesão corporal** (qualquer uma) aumenta **de metade**; **morte**, aplica-se a pena do **homicídio culposo aumentada de um terço**. O resultado é **preterdoloso**: o agente quis o perigo, não a morte. Se quis matar, usa o fogo ou a explosão como meio e responde por **homicídio qualificado** (art. 121, § 2º, III). O art. 258 vale para os crimes de perigo comum (arts. 250 a 259), para os crimes contra a segurança dos transportes **quando há desastre ou sinistro** (art. 263) e para os crimes contra a **saúde pública**, **menos a epidemia**, que tem regra própria (art. 285).',
['Doloso com lesão grave: + metade.', 'Doloso com morte: pena em dobro.', 'Culposo com lesão: + metade; com morte: homicídio culposo + 1/3.', 'Vale para transportes (art. 263) e saúde pública (art. 285).', 'Epidemia tem regra própria (art. 267, §§ 1º e 2º).'],
'Grave = metade; morte = dobro (no doloso).',
['Somar homicídio ao crime de perigo quando a morte não foi querida.', 'Aplicar o art. 258 à epidemia.', 'Exigir lesão grave para aumentar a pena na forma culposa.'],
[
 apx(1, 'É o art. 258: os crimes de perigo comum têm formas qualificadas pelo resultado (lesão grave ou morte). O incêndio é de perigo concreto; esses crimes admitem tentativa e, em boa parte, forma culposa; e basta o dolo de perigo.', 'CP, art. 258'),
 apx(3, 'Caio causou inundação dolosa (art. 254). As mortes que resultaram dela, sem que ele as quisesse, aplicam o art. 258: a pena é aplicada em dobro. Não se soma homicídio.', 'CP, arts. 254 e 258'),
 ce('Se do incêndio doloso resulta a morte de uma pessoa que o agente não quis matar, a pena do incêndio é aplicada em dobro.', 'C', 'É a regra do art. 258 para o crime doloso de perigo comum com resultado morte.', 'CP, arts. 250 e 258'),
 ce('Se do incêndio culposo resulta morte, aplica-se a pena do homicídio culposo aumentada de um terço.', 'C', 'É a segunda parte do art. 258, para a forma culposa.', 'CP, art. 258'),
 ce('O art. 258 do Código Penal se aplica a todos os crimes contra a saúde pública, inclusive à epidemia.', 'E', 'O art. 285 manda aplicar o art. 258 aos crimes contra a saúde pública, salvo a epidemia (art. 267), que tem aumentos próprios.', 'CP, arts. 267 e 285'),
 ce('Quem põe fogo na casa da vítima com a intenção de matá-la responde por homicídio qualificado pelo emprego de fogo, e não pelo art. 258.', 'C', 'Quando a morte é querida, o fogo é meio do homicídio (art. 121, § 2º, III). O art. 258 é para o resultado não querido.', 'CP, arts. 121, § 2º, III, e 258'),
]))

# 5 ------------------------------------------------------------------------
B.append(bloco(
'Segurança dos meios de transporte (arts. 260 a 263)', 'media', 'CP, arts. 260 a 263',
lei(('Art. 260', 'Art. 264')),
'O **perigo de desastre ferroviário** (art. 260) é impedir ou perturbar serviço de **estrada de ferro** destruindo ou danificando a linha ou o material, pondo **obstáculo na linha**, dando **falso aviso** sobre o movimento dos trens ou praticando outro ato de que possa resultar desastre: **2 a 5 anos e multa**. Se **resulta desastre**, **4 a 12 anos** (§ 1º); com culpa e desastre, **6 meses a 2 anos**. Para a lei, **estrada de ferro** é qualquer via em que circulem veículos de **tração mecânica em trilhos ou por cabo aéreo** (metrô, bonde, teleférico). O art. 261 protege **embarcação e aeronave** (própria ou alheia) e a navegação marítima, fluvial ou aérea; se há **naufrágio, submersão, encalhe** ou **queda ou destruição da aeronave**, 4 a 12 anos; com **fim de lucro**, também multa. O art. 262 protege **outro meio de transporte público** (o ônibus, por exemplo), com formas **dolosa** e **culposa**. Se do desastre resulta lesão ou morte, aplica-se o **art. 258** (art. 263).',
['Ferrovia: art. 260; com desastre, 4 a 12 anos.', 'Estrada de ferro inclui trilhos e cabo aéreo.', 'Embarcação ou aeronave: art. 261.', 'Outro transporte público: art. 262, doloso ou culposo.', 'Lesão ou morte no desastre: art. 258 (art. 263).'],
'Trilho ou cabo: 260; água ou ar: 261; o resto público: 262.',
['Enquadrar destruição de linha férrea no art. 262.', 'Achar que o art. 262 protege transporte particular.', 'Excluir o teleférico da “estrada de ferro”.'],
[
 apx(4, 'O art. 262 tem forma dolosa (caput e § 1º) e forma culposa quando ocorre desastre (§ 2º). Ele não cuida de transporte marítimo ou aéreo (é o art. 261) e exige transporte público.', 'CP, arts. 261 e 262'),
 qc('Q2958478', 'E', 'Destruir linha férrea e provocar desastre é o crime do art. 260, na forma do § 1º (desastre ferroviário), e não o atentado contra a segurança de outro meio de transporte.', 'CP, art. 260, § 1º', C_ + 'ABIN · Oficial de Inteligência · 2008'),
 ce('Para o Código Penal, estrada de ferro abrange a via em que circulam veículos de tração mecânica por meio de cabo aéreo.', 'C', 'É a definição do § 3º do art. 260.', 'CP, art. 260, § 3º'),
 ce('Expor a perigo aeronave própria não é crime, pois ninguém pode ser punido por arriscar o que é seu.', 'E', 'O art. 261 protege embarcação ou aeronave “própria ou alheia”: o perigo é para a coletividade.', 'CP, art. 261'),
 ce('Transmitir falso aviso sobre o movimento de trens, perturbando o serviço da ferrovia, é um dos modos de cometer o perigo de desastre ferroviário.', 'C', 'Está no art. 260, III.', 'CP, art. 260, III'),
]))

# 6 ------------------------------------------------------------------------
B.append(bloco(
'Arremesso de projétil e serviços de utilidade pública (arts. 264 a 266)', 'alta', 'CP, arts. 264 a 266',
lei(('Art. 264', 'CAPÍTULO III')),
'**Arremesso de projétil** (art. 264) é atirar pedra ou qualquer objeto contra **veículo em movimento** destinado ao **transporte público** por terra, água ou ar. Consuma-se com o **arremesso**, mesmo que não acerte ninguém (perigo abstrato). Se resulta **lesão**, 6 meses a 2 anos; se resulta **morte**, pena do **homicídio culposo aumentada de um terço**. Veículo **parado** ou **particular** fica fora desse tipo. O art. 265 pune quem **atenta contra a segurança ou o funcionamento** de serviço de **água, luz, força, calor** ou outro de **utilidade pública**: 1 a 5 anos e multa, com aumento de 1/3 até metade se o dano vem da **subtração de material essencial** (o furto de cabos, por exemplo). O art. 266 protege o serviço **telefônico e telegráfico** e, no § 1º, o serviço **telemático ou de informação de utilidade pública**. A **Lei nº 15.397/2026** endureceu esse crime: agora é **reclusão de 2 a 4 anos e multa**, e as penas dobram se o fato ocorre em **calamidade pública** ou mediante **subtração, dano ou destruição de equipamento de telecomunicações** (como torres e cabos).',
['Projétil em veículo público em movimento: crime com o arremesso.', 'Com morte: homicídio culposo + 1/3.', 'Água, luz, força, calor: art. 265.', 'Telefone e internet: art. 266, reclusão de 2 a 4 anos (Lei 15.397/2026).', 'Dobra em calamidade ou com dano a equipamento de telecom.'],
'Ônibus andando + pedra = crime, mesmo sem acertar ninguém.',
['Exigir lesão para o arremesso de projétil ser crime.', 'Aplicar o art. 264 a carro particular ou parado.', 'Citar a pena antiga (detenção) no art. 266.'],
[
 apx(5, 'O art. 264 se consuma com o arremesso contra o veículo público em movimento. Lesão ou morte só agravam a pena (parágrafo único); não são condição para haver crime.', 'CP, art. 264'),
 ce('Quem atira uma pedra contra ônibus de linha estacionado na garagem, sem passageiros, comete o crime do art. 264 do Código Penal.', 'E', 'O art. 264 exige veículo em movimento. O fato pode ser dano, mas não esse crime.', 'CP, art. 264'),
 ce('Se do arremesso de projétil contra trem em movimento resulta a morte de um passageiro, aplica-se a pena do homicídio culposo aumentada de um terço.', 'C', 'É o parágrafo único do art. 264.', 'CP, art. 264, parágrafo único'),
 ce('Depois da Lei nº 15.397/2026, interromper serviço telefônico é punido com reclusão de 2 a 4 anos e multa.', 'C', 'É a nova pena do art. 266.', 'CP, art. 266'),
 ce('A pena do art. 266 é aplicada em dobro se o serviço é interrompido mediante destruição de equipamento instalado em estrutura de telecomunicações.', 'C', 'É o § 2º, II, incluído pela Lei nº 15.397/2026.', 'CP, art. 266, § 2º, II'),
 ce('Furtar cabos essenciais ao fornecimento de energia, causando dano ao serviço, pode aumentar a pena do atentado contra serviço de utilidade pública.', 'C', 'O parágrafo único do art. 265 aumenta a pena de 1/3 até metade se o dano vem da subtração de material essencial.', 'CP, art. 265, parágrafo único'),
]))

# 7 ------------------------------------------------------------------------
B.append(bloco(
'Epidemia, medida sanitária e notificação de doença (arts. 267 a 269)', 'alta', 'CP, arts. 267 a 269',
lei(('Art. 267', 'Art. 270')),
'**Epidemia** (art. 267) é causar epidemia **propagando germes patogênicos** que atingem **pessoas**: **10 a 15 anos**; se resulta **morte**, a pena é aplicada **em dobro**, e essa forma é **crime hediondo** (Lei nº 8.072/1990). Há forma culposa (§ 2º). Germes que atingem só **plantas ou animais** não são epidemia. **Infração de medida sanitária preventiva** (art. 268) é **desobedecer determinação do poder público** feita para **impedir a introdução ou a propagação de doença contagiosa** (como uma quarentena): é **norma penal em branco**, porque o conteúdo vem do ato do poder público. A pena aumenta **um terço** se o agente é **funcionário da saúde pública** ou exerce a profissão de **médico, farmacêutico, dentista ou enfermeiro**. **Omissão de notificação de doença** (art. 269) é crime **próprio do médico** que deixa de avisar a autoridade sobre doença de **notificação compulsória**. É **omissivo próprio**: consuma-se com a omissão e **não admite tentativa**. Também é **norma penal em branco** (a lista de doenças vem de ato do Ministério da Saúde).',
['Epidemia: 10 a 15 anos; com morte, dobro e hediondo.', 'Só germes que atingem pessoas.', 'Art. 268: desobedecer medida sanitária; norma em branco.', '+ 1/3 para servidor da saúde, médico, farmacêutico, dentista, enfermeiro.', 'Art. 269: só o médico; omissivo próprio, sem tentativa.'],
'Epidemia com morte: dobro e hediondo.',
['Tratar a omissão de notificação como crime de qualquer profissional.', 'Admitir tentativa no art. 269.', 'Incluir “intenção de lucro” como aumento no art. 268.'],
[
 apx(6, 'A epidemia do art. 267 é a propagação de germes que atingem pessoas. Doença em plantas ou animais fica no art. 259 do Código Penal ou na lei ambiental.', 'CP, arts. 259 e 267'),
 apx(7, 'O parágrafo único do art. 268 aumenta a pena de um terço só para o funcionário da saúde pública e para quem exerce medicina, farmácia, odontologia ou enfermagem. Não há aumento por intenção de lucro.', 'CP, art. 268, parágrafo único'),
 apx(9, 'É norma penal em branco (depende da lista de doenças de notificação compulsória), mas não admite tentativa: é crime omissivo próprio, que se consuma no momento em que o médico deixa de notificar.', 'CP, art. 269', fonte='VUNESP · Pref. Piracicaba · Procurador Jurídico · 2023 · adaptada'),
 ce('A epidemia com resultado morte é crime hediondo.', 'C', 'Está na lista do art. 1º da Lei nº 8.072/1990.', 'CP, art. 267, § 1º; Lei nº 8.072/1990, art. 1º'),
 ce('O enfermeiro que deixa de comunicar à autoridade doença de notificação compulsória comete o crime de omissão de notificação de doença.', 'E', 'O art. 269 só fala no médico: é crime próprio. Outro profissional não comete esse crime.', 'CP, art. 269'),
 ce('Descumprir ordem do poder público que determina isolamento para impedir a propagação de doença contagiosa é crime previsto no Código Penal.', 'C', 'É a infração de medida sanitária preventiva do art. 268.', 'CP, art. 268'),
]))

# 8 ------------------------------------------------------------------------
B.append(bloco(
'Água, alimentos e substâncias nocivas (arts. 270 a 272 e 274 a 278)', 'media', 'CP, arts. 270 a 272 e 274 a 278',
lei(('Art. 270', 'Art. 273'), ('Art. 274', 'Art. 279')),
'**Envenenar** água potável, de uso **comum ou particular**, ou substância alimentícia ou medicinal destinada a consumo é o art. 270: **10 a 15 anos**, com forma culposa. Também responde quem **entrega a consumo** ou **tem em depósito** para distribuir a água ou a substância envenenada. **Corromper ou poluir** água potável, tornando-a imprópria ou nociva, é o art. 271 (2 a 5 anos). Não se exige intenção de atingir pessoa certa: a vítima é a coletividade. O art. 272 pune **falsificar, corromper, adulterar ou alterar alimento** destinado a consumo, tornando-o **nocivo à saúde** ou **reduzindo-lhe o valor nutritivo**: **4 a 8 anos e multa**. Vale também para **bebidas**, com ou sem álcool, e para quem **vende, expõe à venda ou tem em depósito** o produto. Há **forma culposa** (§ 2º). Os arts. 274 a 277 tratam de **processo ou substância proibida** no fabrico, **embalagem com falsa indicação** e **substância destinada à falsificação**. O art. 278 alcança **outras coisas nocivas à saúde**, mesmo que **não** sejam alimento ou remédio.',
['Envenenar água ou alimento: 10 a 15 anos.', 'Poluir água potável: 2 a 5 anos.', 'Adulterar alimento ou bebida: 4 a 8 anos e multa.', 'Art. 272 tem forma culposa.', 'Não precisa querer atingir pessoa certa.'],
'Alimento estragado de propósito ou por descuido: art. 272 (doloso ou culposo).',
['Exigir vítima determinada no envenenamento de água.', 'Achar que o art. 272 não alcança bebidas.', 'Dizer que a adulteração de alimento não tem forma culposa.'],
[
 apx(8, 'Não se exige intenção de atingir alguém em especial: são crimes de perigo contra a coletividade (crimes vagos).', 'CP, arts. 270 e 271', fonte='VUNESP · Pref. Piracicaba · Procurador Jurídico · 2023 · adaptada'),
 qc('Q424371', 'C', 'Reduzir o valor nutritivo do alimento está no art. 272, que tem forma culposa no § 2º.', 'CP, art. 272, § 2º', C_ + 'Câmara dos Deputados · Consultor Legislativo · Área XXII · 2014'),
 qc('Q1950478', 'D', 'O art. 272 tem forma culposa (§ 2º). O medicamento em desacordo com receita também é punido por culpa (art. 280); curandeirismo e charlatanismo seguem sendo crimes; não há exclusão de ilicitude por parentesco no art. 269; e o lucro, no art. 282, só acrescenta multa.', 'CP, arts. 269, 272, 280, 282, 283 e 284', C_ + 'POLITEC-RO · Perito Criminal · Área 2 · 2022'),
 ce('Adulterar refrigerante destinado a consumo, tornando-o nocivo à saúde, é crime do art. 272 do Código Penal.', 'C', 'O § 1º estende o art. 272 a bebidas, com ou sem teor alcoólico.', 'CP, art. 272, § 1º'),
 ce('Quem tem em depósito, para distribuir, água que sabe estar envenenada responde com a mesma pena de quem a envenenou.', 'C', 'É o § 1º do art. 270.', 'CP, art. 270, § 1º'),
 ce('Vender produto nocivo à saúde só é crime se ele for alimento ou remédio.', 'E', 'O art. 278 pune a coisa ou substância nociva à saúde ainda que não destinada à alimentação ou a fim medicinal.', 'CP, art. 278'),
]))

# 9 ------------------------------------------------------------------------
B.append(bloco(
'Medicamentos falsificados ou sem registro (arts. 273 e 280)', 'alta', 'CP, arts. 273 e 280',
lei(('Art. 273', 'Art. 274'), ('Art. 280', 'COMÉRCIO')),
'O art. 273 pune **falsificar, corromper, adulterar ou alterar** produto destinado a **fins terapêuticos ou medicinais**: **10 a 15 anos e multa**. O § 1º alcança quem **importa, vende, expõe à venda, tem em depósito ou distribui** esse produto. O § 1º-A amplia o objeto: **medicamentos, matérias-primas, insumos, cosméticos, saneantes** e produtos de **diagnóstico**. O § 1º-B equipara produtos **sem registro** na vigilância sanitária, **fora da fórmula** registrada, **sem qualidade**, com **valor terapêutico reduzido**, de **procedência ignorada** ou comprados de estabelecimento **sem licença**. Por isso vender no Brasil remédio **sem registro na Anvisa** é crime, **mesmo que registrado lá fora**. O crime é **hediondo** (Lei nº 8.072/1990). Atenção à pena: no **Tema 1003** (RE 979.962), o **STF** declarou **inconstitucional** a pena de 10 a 15 anos para o **§ 1º-B, I** (importar ou vender produto **sem registro**) e mandou usar a pena **original** do art. 273: **1 a 3 anos e multa**. O STF limitou essa tese ao inciso I. Há forma **culposa** (§ 2º). Já **fornecer remédio em desacordo com a receita** médica é o art. 280, com forma culposa.',
['Falsificar remédio: 10 a 15 anos e multa; hediondo.', 'Inclui cosméticos e saneantes (§ 1º-A).', 'Sem registro na Anvisa é crime, mesmo registrado no exterior.', 'STF, Tema 1003: § 1º-B, I volta a 1 a 3 anos e multa.', 'Remédio fora da receita: art. 280, doloso ou culposo.'],
'Sem registro = crime; a pena do inciso I é que o STF reduziu.',
['Achar que registro estrangeiro afasta o crime.', 'Dizer que o STF descriminalizou a venda de remédio sem registro.', 'Esquecer que cosmético e saneante entram no art. 273.'],
[
 qc('Q1634622', 'C', 'O § 1º-B, I do art. 273 exige registro no órgão de vigilância sanitária competente no Brasil. O registro em outro país não afasta o crime.', 'CP, art. 273, § 1º-B, I', C_ + 'PC-SE · Delegado de Polícia · Curso de Instrução · 2020'),
 ce('No Tema 1003, o STF descriminalizou a importação de medicamento sem registro sanitário.', 'E', 'O STF não tirou o crime: considerou desproporcional a pena de 10 a 15 anos para o § 1º-B, I e mandou aplicar a pena original, de 1 a 3 anos e multa.', 'CP, art. 273, § 1º-B, I; STF, Tema 1003'),
 ce('Cosméticos e saneantes estão entre os produtos protegidos pelo art. 273 do Código Penal.', 'C', 'O § 1º-A inclui medicamentos, matérias-primas, insumos farmacêuticos, cosméticos, saneantes e produtos de diagnóstico.', 'CP, art. 273, § 1º-A'),
 ce('A falsificação de produto destinado a fins terapêuticos ou medicinais é crime hediondo.', 'C', 'O art. 273, com seus parágrafos, está na lista do art. 1º da Lei nº 8.072/1990.', 'CP, art. 273; Lei nº 8.072/1990, art. 1º'),
 ce('O farmacêutico que, por descuido, entrega ao cliente medicamento diferente do prescrito na receita não comete crime, pois o art. 280 só é punido a título de dolo.', 'E', 'O art. 280 tem forma culposa no parágrafo único: detenção de 2 meses a 1 ano.', 'CP, art. 280, parágrafo único'),
 ce('Ter em depósito, para vender, medicamento de procedência ignorada é conduta prevista no art. 273 do Código Penal.', 'C', 'É o § 1º-B, V, combinado com o § 1º.', 'CP, art. 273, §§ 1º e 1º-B, V'),
]))

# 10 -----------------------------------------------------------------------
B.append(bloco(
'Exercício ilegal da medicina, charlatanismo e curandeirismo (arts. 282 a 284)', 'alta', 'CP, arts. 282 a 285',
lei(('Art. 282', 'TÍTULO IX')),
'O art. 282 pune quem **exerce**, **mesmo de graça**, a profissão de **médico, médico veterinário, dentista ou farmacêutico** **sem autorização legal** ou **excedendo os limites** dela: **6 meses a 2 anos**. A **Lei nº 15.425/2026** incluiu o **médico veterinário**, mandou o agente responder **também** pela **lesão grave ou gravíssima** (art. 129, §§ 1º e 2º), pelo **homicídio** (art. 121) ou pelo crime de **maus-tratos a animais** (art. 32 da Lei nº 9.605/1998) quando esses resultados ocorrem, e estendeu o crime a quem exerce a profissão **durante a suspensão** ou **depois do cancelamento** do registro. Com **fim de lucro**, aplica-se **também multa** (§ 1º): o lucro **não** é elementar. Exige **habitualidade**: um ato isolado não basta. **Não existe** crime genérico de “exercício ilegal da profissão” no Código Penal (outras profissões caem na contravenção do art. 47 da LCP). **Charlatanismo** (art. 283) é **anunciar cura por meio secreto ou infalível**: o charlatão **sabe** que engana. **Curandeirismo** (art. 284) é quem, **sem ser médico**, **prescreve ou aplica habitualmente** substâncias, usa **gestos ou palavras** ou faz **diagnósticos**: o curandeiro costuma **acreditar** no que faz. Se cobra, também multa.',
['Médico, veterinário, dentista ou farmacêutico: 6 meses a 2 anos.', 'Lei 15.425/2026: veterinário, resultados lesão e morte, suspensão.', 'De graça também é crime; lucro só soma multa.', 'Charlatão anuncia cura infalível sabendo que mente.', 'Curandeiro prescreve, benze ou diagnostica sem ser médico.'],
'Charlatão engana; curandeiro acredita.',
['Exigir lucro no exercício ilegal da medicina.', 'Falar em crime de “exercício ilegal da profissão” no CP.', 'Confundir charlatanismo com curandeirismo.'],
[
 apx(10, 'Não existe no Código Penal o tipo genérico “exercício ilegal da profissão”. Marcos, que fazia consultas, receitava e operava sem ser médico, pratica o exercício ilegal da medicina (art. 282).', 'CP, art. 282', fonte=None),
 qc('Q1968388', 'D', 'Paulo anunciou cura infalível sabendo que a substância não curava: é charlatanismo (art. 283). No curandeirismo o agente costuma acreditar no que faz; não há falsificação de remédio nem relato de vantagem econômica.', 'CP, arts. 283 e 284', C_ + 'PC-RO · Delegado de Polícia · 2022'),
 ce('Depois da Lei nº 15.425/2026, exercer a profissão de médico veterinário sem autorização legal passou a ser crime previsto no art. 282 do Código Penal.', 'C', 'A lei incluiu o médico veterinário no art. 282.', 'CP, art. 282'),
 ce('O exercício ilegal da medicina só é crime se o agente cobrar pelos atendimentos.', 'E', 'O art. 282 vale “ainda que a título gratuito”. O fim de lucro só acrescenta multa (§ 1º).', 'CP, art. 282, caput e § 1º'),
 ce('O dentista que continua atendendo durante a suspensão do seu registro profissional incorre no art. 282 do Código Penal.', 'C', 'É o § 5º, incluído pela Lei nº 15.425/2026.', 'CP, art. 282, § 5º'),
 ce('Se do exercício ilegal da medicina resulta a morte do paciente, o agente responde também pelo crime de homicídio.', 'C', 'É o § 3º do art. 282, incluído pela Lei nº 15.425/2026.', 'CP, art. 282, § 3º'),
 ce('Quem, sem ser médico, prescreve habitualmente chás e faz diagnósticos de doenças comete curandeirismo.', 'C', 'É o art. 284, I e III.', 'CP, art. 284'),
]))

# PRF primeiro, inéditas por último
for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if 'PRF ·' in q['fonte']['texto'] else 1))

radar = {'baseadoEm': 'Questões da apostila e provas reais da Cebraspe (com gabarito oficial), atualizadas pelas Leis nº 15.397/2026 e 15.425/2026 e pelo Tema 1003 do STF.',
 'peso': 'Médio: costuma aparecer em uma ou duas questões, quase sempre sobre incêndio, explosão, arremesso de projétil, medicamentos e exercício ilegal da medicina.',
 'pegadinhasClassicas': ['Incêndio é perigo concreto e dispensa fim de lucro.', 'Pedra em ônibus em movimento já é crime, sem ferir ninguém.', 'Lesão ou morte nos crimes de perigo comum: art. 258, não concurso.', 'Remédio sem registro na Anvisa é crime; o STF só reduziu a pena do § 1º-B, I.', 'Não existe “exercício ilegal da profissão” no CP; lucro só soma multa.']}

grava_aula(12, 'Crimes contra a incolumidade pública',
 'Incêndio, explosão e outros perigos comuns, segurança dos transportes e dos serviços públicos, epidemia, alimentos, medicamentos e exercício ilegal da medicina, com as leis de 2026.',
 'Edital PRF 2021, Direito Penal, item 6 (crimes contra a incolumidade pública)', 180, radar, B)

C = [
 ('icincend', 1, 'O incêndio é crime de perigo abstrato ou concreto?', 'Concreto: precisa expor a perigo a vida, a integridade ou o patrimônio de outrem.'),
 ('icincend', 1, 'Pena do incêndio doloso?', 'Reclusão de 3 a 6 anos e multa; + 1/3 com fim de lucro ou em lugar especial.'),
 ('icincend', 1, 'Pôr fogo no próprio bem pode ser incêndio?', 'Sim, se expõe outras pessoas ou bens a perigo.'),
 ('icincend', 1, 'O incêndio exige finalidade especial?', 'Não. A vantagem pecuniária só aumenta a pena.'),
 ('icexplos', 2, 'Explosão com substância que não é dinamite?', 'Pena menor: 1 a 4 anos e multa (art. 251, § 1º).'),
 ('icexplos', 2, 'Adquirir explosivo sem licença?', 'Art. 253, crime de perigo abstrato (6 meses a 2 anos e multa).'),
 ('icexplos', 2, 'A explosão é crime de dano?', 'Não. É crime de perigo comum.'),
 ('icoutros', 3, 'Destruir dique sem que haja inundação?', 'Perigo de inundação (art. 255).'),
 ('icoutros', 3, 'Esconder material de socorro durante incêndio?', 'Art. 257: 2 a 5 anos e multa.'),
 ('icqualif', 4, 'Crime doloso de perigo comum com lesão grave?', 'Pena aumentada de metade (art. 258).'),
 ('icqualif', 4, 'Crime doloso de perigo comum com morte?', 'Pena aplicada em dobro (art. 258).'),
 ('icqualif', 4, 'Crime culposo de perigo comum com morte?', 'Pena do homicídio culposo aumentada de um terço.'),
 ('icqualif', 4, 'O art. 258 vale para a epidemia?', 'Não. O art. 285 exclui a epidemia, que tem regra própria.'),
 ('ictransp', 5, 'O que é estrada de ferro para o art. 260?', 'Via de veículos de tração mecânica em trilhos ou por cabo aéreo.'),
 ('ictransp', 5, 'Destruir linha férrea e causar desastre?', 'Art. 260, § 1º: 4 a 12 anos e multa.'),
 ('ictransp', 5, 'O art. 262 protege qual transporte?', 'Outro meio de transporte público (fora ferrovia, barco e avião).'),
 ('icservico', 6, 'Quando se consuma o arremesso de projétil?', 'Com o arremesso contra veículo público em movimento, sem precisar de lesão.'),
 ('icservico', 6, 'Arremesso de projétil com morte?', 'Pena do homicídio culposo aumentada de um terço.'),
 ('icservico', 6, 'Pena do art. 266 depois da Lei 15.397/2026?', 'Reclusão de 2 a 4 anos e multa; dobra em calamidade ou com dano a equipamento de telecom.'),
 ('icepidem', 7, 'Epidemia com resultado morte?', 'Pena em dobro; crime hediondo.'),
 ('icepidem', 7, 'Quem comete a omissão de notificação de doença?', 'Só o médico (crime próprio, omissivo próprio, sem tentativa).'),
 ('icepidem', 7, 'Aumento do art. 268?', '+ 1/3 se funcionário da saúde pública ou médico, farmacêutico, dentista ou enfermeiro.'),
 ('icagua', 8, 'Pena por adulterar alimento (art. 272)?', 'Reclusão de 4 a 8 anos e multa; vale para bebidas; tem forma culposa.'),
 ('icagua', 8, 'Envenenamento de água potável exige vítima certa?', 'Não. A vítima é a coletividade.'),
 ('icmedic', 9, 'Remédio registrado no exterior, sem registro na Anvisa?', 'Crime do art. 273, § 1º-B, I.'),
 ('icmedic', 9, 'O que o STF decidiu no Tema 1003?', 'Para o art. 273, § 1º-B, I, vale a pena original: 1 a 3 anos e multa.'),
 ('icmedic', 9, 'O art. 273 é hediondo?', 'Sim, com seus parágrafos (Lei nº 8.072/1990).'),
 ('icmedicina', 10, 'Quem entra no art. 282?', 'Médico, médico veterinário (Lei 15.425/2026), dentista e farmacêutico.'),
 ('icmedicina', 10, 'O lucro é elementar do art. 282?', 'Não. Com fim de lucro, só se soma multa.'),
 ('icmedicina', 10, 'Charlatanismo x curandeirismo?', 'Charlatão anuncia cura infalível sabendo que mente; curandeiro prescreve, benze ou diagnostica sem ser médico.'),
]
CARTOES = [(t, 12, b, p, r) for t, b, p, r in C]
TEMAS = [('icincend', 'Incêndio'), ('icexplos', 'Explosão e explosivos'), ('icoutros', 'Inundação e outros perigos'), ('icqualif', 'Resultado lesão ou morte (art. 258)'), ('ictransp', 'Segurança dos transportes'), ('icservico', 'Projétil e serviços públicos'), ('icepidem', 'Epidemia e medida sanitária'), ('icagua', 'Água e alimentos'), ('icmedic', 'Medicamentos (art. 273)'), ('icmedicina', 'Exercício ilegal da medicina')]
