p='index.html'; h=open(p,encoding='utf-8').read()
anchor='<div class="secao">Dezembro de 2026</div>\n'
assert anchor in h
novo='''
  <a class="item" href="analise-diaria-2026-12-08/">
    <div class="corpo">
      <div class="l1"><span class="tit">An&aacute;lise Di&aacute;ria &middot; 08/12/2026</span><span class="tag ok">Publicado</span></div>
      <div class="sub2">Acompanhamento do dia</div>
    </div>
  </a>
'''
assert 'analise-diaria-2026-12-08' not in h
h=h.replace(anchor, anchor+novo, 1)
open(p,'w',encoding='utf-8').write(h); print('ok')
