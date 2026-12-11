s=open('index.html',encoding='utf-8').read()
anchor='<div class="secao">Dezembro de 2026</div>'
i=s.index(anchor)+len(anchor)
novo='''

  <a class="item" href="analise-criativos-2026-12-10/">
    <div class="corpo">
      <div class="l1"><span class="tit">An&aacute;lise de Criativos &middot; 04/12 a 10/12</span><span class="tag ok">Publicado</span></div>
      <div class="sub2">Avalia&ccedil;&atilde;o semanal de fadiga e rota&ccedil;&atilde;o de an&uacute;ncios</div>
    </div>
  </a>
'''
assert 'analise-criativos-2026-12-10' not in s
s=s[:i]+novo+s[i:]
open('index.html','w',encoding='utf-8').write(s)
print('ok')
