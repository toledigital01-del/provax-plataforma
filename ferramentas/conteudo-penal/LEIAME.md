# Geradores das aulas de Direito Penal

Estes scripts escrevem `public/conteudo/direito-penal/`. Rodar da pasta `penal/`:

1. `python -I aulaNN.py` (a aula nova primeiro)
2. `python -I materia.py` (trilha, flashcards)
3. na raiz do projeto: `npm run build`

Os arquivos `penal-mN.json` têm só enunciado, fonte e gabarito das questões da apostila.
O caminho de destino está em `penal/comum.py`.

Aulas 10 a 14 (desde 08/12/2026):
- `pNNN.txt` têm o texto do Código Penal lido no Planalto (p155 = patrimônio, p213 = dignidade sexual, p250 = incolumidade pública, p289 = fé pública, p312 = Administração Pública).
- `fontesNN.py` buscam as questões Cebraspe em páginas do QConcursos salvas fora do projeto (pasta temporária do Claude). Elas não estão aqui: se sumirem, a aula pronta continua valendo, mas para gerar de novo é preciso salvar as páginas outra vez ou copiar as questões do `aula-NN.json`.
