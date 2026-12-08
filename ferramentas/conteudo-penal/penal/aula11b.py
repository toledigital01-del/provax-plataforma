
# 6 ------------------------------------------------------------------------
B.append(bloco(
'Assédio sexual', 'alta', 'CP, art. 216-A',
lei(('Art. 216-A.', 'CAPÍTULO I-A')),
'Assédio sexual é **constranger alguém com o intuito de obter vantagem ou favorecimento sexual**, **prevalecendo-se da condição de superior hierárquico ou da ascendência** ligada a **emprego, cargo ou função**. A pena é de **detenção de 1 a 2 anos**, **aumentada em até um terço** se a vítima tem **menos de 18 anos** (§ 2º). O **sujeito ativo é próprio**: só quem tem **superioridade** na relação de trabalho ou de função. O crime é **formal**: consuma-se com o **constrangimento**, mesmo que o agente **não obtenha** o favorecimento. **Não há violência nem grave ameaça**: com elas, o crime seria estupro. Como o tipo exige a relação **de emprego, cargo ou função**, a conduta entre colegas de mesmo nível, ou de alguém sem essa ascendência (em regra, o professor com o aluno ou o líder religioso com o fiel), não se encaixa no art. 216-A. Não é crime hediondo e a ação é pública incondicionada.',
['Constranger por vantagem sexual, valendo-se de superioridade no trabalho.', 'Detenção de 1 a 2 anos; + 1/3 se vítima menor de 18.', 'Crime próprio e formal.', 'Sem violência ou grave ameaça.', 'Relação de emprego, cargo ou função.'],
'Chefe que pede em troca do emprego: assédio. Colega de mesmo nível: não.',
['Aplicar a colegas de mesma hierarquia.', 'Exigir que o agente obtenha a vantagem.', 'Chamar de assédio o constrangimento com violência.'],
[
 apx(8, 'José tem classe superior à de Maria e constrangeu a subordinada, sem violência, para obter sexo oral: assédio sexual.', 'CP, art. 216-A'),
 apx(9, 'O crime é formal: consuma-se com o constrangimento, ainda que o agente não consiga a vantagem sexual. Paulo, diretor, usou a demissão para constranger Joana.', 'CP, art. 216-A'),
 apx(10, 'O diretor usou a posição de chefe para constranger a subordinada, sem violência ou grave ameaça: assédio sexual.', 'CP, art. 216-A'),
 ce('O assédio sexual exige que o agente empregue violência ou grave ameaça contra o subordinado.', 'E', 'O constrangimento do art. 216-A se faz pela posição de superioridade. Com violência ou grave ameaça, o crime é estupro.', 'CP, arts. 213 e 216-A'),
 ce('A pena do assédio sexual é aumentada em até um terço se a vítima é menor de 18 anos.', 'C', 'É o § 2º do art. 216-A.', 'CP, art. 216-A, § 2º'),
 ce('Comete assédio sexual o colega de mesma hierarquia que insiste em convites de natureza sexual para uma colega de trabalho.', 'E', 'Falta a superioridade hierárquica ou a ascendência. O fato pode ser outro crime ou infração, mas não o do art. 216-A.', 'CP, art. 216-A'),
]))

