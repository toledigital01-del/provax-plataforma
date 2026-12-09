import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import DEST

ler = lambda n: json.loads((DEST / f'aula-{n:02d}.json').read_text(encoding='utf-8'))
grava = lambda nome, d: (DEST / nome).write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

# --- trilha (todas as aulas do edital; só as duas primeiras prontas) ---
plano = [
    ('Módulo 1 · A base', 'Os princípios que limitam o poder de punir e como a lei penal vale no tempo e no espaço.', [(1, 'Princípios do Direito Penal', 4), (2, 'Aplicação da lei penal', 5)]),
    ('Módulo 2 · Teoria do crime', 'O que é preciso para existir crime e para alguém responder por ele.', [(3, 'Fato típico e tipicidade', 4), (4, 'Dolo, culpa e erro de tipo', 5), (5, 'Consumação, tentativa e crime impossível', 5), (6, 'Punibilidade e sua extinção', 3), (7, 'Ilicitude e suas excludentes', 4), (8, 'Culpabilidade, imputabilidade e erro de proibição', 4)]),
    ('Módulo 3 · Crimes em espécie', 'Os grupos de crimes que o edital lista.', [(9, 'Crimes contra a pessoa', 4), (10, 'Crimes contra o patrimônio', 5), (11, 'Crimes contra a dignidade sexual', 2), (12, 'Crimes contra a incolumidade pública', 2), (13, 'Crimes contra a fé pública', 3), (14, 'Crimes contra a Administração Pública', 5)]),
]
prontas = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14}
modulos = [{'id': f'm{i}', 'titulo': t, 'objetivo': o, 'aulas': [{'id': f'aula-{n:02d}', 'numero': n, 'titulo': nome, 'peso': p, 'status': 'pronta' if n in prontas else 'breve'} for n, nome, p in aulas]} for i, (t, o, aulas) in enumerate(plano, 1)]
grava('materia.json', {
    'id': 'direito-penal', 'nome': 'Direito Penal',
    'edital': {'origem': 'Edital PRF/Cebraspe nº 1, de 18/01/2021 (último edital publicado).', 'itens': [
        '1 Princípios básicos.',
        '2 Aplicação da lei penal: a lei penal no tempo (tempo do crime e conflito de leis penais no tempo) e no espaço (lugar do crime, territorialidade e extraterritorialidade).',
        '3 Tipicidade: crime doloso e culposo; erro de tipo; crime consumado e tentado; crime impossível; punibilidade e causas de extinção.',
        '4 Ilicitude: causas de exclusão e excesso punível.',
        '5 Culpabilidade: causas de exclusão; imputabilidade; erro de proibição.',
        '6 Crimes contra a pessoa, o patrimônio, a dignidade sexual, a incolumidade pública, a fé pública e a Administração Pública.']},
    'trilhaNota': 'Por que nesta ordem: primeiro os limites do poder de punir, depois a teoria do crime e, por fim, os crimes em espécie.',
    'orientacao': 'Siga as aulas na ordem. As que aparecem “em breve” ainda estão sendo escritas.',
    'modulos': modulos,
    'aulas': [{'id': f'aula-{n:02d}', 'arquivo': f'aula-{n:02d}.json', 'numero': n, 'titulo': ler(n)['titulo']} for n in sorted(prontas)],
})
grava('podcast.json', {'versao': 1, 'episodios': []})

# --- flashcards de números, prazos e distinções: (tema, aula, bloco, pergunta, resposta) ---
C = []
def c(tema, aula, bloco, p, r): C.append((tema, aula, bloco, p, r))

