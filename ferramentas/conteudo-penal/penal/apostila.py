"""Questões das aulas 00 e 01 da apostila (enunciado, alternativas, gabarito e fonte como estão lá), com comentário reescrito."""
import json, re, pathlib
from comum import ce, me

Q = json.load(open(pathlib.Path(__file__).parent.parent / 'penal-m01.json', encoding='utf-8'))

# indice na extração: (aula, bloco, comentário, dispositivo)
M = {
 0: (1, 2, 'É o texto do art. 1º: a lei precisa definir o crime e cominar a pena antes do fato.', 'CF, art. 5º, XXXIX; CP, art. 1º'),
 2: (1, 1, 'A legalidade não se esgota em existir um papel chamado lei: exige o processo legislativo correto e um conteúdo claro e compatível com a Constituição.', 'CF, art. 5º, XXXIX'),
 3: (1, 1, 'É o contrário: exige-se lei em sentido formal (aprovada pelo Legislativo), e não só um ato com conteúdo de norma.', 'CF, art. 5º, XXXIX'),
 4: (1, 2, 'A retroatividade não é a regra. A regra é a irretroatividade, com a exceção da lei que beneficia o réu.', 'CF, art. 5º, XL'),
 6: (1, 1, 'Decreto não cria crime. A reserva legal exige lei.', 'CF, art. 5º, XXXIX'),
 7: (1, 2, 'A lei benéfica retroage (alcança o passado) e é ultrativa (continua regendo os fatos do seu tempo, mesmo revogada).', 'CF, art. 5º, XL; CP, art. 2º, parágrafo único'),
 9: (1, 2, 'A regra é a atividade: a lei vale enquanto vigora. A extra-atividade benéfica é a exceção, com as duas espécies citadas.', 'CF, art. 5º, XL'),
 10: (1, 3, 'Reproduz o inciso XLV: pena não passa; reparação do dano e perdimento de bens alcançam os sucessores até o limite da herança.', 'CF, art. 5º, XLV'),
 11: (1, 3, 'A frase descreve a intranscendência (a pena não passa da pessoa do condenado), e não a individualização.', 'CF, art. 5º, XLV e XLVI'),
 12: (1, 3, 'Intranscendência significa que a pena não passa da pessoa do condenado. A exigência de pena prevista em lei é a legalidade.', 'CF, art. 5º, XLV'),
 13: (1, 3, 'A individualização vincula também o legislador, que deve cominar penas proporcionais e permitir a graduação.', 'CF, art. 5º, XLVI'),
 14: (1, 3, 'Ninguém cumpre pena no lugar do falecido. A morte do agente extingue a punibilidade.', 'CF, art. 5º, XLV; CP, art. 107, I'),
 15: (1, 4, 'As duas estão na lista de penas proibidas do inciso XLVII.', 'CF, art. 5º, XLVII, c e d'),
 16: (1, 3, 'Ficar preso além do tempo da sentença viola a legalidade e a liberdade (há até indenização), mas não tem a ver com a intranscendência, que trata de quem sofre a pena.', 'CF, art. 5º, XLV e LXXV'),
 17: (1, 5, 'O STF entende que, sem condenação definitiva e sem previsão constitucionalmente adequada em lei, a exclusão ofende a presunção de inocência (hoje, Tema 22).', 'CF, art. 5º, LVII; STF, Tema 22'),
 18: (1, 5, 'Havendo recurso, não há trânsito em julgado: ninguém é considerado culpado antes dele. A execução imediata no júri não muda essa afirmação.', 'CF, art. 5º, LVII'),
 19: (1, 6, 'Alteridade vem de “outro”: não se pune a conduta que não lesa bem jurídico alheio. A letra E descreve a adequação social.', 'Princípio da alteridade'),
 20: (1, 6, 'Definição direta de alteridade: é preciso atingir ou expor a perigo bem de terceiro.', 'Princípio da alteridade'),
 21: (1, 6, 'A alteridade e a ofensividade se opõem a punir quem só atinge a si mesmo, o que alcança a tentativa de suicídio.', 'Princípios da alteridade e da ofensividade'),
 22: (1, 6, 'A lesividade impede punir o que fica só no íntimo, mas motivos e disposições internas podem pesar na dosimetria de um fato praticado (o motivo é circunstância judicial).', 'CP, art. 59'),
 23: (1, 6, 'Adequação social não revoga lei, e a venda de CDs e DVDs piratas é típica.', 'STJ, Súmula 502; CP, art. 184, § 2º'),
 24: (1, 6, 'O entendimento é o oposto: a conduta é típica.', 'STJ, Súmula 502'),
 25: (1, 7, 'É o núcleo da fragmentariedade: só as agressões graves aos bens mais relevantes.', 'Princípio da fragmentariedade'),
 26: (1, 7, 'A intervenção mínima limita a tutela penal aos bens mais relevantes, quando indispensável.', 'Princípio da intervenção mínima'),
 27: (1, 7, 'O nome não tem relação com os verbos do tipo. Fragmentariedade é a seleção de parte dos ilícitos para a proteção penal.', 'Princípio da fragmentariedade'),
 28: (1, 7, 'Ultima ratio é o Direito Penal como último recurso. Não depende de autorização da vítima.', 'Princípio da intervenção mínima'),
 29: (1, 7, 'Essa é a definição de subsidiariedade. A fragmentariedade trata da relevância do bem e da gravidade da ofensa.', 'Princípios da fragmentariedade e da subsidiariedade'),
 30: (1, 7, 'Se outros meios bastam, a criminalização não se recomenda.', 'Princípio da intervenção mínima'),
 31: (1, 7, 'Proteção dos bens essenciais e atuação como último recurso: intervenção mínima.', 'Princípio da intervenção mínima'),
 32: (1, 8, 'O STF liga a insignificância à fragmentariedade e à intervenção mínima do Estado em matéria penal.', 'STF, HC 84.412'),
 33: (1, 9, 'Para o STJ, o princípio é inaplicável a esses crimes, sem faixa de valor.', 'STJ, Súmula 599'),
 34: (1, 8, 'O reduzidíssimo grau de reprovabilidade é um dos quatro vetores. As demais alternativas invertem os outros.', 'STF, HC 84.412'),
 35: (1, 8, 'A profissão da vítima, sozinha, não aumenta a reprovabilidade a ponto de impedir o princípio: olham-se os vetores no caso concreto.', 'STF, HC 84.412'),
 36: (1, 8, 'Insignificância trata de lesão irrisória ao bem jurídico, que afasta a tipicidade material. Não é um discurso sobre o valor da vida.', 'Princípio da insignificância'),
 37: (1, 8, 'Lista os quatro vetores cumulativos.', 'STF, HC 84.412'),
 38: (1, 8, 'A conduta continua formalmente típica; o que falta é a tipicidade material.', 'Princípio da insignificância'),
 39: (1, 8, 'Os vetores são cumulativos: um só não basta.', 'STF, HC 84.412'),
 40: (1, 8, 'A habitualidade pesa contra e costuma afastar o benefício, porque aumenta a reprovabilidade.', 'STF e STJ, reiteração delitiva'),
 41: (1, 8, 'Os requisitos citados não são os do STF e do STJ. Primariedade e salário mínimo não integram os quatro vetores.', 'STF, HC 84.412'),
 42: (1, 9, 'É a linha do STJ: protege-se também a moralidade administrativa.', 'STJ, Súmula 599'),
 43: (1, 10, 'A Constituição diz que a ação de grupos armados é inafiançável e imprescritível. A vedação de graça e anistia está no inciso XLIII, que não a menciona.', 'CF, art. 5º, XLIII e XLIV'),

 45: (2, 2, 'A lei nova mais grave não alcança o furto anterior à sua vigência.', 'CF, art. 5º, XL; CP, art. 2º'),
 46: (2, 2, 'Não se combinam pedaços de leis: o juiz aplica por inteiro a que for mais favorável. A lei intermediária benéfica vale, e no crime continuado incide a lei mais grave (Súmula 711).', 'STJ, Súmula 501; STF, Súmula 711'),
 47: (2, 3, 'I está certo (teoria da atividade) e II está certo (lei temporária é ultrativa). III está errado: a lei benéfica alcança até a sentença transitada em julgado.', 'CP, arts. 2º, parágrafo único, 3º e 4º'),
 48: (2, 1, 'Teoria da atividade: vale o dia dos disparos, 15/12/2023.', 'CP, art. 4º'),
 49: (2, 2, 'A lei benéfica retroage, com ou sem ação penal em andamento.', 'CP, art. 2º, parágrafo único'),
 50: (2, 2, 'Alcança também quem já tem condenação definitiva. Nesse caso quem aplica é o juízo da execução.', 'CP, art. 2º, parágrafo único; STF, Súmula 611'),
 51: (2, 2, 'No crime permanente, a lei mais grave se aplica se entrar em vigor antes de cessar a permanência.', 'STF, Súmula 711'),
 52: (2, 2, 'A primeira parte está certa, mas a conclusão não: a lei retroage para beneficiar.', 'CF, art. 5º, XL'),
 53: (2, 2, 'São os dois caminhos do benefício: pena mais branda (novatio legis in mellius) ou fim do crime (abolitio criminis).', 'CP, art. 2º'),
 54: (2, 5, 'É a extraterritorialidade pela nacionalidade ativa. Lembre que ela é condicionada: exige, entre outros requisitos, que Caroline entre no Brasil.', 'CP, art. 7º, II, b, e § 2º'),
 55: (2, 4, 'Texto do § 1º: as privadas contam como território no espaço aéreo correspondente ao alto-mar ou em alto-mar.', 'CP, art. 5º, § 1º'),
 56: (2, 4, 'B reproduz o § 2º do art. 5º. Antes do trânsito em julgado, quem aplica a lei benéfica é o juízo do processo; lugar do crime é ubiquidade; no prazo penal inclui-se o dia do começo.', 'CP, art. 5º, § 2º'),
 57: (2, 4, 'Ubiquidade é sobre o lugar (conduta e resultado). Sobre o momento do crime vale a atividade.', 'CP, arts. 4º e 6º'),
 58: (2, 5, 'Proteger interesse nacional no exterior é o princípio da defesa (ou real). Nacionalidade olha a nacionalidade das pessoas.', 'CP, art. 7º, I'),
 59: (2, 5, 'Representação, ou da bandeira: aeronave ou embarcação privada brasileira, no estrangeiro, quando ali não julgado.', 'CP, art. 7º, II, c'),
 60: (2, 5, 'Agente brasileiro no exterior é caso de nacionalidade ativa. Territorialidade diz respeito ao crime cometido no território.', 'CP, arts. 5º e 7º, II, b'),
 61: (2, 9, 'Familiar dependente de agente diplomático tem a mesma imunidade e não responde aqui, salvo renúncia, que cabe ao Estado que o enviou. Isso não impede o julgamento lá.', 'Convenção de Viena sobre Relações Diplomáticas, arts. 31, 32 e 37'),
 62: (2, 6, 'O prazo penal é contínuo: não para em feriado nem no recesso.', 'CP, art. 10'),
 63: (2, 6, 'O dia do começo entra na conta e o prazo penal não se prorroga.', 'CP, art. 10'),
 64: (2, 6, 'O CP adota a atividade para o tempo do crime. Lugar é ubiquidade, fração de moeda se despreza, abolitio não apaga efeitos civis e não se combinam leis.', 'CP, arts. 4º, 6º, 11 e 2º'),
 65: (2, 7, 'A analogia que favorece o réu é admitida.', 'CP, art. 1º'),
 5: (2, 7, 'A proibição é da analogia que prejudica o réu. A favorável é admitida.', 'CP, art. 1º'),
 66: (2, 7, 'Quanto ao sujeito: autêntica (legislativa), jurisprudencial e doutrinária.', 'Hermenêutica penal'),
 68: (2, 7, 'A exposição de motivos não integra o texto da lei: é interpretação doutrinária.', 'Hermenêutica penal'),
 69: (2, 7, 'Há lacuna e a solução favorece o réu: analogia in bonam partem.', 'CP, art. 181, I'),
 70: (2, 7, 'Na interpretação analógica a própria lei dá exemplos e acrescenta uma fórmula genérica.', 'CP, art. 121, § 2º, I'),
 71: (2, 7, 'Fala em seminário não é decisão em processo: é opinião, com valor doutrinário.', 'Hermenêutica penal'),
 72: (2, 7, 'Toda lei precisa ser interpretada, ainda que o texto pareça claro.', 'Hermenêutica penal'),
 73: (2, 8, 'A consunção não está expressa na parte geral nem é desdobramento da intervenção mínima.', 'Conflito aparente de normas'),
 74: (2, 8, 'Consunção resolve conflito aparente entre normas vigentes ao mesmo tempo, e não sucessão de leis no tempo.', 'Conflito aparente de normas'),
}
# repetidas: 1 (PRF 2019), 8 e 44 (PRF 2013) entram direto no texto da aula; 67 é igual à 5
IGNORADAS = {1, 8, 44, 67}
FONTE = {45: 'CESPE/Cebraspe · PC-PE · Escrivão · concurso de 2023', 54: 'CESPE/Cebraspe · PC-PE · Escrivão · concurso de 2023',
         55: 'CESPE/Cebraspe · POLC-AL · 2023'}