# 7 ------------------------------------------------------------------------
B.append(bloco(
'Registro e divulgação de cenas íntimas (arts. 216-B e 218-C)', 'media', 'CP, arts. 216-B e 218-C',
lei(('Art. 216-B.', 'CAPÍTULO II'), ('Art. 218-C.', 'CAPÍTULO III')),
'O **art. 216-B** pune quem **produz, fotografa, filma ou registra**, por qualquer meio, **cena de nudez ou ato sexual ou libidinoso de caráter íntimo e privado, sem autorização dos participantes**: **detenção de 6 meses a 1 ano e multa**. A mesma pena vale para quem faz **montagem** que **inclui uma pessoa** em cena de nudez ou ato sexual (parágrafo único), como o deepfake. O **art. 218-C** pune quem **oferece, troca, transmite, vende, distribui, publica ou divulga** foto ou vídeo com **cena de estupro** ou de estupro de vulnerável, ou que faça **apologia** a eles, ou, **sem o consentimento da vítima**, **cena de sexo, nudez ou pornografia**: **4 a 10 anos e multa** (Lei nº 15.280/2025), se não houver crime mais grave. A pena sobe **de 1/3 a 2/3** quando o agente tem ou teve **relação íntima de afeto** com a vítima ou age com **fim de vingança ou humilhação**. **Não há crime** quando a publicação é **jornalística, científica, cultural ou acadêmica** e usa **recurso que impossibilita identificar a vítima**, ressalvada a **autorização prévia** se for maior de 18 anos. Se a vítima é **criança ou adolescente**, o ECA (art. 241-A) trata da divulgação de pornografia infantil.',
['216-B: registrar cena íntima sem autorização: 6 meses a 1 ano e multa.', 'Montagem que insere pessoa em cena sexual: mesma pena.', '218-C: divulgar cena de estupro ou cena íntima sem consentimento: 4 a 10 anos.', 'Aumento de 1/3 a 2/3: afeto, vingança ou humilhação.', 'Exclusão de ilicitude: publicação jornalística ou científica que oculta a vítima.'],
'Gravar sem autorização: 216-B. Espalhar: 218-C.',
['Trocar o 216-B pelo 218-C: um registra, o outro divulga.', 'Achar que borrar só o rosto do agressor exclui o crime.', 'Esquecer o aumento por vingança ou humilhação.'],
[
 qc('Q3306768', 'C', 'A montagem que usa o rosto de uma pessoa para simular cena de ato sexual é punida com a mesma pena do registro não autorizado (parágrafo único do art. 216-B).', 'CP, art. 216-B, parágrafo único', C_ + 'MPE-CE · Técnico Ministerial · 2025'),
 qc('Q3170611', 'C', 'A exclusão de ilicitude do § 2º do art. 218-C cobre a divulgação acadêmica, e a autorização da vítima maior de 18 anos afasta o crime: não se configura o delito.', 'CP, art. 218-C, § 2º', C_ + 'TRF 6ª Região · Técnico Judiciário · Agente de Polícia Judicial · 2025'),
 qc('Q4447897', 'E', 'Dois agentes em comunhão de desígnios praticaram estupro de vulnerável com o aumento do estupro coletivo (art. 226, IV, “a”). Tiago divulgou a cena com fim de humilhação, o que sobe a pena do art. 218-C (§ 1º). O pesquisador não está amparado: a excludente exige recurso que impeça identificar a vítima, e Júlia continuou identificável.', 'CP, arts. 217-A, 218-C e 226, IV, “a”', C_ + 'PC-MA · Delegado de Polícia Civil · 3ª Classe · 2026'),
 ce('Para o crime do art. 216-B, o agente precisa divulgar o conteúdo íntimo registrado sem autorização.', 'E', 'O art. 216-B pune produzir ou registrar. Divulgar é o art. 218-C.', 'CP, arts. 216-B e 218-C'),
 ce('A pena do art. 218-C é aumentada de 1/3 a 2/3 se o agente age com fim de vingança ou humilhação.', 'C', 'É o aumento do § 1º, que vale também para quem tem ou teve relação íntima de afeto com a vítima.', 'CP, art. 218-C, § 1º'),
]))

# 8 ------------------------------------------------------------------------
B.append(bloco(
'Corrupção de menores e satisfação de lascívia (arts. 218 e 218-A)', 'media', 'CP, arts. 218 e 218-A',
lei(('Art. 218.', 'Favorecimento da prostituição ou de outra forma de exploração sexual de criança')),
'No **art. 218**, o agente **induz alguém menor de 14 anos a satisfazer a lascívia de outra pessoa**: **6 a 14 anos e multa** (Lei nº 15.280/2025). A vítima é levada a **agir** para o prazer de um terceiro. No **art. 218-A**, o agente **pratica, na presença de menor de 14 anos, conjunção carnal ou outro ato libidinoso**, ou **induz o menor a presenciar**, **para satisfazer lascívia própria ou alheia**: **5 a 12 anos e multa**. Aqui a vítima só **assiste**. É preciso o **fim de satisfazer a lascívia**: quem tem relação na casa onde a criança acorda, sem saber, não comete o crime. Se o agente pratica ato libidinoso **com** a criança, é **estupro de vulnerável**. Não confunda o art. 218 com a **corrupção de menores do ECA** (art. 244-B): são crimes diferentes. Os arts. 218 e 218-A **não** estão na lista de **crimes hediondos**.',
['218: induzir menor de 14 a satisfazer a lascívia de outrem: 6 a 14 anos.', '218-A: praticar ato na presença do menor de 14 ou induzi-lo a presenciar: 5 a 12 anos.', 'Exige o fim de satisfazer lascívia.', 'Se há ato libidinoso com a criança: art. 217-A.', 'Não são hediondos.'],
'218: faz para outro. 218-A: assiste. 217-A: sofre o ato.',
['Dar a pena antiga (2 a 5 e 2 a 4 anos).', 'Aplicar o 218-A sem o fim de satisfazer lascívia.', 'Confundir com a corrupção de menores do ECA.'],
[
 apx(17, 'Gumercinda e Caio nem perceberam que Joaquim acordou: faltou o fim de satisfazer a lascívia por meio da presença da criança. Não há dolo do art. 218-A.', 'CP, art. 218-A'),
 apx(18, 'Maria induziu a menina de 12 anos a assistir à intimidade sexual de Joana, para satisfazer a lascívia desta: é o art. 218-A (induzir a presenciar). Não é o art. 218, em que a vítima age para satisfazer a lascívia alheia.', 'CP, art. 218-A'),
 qc('Q2388749', 'E', 'João induziu Maria, menor de 14 anos, a satisfazer a lascívia de Paulo: é o crime do art. 218, chamado de corrupção de menores.', 'CP, art. 218', C_ + 'PC-PE · Delegado de Polícia · 2024'),
 ce('No art. 218-A a vítima menor de 14 anos apenas presencia o ato; no art. 218 ela é induzida a satisfazer a lascívia de outra pessoa.', 'C', 'É a diferença entre os dois tipos.', 'CP, arts. 218 e 218-A'),
 ce('Desde a Lei nº 15.280/2025, a pena do art. 218 é de 6 a 14 anos e multa.', 'C', 'A Lei nº 15.280/2025 aumentou a pena do art. 218.', 'CP, art. 218'),
]))

