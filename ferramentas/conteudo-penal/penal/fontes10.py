"""Lê as questões Cebraspe das páginas salvas e os trechos de lei do Código Penal usados na aula 10."""
import json, re, pathlib, glob

RAIZ = pathlib.Path(__file__).parent.parent
SALVAS = 'C:/Users/fmtol/.claude/projects/C--Users-fmtol-agente-ia-vendas-agente-ia-vendas/693355c5-50b0-4b1c-bfe2-dc492e5b29d6/tool-results/mcp-a03c37ab*.json'

PAGINAS = []
for f in glob.glob(SALVAS):
    try:
        PAGINAS.append(json.load(open(f, encoding='utf-8'))['markdown'])
    except Exception:
        pass


def junta(t):
    t = t.replace(chr(92), '').replace('**', '')
    t = re.sub(r'(?<=\w)-\n(?=(se|lhe|la|lo|o|a)\b)', '-', t)
    return re.sub(r'\s+', ' ', t).strip()


def questao(qid):
    """(enunciado, alternativas) de uma questão salva."""
    for m in PAGINAS:
        t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', m)
        i = t.find('\n' + qid + 'Direito')
        if i < 0:
            continue
        corpo = t[i:t.find('Responder', i)].split('\n', 2)[2]
        if 'Alternativas' not in corpo:
            continue
        stem, alts = corpo.split('Alternativas', 1)
        stem = junta(stem.replace('Texto associado', ''))
        if re.search(r'^\s*Certo\s*$', alts, re.M):
            return stem, []
        ops = re.split(r'\n\s*[A-E]\s*\n', '\n' + alts.strip() + '\n')
        ops = [junta(o) for o in ops if o.strip()]
        return stem, ops
    raise KeyError(qid)


LEI = (RAIZ / 'p155.txt').read_text(encoding='utf-8')


def trecho(inicio, fim):
    i = LEI.index(inicio)
    t = LEI[i:LEI.index(fim, i + len(inicio))]
    t = re.sub(r'\(mailto:[^)]*\)', '', t)
    t = re.sub(r'\{[^}]*\}', '', t)
    t = t.replace('_', '').replace('~', '').replace('[(revogado)]', '(revogado)').replace('[Vide Lei nº 8.072, de 25.7.90]', '').replace('[Vigência]', '')
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r' (?=(§ ?\d|Pena ?[-–]|Parágrafo único|Art\. \d)|(?:I|II|III|IV|V|VI|VII|VIII|IX|X|XI) ?[-–] )', '\n', t)
    t = re.sub(r'\b(art\.|no|nos|do|dos|ao|neste)\n(?=§)', r'\1 ', t)
    return t.strip()