c('principios', 1, 1, 'Quais as quatro exigências que a legalidade faz à lei penal?', 'Anterior, escrita, estrita e certa (taxativa).')
c('principios', 1, 1, 'Medida provisória pode tratar de Direito Penal?', 'Não. A Constituição veda (art. 62, § 1º, I, b).')
c('principios', 1, 1, 'O que é norma penal em branco e ela fere a legalidade?', 'É a que depende de complemento em outro ato. É admitida: crime e pena continuam na lei.')
c('principios', 1, 2, 'Quais as duas espécies de extra-atividade da lei penal?', 'Retroatividade e ultratividade, sempre em favor do agente.')
c('principios', 1, 2, 'A lei benéfica alcança condenação transitada em julgado?', 'Sim (CP, art. 2º, parágrafo único).')
c('principios', 1, 3, 'O que pode passar da pessoa do condenado aos sucessores?', 'Reparação do dano e perdimento de bens, até o limite do patrimônio transferido. A pena não passa.')
c('principios', 1, 4, 'Quais penas a Constituição proíbe?', 'Morte (salvo guerra declarada), caráter perpétuo, trabalhos forçados, banimento e cruéis.')
c('principios', 1, 4, 'Tempo máximo de cumprimento de pena privativa de liberdade?', '40 anos (CP, art. 75).')
c('principios', 1, 5, 'Até quando alguém é presumido não culpado?', 'Até o trânsito em julgado da sentença penal condenatória.')
c('principios', 1, 5, 'Inquérito e ação penal em curso servem para aumentar a pena-base?', 'Não (STJ, Súmula 444).')
c('principios', 1, 5, 'Júri: a condenação pode ser executada de imediato?', 'Sim, qualquer que seja o total da pena (STF, Tema 1.068).')
c('principios', 1, 6, 'O que diz o princípio da alteridade?', 'Não se pune conduta que não lesa nem ameaça bem de terceiro.')
c('principios', 1, 6, 'Vender CD e DVD pirata é atípico pela adequação social?', 'Não. É crime (STJ, Súmula 502).')
c('principios', 1, 7, 'Fragmentariedade em uma frase?', 'O Direito Penal protege só os bens mais importantes contra as agressões mais graves.')
c('principios', 1, 7, 'Subsidiariedade em uma frase?', 'O Direito Penal só entra quando os outros ramos não bastam (ultima ratio).')
c('insignificancia', 1, 8, 'Quais os quatro vetores da insignificância?', 'Mínima ofensividade da conduta, nenhuma periculosidade social, reduzidíssima reprovabilidade e inexpressividade da lesão.')
c('insignificancia', 1, 8, 'A insignificância exclui o quê?', 'A tipicidade material.')
c('insignificancia', 1, 8, 'Devolver o bem basta para a insignificância no furto?', 'Não, sozinho não basta (STJ, Tema 1.205).')
c('insignificancia', 1, 9, 'Insignificância em crime contra a Administração Pública, segundo o STJ?', 'Inaplicável (Súmula 599).')
c('insignificancia', 1, 9, 'Insignificância em violência doméstica contra a mulher?', 'Inaplicável a crimes e contravenções (STJ, Súmula 589).')
c('insignificancia', 1, 9, 'Insignificância em rádio clandestina (telecomunicações)?', 'Inaplicável (STJ, Súmula 606).')
c('insignificancia', 1, 9, 'Descaminho: qual o parâmetro de valor para a insignificância?', 'Tributo iludido de até R$ 20 mil; a reiteração afasta, em regra (STJ, Tema 1.218).')
c('insignificancia', 1, 9, 'Contrabando de cigarros: quando cabe a insignificância?', 'Até 1.000 maços, salvo reiteração (STJ, Tema 1.143).')
c('constituicao', 1, 10, 'Quais condutas a CF diz serem inafiançáveis e imprescritíveis?', 'Racismo e ação de grupos armados contra a ordem constitucional e o Estado Democrático.')
c('constituicao', 1, 10, 'Quais são inafiançáveis e insuscetíveis de graça ou anistia?', 'Tortura, tráfico, terrorismo e crimes hediondos.')
c('constituicao', 1, 10, 'Idade da inimputabilidade penal na Constituição?', 'Menores de 18 anos.')
c('tempo', 2, 1, 'Teoria do tempo do crime?', 'Atividade: momento da ação ou omissão.')
c('tempo', 2, 1, 'Mnemônico LUTA?', 'Lugar = Ubiquidade; Tempo = Atividade.')
c('tempo', 2, 2, 'Abolitio criminis: o que cessa e o que permanece?', 'Cessam a execução e os efeitos penais; permanecem os civis.')
c('tempo', 2, 2, 'Quem aplica a lei mais benéfica depois do trânsito em julgado?', 'O juízo da execução (STF, Súmula 611).')
c('tempo', 2, 2, 'Crime continuado ou permanente e lei mais grave?', 'Aplica-se a mais grave se vigente antes de cessar a continuidade ou a permanência (Súmula 711).')
c('tempo', 2, 2, 'Pode combinar partes de duas leis penais?', 'Não. Aplica-se por inteiro a mais favorável (STF, Tema 169; STJ, Súmula 501).')
c('tempo', 2, 2, 'O que é continuidade normativo-típica?', 'O artigo é revogado, mas a conduta continua crime em outro dispositivo.')
c('tempo', 2, 3, 'Lei excepcional e temporária valem depois de encerradas?', 'Sim, para os fatos praticados na vigência (ultratividade).')
c('espaco', 2, 4, 'Teoria do lugar do crime?', 'Ubiquidade: conduta, resultado ocorrido ou que deveria ocorrer.')
c('espaco', 2, 4, 'Embarcação brasileira pública no exterior é território nacional?', 'Sim, onde quer que se encontre.')
c('espaco', 2, 4, 'E a embarcação brasileira mercante ou privada?', 'Só em alto-mar (aeronave: no espaço aéreo correspondente).')
c('espaco', 2, 4, 'Largura do mar territorial brasileiro?', '12 milhas marítimas (Lei nº 8.617/1993).')
c('espaco', 2, 5, 'Casos de extraterritorialidade incondicionada do art. 7º, I?', 'Vida ou liberdade do Presidente; patrimônio ou fé pública da Administração; Administração por quem está a seu serviço; genocídio por brasileiro ou domiciliado.')
c('espaco', 2, 5, 'Quais as condições da extraterritorialidade condicionada?', 'Entrar no país; punível também lá; admitir extradição; não ter sido absolvido nem cumprido pena; não ter sido perdoado nem extinta a punibilidade.')
c('espaco', 2, 5, 'Estrangeiro contra brasileiro no exterior: exigências extras?', 'Extradição não pedida ou negada e requisição do Ministro da Justiça.')
c('espaco', 2, 5, 'Princípio da bandeira (representação) cobre o quê?', 'Crimes em aeronave ou embarcação brasileira privada no exterior, ali não julgados.')
c('prazos', 2, 6, 'Pena cumprida no estrangeiro pelo mesmo crime?', 'Diversa: atenua. Idêntica: é computada.')
c('prazos', 2, 6, 'Quem homologa sentença estrangeira?', 'O STJ.')
c('prazos', 2, 6, 'Como se conta prazo penal?', 'Inclui o dia do começo, pelo calendário comum, sem prorrogação.')
c('prazos', 2, 6, 'O que se despreza na pena?', 'Frações de dia (privativas e restritivas) e frações da moeda na multa.')
c('interpretacao', 2, 7, 'Interpretação quanto ao sujeito?', 'Autêntica, doutrinária e jurisprudencial.')
c('interpretacao', 2, 7, 'A exposição de motivos do CP é que interpretação?', 'Doutrinária.')
c('interpretacao', 2, 7, 'Analogia é admitida no Direito Penal?', 'Só em favor do réu (in bonam partem).')
c('interpretacao', 2, 7, 'Diferença entre interpretação analógica e analogia?', 'Na interpretação analógica a lei dá exemplos e uma fórmula genérica; a analogia preenche lacuna.')
c('interpretacao', 2, 8, 'Os quatro critérios do conflito aparente?', 'Subsidiariedade, especialidade, consunção e alternatividade (SECA).')
c('interpretacao', 2, 8, 'Falso que se esgota no estelionato?', 'É absorvido (STJ, Súmula 17).')
c('interpretacao', 2, 9, 'Quem pode renunciar à imunidade diplomática?', 'Só o Estado que envia o agente, de forma expressa.')
c('interpretacao', 2, 9, 'Limite da imunidade material do vereador?', 'Circunscrição do município e relação com o mandato (STF, Tema 469).')