# 9 ------------------------------------------------------------------------
B.append(bloco(
'Exploração sexual de menor de 18 anos ou de vulnerável (art. 218-B)', 'alta', 'CP, art. 218-B',
lei(('Art. 218-B.', 'Divulgação de cena')),
'No **art. 218-B** o agente **submete, induz ou atrai** à **prostituição ou outra forma de exploração sexual** alguém **menor de 18 anos** (ou sem discernimento por enfermidade ou deficiência mental), **facilita** essa situação ou **impede ou dificulta que a vítima a abandone**. A pena é de **7 a 16 anos e multa** (Lei nº 15.280/2025, que **revogou o § 1º**). Incorrem nas mesmas penas (§ 2º): **quem pratica conjunção carnal ou outro ato libidinoso com maior de 14 e menor de 18 anos na situação de exploração** (o cliente) e **o proprietário, gerente ou responsável pelo local**; neste último caso, a condenação tem como **efeito obrigatório** a **cassação da licença de funcionamento** (§ 3º). O **consentimento** do adolescente **não** importa: a lei protege o menor de 18 anos. O crime é **hediondo**. Se a vítima é **menor de 14 anos**, o ato sexual é estupro de vulnerável (art. 217-A). Exploração de adolescente em **rodovia federal** é situação que interessa de perto à PRF.',
['Submeter, induzir ou atrair menor de 18 anos à exploração sexual: 7 a 16 anos.', 'Quem usa o serviço sexual do maior de 14 e menor de 18 também responde.', 'Dono ou gerente do local: mesma pena e cassação da licença.', 'Consentimento irrelevante.', 'Crime hediondo.'],
'Menor de 18 em exploração sexual: ninguém precisa “concordar”; o cliente também responde.',
['Aceitar o consentimento do adolescente como excludente.', 'Esquecer o cliente e o dono do local (§ 2º).', 'Usar a pena antiga de 4 a 10 anos.'],
[
 apx(19, 'O art. 218-B protege quem tem menos de 18 anos em situação de exploração sexual. O consentimento do adolescente não afasta o crime.', 'CP, art. 218-B'),
 apx(20, 'É a redação literal do caput do art. 218-B: submeter, induzir ou atrair à prostituição ou outra forma de exploração sexual menor de 18 anos ou pessoa sem discernimento.', 'CP, art. 218-B'),
 apx(21, 'Sem violência ou grave ameaça, a relação com adolescente de 14 a 18 anos só é crime se a vítima estiver em situação de prostituição ou exploração sexual (§ 2º, I). Em regra, é fato atípico.', 'CP, art. 218-B, § 2º, I'),
 qc('Q647309', 'B', 'O cliente que mantém conjunção carnal com adolescente de 17 anos explorada sexualmente incorre nas penas do art. 218-B (§ 2º, I). A: induzir à prostituição já é crime. C: sem resistência, é estupro de vulnerável. D: 15 anos não é vulnerável pela idade. E: primo não está entre as pessoas do art. 226, II.', 'CP, arts. 217-A, 218-B, § 2º, I, e 226, II', C_ + 'PC-PE · Escrivão de Polícia Civil · 2016'),
 ce('Desde a Lei nº 15.280/2025 a pena do art. 218-B é de 7 a 16 anos e multa, e o § 1º foi revogado.', 'C', 'A mesma lei elevou a pena e revogou o § 1º.', 'CP, art. 218-B'),
 ce('O proprietário do local onde ocorre exploração sexual de adolescente responde pelo art. 218-B e, na condenação, perde obrigatoriamente a licença de funcionamento do estabelecimento.', 'C', 'É o § 2º, II, combinado com o § 3º.', 'CP, art. 218-B, §§ 2º, II, e 3º'),
]))

