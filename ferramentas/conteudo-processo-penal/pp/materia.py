"""Trilha, índice e flashcards de Direito Processual Penal. Rodar depois das aulas: python -I materia.py"""
import json, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from comum import DEST

ler = lambda n: json.loads((DEST / f'aula-{n:02d}.json').read_text(encoding='utf-8'))
grava = lambda nome, d: (DEST / nome).write_text(json.dumps(d, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

# --- trilha: as 14 aulas planejadas a partir do edital; só as prontas abrem ---
plano = [
    ('Módulo 1 · Ação penal', 'Quem acusa, quando pode acusar e como o processo começa.', [
        (1, 'Ação penal: conceito, condições e ação pública', 5),
        (2, 'Ação pública condicionada: representação e requisição', 4),
        (3, 'Ação privada, subsidiária, denúncia e queixa', 4),
        (4, 'Termo circunstanciado, Juizado Especial e ANPP', 5)]),
    ('Módulo 2 · Prova', 'Como os fatos se provam no processo e o que não pode ser usado.', [
        (5, 'Teoria da prova: conceito, objeto, classificação e ônus', 4),
        (6, 'Provas ilícitas e derivadas', 5),
        (7, 'Perícia, corpo de delito, cadeia de custódia e local de crime', 5),
        (8, 'Interrogatório, confissão e ofendido', 3),
        (9, 'Testemunhas, reconhecimento, acareação, documentos e indícios', 3),
        (10, 'Busca e apreensão', 5)]),
    ('Módulo 3 · Investigação e prisão', 'O trabalho da polícia antes do processo e as regras da prisão.', [
        (11, 'Inquérito policial e diligências investigatórias', 5),
        (12, 'Prazos, arquivamento do inquérito e identificação criminal', 4),
        (13, 'Prisão: conceito, espécies, mandado e cumprimento', 4),
        (14, 'Prisão em flagrante', 5)]),
]
prontas = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14}
modulos = [{'id': f'm{i}', 'titulo': t, 'objetivo': o, 'aulas': [{'id': f'aula-{n:02d}', 'numero': n, 'titulo': nome, 'peso': p, 'status': 'pronta' if n in prontas else 'breve'} for n, nome, p in aulas]} for i, (t, o, aulas) in enumerate(plano, 1)]
grava('materia.json', {
    'id': 'direito-processual-penal', 'nome': 'Direito Processual Penal',
    'edital': {'origem': 'Edital PRF/Cebraspe nº 1, de 18/01/2021 (último edital publicado).', 'itens': [
        '1 Ação penal. 1.1 Conceito. 1.2 Características. 1.3 Espécies. 1.4 Condições.',
        '2 Termo Circunstanciado de Ocorrência (Lei nº 9.099/1995). 2.1 Atos processuais: forma, lugar e tempo.',
        '3 Prova. 3.1 Conceito, objeto, classificação. 3.2 Preservação de local de crime. 3.3 Requisitos e ônus da prova. 3.4 Provas ilícitas. 3.5 Meios de prova: pericial, interrogatório, confissão, perguntas ao ofendido, testemunhas, reconhecimento de pessoas e coisas, acareação, documentos, indícios. 3.6 Busca e apreensão: pessoal, domiciliar, requisitos, restrições, horários.',
        '4 Prisão. 4.1 Conceito, formalidades, espécies e mandado de prisão e cumprimento. 4.2 Prisão em flagrante.',
        '5 Identificação Criminal (art. 5º, LVIII, da Constituição Federal e art. 3º da Lei nº 12.037/2009).',
        '6 Diligências Investigatórias (art. 6º e 13 do CPP).']},
    'trilhaNota': 'Por que nesta ordem: primeiro como a acusação nasce, depois como os fatos se provam e, por fim, o trabalho de rua do policial: investigação e prisão.',
    'orientacao': 'Siga as aulas na ordem. As que aparecem “em breve” ainda estão sendo escritas.',
    'modulos': modulos,
    'aulas': [{'id': f'aula-{n:02d}', 'arquivo': f'aula-{n:02d}.json', 'numero': n, 'titulo': ler(n)['titulo']} for n in sorted(prontas)],
})
grava('podcast.json', {'versao': 1, 'episodios': []})

# --- flashcards: (tema, aula, tópico, pergunta, resposta) ---
C = []
def c(tema, aula, bloco, p, r): C.append((tema, aula, bloco, p, r))

c('acao', 1, 1, 'Qual peça inicia a ação pública e qual inicia a privada?', 'Denúncia (Ministério Público) e queixa (ofendido).')
c('acao', 1, 1, 'O que a denúncia ou a queixa precisa conter (art. 41)?', 'Fato com circunstâncias, qualificação do acusado, classificação do crime e, quando necessário, rol de testemunhas.')
c('acao', 1, 1, 'Por que se diz que a ação penal é abstrata?', 'Porque existe mesmo que o pedido de condenação seja julgado improcedente.')
c('acao', 1, 2, 'Três casos de rejeição da denúncia (art. 395)?', 'Inépcia; falta de pressuposto processual ou condição da ação; falta de justa causa.')
c('acao', 1, 2, 'Condições genéricas da ação penal?', 'Possibilidade jurídica do pedido, interesse de agir e legitimidade.')
c('acao', 1, 2, 'Recurso contra a decisão que não recebe a denúncia?', 'Recurso em sentido estrito (CPP, art. 581, I).')
c('acao', 1, 3, 'O que é justa causa?', 'Lastro mínimo: prova da materialidade e indícios suficientes de autoria.')
c('especies', 1, 4, 'Se a lei nada diz, qual é a ação penal?', 'Pública incondicionada (CP, art. 100).')
c('especies', 1, 4, 'Ação penal nas contravenções?', 'Pública incondicionada (LCP, art. 17).')
c('especies', 1, 4, 'Crime contra patrimônio ou interesse da União, Estado ou Município: qual ação?', 'Pública, seja qual for o crime (CPP, art. 24, § 2º).')
c('especies', 1, 5, 'Quem promove a ação penal pública?', 'Privativamente, o Ministério Público (CF, art. 129, I).')
c('especies', 1, 5, 'O inquérito é indispensável para a denúncia?', 'Não. O MP o dispensa se já tem elementos (CPP, art. 39, § 5º).')
c('principios', 1, 6, 'Prazo para o MP oferecer denúncia?', '5 dias com réu preso; 15 dias com réu solto ou afiançado (art. 46).')
c('principios', 1, 6, 'O MP pode desistir da ação penal?', 'Não (art. 42). Pode pedir absolvição, que não vincula o juiz (art. 385).')
c('principios', 1, 6, 'Exceções à obrigatoriedade?', 'Transação penal e acordo de não persecução penal.')
c('principios', 1, 7, 'A ação pública é divisível ou indivisível para o STF e o STJ?', 'Divisível. A indivisibilidade é da ação privada (art. 48).')
c('principios', 1, 7, 'Diferença entre arquivamento implícito e indireto?', 'Implícito: omitir réu ou fato sem justificar (não aceito). Indireto: MP não denuncia por achar o juízo incompetente.')
c('arquivamento', 1, 8, 'Prazo da vítima para pedir revisão do arquivamento?', '30 dias do recebimento da comunicação (art. 28, § 1º).')
c('arquivamento', 1, 8, 'Quem mais pode provocar a revisão do arquivamento, segundo o STF?', 'O juiz, em caso de patente ilegalidade ou teratologia.')
c('arquivamento', 1, 8, 'Arquivado o inquérito, quando pode haver ação penal?', 'Só com novas provas (STF, Súmula 524).')
c('arquivamento', 1, 8, 'Quando cabe a ação privada subsidiária?', 'Só na inércia do MP no prazo legal. Arquivar ou pedir diligências não é inércia.')

c('condicionada', 2, 1, 'Na ação pública condicionada, quem oferece a denúncia?', 'O Ministério Público. A vítima só autoriza, por representação.')
c('condicionada', 2, 1, 'Quando um crime é de ação pública condicionada?', 'Só quando a lei diz: "somente se procede mediante representação" (ou requisição).')
c('condicionada', 2, 2, 'A quem pode ser feita a representação (art. 39)?', 'Ao juiz, ao Ministério Público ou à autoridade policial, por escrito ou oralmente.')
c('condicionada', 2, 2, 'Sem representação, a polícia pode instaurar inquérito no crime condicionado?', 'Não (CPP, art. 5º, § 4º).')
c('condicionada', 2, 2, 'Morta a vítima, quem pode representar?', 'Cônjuge (e companheiro), ascendente, descendente ou irmão (art. 24, § 1º).')
c('condicionada', 2, 3, 'Prazo de decadência da representação e termo inicial?', '6 meses, contados do dia em que a vítima sabe quem é o autor (art. 38).')
c('condicionada', 2, 3, 'Prazo para representar na violência doméstica contra a mulher?', '12 meses da ciência da autoria (Lei 15.438/2026).')
c('condicionada', 2, 4, 'Até quando a vítima pode se retratar da representação?', 'Até o OFERECIMENTO da denúncia (art. 25), não o recebimento.')
c('condicionada', 2, 4, 'Cabe retratação da retratação?', 'Sim: nova representação, se ainda dentro do prazo decadencial.')
c('condicionada', 2, 5, 'Na Lei Maria da Penha, como e até quando a vítima desiste da representação?', 'Perante o juiz, em audiência própria, antes do RECEBIMENTO da denúncia, ouvido o MP (art. 16).')
c('condicionada', 2, 5, 'Ação penal na lesão corporal com violência doméstica contra a mulher?', 'Pública incondicionada (Súmula 542 do STJ).')
c('condicionada', 2, 6, 'Crime contra a honra de servidor em razão das funções: quem pode agir?', 'O ofendido, por queixa, ou o MP, mediante representação (Súmula 714 do STF).')
c('condicionada', 2, 6, 'A requisição do Ministro da Justiça obriga o MP a denunciar?', 'Não. O MP continua avaliando a justa causa.')
c('condicionada', 2, 7, 'Lesão leve e lesão culposa: qual ação?', 'Pública condicionada à representação (Lei 9.099, art. 88).')
c('condicionada', 2, 7, 'Estelionato depende de representação?', 'Não mais: a Lei 15.397/2026 revogou o § 5º do art. 171; é pública incondicionada.')
c('condicionada', 2, 7, 'Estupro depende de representação?', 'Não: é pública incondicionada desde a Lei 13.718/2018 (CP, art. 225).')

c('privada', 3, 1, 'Em crime de ação privada, a polícia pode abrir inquérito de ofício?', 'Não: só a requerimento de quem pode oferecer a queixa (CPP, art. 5º, § 5º).')
c('privada', 3, 1, 'Exemplo de ação privada personalíssima?', 'Induzimento a erro essencial no casamento (CP, art. 236): morta a vítima, ninguém a substitui.')
c('privada', 3, 2, 'Morta a vítima, quem pode oferecer queixa e em que ordem?', 'Cônjuge, ascendente, descendente e irmão, nessa ordem (CPP, arts. 31 e 36).')
c('privada', 3, 2, 'Vítima menor sem representante ou com interesses em conflito: quem age?', 'Curador especial nomeado pelo juiz, de ofício ou a pedido do MP (CPP, art. 33).')
c('privada', 3, 3, 'Quais os princípios da ação privada?', 'Oportunidade, disponibilidade e indivisibilidade.')
c('privada', 3, 3, 'Queixa contra um dos autores obriga a processar quem?', 'Todos (CPP, art. 48), e o MP vela pela indivisibilidade.')
c('privada', 3, 3, 'Prazo para o MP aditar a queixa?', '3 dias; o silêncio significa que não há o que aditar (CPP, art. 46, § 2º).')
c('privada', 3, 4, 'Renúncia: quando ocorre e precisa de aceitação?', 'Antes da queixa; é unilateral e se estende a todos os autores (CPP, art. 49).')
c('privada', 3, 4, 'Receber indenização é renúncia tácita?', 'Não, pelo CP (art. 104). Mas no Juizado a composição civil homologada é renúncia (Lei 9.099, art. 74).')
c('privada', 3, 5, 'Perdão: até quando e precisa de aceitação?', 'Depois da queixa e até o trânsito em julgado; é bilateral e só vale para quem aceita.')
c('privada', 3, 5, 'Silêncio do querelado intimado sobre o perdão significa o quê?', 'Aceitação, após 3 dias (CPP, art. 58).')
c('privada', 3, 6, 'Hipóteses de perempção (CPP, art. 60)?', '30 dias parado; 60 dias sem sucessor; falta injustificada ou sem pedido de condenação; PJ extinta sem sucessor.')
c('privada', 3, 6, 'Há perempção na ação pública ou na subsidiária?', 'Não. Só na privada exclusiva e personalíssima.')
c('privada', 3, 7, 'Quando cabe a ação privada subsidiária?', 'Só na inércia do MP no prazo legal; arquivamento ou pedido de diligência não é inércia.')
c('privada', 3, 7, 'Prazo da subsidiária e o que acontece depois?', '6 meses do fim do prazo do MP; depois o MP ainda pode denunciar (decadência imprópria).')
c('privada', 3, 8, 'O que a procuração da queixa deve conter?', 'Poderes especiais, nome do querelante e menção do fato criminoso (CPP, art. 44).')
c('jecrim', 4, 1, 'O que é infração de menor potencial ofensivo?', 'Todas as contravenções e os crimes com pena máxima de até 2 anos, com ou sem multa (Lei 9.099, art. 61).')
c('jecrim', 4, 1, 'A Lei 9.099 se aplica à violência doméstica contra a mulher?', 'Não, qualquer que seja a pena (Lei Maria da Penha, art. 41).')
c('jecrim', 4, 2, 'Autor assinou o compromisso de ir ao Juizado. Flagrante? Fiança?', 'Nenhum dos dois (Lei 9.099, art. 69, parágrafo único).')
c('jecrim', 4, 2, 'Só o delegado pode lavrar TCO?', 'Não. Para o STF (ADI 5.637), o TCO não é ato de investigação e pode ser lavrado por outras polícias.')
c('jecrim', 4, 3, 'Quando a lesão culposa no trânsito perde os benefícios da Lei 9.099?', 'Álcool ou substância psicoativa, racha, ou mais de 50 km/h acima da máxima (CTB, art. 291, § 1º).')
c('jecrim', 4, 3, 'Usuário de droga flagrado (art. 28): o que se faz?', 'Nunca flagrante: TCO e compromisso de comparecer; sem juiz, a polícia faz no local, sem detê-lo.')
c('jecrim', 4, 4, 'Efeito da composição civil homologada na ação privada ou condicionada?', 'Renúncia ao direito de queixa ou representação (Lei 9.099, art. 74, parágrafo único).')
c('jecrim', 4, 5, 'Transação penal gera reincidência?', 'Não. Só impede novo benefício em 5 anos (Lei 9.099, art. 76, § 4º).')
c('jecrim', 4, 5, 'Descumpriu a transação penal. E agora?', 'Retoma-se o caso e o MP pode denunciar (Súmula Vinculante 35).')
c('jecrim', 4, 6, 'Acusado não encontrado no Juizado: citação por edital?', 'Não. As peças vão ao juízo comum (Lei 9.099, art. 66, parágrafo único).')
c('jecrim', 4, 7, 'Suspensão condicional do processo: qual pena olhar?', 'A mínima, igual ou inferior a 1 ano, dentro ou fora do Juizado (Lei 9.099, art. 89).')
c('jecrim', 4, 7, 'Período de prova da suspensão do processo?', '2 a 4 anos; a prescrição não corre durante ele.')
c('anpp', 4, 8, 'Requisitos do ANPP?', 'Confissão formal e circunstanciada, sem violência ou grave ameaça e pena mínima inferior a 4 anos (CPP, art. 28-A).')
c('anpp', 4, 8, 'O juiz pode obrigar o MP a oferecer o ANPP?', 'Não. Recusado, o investigado pede remessa ao órgão superior do MP (art. 28-A, § 14).')
c('anpp', 4, 8, 'Serviço à comunidade no ANPP dura quanto?', 'A pena mínima diminuída de um a dois terços (art. 28-A, III).')
c('anpp', 4, 8, 'Quando não cabe ANPP?', 'Cabível transação; reincidente ou habitual; benefício nos últimos 5 anos; violência doméstica ou contra a mulher por razão de gênero.')
c('prova', 5, 1, 'O juiz pode condenar só com base no inquérito?', 'Não (CPP, art. 155), salvo provas cautelares, não repetíveis e antecipadas.')
c('prova', 5, 1, 'Diferença entre prova e elemento informativo?', 'Prova é produzida em juízo, com contraditório; elemento informativo vem da investigação, sem contraditório.')
c('prova', 5, 2, 'Qual o sistema de apreciação da prova adotado como regra?', 'Livre convencimento motivado (persuasão racional). No júri, íntima convicção; em exceções, prova tarifada.')
c('prova', 5, 2, 'Exemplos de prova tarifada no CPP?', 'Estado das pessoas pela lei civil (art. 155, par. único) e morte do acusado só com certidão de óbito (art. 62).')
c('prova', 5, 2, 'A confissão supre o exame de corpo de delito?', 'Não (CPP, art. 158). A confissão vale como as demais provas e é divisível e retratável.')
c('prova', 5, 3, 'Fato incontroverso precisa de prova no processo penal?', 'Sim. Não há confissão tácita nem presunção de veracidade de fato não impugnado.')
c('prova', 5, 3, 'O que independe de prova?', 'Fatos axiomáticos, notórios, presunções legais absolutas e fatos inúteis.')
c('prova', 5, 4, 'Prova real e prova pessoal?', 'Real vem de uma coisa (arma, vestígio); pessoal vem de uma pessoa (depoimento, laudo).')
c('prova', 5, 4, 'Prova não plena serve para quê?', 'Para medidas cautelares; sozinha, não sustenta condenação.')
c('prova', 5, 5, 'Só valem as provas previstas no CPP?', 'Não. Admitem-se provas inominadas ou atípicas, desde que lícitas.')
c('prova', 5, 5, 'Requisito da prova emprestada para o STJ?', 'Contraditório sobre ela; não se exige identidade de partes.')
c('prova', 5, 6, 'A quem cabe o ônus da prova?', 'A quem alega (CPP, art. 156). Fundada dúvida sobre excludente leva à absolvição (art. 386, VI).')
c('prova', 5, 7, 'O juiz pode ordenar prova de ofício?', 'Sim: produção antecipada de provas urgentes e relevantes (art. 156, I) e diligências para dúvida relevante (II).')
c('prova', 5, 7, 'O que o STF decidiu sobre o art. 3º-A?', 'Juiz não substitui as partes, mas pode, pontualmente, determinar diligências para dúvida relevante (ADI 6.298).')
c('prova', 5, 8, 'Recusar o bafômetro é crime?', 'Não, mas é infração gravíssima (CTB, art. 165-A): multa x10 e suspensão por 12 meses.')
c('prova', 5, 8, 'O que o investigado não pode recusar?', 'Identificação datiloscópica e reconhecimento de pessoa (postura passiva).')

c('ilicitas', 6, 1, 'O que é prova ilícita (CPP, art. 157)?', 'A obtida com violação a normas constitucionais ou legais. É inadmissível e deve ser desentranhada.')
c('ilicitas', 6, 1, 'Prova ilícita colhida no inquérito pode ser usada no processo?', 'Não. A inadmissibilidade vale em qualquer fase (CF, art. 5º, LVI).')
c('ilicitas', 6, 2, 'Diferença entre prova ilícita e ilegítima?', 'Ilícita viola direito material (obtenção); ilegítima viola direito processual (produção) e segue as nulidades.')
c('ilicitas', 6, 3, 'O que é prova ilícita por derivação?', 'Prova lícita em si, mas descoberta a partir de uma prova ilícita (frutos da árvore envenenada).')
c('ilicitas', 6, 3, 'Onde está prevista a teoria dos frutos da árvore envenenada?', 'No CPP, art. 157, § 1º. A CF não menciona as derivadas.')
c('ilicitas', 6, 4, 'Quando a prova derivada é admitida?', 'Quando não há nexo de causalidade ou quando pode ser obtida por fonte independente (art. 157, § 1º).')
c('ilicitas', 6, 4, 'O que é fonte independente (art. 157, § 2º)?', 'A que, por si só, seguindo os trâmites de praxe da investigação, levaria ao fato objeto da prova.')
c('ilicitas', 6, 5, 'O que acontece com a prova ilícita no processo?', 'É desentranhada e, preclusa a decisão, inutilizada por decisão judicial; as partes podem acompanhar.')
c('ilicitas', 6, 5, 'A prova ilícita anula o processo?', 'Não. Cai a prova; o processo segue com as provas válidas.')
c('ilicitas', 6, 5, 'O juiz que viu a prova ilícita fica impedido de sentenciar?', 'Não. O STF declarou inconstitucional o § 5º do art. 157 (ADI 6.298).')
c('ilicitas', 6, 6, 'Prova ilícita pode ser usada a favor do réu?', 'Sim, pela proporcionalidade, para provar a inocência. Nunca para condenar.')
c('ilicitas', 6, 7, 'Quem pode determinar interceptação telefônica?', 'Só o juiz competente (Lei 9.296, art. 1º). Não cabe para crime punido no máximo com detenção.')
c('ilicitas', 6, 7, 'Gravação de conversa por um dos interlocutores é lícita?', 'Sim, segundo o STF (Tema 237). Não é interceptação.')
c('ilicitas', 6, 8, 'O policial pode ler o WhatsApp do celular apreendido?', 'Não sem autorização judicial: para o STJ, é prova ilícita.')
c('ilicitas', 6, 8, 'Quando a busca pessoal dispensa mandado?', 'Na prisão, na fundada suspeita objetiva de arma ou corpo de delito, ou no curso de busca domiciliar (art. 244).')
c('ilicitas', 6, 8, 'Quando é lícita a entrada em casa sem mandado?', 'Com fundadas razões de flagrante, justificadas depois, a qualquer hora (STF, Tema 280).')

c('pericia', 7, 1, 'O que é corpo de delito?', 'O conjunto de vestígios deixados pela infração.')
c('pericia', 7, 1, 'A confissão supre o exame de corpo de delito?', 'Não. Havendo vestígios, o exame é indispensável (art. 158).')
c('pericia', 7, 2, 'Vestígios desapareceram: o que pode suprir o exame?', 'A prova testemunhal (art. 167).')
c('pericia', 7, 2, 'Quais crimes têm prioridade no exame de corpo de delito?', 'Violência doméstica contra a mulher e violência contra criança, adolescente, idoso ou pessoa com deficiência.')
c('pericia', 7, 3, 'Quantos peritos: oficial e não oficial?', 'Um oficial; na falta, duas pessoas idôneas com diploma superior, que prestam compromisso.')
c('pericia', 7, 3, 'Quando o assistente técnico começa a atuar?', 'Depois de admitido pelo juiz e de concluído o laudo oficial.')
c('pericia', 7, 4, 'Prazo do laudo pericial?', 'Até 10 dias, prorrogável em casos excepcionais.')
c('pericia', 7, 4, 'O juiz fica preso ao laudo?', 'Não. Pode aceitar ou rejeitar, no todo ou em parte (art. 182).')
c('pericia', 7, 5, 'Prazo mínimo para a autópsia?', 'Pelo menos 6 horas depois do óbito, salvo sinais evidentes de morte.')
c('pericia', 7, 6, 'Onde começa a cadeia de custódia?', 'Na preservação do local ou no procedimento em que se detecta o vestígio.')
c('pericia', 7, 6, 'Quem responde por preservar o vestígio reconhecido?', 'O agente público que o reconheceu.')
c('pericia', 7, 7, 'Quais são as dez etapas da cadeia de custódia?', 'Reconhecimento, isolamento, fixação, coleta, acondicionamento, transporte, recebimento, processamento, armazenamento e descarte.')
c('pericia', 7, 7, 'O que é a fixação do vestígio?', 'A descrição detalhada dele como e onde foi encontrado.')
c('pericia', 7, 8, 'A quebra da cadeia de custódia anula a prova?', 'Não automaticamente: o juiz avalia a confiabilidade com as outras provas (STJ).')
c('pericia', 7, 9, 'Quando os objetos do local podem ser apreendidos?', 'Depois de liberados pelos peritos (art. 6º, II).')
c('pericia', 7, 10, 'Quem pode autorizar a remoção de feridos e veículos antes da perícia no trânsito?', 'A autoridade ou o agente policial que primeiro tomar conhecimento (Lei 5.970/1973).')
c('pericia', 7, 10, 'Condições para remover os veículos sem exame do local?', 'Estar no leito da via, prejudicar o tráfego e haver boletim da ocorrência.')
c('pericia', 7, 10, 'Não preservar o local em sinistro com vítima: que infração?', 'Gravíssima, multa 5 vezes e suspensão (CTB, art. 176, III).')

c('interrogatorio', 8, 1, 'Em que momento da instrução o réu é interrogado?', 'Por último, depois do ofendido e das testemunhas (CPP, art. 400).')
c('interrogatorio', 8, 1, 'Falta de defesa e defesa deficiente: qual a diferença?', 'A falta é nulidade absoluta; a deficiência só anula com prova de prejuízo (STF, Súmula 523).')
c('interrogatorio', 8, 2, 'O silêncio do réu pode pesar contra ele?', 'Não (art. 186, parágrafo único). A parte final do art. 198 está superada.')
c('interrogatorio', 8, 2, 'Dar nome falso à polícia é autodefesa?', 'Não: é crime de falsa identidade (STJ, Súmula 522).')
c('interrogatorio', 8, 3, 'Quais as duas partes do interrogatório?', 'Sobre a pessoa do acusado e sobre os fatos (art. 187).')
c('interrogatorio', 8, 3, 'Como se interroga o surdo e o mudo?', 'Surdo: pergunta escrita, resposta oral. Mudo: pergunta oral, resposta escrita.')
c('interrogatorio', 8, 4, 'Cabe condução coercitiva para interrogatório?', 'Não (STF, ADPF 395 e 444).')
c('interrogatorio', 8, 4, 'Com que antecedência as partes são avisadas da videoconferência?', '10 dias (art. 185, § 3º).')
c('interrogatorio', 8, 5, 'Duas características da confissão (art. 200)?', 'É divisível e retratável.')
c('interrogatorio', 8, 5, 'Existe confissão ficta no processo penal?', 'Não. Silêncio e revelia não tornam o fato verdadeiro.')
c('interrogatorio', 8, 6, 'O juiz precisa usar a confissão para haver atenuante?', 'Não (STJ, Súmula 545 revista em 2025).')
c('interrogatorio', 8, 6, 'Retratou a confissão: ainda há atenuante?', 'Só se a confissão inicial serviu à apuração dos fatos (STJ, Tema 1.194).')
c('interrogatorio', 8, 7, 'O ofendido presta compromisso?', 'Não. Ele presta declarações e não responde por falso testemunho.')
c('interrogatorio', 8, 7, 'O ofendido pode ser conduzido?', 'Sim, se faltar sem motivo justo (art. 201, § 1º).')
c('interrogatorio', 8, 8, 'Escuta especializada × depoimento especial?', 'Escuta: rede de proteção. Depoimento especial: autoridade policial ou judiciária.')
c('interrogatorio', 8, 8, 'Quando o depoimento especial é prova antecipada?', 'Criança com menos de 7 anos ou violência sexual (Lei 13.431, art. 11, § 1º).')

c('testemunhas', 9, 1, 'A testemunha pode levar o depoimento escrito?', 'Não. O depoimento é oral, com breve consulta a apontamentos (art. 204).')
c('testemunhas', 9, 2, 'Quem não presta compromisso?', 'Doentes e deficientes mentais, menores de 14 anos e os parentes do art. 206.')
c('testemunhas', 9, 2, 'Quem é proibido de depor?', 'Quem deve guardar segredo pela função ou profissão, salvo se liberado e quiser (art. 207).')
c('testemunhas', 9, 3, 'Até quando se pode contraditar a testemunha?', 'Antes de iniciado o depoimento (art. 214).')
c('testemunhas', 9, 3, 'Quantas testemunhas no ordinário e no sumário?', '8 no ordinário e 5 no sumário, para cada lado.')
c('testemunhas', 9, 4, 'Quem pode depor por escrito?', 'Presidente e Vice da República e presidentes do Senado, da Câmara e do STF.')
c('testemunhas', 9, 5, 'Primeiro passo do reconhecimento de pessoa?', 'O reconhecedor descreve a pessoa antes de vê-la (art. 226, I).')
c('testemunhas', 9, 5, 'Quem assina o auto de reconhecimento?', 'A autoridade, o reconhecedor e duas testemunhas presenciais.')
c('testemunhas', 9, 6, 'Reconhecimento irregular serve para decretar preventiva?', 'Não (STJ, Tema 1.258).')
c('testemunhas', 9, 6, 'Dá para consertar um reconhecimento viciado repetindo o ato?', 'Não: para o STJ, é prova irrepetível.')
c('testemunhas', 9, 7, 'Entre quem cabe acareação?', 'Acusados, testemunhas e ofendidos, entre si, quando divergirem sobre fato relevante.')
c('testemunhas', 9, 8, 'Quando se podem juntar documentos?', 'Em qualquer fase; para o plenário do Júri, 3 dias úteis antes.')
c('testemunhas', 9, 8, 'O destinatário pode usar a carta particular no processo?', 'Sim, para defender direito seu, mesmo sem consentimento do remetente.')
c('testemunhas', 9, 9, 'O que é indício (art. 239)?', 'Circunstância conhecida e provada que, por indução, leva a concluir outra.')

c('busca', 10, 1, 'Quem pode determinar busca domiciliar?', 'Só o juiz. CPI, delegado e Ministério Público não.')
c('busca', 10, 2, 'O que o CPP e a Constituição protegem como casa?', 'Moradia, quarto de hotel ocupado e local de trabalho não aberto ao público.')
c('busca', 10, 2, 'Entre que horas cumprir mandado domiciliar é abuso de autoridade?', 'Depois das 21h ou antes das 5h (Lei 13.869, art. 22).')
c('busca', 10, 3, 'O que exige o Tema 280 para entrar sem mandado?', 'Fundadas razões anteriores de flagrante dentro da casa, justificadas depois.')
c('busca', 10, 3, 'Fuga para dentro de casa ao ver a polícia justifica a entrada?', 'Para o STF, evidencia fundadas razões (RE 1.492.256).')
c('busca', 10, 4, 'O que o mandado de busca deve conter?', 'Casa e morador (ou pessoa), motivo e fins, assinatura do juiz e do escrivão.')
c('busca', 10, 5, 'Quando a busca pessoal dispensa mandado?', 'Na prisão, com fundada suspeita de arma ou corpo de delito, ou durante busca domiciliar.')
c('busca', 10, 6, 'Nervosismo ou intuição bastam para revistar?', 'Não. É preciso fato concreto e descrito (STJ, RHC 158.580).')
c('busca', 10, 6, 'O que o STF proíbe como motivo de busca pessoal?', 'Raça, sexo, orientação sexual, cor da pele ou aparência física.')
c('busca', 10, 7, 'Busca veicular precisa de mandado?', 'Não, havendo fundada suspeita; salvo veículo usado como moradia.')
c('busca', 10, 7, 'Quem revista mulher?', 'Outra mulher, se isso não atrasar ou prejudicar a diligência.')
c('busca', 10, 8, 'Celular apreendido no flagrante: quando abrir os dados?', 'Com consentimento expresso e livre do dono ou ordem judicial (Tema 977).')

c('inquerito', 11, 1, 'Quem preside o inquérito policial?', 'O delegado de polícia. O MP não preside inquérito.')
c('inquerito', 11, 2, 'Oficiosidade × oficialidade?', 'Oficiosidade: instaura de ofício. Oficialidade: conduzido por órgão do Estado.')
c('inquerito', 11, 2, 'O delegado pode arquivar o inquérito?', 'Não (art. 17).')
c('inquerito', 11, 3, 'O juiz pode condenar só com o inquérito?', 'Não, salvo provas cautelares, não repetíveis e antecipadas. Absolver, pode.')
c('inquerito', 11, 4, 'Recurso contra o indeferimento de abertura de inquérito?', 'Para o chefe de polícia (art. 5º, § 2º).')
c('inquerito', 11, 5, 'Denúncia anônima basta para instaurar inquérito?', 'Não: exige verificação preliminar, salvo quando é o próprio corpo de delito.')
c('inquerito', 11, 6, 'Quando apreender os objetos no local do crime?', 'Depois de liberados pelos peritos (art. 6º, II).')
c('inquerito', 11, 7, 'Prazos dos arts. 13-A e 13-B?', 'Cadastro: 24 h para atender. Localização: juiz tem 12 h; sinal até 30 dias, renovável uma vez.')
c('inquerito', 11, 8, 'O que o defensor acessa no inquérito?', 'O que já está documentado (SV 14); não as diligências em andamento.')
c('inquerito', 11, 8, 'Quem indicia?', 'Só o delegado, por ato fundamentado.')
c('inquerito', 11, 8, 'O que garante o art. 14-A?', 'Defensor para agente de segurança investigado por uso de força letal; 48 horas para constituir.')
c('inquerito', 11, 9, 'Até quando atua o juiz das garantias?', 'Até o oferecimento da denúncia; fora Júri e violência doméstica.')

c('prazos', 12, 1, 'Prazo do inquérito no CPP: preso e solto?', '10 dias (preso) e 30 dias (solto).')
c('prazos', 12, 1, 'De quando se conta o prazo com o indiciado preso?', 'Do dia em que se executa a prisão.')
c('prazos', 12, 2, 'Prorrogação com preso: lei × STF?', 'Lei: uma vez, até 15 dias. STF: cabem novas, fundamentadas, sem soltura automática.')
c('prazos', 12, 3, 'Prazo do inquérito na Lei de Drogas?', '30 dias (preso) e 90 (solto), duplicáveis pelo juiz.')
c('prazos', 12, 3, 'Prazo do inquérito federal com preso?', '15 dias, prorrogáveis por mais 15.')
c('prazos', 12, 4, 'Quando o MP pode devolver o inquérito à polícia?', 'Só para diligência imprescindível à denúncia (art. 16).')
c('prazos', 12, 5, 'Quem arquiva o inquérito?', 'O Ministério Público. O delegado nunca.')
c('prazos', 12, 5, 'Prazo da vítima para pedir revisão do arquivamento?', '30 dias da comunicação.')
c('prazos', 12, 6, 'Arquivamento por falta de provas permite reabrir?', 'Sim, com prova nova (art. 18; Súmula 524).')
c('prazos', 12, 6, 'Arquivamento por atipicidade permite reabrir?', 'Não: coisa julgada material.')
c('identificacao', 12, 7, 'Civilmente identificado passa por identificação criminal?', 'Em regra não; só nas hipóteses da Lei 12.037.')
c('identificacao', 12, 7, 'Identificação criminal essencial à investigação exige o quê?', 'Decisão do juiz.')
c('identificacao', 12, 8, 'Quando o perfil genético é excluído do banco?', 'Na absolvição ou, na condenação, a pedido, 20 anos após cumprida a pena.')

c('prisao', 13, 1, 'Quais são as prisões cautelares?', 'Flagrante, preventiva e temporária.')
c('prisao', 13, 1, 'Condenação pelo júri pode ser executada de imediato?', 'Sim, qualquer que seja a pena (STF, Tema 1.068).')
c('prisao', 13, 2, 'Cabe cautelar para infração punida só com multa?', 'Não.')
c('prisao', 13, 3, 'Qual o prazo da prisão temporária?', '5 + 5 dias; hediondo e equiparado, 30 + 30.')
c('prisao', 13, 4, 'Mandado de prisão pode ser cumprido em casa à noite?', 'Não, sem consentimento só durante o dia.')
c('prisao', 13, 4, 'Qual o período de proteção do eleitor?', 'De 5 dias antes até 48 horas depois da eleição, salvo as exceções.')
c('prisao', 13, 5, 'Sem exibir o mandado, pode prender?', 'Sim, se a infração for inafiançável.')
c('prisao', 13, 6, 'O que o executor faz à noite se o morador não entrega o procurado?', 'Cerca a casa e entra ao amanhecer.')
c('prisao', 13, 6, 'Réu perseguido passa a outro município: o que fazer?', 'Prender onde alcançar e apresentar à autoridade local.')
c('prisao', 13, 7, 'Quando é lícito usar algemas?', 'Resistência, receio de fuga ou perigo, justificado por escrito (SV 11).')
c('prisao', 13, 7, 'Pode atirar em veículo que fura bloqueio?', 'Só se houver risco de morte ou lesão.')
c('prisao', 13, 8, 'Quando um deputado pode ser preso antes da condenação?', 'Em flagrante de crime inafiançável.')
c('prisao', 13, 8, 'Diploma superior dá direito a prisão especial?', 'Não (STF, ADPF 334).')

c('flagrante', 14, 1, 'No flagrante, quem pode e quem deve prender?', 'Qualquer pessoa pode; autoridades policiais e agentes devem.')
c('flagrante', 14, 2, 'Perseguido logo após o crime: qual o flagrante?', 'Impróprio (art. 302, III).')
c('flagrante', 14, 2, 'Encontrado logo depois com a arma: qual o flagrante?', 'Presumido ou ficto (art. 302, IV).')
c('flagrante', 14, 3, 'O que diz a Súmula 145 do STF?', 'Não há crime quando o flagrante preparado torna impossível a consumação.')
c('flagrante', 14, 4, 'Condutor que socorre a vítima é preso em flagrante?', 'Não, nem paga fiança (CTB, art. 301).')
c('flagrante', 14, 4, 'Droga para consumo pessoal gera prisão em flagrante?', 'Não.')
c('flagrante', 14, 5, 'O que o STF exige para entrar em casa sem mandado?', 'Fundadas razões antes, justificadas depois (Tema 280).')
c('flagrante', 14, 6, 'Quem é ouvido primeiro no auto de flagrante?', 'O condutor.')
c('flagrante', 14, 6, 'Falta de testemunha impede o auto?', 'Não; assinam duas pessoas que viram a apresentação.')
c('flagrante', 14, 7, 'Quem é comunicado imediatamente da prisão?', 'Juiz, Ministério Público e família ou pessoa indicada.')
c('flagrante', 14, 7, 'Até que pena o delegado concede fiança?', 'Pena máxima de até 4 anos.')
c('flagrante', 14, 8, 'O que o juiz pode fazer na audiência de custódia?', 'Relaxar, converter em preventiva ou conceder liberdade provisória.')
c('flagrante', 14, 8, 'Qual o prazo da audiência de custódia?', 'Até 24 horas da prisão.')

aulas = {n: ler(n) for n in prontas}
temas = [('acao', 'Ação penal e condições'), ('especies', 'Espécies e titularidade'), ('principios', 'Princípios da ação pública'), ('arquivamento', 'Arquivamento e ação subsidiária'), ('condicionada', 'Representação e requisição'), ('privada', 'Ação privada e queixa'), ('jecrim', 'TCO e Juizado Especial'), ('anpp', 'Acordo de não persecução penal'), ('prova', 'Teoria da prova'), ('ilicitas', 'Provas ilícitas'), ('pericia', 'Perícia e cadeia de custódia'), ('interrogatorio', 'Interrogatório, confissão e ofendido'), ('testemunhas', 'Testemunhas e outros meios de prova'), ('busca', 'Busca e apreensão'), ('inquerito', 'Inquérito policial'), ('prazos', 'Prazos e arquivamento'), ('identificacao', 'Identificação criminal'), ('prisao', 'Prisão: mandado e cumprimento'), ('flagrante', 'Prisão em flagrante')]
cartoes = [{'id': f'c7{i:03d}', 'tema': t, 'p': p, 'r': r, 'aula': f'aula-{a:02d}', 'bloco': b,
            'fonte': f"Aula {a} · {aulas[a]['blocos'][b - 1]['titulo']}"} for i, (t, a, b, p, r) in enumerate(C, 1)]
grava('flashcards.json', {'versao': 1, 'temas': [{'id': i, 'nome': n} for i, n in temas], 'cartoes': cartoes})
print(len(cartoes), 'cartões')
