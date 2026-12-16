"""Trilha, índice e flashcards de Direitos Humanos. Rodar depois das aulas: python -I materia.py"""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import DEST

ler = lambda n: json.loads((DEST / f'aula-{n:02d}.json').read_text(encoding='utf-8'))
grava = lambda nome, d: (DEST / nome).write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

# --- trilha: as 5 aulas planejadas a partir do edital; só as prontas abrem ---
plano = [
    ('Módulo 1 · Constituição', 'Como a Constituição de 1988 trata os direitos humanos e os tratados.', [
        (1, 'A Constituição de 1988 e os direitos humanos', 5),
        (2, 'A Constituição e os tratados internacionais de direitos humanos', 5)]),
    ('Módulo 2 · Sistemas internacionais', 'A Declaração Universal e o sistema interamericano.', [
        (3, 'Declaração Universal dos Direitos Humanos', 4),
        (4, 'Convenção Americana: os direitos protegidos', 5),
        (5, 'Convenção Americana: Comissão, Corte e suspensão de garantias', 4)]),
]
prontas = {1, 2}
modulos = [{'id': f'm{i}', 'titulo': t, 'objetivo': o, 'aulas': [{'id': f'aula-{n:02d}', 'numero': n, 'titulo': nome, 'peso': p, 'status': 'pronta' if n in prontas else 'breve'} for n, nome, p in aulas]} for i, (t, o, aulas) in enumerate(plano, 1)]
grava('materia.json', {
    'id': 'direitos-humanos', 'nome': 'Direitos Humanos',
    'edital': {'origem': 'Edital PRF/Cebraspe nº 1, de 18/01/2021 (último edital publicado).', 'itens': [
        '1 Direitos humanos na Constituição Federal. 1.1 A Constituição Federal e os tratados internacionais de direitos humanos.',
        '2 Declaração Universal dos Direitos Humanos.',
        '3 Convenção Americana sobre Direitos Humanos (Decreto nº 678/1992).']},
    'trilhaNota': 'Por que nesta ordem: primeiro a Constituição, que é o que o candidato já conhece; depois a porta para os tratados; por fim, os dois documentos internacionais do edital.',
    'orientacao': 'Siga as aulas na ordem. As que aparecem “em breve” ainda estão sendo escritas.',
    'modulos': modulos,
    'aulas': [{'id': f'aula-{n:02d}', 'arquivo': f'aula-{n:02d}.json', 'numero': n, 'titulo': ler(n)['titulo']} for n in sorted(prontas)],
})
grava('podcast.json', {'versao': 1, 'episodios': []})

# --- flashcards: (tema, aula, tópico, pergunta, resposta) ---
C = []
def c(tema, aula, bloco, p, r): C.append((tema, aula, bloco, p, r))

c('teoria', 1, 1, 'Qual a diferença entre direitos humanos e direitos fundamentais?', 'O plano: internacional para os humanos, interno (Constituição) para os fundamentais.')
c('teoria', 1, 1, 'O que é a vedação do retrocesso?', 'Não se pode suprimir o nível de proteção já conquistado.')
c('principios', 1, 2, 'Quais os cinco fundamentos da República?', 'Soberania, cidadania, dignidade, valores sociais do trabalho e da livre iniciativa e pluralismo político.')
c('principios', 1, 2, 'Como o povo exerce o poder?', 'Por representantes eleitos ou diretamente.')
c('principios', 1, 3, 'Quais os quatro objetivos fundamentais?', 'Construir, garantir, erradicar e reduzir, promover (art. 3º).')
c('principios', 1, 3, 'A dignidade é fundamento ou objetivo?', 'Fundamento (art. 1º, III).')
c('principios', 1, 4, 'Onde está a prevalência dos direitos humanos?', 'No art. 4º, II: relações internacionais.')
c('fundamentais', 1, 5, 'O que diz o art. 5º, § 1º?', 'As normas de direitos fundamentais têm aplicação imediata.')
c('fundamentais', 1, 5, 'O rol de direitos fundamentais é fechado?', 'Não; há outros dos princípios e dos tratados (§ 2º).')
c('fundamentais', 1, 5, 'Quais são as três primeiras gerações?', 'Liberdade, igualdade e fraternidade.')
c('fundamentais', 1, 6, 'Emenda pode abolir direitos individuais?', 'Não: é cláusula pétrea.')
c('fundamentais', 1, 7, 'Quem pede a federalização e a quem?', 'O Procurador-Geral da República, ao STJ.')
c('fundamentais', 1, 7, 'A que tribunal penal internacional o Brasil se submete?', 'Àquele a cuja criação tenha manifestado adesão.')
c('tratados', 2, 1, 'Quem celebra e quem aprova um tratado?', 'O Presidente celebra; o Congresso aprova por decreto legislativo.')
c('tratados', 2, 1, 'O que dá efeito interno ao tratado já aprovado e ratificado?', 'O decreto de promulgação do Presidente.')
c('tratados', 2, 2, 'Rito para o tratado equivaler a emenda?', 'Cada Casa, dois turnos, três quintos dos membros.')
c('tratados', 2, 2, 'Qual emenda criou o § 3º do art. 5º?', 'A EC 45, de 2004.')
c('tratados', 2, 3, 'Quais tratados têm força de emenda?', 'Pessoas com deficiência (e Protocolo), Marraqueche e a Convenção Interamericana contra o Racismo.')
c('hierarquia', 2, 4, 'Status do tratado de direitos humanos sem o rito do § 3º?', 'Supralegal: acima das leis, abaixo da Constituição.')
c('hierarquia', 2, 4, 'Status do Pacto de São José?', 'Supralegal.')
c('hierarquia', 2, 5, 'O que diz a Súmula Vinculante 25?', 'É ilícita a prisão civil de depositário infiel, qualquer que seja a modalidade do depósito.')
c('hierarquia', 2, 5, 'Quem ainda pode sofrer prisão civil por dívida?', 'O devedor de alimentos, por inadimplemento voluntário e inescusável.')
c('hierarquia', 2, 6, 'O que é controle de convencionalidade?', 'Conferir se a lei é compatível com os tratados de direitos humanos.')
c('hierarquia', 2, 6, 'Tratado pode ser declarado inconstitucional?', 'Sim (CF, art. 102, III, b).')

aulas = {n: ler(n) for n in prontas}
temas = [('teoria', 'Teoria geral'), ('principios', 'Princípios fundamentais'), ('fundamentais', 'Direitos fundamentais'), ('tratados', 'Tratados: incorporação'), ('hierarquia', 'Tratados: hierarquia e efeitos')]
cartoes = [{'id': f'c8{i:03d}', 'tema': t, 'p': p, 'r': r, 'aula': f'aula-{a:02d}', 'bloco': b,
            'fonte': f"Aula {a} · {aulas[a]['blocos'][b - 1]['titulo']}"} for i, (t, a, b, p, r) in enumerate(C, 1)]
grava('flashcards.json', {'versao': 1, 'temas': [{'id': i, 'nome': n} for i, n in temas], 'cartoes': cartoes})
print(len(cartoes), 'cartões')