# 10 -----------------------------------------------------------------------
B.append(bloco(
'Lenocínio e tráfico de pessoas (arts. 227 a 232-A)', 'media', 'CP, arts. 227 a 230',
lei(('Art. 227 -', 'Tráfico internacional')),
'A **prostituição exercida por adulto**, por si só, **não é crime**. São punidos os que **exploram ou favorecem**. **Mediação para servir a lascívia de outrem** (art. 227): induzir alguém a satisfazer a lascívia de outra pessoa; **1 a 3 anos**. **Favorecimento da prostituição ou de outra forma de exploração sexual** (art. 228): induzir ou atrair alguém à prostituição, facilitá-la ou impedir que a abandone; **2 a 5 anos e multa**. **Casa de prostituição** (art. 229): **manter estabelecimento em que ocorra exploração sexual**, **haja ou não intuito de lucro** ou mediação direta do dono; **2 a 5 anos e multa**. É **crime habitual**, e a interdição logo na abertura impede a configuração. **Rufianismo** (art. 230): **tirar proveito da prostituição alheia**, participando dos lucros ou sendo sustentado por quem a exerce; **1 a 4 anos e multa**. Os antigos arts. **231 e 231-A** (tráfico de pessoas para fim sexual) foram **revogados** pela Lei nº 13.344/2016: o tráfico de pessoas está no **art. 149-A**. O **art. 232-A** (promoção de migração ilegal), da Lei nº 13.445/2017, ficou no mesmo Título.',
['Prostituição do adulto não é crime.', 'Casa de prostituição exige exploração sexual no local, com ou sem lucro.', 'Rufianismo: viver da prostituição alheia.', 'Tráfico de pessoas: art. 149-A (231 revogado).', 'Art. 232-A: promoção de migração ilegal.'],
'O adulto que se prostitui não comete crime; quem explora, sim.',
['Dizer que a prostituição é crime.', 'Exigir lucro para configurar a casa de prostituição.', 'Admitir tentativa em crime habitual como a casa de prostituição.'],
[
 apx(24, 'O art. 229 exige manter o estabelecimento, ou seja, habitualidade. Sendo crime habitual, não admite tentativa: a interdição na inauguração impede a figura.', 'CP, art. 229'),
 qc('Q1964323', 'B', 'O art. 229 exige que no local ocorra exploração sexual, e não basta manter casa para fins libidinosos. A: importunação não tem constrangimento. C: há causas de aumento. D: induzir à prostituição é o art. 228. E: estupro é o art. 213, de ação pública incondicionada.', 'CP, arts. 213, 215-A, 226, 228 e 229', C_ + 'PC-ES · Delegado de Polícia · 2022'),
 qc('Q1933400', 'E', 'O art. 232-A (promoção de migração ilegal), incluído pela Lei nº 13.445/2017, está no Título dos crimes contra a dignidade sexual. A: o aliciamento para exploração sexual hoje está no art. 149-A. B: imagem de adolescente identificado de 16 anos sem autorização é crime. C: montagem também é crime. D: o art. 218-A vale para menor de 14 anos.', 'CP, arts. 149-A, 216-B, 218-A, 218-C e 232-A', C_ + 'PC-PB · Escrivão de Polícia · 2022'),
 ce('A prostituição exercida por pessoa adulta, por si só, é crime no Código Penal.', 'E', 'A prostituição do adulto não é crime. Punem-se o favorecimento, a casa de prostituição, o rufianismo e a mediação.', 'CP, arts. 227 a 230'),
 ce('Tirar proveito da prostituição alheia, participando diretamente de seus lucros ou fazendo-se sustentar por quem a exerça, é rufianismo.', 'C', 'É a redação do art. 230.', 'CP, art. 230'),
 ce('O tráfico de pessoas para fim de exploração sexual está nos arts. 231 e 231-A do Código Penal.', 'E', 'Esses artigos foram revogados pela Lei nº 13.344/2016. O tráfico de pessoas passou ao art. 149-A.', 'CP, arts. 149-A, 231 e 231-A'),
]))

