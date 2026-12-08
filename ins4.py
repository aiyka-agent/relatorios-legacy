p='index.html'
h=open(p,encoding='utf-8').read()
anchor='  <div class="secao">Dezembro de 2026</div>\n'
new='''  <a class="item" href="lancamento-clailton-2026-12-07/">
    <div class="corpo">
      <div class="l1"><span class="tit">Lançamento Clailton · 07/12/2026</span><span class="tag ok">Publicado</span></div>
      <div class="sub2">Acompanhamento diário até o evento de 16/12</div>
    </div>
  </a>

'''
assert anchor in h and 'lancamento-clailton-2026-12-07' not in h
h=h.replace(anchor,anchor+'\n'+new,1)
open(p,'w',encoding='utf-8').write(h)
print('ok')
