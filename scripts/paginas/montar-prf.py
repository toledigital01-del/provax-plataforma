# Monta a página de vendas do PRF completo (public/prf/index.html).
# Usa o visual da página de Legislação de Trânsito (public/transito/index.html): o mesmo estilo,
# as seções de ferramentas e do TAF e os scripts de animação; o texto do curso fica em prf-corpo.html.
# Também monta a página principal (public/vitrine/index.html) a partir de inicio-corpo.html.
# Rodar de novo sempre que mudar prf-corpo.html, inicio-corpo.html, o conteúdo ou a página de Legislação:  python scripts/paginas/montar-prf.py
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
lt = (RAIZ / 'public/transito/index.html').read_text(encoding='utf-8')
corpo = (RAIZ / 'scripts/paginas/prf-corpo.html').read_text(encoding='utf-8')
APP = 'https://plataforma.provaxai.com.br'


def trecho(ini, fim):
    i, j = lt.index(ini), lt.index(fim)
    return lt[i:j]


def para_plataforma(t):
    t = t.replace('https://app.provaxai.com.br', APP)
    return t


css = re.search(r'<style>([\s\S]*?)</style>', lt).group(1)

EXTRA = """
/* PRF completo: quadro das disciplinas no herói */
.edital{background:#fff;color:var(--tinta);border-radius:24px;padding:1.4rem 1.3rem 1.1rem;box-shadow:0 40px 80px -30px rgba(0,0,0,.65),0 0 0 3px rgba(244,183,10,.55);max-width:430px;width:100%;justify-self:center}
.edital-cab strong{display:block;font-family:var(--serif);font-size:1.35rem;font-weight:800;letter-spacing:-.01em;line-height:1.15}
.edital-cab span{display:block;color:var(--suave);font-size:.85rem;margin-top:.2rem}
.edital-bloco{margin-top:1rem;padding-top:.9rem;border-top:1px solid #e6e1d2}
.edital-nome{display:flex;justify-content:space-between;align-items:baseline;margin:0 0 .45rem;font-weight:800;font-size:.95rem;color:var(--azul)}
.edital-nome small{font-weight:600;color:var(--suave);font-size:.8rem}
.edital ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:.35rem}
.edital li{font-size:.8rem;font-weight:600;line-height:1.2;padding:.32rem .6rem;border-radius:999px;background:#f1efe8;color:#6b7186}
.edital li.pronta{background:var(--amarelo);color:#1a1300;font-weight:800;box-shadow:inset 0 -2px 0 rgba(0,0,0,.12)}
.edital li.pronta::before{content:"✓";margin-right:.35rem}
.edital-legenda{display:flex;flex-wrap:wrap;gap:.3rem 1rem;margin:1rem 0 0;font-size:.78rem;color:var(--suave);font-weight:600}
.edital-legenda span::before{content:"";display:inline-block;width:10px;height:10px;border-radius:3px;background:#e4e1d8;margin-right:.4rem;vertical-align:-1px}
.edital-legenda .ok::before{background:var(--amarelo)}
.edital li.andamento{background:#fff6d6;color:#1a1300;font-weight:700;box-shadow:inset 0 0 0 1.5px var(--amarelo)}
.edital li.andamento::before{content:"◐";margin-right:.35rem}
.edital-legenda .meio::before{background:#fff6d6;box-shadow:inset 0 0 0 1.5px var(--amarelo)}
.disc.disc-andamento{border-top-style:dashed}
.heroi .link-aula{color:#cfd8ee}
@media(max-width:899px){.edital{margin-top:.4rem}}
/* PRF completo: disciplinas prontas */
.prontas{background:var(--papel)}
.disc-grade{display:grid;gap:1.2rem;margin-top:2.4rem}
@media(min-width:800px){.disc-grade{grid-template-columns:1fr 1fr;gap:1.6rem}}
.disc{background:#fff;border-radius:var(--raio);padding:1.6rem 1.5rem;box-shadow:0 1px 0 rgba(13,26,51,.06),0 18px 36px -26px rgba(13,26,51,.45);border-top:5px solid var(--amarelo)}
.disc-bloco{margin:0 0 .5rem;font-size:.82rem;font-weight:800;color:#8a6400}
.disc h3{font-size:1.7rem;font-weight:800;margin-bottom:.55rem}
.disc>p{color:var(--suave)}
.disc ul{list-style:none;margin:1rem 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:.5rem .8rem}
.disc li{font-size:.95rem;color:#2b2f40}
.disc li b{font-family:var(--serif);font-size:1.25rem;color:var(--azul);margin-right:.15rem}
.disc-nota{margin:1.6rem 0 0;max-width:46rem;color:var(--suave);font-size:.98rem}
/* estudo adaptativo */
.adapta{background:#fff}
.adapta-grade{list-style:none;margin:2.2rem 0 0;padding:0;display:grid;gap:1.4rem;counter-reset:passo}
@media(min-width:640px){.adapta-grade{grid-template-columns:1fr 1fr}}
@media(min-width:1000px){.adapta-grade{grid-template-columns:repeat(4,1fr)}}
.adapta-grade li{counter-increment:passo;border-top:4px solid var(--amarelo);padding-top:1rem}
.adapta-grade li::before{content:counter(passo);display:block;font-family:var(--serif);font-size:1.6rem;font-weight:800;color:var(--azul);line-height:1;margin-bottom:.5rem}
.adapta-grade h3{font-size:1.15rem;font-weight:800;margin:0 0 .35rem}
.adapta-grade p{margin:0;color:var(--suave);font-size:.95rem}
/* dois planos lado a lado */
.planos .plano:not(.top) .btn{margin-top:auto}
.planos .plano:not(.top) .por-mes{margin-bottom:1.4rem}
"""
css = css + EXTRA

