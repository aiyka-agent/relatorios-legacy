p='index.html'
s=open(p,encoding='utf-8').read()
anchor='  <div class="secao">Dezembro de 2026</div>\n\n'
assert anchor in s, 'anchor nao encontrada'
item='''  <a class="item" href="analise-criativos-2026-12-31/">
    <div class="corpo">
      <div class="l1"><span class="tit">An&aacute;lise de Criativos &middot; 25/12 a 31/12</span><span class="tag ok">Publicado</span></div>
      <div class="sub2">Avalia&ccedil;&atilde;o semanal de fadiga e rota&ccedil;&atilde;o de an&uacute;ncios</div>
    </div>
  </a>

'''
s=s.replace(anchor,anchor+item,1)
open(p,'w',encoding='utf-8').write(s)
print('ok',len(s))
