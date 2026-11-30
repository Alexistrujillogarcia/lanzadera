# Deriva las variantes naranja y transparente a partir de alquileres.html
s=open('alquileres.html').read()
naranja='''
  /* ---- variante naranja ---- */
  html,body,.page{background:var(--or)}
  .stripe{background:#121212}
  header{border-bottom-color:#121212}
  header .t h1{color:#121212} header .t h1 span{color:#fff}
  header .t .hen{color:#121212} header .t .valid{color:rgba(0,0,0,.72)} header .t .valid b{color:#121212} header .t .valid .en2{color:rgba(0,0,0,.65)}
  .card,.notes,.dep{background:#161616;border-color:rgba(0,0,0,.35);box-shadow:0 2mm 6mm rgba(0,0,0,.18)}
  .card::before{background:#fff}
  .tile{background:rgba(255,255,255,.06)}
  footer{left:0;right:0;bottom:0;padding:4mm 12mm 7mm 12mm;background:#121212;border-top:none}
'''
transp='''
  /* ---- variante transparente / fondo blanco ---- */
  :root{--wh:#121212;--mu:#6B6B6B;--tx:#2A2A2A;--bk2:#F6F6F6;--line:rgba(0,0,0,.12)}
  html,body,.page{background:transparent}
  .card,.notes{box-shadow:0 1mm 4mm rgba(0,0,0,.06)}
  .dep{background:linear-gradient(90deg,rgba(244,123,32,.16),rgba(244,123,32,.04));border-color:rgba(244,123,32,.7)}
  .tile{background:rgba(0,0,0,.03)}
  footer .c b{color:#121212}
'''
n=s.replace('<title>Alquileres Kontraola Surf School</title>','<title>Alquileres Kontraola Surf School (naranja)</title>').replace('</style>',naranja+'</style>')
open('alquileres-naranja.html','w').write(n)
t=s.replace('<title>Alquileres Kontraola Surf School</title>','<title>Alquileres Kontraola Surf School (transparente)</title>').replace('</style>',transp+'</style>').replace('src="wordmark_light.png"','src="wordmark_dark.png"')
open('alquileres-transparente.html','w').write(t)
print('ok')