# 11 -----------------------------------------------------------------------
B.append(bloco(
'Ação penal, aumentos de pena e segredo de justiça (arts. 225, 226, 234-A e 234-B)', 'alta', 'CP, arts. 225, 226, 234-A e 234-B',
lei(('Art. 225.', 'CAPÍTULO V'), ('Art. 234-A.', 'Art. 234-C.')),
'Nos crimes dos Capítulos I e II (estupro, violação sexual mediante fraude, importunação, assédio, estupro de vulnerável e outros) a ação é **pública incondicionada** (art. 225, desde a **Lei nº 13.718/2018**). Não existe mais representação nem ação privada. O **art. 226** aumenta a pena **de quarta parte** se há **concurso de duas ou mais pessoas**; **de metade** se o agente é **ascendente, padrasto ou madrasta, tio, irmão, cônjuge, companheiro, tutor, curador, preceptor, empregador** ou tem **autoridade** sobre a vítima; e **de 1/3 a 2/3** no **estupro coletivo** (dois ou mais agentes) e no **estupro corretivo** (para controlar o comportamento social ou sexual da vítima). O **art. 234-A** aumenta a pena **de metade a 2/3** se resulta **gravidez**, e **de 1/3 a 2/3** se o agente transmite **doença sexualmente transmissível** que sabe ou deveria saber ter, ou se a vítima é **idosa ou pessoa com deficiência**. O **art. 234-B** manda correr os processos em **segredo de justiça**; a Lei nº 15.035/2024 acrescentou que, **depois da condenação em primeira instância** por certos crimes (arts. 213, 216-B, 217-A, 218-B, 227, 228, 229 e 230), o **nome, o CPF e a tipificação** do réu ficam **públicos** na consulta processual, e o condenado passa a ser **monitorado por dispositivo eletrônico**.',
['Ação pública incondicionada em todos os crimes dos Capítulos I e II.', 'Aumento de metade: ascendente, padrasto, tio, empregador, tutor…', 'Estupro coletivo e corretivo: 1/3 a 2/3.', 'Gravidez: metade a 2/3. DST, idosa ou deficiente: 1/3 a 2/3.', 'Segredo de justiça, com nome público após condenação.'],
'Família e empregador: metade. Gravidez: metade a 2/3.',
['Falar em ação condicionada ou privada em crime sexual.', 'Esquecer o tio na lista do art. 226, II.', 'Achar que o processo é sempre totalmente sigiloso.'],
[
 apx(6, 'Todos os crimes sexuais dos Capítulos I e II são de ação pública incondicionada, e não só o estupro de vulnerável. O aumento de metade para ascendente, padrasto ou madrasta está certo, mas a regra geral da questão está errada.', 'CP, arts. 225 e 226, II'),
 apx(22, 'A majorante “para controlar o comportamento social ou sexual da vítima” é o estupro corretivo (art. 226, IV, “b”).', 'CP, art. 226, IV, “b”'),
 apx(23, 'O estupro coletivo e o estupro corretivo estão no mesmo inciso IV do art. 226, com o mesmo aumento, de 1/3 a 2/3.', 'CP, art. 226, IV'),
 qc('Q1968608', 'D', 'O empregador da vítima está entre os agentes do art. 226, II (aumento de metade). A: a ação é pública incondicionada. B: o indiciamento não exige advogado. C: com constrangimento sexual forçado, o crime é estupro, e não assédio. E: confissão não supre o exame quando há vestígios.', 'CP, arts. 213, 216-A, 225 e 226, II', C_ + 'PC-RO · Datiloscopista Policial · 2022'),
 ce('Se do crime sexual resulta gravidez, a pena é aumentada de metade a dois terços.', 'C', 'É o inciso III do art. 234-A.', 'CP, art. 234-A, III'),
 ce('Nos crimes sexuais, depois da condenação em primeira instância por estupro, o nome do réu passa a constar na consulta processual pública, apesar do segredo de justiça.', 'C', 'É a regra do art. 234-B, § 1º, incluída pela Lei nº 15.035/2024.', 'CP, art. 234-B, § 1º'),
]))

