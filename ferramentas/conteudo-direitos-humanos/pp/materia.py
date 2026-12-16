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
prontas = {1, 2, 3, 4, 5}
modulos = [{'id': f'm{i}', 'titulo': t, 'objetivo': o, 'aulas': [{'id': f'aula-{n:02d}', 'numero': n, 'titulo': nome, 'peso': p, 'status': 'pronta' if n in prontas else 'breve'} for n, nome, p in aulas]} for i, (t, o, aulas) in enumerate(plano, 1)]
grava('materia.json', {
    'id': 'direitos-humanos', 'nome': 'Direitos Humanos',
    'edital': {'origem': 'Edital PRF/Cebraspe nº 1, de 18/01/2021 (último edital publicado).', 'itens': [
        '1 Direitos humanos na Constituição Federal. 1.1 A Constituição Federal e os tratados internacionais de direitos humanos.',
        '2 Declaração Universal dos Direitos Humanos.',
        '3 Convenção Americana sobre Direitos Humanos (Decreto nº 678/1992).']},
    'trilhaNota': 'Por que nesta ordem: primeiro a Constituição, que é o que o candidato já conhece; depois a porta para os tratados; por fim, os dois documentos internacionais do edital.',
    'orientacao': 'Siga as aulas na ordem.',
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
c('dudh', 3, 1, 'A Declaração Universal é tratado?', 'Não: é resolução da Assembleia Geral da ONU, de 10/12/1948.')
c('dudh', 3, 1, 'A Declaração cria órgão de fiscalização?', 'Não; os mecanismos vieram com tratados posteriores.')
c('dudh', 3, 2, 'Quantos artigos tem a Declaração?', 'Preâmbulo e 30 artigos.')
c('dudh', 3, 2, 'A Declaração trata de meio ambiente?', 'Não.')
c('dudh', 3, 3, 'Direitos do artigo 3?', 'Vida, liberdade e segurança pessoal.')
c('dudh', 3, 3, 'O que os artigos 4 e 5 proíbem?', 'Escravidão e servidão; tortura e tratamento cruel, desumano ou degradante.')
c('dudh', 3, 4, 'O que diz a presunção de inocência do artigo 11?', 'Inocente até a culpa ser provada de acordo com a lei, em julgamento público com defesa.')
c('dudh', 3, 5, 'Quando o asilo não pode ser invocado?', 'Perseguição legítima por crime comum ou por ato contrário à ONU.')
c('dudh', 3, 6, 'O que inclui a liberdade de expressão?', 'Ter opiniões e procurar, receber e transmitir informações, por quaisquer meios e sem fronteiras.')
c('dudh', 3, 7, 'Que ensino a Declaração quer gratuito?', 'Pelo menos o elementar e o fundamental.')
c('dudh', 3, 8, 'Como podem ser limitados os direitos?', 'Só por lei, pelos direitos alheios, moral, ordem pública e bem-estar democrático.')
c('cadh', 4, 1, 'Quando o Brasil aderiu à Convenção e quando reconheceu a Corte?', 'Adesão em 1992 (Decreto 678); Corte em 1998.')
c('cadh', 4, 1, 'Que declaração o Brasil fez ao aderir?', 'Visitas e inspeções da Comissão dependem de anuência expressa.')
c('cadh', 4, 2, 'Quais os deveres do artigo 1?', 'Respeitar e garantir os direitos, sem discriminação.')
c('cadh', 4, 3, 'Desde quando a vida é protegida?', 'Em geral, desde a concepção.')
c('cadh', 4, 3, 'Quem não pode sofrer pena de morte?', 'Menor de 18, maior de 70 (no momento do delito) e grávida.')
c('cadh', 4, 4, 'Finalidade essencial da pena privativa de liberdade?', 'Reforma e readaptação social.')
c('cadh', 4, 5, 'Direitos do detido no artigo 7?', 'Saber os motivos e a acusação e ir sem demora ao juiz.')
c('cadh', 4, 6, 'O que diz o artigo 8.4?', 'Absolvido com trânsito em julgado não é processado de novo pelos mesmos fatos.')
c('cadh', 4, 7, 'Quem pode ter o direito de associação restringido?', 'Membros das forças armadas e da polícia (art. 16.3).')
c('cadh', 4, 8, 'O que a Convenção proíbe sobre estrangeiros?', 'A expulsão coletiva.')
c('cadh', 4, 9, 'Como a Convenção trata os direitos sociais?', 'Desenvolvimento progressivo (art. 26).')
c('orgaos', 5, 1, 'Quando se podem suspender garantias da Convenção?', 'Guerra, perigo público ou emergência, na medida e pelo tempo necessários.')
c('orgaos', 5, 1, 'Cite direitos que nunca se suspendem.', 'Vida, integridade, proibição da escravidão, legalidade penal, consciência e religião, direitos políticos.')
c('orgaos', 5, 2, 'O que é a cláusula federal?', 'O governo nacional cumpre o que é seu e toma medidas para que os entes cumpram o resto.')
c('orgaos', 5, 3, 'Composição e mandato da Comissão?', '7 membros, 4 anos, uma reeleição.')
c('orgaos', 5, 4, 'Quem pode peticionar à Comissão?', 'Qualquer pessoa, grupo ou ONG legalmente reconhecida.')
c('orgaos', 5, 4, 'Prazo para a petição?', 'Seis meses da decisão definitiva interna.')
c('orgaos', 5, 4, 'Quando se dispensa o esgotamento dos recursos internos?', 'Falta de devido processo, acesso impedido ou demora injustificada.')
c('orgaos', 5, 5, 'A solução amistosa precisa de homologação da Corte?', 'Não.')
c('orgaos', 5, 6, 'Composição, mandato e quórum da Corte?', '7 juízes, 6 anos, quórum de 5.')
c('orgaos', 5, 6, 'Quem pode levar um caso à Corte?', 'Só os Estados-Partes e a Comissão.')
c('orgaos', 5, 7, 'Cabe recurso da sentença da Corte?', 'Não: é definitiva e inapelável; cabe pedido de interpretação em 90 dias.')

aulas = {n: ler(n) for n in prontas}
temas = [('teoria', 'Teoria geral'), ('principios', 'Princípios fundamentais'), ('fundamentais', 'Direitos fundamentais'), ('tratados', 'Tratados: incorporação'), ('hierarquia', 'Tratados: hierarquia e efeitos'), ('dudh', 'Declaração Universal'), ('cadh', 'Convenção Americana'), ('orgaos', 'Comissão e Corte')]
cartoes = [{'id': f'c8{i:03d}', 'tema': t, 'p': p, 'r': r, 'aula': f'aula-{a:02d}', 'bloco': b,
            'fonte': f"Aula {a} · {aulas[a]['blocos'][b - 1]['titulo']}"} for i, (t, a, b, p, r) in enumerate(C, 1)]
grava('flashcards.json', {'versao': 1, 'temas': [{'id': i, 'nome': n} for i, n in temas], 'cartoes': cartoes})
print(len(cartoes), 'cartões')
