p='index.html'
h=open(p,encoding='utf-8').read()
anchor='  <div class="secao">Dezembro de 2026</div>\n'
new='''  <a class="item" href="analise-diaria-2026-12-06/">
    <div class="corpo">
      <div class="l1"><span class="tit">Análise Diária · 05/12 a 06/12/2026</span><span class="tag ok">Publicado</span></div>
      <div class="sub2">Acompanhamento do fim de semana</div>
    </div>
  </a>

'''
assert anchor in h and 'analise-diaria-2026-12-06' not in h
h=h.replace(anchor,anchor+'\n'+new,1)
open(p,'w',encoding='utf-8').write(h)
print('ok')