# 12 -----------------------------------------------------------------------
B.append(bloco(
'Ato obsceno e escrito obsceno (ultraje público ao pudor)', 'baixa', 'CP, arts. 233 e 234',
lei(('Art. 233 -', 'CAPÍTULO VII')),
'No **ato obsceno** (art. 233) o agente **pratica ato obsceno em lugar público, ou aberto ou exposto ao público**; a pena é **detenção de 3 meses a 1 ano, ou multa**. O bem protegido é o **pudor coletivo**: **não há vítima determinada**, o que o distingue da **importunação sexual**, em que o ato é praticado **contra alguém**. Um **cinema** é lugar aberto ao público: quem se masturba na sala comete o crime, mesmo com filme de sexo em cartaz. O **escrito ou objeto obsceno** (art. 234) pune quem **faz, importa, exporta, adquire ou guarda**, para **comércio, distribuição ou exposição pública**, escrito, desenho, pintura, estampa ou objeto obsceno: **detenção de 6 meses a 2 anos, ou multa**. A mesma pena vale para quem **vende, distribui ou expõe**, ou realiza espetáculo, exibição ou audição obscena em lugar público. São **infrações de menor potencial ofensivo**.',
['Ato obsceno: lugar público ou aberto ou exposto ao público.', 'Pena: detenção de 3 meses a 1 ano, ou multa.', 'Sem vítima determinada (pudor coletivo).', 'Escrito ou objeto obsceno: 6 meses a 2 anos, ou multa.', 'Importunação tem vítima; ato obsceno não.'],
'Ato obsceno ofende o público; importunação ofende alguém.',
['Chamar de importunação o ato sem vítima determinada.', 'Achar que o cinema é lugar apropriado para o ato.', 'Trocar as penas dos arts. 233 e 234.'],
[
 apx(25, 'O cinema é lugar aberto ao público, e não há excludente: a exposição e a manipulação da genitália são ato obsceno. O crime fere o pudor da coletividade presente.', 'CP, art. 233'),
 ce('O ato obsceno do art. 233 exige que o ato seja praticado contra uma vítima determinada.', 'E', 'O ato obsceno ofende o pudor coletivo e não tem vítima determinada. Com vítima, pode ser importunação sexual.', 'CP, arts. 215-A e 233'),
 ce('A pena do ato obsceno é de detenção de três meses a um ano, ou multa.', 'C', 'É a pena do art. 233.', 'CP, art. 233'),
]))

# 13 -----------------------------------------------------------------------
B.append(bloco(
'Lei nº 15.280/2025: o que mudou nos crimes sexuais', 'alta', 'Lei nº 15.280/2025 (CP, art. 338-A; CPP, art. 300-A; LEP, art. 119-A)',
'CP, art. 338-A. Descumprir decisão judicial que defere medidas protetivas de urgência:' + chr(10) + 'Pena – reclusão, de 2 (dois) a 5 (cinco) anos, e multa.' + chr(10) + '§ 1º A configuração do crime independe da competência civil ou criminal do juiz que deferiu as medidas.' + chr(10) + '§ 2º Na hipótese de prisão em flagrante, apenas a autoridade judicial pode conceder fiança.' + chr(10) + '§ 3º O disposto neste artigo não exclui a aplicação de outras sanções cabíveis.' + chr(10) + 'CPP, art. 300-A. O investigado por crimes contra a dignidade sexual, quando preso cautelarmente, e o condenado pelos mesmos crimes deverão ser submetidos obrigatoriamente à identificação do perfil genético, mediante extração de DNA, por técnica adequada e indolor, por ocasião do ingresso no estabelecimento prisional.' + chr(10) + 'LEP, art. 119-A. O condenado por crimes contra a dignidade sexual somente ingressará em regime mais benéfico de cumprimento de pena ou perceberá benefício penal que autorize a saída do estabelecimento se os resultados do exame criminológico afirmarem a existência de indícios de que não voltará a cometer crimes da mesma natureza.',
'A **Lei nº 15.280/2025** (publicada em 8/12/2025) endureceu a resposta aos crimes sexuais contra vulneráveis. No Código Penal, **aumentou as penas** dos arts. **217-A, 218, 218-A, 218-B e 218-C**, **revogou o § 1º do art. 218-B** e criou o **art. 338-A**: descumprir medida protetiva de urgência é crime, com **reclusão de 2 a 5 anos e multa**, e em flagrante **só o juiz concede fiança**. No **CPP** entraram o **art. 300-A** (**DNA obrigatório** do preso cautelar ou condenado por crime sexual), o **art. 350-A** (medidas protetivas de urgência, com **monitoração eletrônica** do agressor) e o **art. 350-B** (proibição de atividades com contato direto com vulneráveis). Na **LEP**, o **art. 119-A** só permite **progressão de regime e saídas** se o **exame criminológico** apontar indícios de que o condenado **não voltará a cometer crimes da mesma natureza**, e o **art. 146-E** manda **monitorar** quem sair do presídio. São **hediondos** o **estupro**, o **estupro de vulnerável** e o **art. 218-B** (Lei nº 8.072/1990). **Não** são hediondos os arts. 215, 215-A, 216-A, 218 e 218-A.',
['Penas maiores nos arts. 217-A, 218, 218-A, 218-B e 218-C.', 'Revogado o § 1º do art. 218-B.', 'Novo art. 338-A: descumprir medida protetiva, 2 a 5 anos.', 'CPP: DNA, medidas protetivas e monitoração.', 'LEP: exame criminológico para progredir de regime.'],
'Hediondos do capítulo: estupro, estupro de vulnerável e 218-B.',
['Dizer que a importunação sexual é crime hediondo.', 'Usar as penas anteriores à Lei 15.280/2025.', 'Esquecer o exame criminológico na progressão.'],
[
 ce('O condenado por crime contra a dignidade sexual só ingressa em regime mais benéfico se o exame criminológico indicar que provavelmente não voltará a cometer crimes da mesma natureza.', 'C', 'É a regra do art. 119-A da Lei de Execução Penal, incluída pela Lei nº 15.280/2025.', 'LEP, art. 119-A'),
 ce('Descumprir decisão judicial que defere medida protetiva de urgência passou a ser crime, com reclusão de 2 a 5 anos e multa.', 'C', 'É o art. 338-A do Código Penal.', 'CP, art. 338-A'),
 ce('São crimes hediondos o estupro, o estupro de vulnerável e o favorecimento da exploração sexual de menor de 18 anos (art. 218-B).', 'C', 'Estão na lista do art. 1º da Lei nº 8.072/1990.', 'Lei nº 8.072/1990, art. 1º'),
 ce('A importunação sexual é crime hediondo.', 'E', 'Não está na lista da Lei nº 8.072/1990, que traz o estupro, o estupro de vulnerável e o art. 218-B.', 'CP, art. 215-A; Lei nº 8.072/1990, art. 1º'),
 ce('O preso cautelarmente por crime contra a dignidade sexual deve, ao ingressar no presídio, ser submetido à identificação do perfil genético.', 'C', 'É a regra do art. 300-A do Código de Processo Penal.', 'CPP, art. 300-A'),
]))

