p="index.html"
h=open(p,encoding="utf-8").read()
# 1) remove o bloco orfao colado depois de </html> (publicacao de 09/12 ficou fora do HTML)
orf_start=h.find('</html><a class="card" href="trafego-lancamento-clailton-2026-12-09/">')
assert orf_start>0
h=h[:orf_start]+"</html>\n"
# 2) insere o item orfao como item normal da lista e o novo relatorio no topo
anchor='<div class="secao">Dezembro de 2026</div>\n'
assert anchor in h
novo='''
  <a class="item" href="lancamento-clailton-2026-12-09/">
    <div class="corpo">
      <div class="l1"><span class="tit">Lan&ccedil;amento Clailton &middot; 09/12/2026</span><span class="tag ok">Publicado</span></div>
      <div class="sub2">Acompanhamento di&aacute;rio at&eacute; o evento de 16/12</div>
    </div>
  </a>

  <a class="item" href="trafego-lancamento-clailton-2026-12-09/">
    <div class="corpo">
      <div class="l1"><span class="tit">Tr&aacute;fego do Lan&ccedil;amento Clailton &middot; 09/12/2026</span><span class="tag ok">Publicado</span></div>
      <div class="sub2">Campanha 127 de 01 a 09/12: convers&atilde;o da p&aacute;gina, p&uacute;blicos e an&uacute;ncios</div>
    </div>
  </a>
'''
assert '"lancamento-clailton-2026-12-09/"' not in h
h=h.replace(anchor,anchor+novo,1)
open(p,"w",encoding="utf-8").write(h)
print("ok")