from aula03 import CARTOES, TEMAS
for x in CARTOES: c(*x)
import aula04
for x in aula04.CARTOES: c(*x)
import aula05
for x in aula05.CARTOES: c(*x)
import aula06
for x in aula06.CARTOES: c(*x)
import aula07
for x in aula07.CARTOES: c(*x)
import aula08
for x in aula08.CARTOES: c(*x)
import aula09
for x in aula09.CARTOES: c(*x)
import aula10
for x in aula10.CARTOES: c(*x)
import aula11
for x in aula11.CARTOES: c(*x)
import aula12
for x in aula12.CARTOES: c(*x)
import aula13
for x in aula13.CARTOES: c(*x)
import aula14
for x in aula14.CARTOES: c(*x)
aulas = {n: ler(n) for n in prontas}
temas = [('principios', 'Princípios'), ('insignificancia', 'Insignificância'), ('constituicao', 'Regras penais da Constituição'), ('tempo', 'Lei penal no tempo'), ('espaco', 'Lei penal no espaço'), ('prazos', 'Sentença estrangeira e prazos'), ('interpretacao', 'Interpretação, conflito e imunidades')] + TEMAS + aula04.TEMAS + aula05.TEMAS + aula06.TEMAS + aula07.TEMAS + aula08.TEMAS + aula09.TEMAS + aula10.TEMAS + aula11.TEMAS + aula12.TEMAS + aula13.TEMAS + aula14.TEMAS
cartoes = [{'id': f'c9{i:03d}', 'tema': t, 'p': p, 'r': r, 'aula': f'aula-{a:02d}', 'bloco': b,
            'fonte': f"Aula {a} · {aulas[a]['blocos'][b - 1]['titulo']}"} for i, (t, a, b, p, r) in enumerate(C, 1)]
grava('flashcards.json', {'versao': 1, 'temas': [{'id': i, 'nome': n} for i, n in temas], 'cartoes': cartoes})
print(len(cartoes), 'cartões')