# PRF primeiro, inéditas por último
for b in B:
    b['questoes'].sort(key=lambda q: 2 if q['fonte']['origem'] == 'inedita' else (0 if 'PRF ·' in q['fonte']['texto'] else 1))

radar = {'baseadoEm': 'Questões da apostila e provas reais da Cebraspe, com a PRF em primeiro lugar, atualizadas pelas Leis nº 15.280/2025, 15.353/2026 e 15.035/2024.',
 'peso': 'Alto: os crimes sexuais aparecem em quase toda prova de Penal, e as leis de 2025 e 2026 mudaram penas e a presunção de vulnerabilidade.',
 'pegadinhasClassicas': ['Consentimento e namoro não afastam o estupro de vulnerável.', 'Quem tem 14 anos completos não é vulnerável pela idade.', 'Importunação sexual é sem violência; com violência, estupro.', 'Toda ação penal nos crimes sexuais é pública incondicionada.', 'Hediondos: estupro, estupro de vulnerável e art. 218-B.']}

grava_aula(11, 'Crimes contra a dignidade sexual',
 'Estupro, estupro de vulnerável, importunação e assédio sexual, exploração sexual, lenocínio, ação penal e aumentos, com as leis de 2025 e 2026.',
 'Edital PRF 2021, Direito Penal, item 6 (crimes contra a dignidade sexual)', 210, radar, B)

