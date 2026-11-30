# Deriva las variantes naranja y transparente a partir de tarifas.html
s=open('tarifas.html').read()
naranja='''
  /* ---- variante naranja ---- */
  html,body,.page{background:var(--or)}
  .stripe{background:#121212}
  header{border-bottom-color:#121212}
  header .t h1{color:#121212} header .t h1 span{color:#fff}
  header .t .en{color:#121212} header .t .valid{color:rgba(0,0,0,.72)} header .t .valid b{color:#121212} header .t .valid .en2{color:rgba(0,0,0,.65)}
  h2{color:#121212} h2 small{color:rgba(0,0,0,.65)}
  .card,.tbl,.box,.adapt{background:#161616;border-color:rgba(0,0,0,.35);box-shadow:0 2mm 6mm rgba(0,0,0,.18)}
  .card::before{background:#fff}
  .adapt{background:#161616;border-color:#161616}
  footer{left:0;right:0;bottom:0;padding:4mm 12mm 7mm 12mm;background:#121212;border-top:none}
'''
transp='''
  /* ---- variante transparente / fondo blanco ---- */
  :root{--wh:#121212;--mu:#6B6B6B;--bk2:#F6F6F6;--line:rgba(0,0,0,.12)}
  html,body,.page{background:transparent}
  header .t h1{color:#121212}
  .card .e,.box li,.box .kv span,.adapt .d,.tbl .tt small{color:#2A2A2A}
  .card,.tbl,.box{box-shadow:0 1mm 4mm rgba(0,0,0,.06)}
  .adapt{background:linear-gradient(90deg,rgba(244,123,32,.16),rgba(244,123,32,.04));border-color:rgba(244,123,32,.7)}
  .adapt .n{color:#121212}
  footer .c b{color:#121212}
'''
n=s.replace('<title>Tarifas Kontraola Surf School</title>','<title>Tarifas Kontraola Surf School (naranja)</title>').replace('</style>',naranja+'</style>')
open('tarifas-naranja.html','w').write(n)
t=s.replace('<title>Tarifas Kontraola Surf School</title>','<title>Tarifas Kontraola Surf School (transparente)</title>').replace('</style>',transp+'</style>').replace('src="wordmark_light.png"','src="wordmark_dark.png"')
open('tarifas-transparente.html','w').write(t)
print('ok')
