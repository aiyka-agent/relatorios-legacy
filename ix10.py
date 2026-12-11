p='index.html'
s=open(p,encoding='utf-8').read()
anchor='<div class="secao">Dezembro de 2026</div>\n'
novo='''
  <a class="item" href="analise-diaria-2026-12-10/">
    <div class="corpo">
      <div class="l1"><span class="tit">An&aacute;lise Di&aacute;ria &middot; 10/12/2026</span><span class="tag ok">Publicado</span></div>
      <div class="sub2">Acompanhamento do dia</div>
    </div>
  </a>
'''
assert anchor in s, 'ancora nao encontrada'
assert 'analise-diaria-2026-12-10/' not in s, 'ja existe'
s=s.replace(anchor, anchor+novo, 1)
open(p,'w',encoding='utf-8').write(s)
print('ok')