C = [
 ('sxestupro', 1, 'Pena do estupro simples?', 'Reclusão de 6 a 10 anos.'),
 ('sxestupro', 1, 'Quando o estupro vai de 8 a 12 anos?', 'Se há lesão grave ou a vítima tem mais de 14 e menos de 18 anos.'),
 ('sxestupro', 1, 'O estupro exige contato físico?', 'Não. O STJ aceita ato libidinoso sem contato, como a contemplação lasciva, se houver constrangimento.'),
 ('sxestupro', 1, 'Conjunção carnal e outro ato libidinoso, no mesmo contexto e contra a mesma vítima?', 'Crime único (tipo misto alternativo).'),
 ('sxvuln', 2, 'Pena do estupro de vulnerável desde 2025?', '10 a 18 anos e multa (Lei 15.280/2025).'),
 ('sxvuln', 2, 'O que diz a Súmula 593 do STJ?', 'Consentimento, experiência sexual anterior e namoro não afastam o estupro de vulnerável.'),
 ('sxvuln', 2, 'O que o § 4º-A do art. 217-A afirma?', 'A presunção de vulnerabilidade é absoluta e inadmissível sua relativização (Lei 15.353/2026).'),
 ('sxvuln', 2, 'Vítima com 14 anos completos é vulnerável pela idade?', 'Não. A idade vulnerável é menos de 14 anos.'),
 ('sxvuln', 3, 'Quem é vulnerável pelo § 1º do art. 217-A?', 'Quem por enfermidade ou deficiência mental não tem discernimento, ou por qualquer causa não pode resistir.'),
 ('sxfraude', 4, 'Pena da violação sexual mediante fraude?', '2 a 6 anos; multa se há fim econômico.'),
 ('sxfraude', 4, 'Diferença entre violação sexual mediante fraude e estupro?', 'A fraude vicia a vontade sem violência ou grave ameaça.'),
 ('sximportun', 5, 'Pena da importunação sexual?', '1 a 5 anos, se não for crime mais grave.'),
 ('sximportun', 5, 'Com violência ou grave ameaça, o ato libidinoso vira o quê?', 'Estupro.'),
 ('sximportun', 5, 'Que contravenção a Lei 13.718/2018 revogou?', 'A importunação ofensiva ao pudor (LCP, art. 61).'),
 ('sxassedio', 6, 'Pena do assédio sexual?', 'Detenção de 1 a 2 anos, aumentada em até 1/3 se a vítima é menor de 18 anos.'),
 ('sxassedio', 6, 'O assédio sexual é crime formal ou material?', 'Formal: consuma-se com o constrangimento.'),
 ('sxintim', 7, 'Diferença entre os arts. 216-B e 218-C?', 'O 216-B pune registrar cena íntima sem autorização; o 218-C pune divulgar.'),
 ('sxintim', 7, 'Pena do art. 218-C?', '4 a 10 anos e multa, se não houver crime mais grave.'),
 ('sxlasciv', 8, 'Pena da corrupção de menores do art. 218?', '6 a 14 anos e multa.'),
 ('sxlasciv', 8, 'Pena do art. 218-A?', '5 a 12 anos e multa.'),
 ('sxexplor', 9, 'Pena do art. 218-B?', '7 a 16 anos e multa.'),
 ('sxexplor', 9, 'Quem mais responde no art. 218-B, § 2º?', 'O cliente que pratica ato sexual com maior de 14 e menor de 18 anos explorado, e o dono, gerente ou responsável pelo local.'),
 ('sxleno', 10, 'A prostituição do adulto é crime?', 'Não.'),
 ('sxleno', 10, 'Art. 229 exige intuito de lucro?', 'Não. Exige que no local ocorra exploração sexual.'),
 ('sxleno', 10, 'Onde está o tráfico de pessoas hoje?', 'No art. 149-A (arts. 231 e 231-A foram revogados).'),
 ('sxacao', 11, 'Ação penal nos crimes sexuais dos Capítulos I e II?', 'Pública incondicionada (art. 225).'),
 ('sxacao', 11, 'Aumento do art. 226, II?', 'De metade (ascendente, padrasto, tio, tutor, empregador…).'),
 ('sxacao', 11, 'Aumento se resulta gravidez (art. 234-A)?', 'De metade a 2/3.'),
 ('sxobsc', 12, 'Pena do ato obsceno?', 'Detenção de 3 meses a 1 ano, ou multa.'),
 ('sxlei', 13, 'Quais crimes sexuais são hediondos?', 'Estupro, estupro de vulnerável e art. 218-B.'),
 ('sxlei', 13, 'Pena do art. 338-A (descumprir medida protetiva)?', 'Reclusão de 2 a 5 anos e multa.'),
]
CARTOES = [(t, 11, b, p, r) for t, b, p, r in C]
TEMAS = [('sxestupro', 'Estupro'), ('sxvuln', 'Estupro de vulnerável'), ('sxfraude', 'Violação sexual mediante fraude'), ('sximportun', 'Importunação sexual'), ('sxassedio', 'Assédio sexual'), ('sxintim', 'Cenas íntimas'), ('sxlasciv', 'Corrupção de menores e lascívia'), ('sxexplor', 'Exploração sexual'), ('sxleno', 'Lenocínio e tráfico'), ('sxacao', 'Ação penal e aumentos'), ('sxobsc', 'Ato obsceno'), ('sxlei', 'Lei 15.280/2025')]