def fonte(i):
    if i in FONTE:
        return FONTE[i]
    s = Q[i]['src']
    adaptada = '(adaptada)' in s
    partes = [p.strip() for p in s.replace('(adaptada)', '').split('—')]
    resto = ' · '.join(p.replace('/', ' · ', 1) for p in partes[1:])
    return f"CESPE/Cebraspe · {resto}" + (' · adaptada' if adaptada else '')


def limpa(t):
    return re.sub(r'^\s*\d+\.\s*', '', t).strip()


def das_aulas(n):
    assert set(M) | IGNORADAS == set(range(len(Q))), sorted(set(range(len(Q))) - set(M) - IGNORADAS)
    saida = {}
    for i, (aula, bloco, com, disp) in sorted(M.items()):
        if aula != n:
            continue
        q = Q[i]
        g = q['gab'].replace('Gabarito:', '').strip(' .')
        f = fonte(i)
        if q['alts']:
            ops = [re.sub(r'^[A-E]\)\s*', '', a).strip() for a in q['alts']]
            nova = me(limpa(q['stem']), ops, g.replace('Letra', '').strip(), com, disp, f)
        else:
            nova = ce(limpa(q['stem']), {'CERTO': 'C', 'ERRADO': 'E'}[g], com, disp, f)
        saida.setdefault(bloco, []).append(nova)
    return saida


def juntar(n, blocos, tirar=()):
    """Põe as questões da apostila nos blocos, tira inéditas repetidas e ordena: PRF, outras provas, inéditas."""
    extra = das_aulas(n)
    achadas = set()
    for i, b in enumerate(blocos, 1):
        qs = []
        for q in b['questoes']:
            alvo = next((t for t in tirar if q['enunciado'].startswith(t)), None)
            if alvo:
                achadas.add(alvo)
                continue
            qs.append(q)
        qs += extra.pop(i, [])
        qs.sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if '· PRF ·' in q['fonte']['texto'] else 1))
        b['questoes'] = qs
    assert not extra, extra.keys()
    assert achadas == set(tirar), set(tirar) - achadas
    return blocos
