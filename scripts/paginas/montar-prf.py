# Monta a página de vendas do PRF completo (public/prf/index.html).
# Usa o visual da página de Legislação de Trânsito (public/legislacao-transito/index.html): o mesmo estilo,
# as seções de ferramentas e do TAF e os scripts de animação; o texto do curso fica em prf-corpo.html.
# Rodar de novo sempre que mudar prf-corpo.html ou a página de Legislação:  python scripts/paginas/montar-prf.py
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
lt = (RAIZ / 'public/legislacao-transito/index.html').read_text(encoding='utf-8')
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
/* dois planos lado a lado */
.planos .plano:not(.top) .btn{margin-top:auto}
.planos .plano:not(.top) .por-mes{margin-bottom:1.4rem}
"""
css = css + EXTRA

head = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<title>Prova X · Curso PRF completo</title>
<meta name="description" content="Curso para o concurso da Polícia Rodoviária Federal: aulas a partir do texto da lei, questões comentadas, simulados, revisão espaçada, podcast e treino do TAF. Legislação de Trânsito e Direito Penal prontos. 7 dias grátis." />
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
<style>{css}</style>
</head>
"""

# Ferramentas: mesmas da página de Legislação, com os números do curso todo
kit = trecho('<section class="kit"', '<!-- POR DENTRO DE CADA BLOCO -->')
kit = re.sub(r'\s*<figure class="pc rv">[\s\S]*?</figure>', '', kit)
for a, b in [
    ('<em>para a prova de trânsito.</em>', '<em>iguais em todas as disciplinas.</em>'),
    ('66 episódios, uma conversa por aula, para o ônibus ou a academia.', 'Uma conversa por aula, para o ônibus ou a academia. Hoje, 66 episódios de trânsito.'),
    ('Mais de 50 aulas em trilha', 'Aulas em trilha'),
    ('Do básico do CTB às resoluções do CONTRAN.', 'Do básico ao detalhe que cai, sempre a partir da lei.'),
    ('Digite “cinto” ou “882” e ache o trecho.', 'Digite “cinto” ou “legítima defesa” e ache o trecho.'),
    ('Mais de 6.000 questões', 'Mais de 6.900 questões'),
    ('Gabarito comentado; quase todas inéditas.', 'Gabarito comentado, com o artigo da lei.'),
    ('235 infrações com busca. A consulta é grátis.', 'Em trânsito: 235 infrações com busca.'),
    ('Mais de 1.700: números, prazos e o resumo das aulas.', 'Mais de 2.000: números, prazos e o resumo das aulas.'),
]:
    assert a in kit, a
    kit = kit.replace(a, b)

taf = trecho('<section class="taf"', '<section class="transp">')
assert 'Com o acesso de 1 ano' in taf
taf = taf.replace('Com o acesso de 1 ano', 'Com a assinatura')

# Scripts: animações, barra fixa, galeria do TAF e origem da visita (sem o teste de trânsito do herói)
blocos = re.findall(r'<script>[\s\S]*?</script>', lt)
usar = [b for b in blocos if ('revelar ao rolar' in b or 'Por dentro do app' in b or 'Origem da visita' in b or 'TAF: demonstração' in b)]
assert len(usar) == 4, len(usar)
scripts = "<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"9a4b0aed359f4ae9978e3245d0729c09\"}'></script>\n" + '\n'.join(usar)

pagina = head + corpo.replace('<!--KIT-->', kit).replace('<!--TAF-->', taf).replace('<!--SCRIPTS-->', scripts) + '\n</html>\n'
pagina = para_plataforma(pagina)
(RAIZ / 'public/prf/index.html').write_text(pagina, encoding='utf-8', newline='\n')

pixel = (RAIZ / 'public/legislacao-transito/pixel.js').read_text(encoding='utf-8')
(RAIZ / 'public/prf/pixel.js').write_text(para_plataforma(pixel), encoding='utf-8', newline='\n')
print('ok', len(pagina))
