"""Funções comuns dos geradores de Direito Processual Penal (mesmo molde de Direito Penal).
Ids: questões a<200 + aula>-q<NN>; flashcards c7<NNN>."""
import json, pathlib
DEST = pathlib.Path(__file__).resolve().parents[3] / 'public' / 'conteudo' / 'direito-processual-penal'
INEDITA = {'origem': 'inedita', 'texto': 'Inédita · Prova X'}
BASE = 200


def ce(enunciado, gab, comentario, disp, prova=None):
    return {'tipo': 'ce', 'enunciado': enunciado, 'gabarito': gab, 'comentario': comentario, 'dispositivo': disp,
            'fonte': {'origem': 'prova', 'texto': prova} if prova else INEDITA}


def me(enunciado, opcoes, gab, comentario, disp, prova=None):
    q = ce(enunciado, gab, comentario, disp, prova)
    return {**q, 'tipo': 'me', 'opcoes': opcoes}


def bloco(titulo, incidencia, artigo, texto, explicacao, resumo, macete, pegadinhas, questoes):
    return dict(titulo=titulo, incidencia=incidencia, lei={'artigo': artigo, 'texto': texto.strip()},
                explicacao=explicacao.strip(), resumo=resumo, macete=macete, pegadinhas=pegadinhas, questoes=questoes)


def ordena(qs):
    """PRF primeiro, depois outras provas, depois inéditas."""
    return sorted(qs, key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if '· PRF ·' in q['fonte']['texto'] else 1))


def grava_aula(n, titulo, resumo, edital, minutos, radar, blocos):
    q = 0
    saida = []
    for i, b in enumerate(blocos, 1):
        qs = []
        for x in ordena(b['questoes']):
            q += 1
            qs.append({'id': f'a{BASE + n}-q{q:02d}', **x})
        saida.append({'id': f'a{BASE + n}-b{i}', **{**b, 'questoes': qs}})
    aula = dict(id=f'aula-{n:02d}', numero=n, titulo=titulo, resumoAula=resumo, edital=edital,
                tempoEstimadoMin=minutos, radar=radar, blocos=saida)
    DEST.mkdir(parents=True, exist_ok=True)
    (DEST / f'aula-{n:02d}.json').write_text(json.dumps(aula, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(aula['id'], len(saida), 'tópicos', q, 'questões')
