p='index.html'
s=open(p,encoding='utf-8').read()
anchor='  <a class="item" href="analise-diaria-2026-12-23/">'
novo='''  <a class="item" href="analise-diaria-2026-12-24/">
    <div class="corpo">
      <div class="l1"><span class="tit">An&aacute;lise Di&aacute;ria &middot; 24/12/2026</span><span class="tag ok">Publicado</span></div>
      <div class="sub2">Acompanhamento do dia</div>
    </div>
  </a>

'''
assert anchor in s and 'analise-diaria-2026-12-24' not in s
s=s.replace(anchor,novo+anchor,1)
open(p,'w',encoding='utf-8').write(s)
print('ok')
