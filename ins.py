s=open('index.html').read()
anchor='  <div class="secao">Dezembro de 2026</div>\n'
assert anchor in s
new='''  <a class="item" href="lancamento-clailton-2026-12-04/">
    <div class="corpo">
      <div class="l1"><span class="tit">Lançamento Clailton · 04/12/2026</span><span class="tag ok">Publicado</span></div>
      <div class="sub2">Acompanhamento diário até o evento de 16/12</div>
    </div>
  </a>

'''
s=s.replace(anchor,anchor+'\n'+new,1)
open('index.html','w').write(s)
print('ok')