# Só a página do PRF completo, no visual claro da página de Legislação
EXTRA_PRF = """
.h-hoje{margin:-.2rem 0 0;font-size:.95rem;line-height:1.45;color:#5a6682;text-wrap:balance;max-width:34rem}
@media(max-width:899px){.h-hoje{font-size:.86rem}}
.edital-sec{background:#fff;border-bottom:1px solid var(--linha)}
.edital-sec h2{color:var(--azul);max-width:18ch}
.mapa{margin-top:2.8rem}
.mapa-bloco{display:grid;gap:.6rem 3rem;padding-top:1.6rem}
.mapa-bloco h3{margin:0;font-size:1.4rem;color:var(--azul)}
.mapa-bloco h3 span{display:block;font-family:var(--sans);font-size:.88rem;font-weight:500;letter-spacing:0;color:#6b7794;margin-top:.2rem}
.mapa-bloco ul{list-style:none;margin:0;padding:0}
.mapa-bloco li{display:grid;grid-template-columns:1fr auto;gap:.3rem 1.5rem;align-items:center;padding:1.1rem 0;border-top:1px solid var(--linha)}
.mapa-bloco li b{display:block;font-size:1.12rem;color:var(--azul)}
.mapa-bloco li p{margin:.15rem 0 0;font-size:1rem;line-height:1.5;color:#4b5873}
.mapa-bloco li .nums{grid-column:1;font-size:.92rem;font-weight:700;color:var(--azul)}
.mapa-bloco li em{grid-column:2;grid-row:1;font-style:normal;font-size:.8rem;font-weight:800;padding:.3rem .7rem;border-radius:999px;white-space:nowrap}
.mapa-bloco .ok em{background:var(--amarelo);color:#1a1300}
.mapa-bloco .meio em{background:#fff8e1;color:#1a1300;box-shadow:inset 0 0 0 1.5px var(--amarelo)}
.mapa-bloco .falta em{color:#6b7794;box-shadow:inset 0 0 0 1px var(--linha)}
.mapa-bloco .falta p{color:#6b7794}
.mapa-nota{margin:1.4rem 0 0;font-size:.98rem;color:#5a6682}
@media(min-width:900px){.mapa-bloco{grid-template-columns:15rem 1fr}.mapa-bloco h3{padding-top:1.1rem}}
@media(max-width:560px){.mapa-bloco li{grid-template-columns:1fr}.mapa-bloco li em{grid-column:1;grid-row:auto;justify-self:start}}
.planos .plano:not(.top) .btn{margin-top:auto}
@media(max-width:759px){.planos .cards .plano.top{order:-1}}
.final .acoes .btn-amarelo{order:1}
@media(min-width:900px) and (max-height:700px){
  .heroi{padding-top:calc(env(safe-area-inset-top) + 84px)}
  .h-tag{margin-bottom:.7rem}
  .heroi h1{font-size:2.45rem;margin-bottom:.7rem}
  .heroi .sub{font-size:1.04rem;margin-bottom:1rem}
  .h-acao{gap:.45rem;margin-bottom:.8rem}
  .heroi .btn-aula{min-height:52px}
}
"""

head = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<title>Prova X · Curso PRF completo</title>
<meta name="description" content="Curso para o concurso da Polícia Rodoviária Federal: aulas de cada disciplina do edital, com o texto da lei nas matérias jurídicas, questões comentadas, simulados, revisão espaçada, podcast e treino do TAF. Legislação de Trânsito e Direito Penal prontos. 7 dias grátis." />
<link rel="canonical" href="https://www.provaxai.com.br/prf/" />
<meta name="theme-color" content="#0a1f44" />
<meta property="og:type" content="website" />
<meta property="og:title" content="Prova X · Curso PRF completo" />
<meta property="og:description" content="As disciplinas do concurso da PRF num app só, com treino do TAF. Teste 7 dias grátis, sem cartão." />
<meta property="og:image" content="https://www.provaxai.com.br/icons/og-imagem.png" />
<link rel="icon" href="/favicon-v2.ico" />
<link rel="apple-touch-icon" href="/icons/apple-touch-icon-v2.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,800;1,9..144,600&family=Hanken+Grotesk:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
<script>document.documentElement.classList.add('js')</script>
<script src="/prf/pixel.js" defer></script>
<style>{css}{EXTRA_PRF}</style>
</head>
"""

# Ferramentas: mesmas da página de Legislação, com os números do curso todo
kit = trecho('<section class="kit"', '<!-- POR DENTRO DO APP -->')
kit = re.sub(r'\s*<figure class="pc rv">[\s\S]*?</figure>', '', kit)
for a, b in [
    ('<em>para a prova de trânsito.</em>', '<em>iguais em todas as disciplinas.</em>'),
    ('66 episódios, uma conversa por aula, para o ônibus ou a academia.', 'Uma conversa por aula, para o ônibus ou a academia. Hoje, 66 episódios de trânsito.'),
    ('Mais de 50 aulas em trilha', 'Aulas em trilha'),
    ('Do básico do CTB às resoluções do CONTRAN.', 'Do básico ao detalhe que cai. Nas matérias jurídicas, a partir do texto da lei.'),
    ('entenda a lei, um bloco por vez', 'entenda a matéria, um tópico por vez'),
    ('<h4>Busca na lei</h4>', '<h4>Busca rápida</h4>'),
    ('Digite “cinto” ou “882” e ache o trecho.', 'Digite “cinto” ou “legítima defesa” e ache o trecho.'),
    ('Mais de 6.000 questões', 'Mais de 7.000 questões'),
    ('Gabarito comentado; quase todas inéditas.', 'Gabarito comentado e, nas matérias jurídicas, o artigo da lei.'),
    ('235 infrações com busca. A consulta é grátis.', 'Em trânsito: 235 infrações com busca.'),
    ('Mais de 1.700: números, prazos e o resumo das aulas.', 'Mais de 2.000: números, prazos e o resumo das aulas.'),
]:
    assert a in kit, a
    kit = kit.replace(a, b)

taf = trecho('<section class="taf"', '<!-- AS AULAS -->')
assert 'Com o acesso de 1 ano' in taf
taf = taf.replace('Com o acesso de 1 ano', 'Com a assinatura')
assert 'Estude a lei <em>' in taf
taf = taf.replace('Estude a lei <em>', 'Estude as matérias <em>')

# As quatro etapas de cada tópico, com a demonstração interativa da página de Legislação
metodo_prf = trecho('<section class="metodo"', '<!-- QUESTÕES E SIMULADOS -->')
metodo_prf, n = re.subn(r'<p class="lead rv"[^>]*>[\s\S]*?</p>', '<p class="lead rv" style="--d:.1s">Cada tópico segue o mesmo caminho: a base (o texto da lei nas matérias jurídicas, a teoria nas outras), a explicação, as pegadinhas e a questão. Toque nas etapas para ver com um trecho real da Aula 1 de Trânsito.</p>', metodo_prf, count=1)
assert n == 1
metodo_prf, n = re.subn(r'<div class="meio-cta rv">[\s\S]*?</div>', '<div class="meio-cta rv">\n      <a class="btn btn-amarelo" href="https://plataforma.provaxai.com.br/#/teste">Começar 7 dias grátis <span class="seta" aria-hidden="true">→</span></a>\n    </div>', metodo_prf, count=1)
assert n == 1
for a, b in [('<p class="rotulo rv">Dentro de cada bloco</p>', '<p class="rotulo rv">Como funciona</p>'), ('Do artigo à questão,', 'Do conteúdo à questão,')]:
    assert a in metodo_prf, a
    metodo_prf = metodo_prf.replace(a, b)

# Scripts: animações, barra fixa, galeria do TAF e origem da visita (sem o teste de trânsito do herói)
blocos = re.findall(r'<script>[\s\S]*?</script>', lt)
usar = [b for b in blocos if ('revelar ao rolar' in b or 'Por dentro do app' in b or 'Origem da visita' in b or 'TAF: demonstração' in b)]
assert len(usar) == 4, len(usar)
scripts = "<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"9a4b0aed359f4ae9978e3245d0729c09\"}'></script>\n" + '\n'.join(usar)

pagina = head + corpo.replace('<!--METODO-->', metodo_prf).replace('<!--KIT-->', kit).replace('<!--TAF-->', taf).replace('<!--SCRIPTS-->', scripts) + '\n</html>\n'
pagina = para_plataforma(pagina)
(RAIZ / 'public/prf/index.html').write_text(pagina, encoding='utf-8', newline='\n')

pixel = (RAIZ / 'public/transito/pixel.js').read_text(encoding='utf-8')
(RAIZ / 'public/prf/pixel.js').write_text(para_plataforma(pixel), encoding='utf-8', newline='\n')
print('ok', len(pagina))

# A vitrine só é refeita quando pedida: o estilo e os textos da página de Legislação mudaram e ela precisa ser revisada antes
if '--vitrine' not in sys.argv:
    sys.exit(0)


# ---------------------------------------------------------------------------------------------
# Página principal (www.provaxai.com.br/ = public/vitrine/index.html): apresenta o Prova X e leva a cada curso.
# Mesmo visual; texto em inicio-corpo.html; números contados direto do conteúdo publicado.
import json
conteudo = RAIZ / 'public/conteudo'
n_aulas = n_q = n_c = n_ep = 0
for m in json.loads((conteudo / 'materias.json').read_text(encoding='utf-8'))['materias']:
    if not m.get('ativa'):
        continue
    pasta = conteudo / m['pasta']
    for f in pasta.glob('aula-*.json'):
        n_aulas += 1
        n_q += sum(len(b['questoes']) for b in json.loads(f.read_text(encoding='utf-8'))['blocos'])
    n_c += len(json.loads((pasta / 'flashcards.json').read_text(encoding='utf-8'))['cartoes'])
    n_ep += len(json.loads((pasta / 'podcast.json').read_text(encoding='utf-8'))['episodios'])
centena = lambda n: n // 100 * 100
milhar = lambda n: f'{n:,}'.replace(',', '.')

metodo = trecho('<section class="metodo"', '<!-- POR DENTRO DO APP -->')
for a, b in [
    ('Cada bloco da aula passa por quatro etapas. Toque para experimentar com um trecho real da Aula 1.',
     'Cada tópico da aula passa por quatro etapas: a base (nas matérias jurídicas, o texto da lei; nas outras, a teoria), a explicação simples, as pegadinhas e a questão. Toque para experimentar com um trecho real da Aula 1 de Legislação de Trânsito.'),
    ('<p class="rotulo rv">Dentro de cada bloco</p>', '<p class="rotulo rv">Como funciona</p>'),
    ('Não basta decorar a lei. <em>Aprenda como ela cai.</em>', 'Não basta decorar. <em>Aprenda como cai na prova.</em>'),
]:
    assert a in metodo, a
    metodo = metodo.replace(a, b)
metodo = re.sub(r'<div class="meio-cta rv">[\s\S]*?</div>', '<div class="meio-cta rv">\n      <a class="btn btn-amarelo" href="#cursos">Escolher meu curso <span class="seta" aria-hidden="true">↑</span></a>\n    </div>', metodo, count=1)

EXTRA_INICIO = """
/* Página principal */
.heroi-marca{padding-bottom:5.5rem;text-align:center}
.heroi-marca .wrap{grid-template-columns:1fr!important;justify-items:center}
.heroi-marca h1{max-width:15ch;margin-inline:auto}
.heroi-marca .sub{max-width:40rem;margin-inline:auto}
.heroi-marca .acoes{justify-content:center;align-items:center}
.heroi-marca .link-aula{color:#cfd8ee}
.inicio .prontas .wrap>.rotulo,.inicio .prontas .wrap>h2,.inicio .prontas .wrap>.lead,.inicio .disc-nota{text-align:center;margin-inline:auto}
.disc ul.curso-lista{grid-template-columns:1fr;gap:0;margin:1.2rem 0 1.4rem}
.curso-lista li{display:flex;justify-content:space-between;gap:1rem;padding:.6rem 0;border-bottom:1px solid #ece8dc;font-size:.95rem}
.curso-lista li span{color:var(--suave);text-align:right}
.curso{display:flex;flex-direction:column}
.curso-acoes{margin-top:auto;display:flex;flex-wrap:wrap;align-items:center;gap:.8rem 1.4rem}
.curso-entrar{color:var(--azul);font-weight:700;font-size:.95rem}
@media(min-width:760px){.inicio .numeros .wrap{grid-template-columns:repeat(4,1fr)}}
"""

head_inicio = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<title>Prova X · Cursos para concurso policial</title>
<meta name="description" content="Cursos para concurso policial com aulas de todas as matérias do edital, o texto da lei nas disciplinas jurídicas, questões comentadas, simulados e revisão espaçada. PRF completo e Legislação de Trânsito." />
<link rel="canonical" href="https://www.provaxai.com.br/" />
<meta name="theme-color" content="#0a1f44" />
<meta property="og:type" content="website" />
<meta property="og:title" content="Prova X · Cursos para concurso policial" />
<meta property="og:description" content="Todas as matérias do concurso num app só, do jeito que a banca cobra. A primeira aula de cada disciplina é grátis." />
<meta property="og:image" content="https://www.provaxai.com.br/icons/og-imagem.png" />
<link rel="icon" href="/favicon-v2.ico" />
<link rel="apple-touch-icon" href="/icons/apple-touch-icon-v2.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,800;1,9..144,600&family=Hanken+Grotesk:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
<script>document.documentElement.classList.add('js')</script>
<style>{css}{EXTRA_INICIO}</style>
</head>
"""

animacoes = next(b for b in blocos if 'revelar ao rolar' in b)
assert "planos=document.getElementById('planos')" in animacoes
animacoes = animacoes.replace("planos=document.getElementById('planos')", "planos=document.getElementById('cursos')")
scripts_inicio = "<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"9a4b0aed359f4ae9978e3245d0729c09\"}'></script>\n" + animacoes

inicio = (RAIZ / 'scripts/paginas/inicio-corpo.html').read_text(encoding='utf-8')
for a, b in [('<!--N_AULAS-->', str(n_aulas)), ('<!--N_QUESTOES-->', str(centena(n_q))), ('<!--T_QUESTOES-->', milhar(centena(n_q))),
             ('<!--N_CARTOES-->', str(centena(n_c))), ('<!--T_CARTOES-->', milhar(centena(n_c))), ('<!--N_EPISODIOS-->', str(n_ep)),
             ('<!--KIT-->', para_plataforma(kit)), ('<!--METODO-->', para_plataforma(metodo)), ('<!--SCRIPTS-->', scripts_inicio)]:
    inicio = inicio.replace(a, b)
assert '<!--' not in inicio.replace('<!-- ', '')
pagina_inicio = head_inicio + inicio + '\n</html>\n'  # sem trocar endereços: Legislação continua no app antigo
(RAIZ / 'public/vitrine/index.html').write_text(pagina_inicio, encoding='utf-8', newline='\n')
print('página principal ok', len(pagina_inicio), n_aulas, 'aulas', n_q, 'questões', n_c, 'cartões', n_ep, 'episódios')
