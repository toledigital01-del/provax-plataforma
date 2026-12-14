# Geradores das aulas de Direito Processual Penal

Mesmo molde de `ferramentas/conteudo-penal`. Escrevem `public/conteudo/direito-processual-penal/`. Rodar da pasta `pp/`:

1. `python -I aulaNN.py` (a aula nova)
2. `python -I materia.py` (trilha, flashcards; marcar a aula em `prontas`)
3. na raiz: `PYTHONIOENCODING=utf-8 python scripts/paginas/montar-prf.py` e `npm run teste`

Ids: questões `a2NN-qNN`, cartões `c7NNN`. Questões de prova vêm da apostila do dono em
`Desktop\ProvaX transito\3-conteudo-fonte\Curso\Processual-Penal` (31 lições, 335 itens com a fonte impressa);
o texto do CPP foi lido no Planalto (baixar com `curl --http1.1`, o site recusa a conexão padrão).
