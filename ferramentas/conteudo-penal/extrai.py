# extrai questões das aulas da apostila: python -I extrai.py <pasta> saida.json 02a 02b ...
import sys,re,json,pathlib,html
sys.stdout.reconfigure(encoding='utf-8')
pasta=pathlib.Path(sys.argv[1]);out=[]
limpa=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',s))).strip()
for cod in sys.argv[3:]:
    f=next(pasta.glob(f'Aula {cod} -*.html'));t=f.read_text(encoding='utf-8')
    for q in re.split(r'<div class="q"',t)[1:]:
        src=re.search(r'class="src">(.*?)</p>',q,re.S);stem=re.search(r'class="stem">(.*?)</p>',q,re.S)
        alts=re.search(r'class="alts">(.*?)</(ul|ol)>',q,re.S)
        ans=re.search(r'class="answer-inner">(.*?)</div>\s*</div>',q,re.S)
        if not stem: continue
        a=limpa(ans[1]) if ans else ''
        g=re.search(r'Gabarito:[^.]*\.',a)
        out.append({'aula':cod,'src':limpa(src[1]) if src else '','stem':limpa(stem[1]),'alts':[limpa(x) for x in re.findall(r'<li[^>]*>(.*?)</li>',alts[1],re.S)] if alts else None,'gab':g[0] if g else '','com':a})
json.dump(out,open(sys.argv[2],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
for i,q in enumerate(out):
    print(f"[{i}] {q['aula']} {q['src']}\n{q['stem']}")
    for a in q['alts'] or []: print('   ',a)
    print(' ',q['com'][:260])
