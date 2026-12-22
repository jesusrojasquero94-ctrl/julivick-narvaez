import re,os,html
S='sitio'; DOM='https://julivicknarvaez.qiuagency.com'
ic=lambda n: re.search(r'<path d="([^"]+)"',open(f'node_modules/simple-icons/icons/{n}.svg').read()).group(1)
I={n:f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{ic(n)}"/></svg>' for n in('whatsapp','instagram','tiktok')}
WA='https://wa.me/584120835874?text='+'Hola%20Julivick%2C%20vi%20tu%20portafolio%20y%20me%20gustar%C3%ADa%20pautar%20una%20colaboraci%C3%B3n%20con%20mi%20marca'
NAV=[('sobre-mi.html','Sobre mí'),('servicios.html','Servicios'),('marcas.html','Marcas'),('galeria.html','Galería'),('contacto.html','Contacto')]
D={'hero':(960,1280,'Julivick Narváez frente a un espejo, con corsé dorado y falda clara'),
   'retrato':(896,672,'Retrato de Julivick Narváez'),
   'donpedro':(960,1280,'Julivick ofrece una salsa Don Pedro en un puesto de degustación frente al mar'),
   'tva':(590,1280,'Julivick sostiene un amortiguador TVA en una feria automotriz'),
   'suzuki':(960,1280,'Julivick con uniforme azul de marca automotriz')}
def foto(k,cls='',lazy=True,extra=''):
    w,h,a=D[k]; l='loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"'
    return f'<img src="img/{k}.webp" width="{w}" height="{h}" alt="{a}" class="{cls}" {l} {extra}>'
def btn(t='Pautar por WhatsApp',h=WA,c='btn'): 
    e=' target="_blank" rel="noopener"' if h.startswith('http') else ''
    return f'<a class="{c}" href="{h}"{e}>{I["whatsapp"] if "wa.me" in h else ""}<span>{t}</span></a>'
def pagina(f,titulo,desc,cuerpo,clase=''):
    url=DOM+'/'+('' if f=='index.html' else f)
    nav=''.join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a>' for h,t in NAV)
    ld=''
    if f=='index.html':
        ld='<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Julivick Narváez","jobTitle":"Modelo promotora y creadora de contenido","url":"'+DOM+'/","image":"'+DOM+'/img/compartir.jpg","email":"mailto:julivicknarvaez@gmail.com","telephone":"+584120835874","homeLocation":{"@type":"Place","name":"Lechería, Anzoátegui, Venezuela"},"sameAs":["https://www.instagram.com/julivicknarvaez","https://www.tiktok.com/@julivicknarvaez"]}</script>'
    robots='<meta name="robots" content="noindex">' if f=='404.html' else f'<link rel="canonical" href="{url}">'
    base='<base href="/">' if f=='404.html' else ''
    open(f'{S}/{f}','w',encoding='utf8').write(f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">{base}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
{robots}
<meta property="og:type" content="website"><meta property="og:locale" content="es_VE"><meta property="og:site_name" content="Julivick Narváez">
<meta property="og:title" content="{titulo}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{DOM}/img/compartir.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#F2A497">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fuentes/playfair.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/sitio.css">
<script>document.documentElement.classList.add('js')</script>
<script src="js/sitio.js" defer></script>
{ld}
</head>
<body class="{clase}">
<a class="salto" href="#contenido">Ir al contenido</a>
<header class="cab"><a class="firma" href="index.html">Julivick</a>
<nav class="nav" aria-label="Principal">{nav}</nav>
{btn('Pautar',WA,'btn btn-ch')}
<button class="abre" type="button" aria-expanded="false" aria-controls="menu">Menú</button></header>
<div class="menu" id="menu" hidden><nav aria-label="Menú">{'<a href="index.html">Inicio</a>'+nav}</nav></div>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie"><div class="pie-g"><p class="pie-n">Julivick Narváez</p>
<nav aria-label="Pie">{nav}</nav>
<div class="pie-r"><a href="https://www.instagram.com/julivicknarvaez" target="_blank" rel="noopener">{I["instagram"]}<span>@julivicknarvaez</span></a><a href="https://www.tiktok.com/@julivicknarvaez" target="_blank" rel="noopener">{I["tiktok"]}<span>@julivicknarvaez</span></a><a href="mailto:julivicknarvaez@gmail.com"><span>julivicknarvaez@gmail.com</span></a></div></div>
<p class="pie-l">© 2026 Julivick Narváez. Sitio desarrollado por <a href="https://qiuagency.com" target="_blank" rel="noopener">Qiu Agency</a>, Qiu Capital Group C.A.</p></footer>
</body></html>
''')
cierre=lambda h,c='coral':f'<section class="cierre {c}"><h2>{h}</h2><div class="acc">{btn()}<a class="btn btn-l" href="contacto.html"><span>Armar mi solicitud</span></a></div></section>'

# ---------- Inicio
pasos=[('coral','hero','Mi nombre','Modelo promotora, imagen de marca y creadora de contenido.'),
('amarillo','donpedro','Salsas Don Pedro','Promotora en punto de venta, inventario e impulso de ventas.'),
('naranja','tva','TVA','Promotora y presencia de marca en feria automotriz.'),
('azul','suzuki','Suzuki','Contenido automotriz.')]
marcas=[('Todo Hortalizas Barcelona','Imagen oficial de marca, creación de contenido y representación',''),('Mavesa','Promotora, animadora de eventos y creadora de contenido','mavesa'),('Mitsuki','Promotora y activación de ventas','mitsuki'),('Haojin','Promotora e impulso de ventas en activaciones','haojin'),('Salsas Don Pedro','Promotora en punto de venta, inventario e impulso de ventas',''),('San Simón','Promotora y asesoría comercial','sansimon'),('TVA','Promotora y presencia de marca','tva'),('Helados Cali','Promotora y degustación','heladoscali'),('La Dulcería Marie / Fracma','Asesora de ventas y atención al cliente','')]
serv=[('Imagen oficial de marca','Representación visual y presencial como rostro oficial de tu marca.','hero'),
('Promotora y activaciones en punto de venta','Presencia estratégica en el punto de venta para conectar con el cliente final.','donpedro'),
('Animación de eventos','Dinamismo y carisma para activaciones, lanzamientos y ferias.','tva'),
('Creación de contenido UGC','Contenido auténtico y profesional para redes sociales.','suzuki'),
('Impulso de ventas y asesoría comercial','Acompañamiento orientado a resultados y conversión.','donpedro'),
('Gestión de inventario en punto de venta','Control y seguimiento del producto durante la activación.','tva')]
logo=lambda n,a:f'<img src="img/marca-{n}.webp" alt="{a}" width="220" height="110" loading="lazy">'
pagina('index.html','Julivick Narváez, modelo promotora en Lechería y Barcelona','Modelo promotora, imagen de marca y creadora de contenido UGC en Barcelona, Puerto La Cruz y Lechería. Activaciones, ferias y eventos. Disponible para viajar.',f'''
<section class="hero"><div class="hero-t"><h1><span class="ln"><span>Julivick</span></span> <span class="ln"><span>Narváez</span></span></h1>
<p class="lead">Modelo promotora, imagen de marca y creadora de contenido en Barcelona, Puerto La Cruz y Lechería. Disponible para viajar.</p>
<div class="acc">{btn()}<a class="btn btn-l" href="galeria.html"><span>Ver mis trabajos</span></a></div></div>
<div class="hero-f">{foto('hero','',False)}</div></section>
<section class="colores" aria-labelledby="h-col"><div class="escena">
<h2 id="h-col">Me pongo los colores de tu marca</h2>
<div class="fotos">{''.join(f'<div class="cuadro" data-c="{c}">{foto(k)}</div>' for c,k,_,_ in pasos[1:])}</div>
<ol class="rol">{''.join(f'<li data-c="{c}"><b>{n}</b><span>{r}</span></li>' for c,k,n,r in pasos[1:])}</ol></div></section>
<section class="hago"><h2>Qué hago por tu marca</h2><ul>{''.join(f'<li><a href="servicios.html#s{i+1}">{t}</a></li>' for i,(t,_,_) in enumerate(serv))}</ul></section>
<section class="logos"><h2>Marcas con las que he trabajado</h2><div class="logos-g">{''.join(f'<div>{logo(l,"Logo de "+n)}</div>' for n,_,l in marcas if l)}</div><p class="tambien">También Todo Hortalizas Barcelona, Salsas Don Pedro y La Dulcería Marie / Fracma. <a class="enl" href="marcas.html">Ver qué hice con cada una</a></p></section>
{cierre('¿Qué día es tu activación?')}''','p-inicio')
# ---------- Sobre mí
pagina('sobre-mi.html','Sobre Julivick Narváez, modelo promotora','Quién es Julivick Narváez: 26 años, 1,62 m, modelo promotora y creadora de contenido en Barcelona, Puerto La Cruz y Lechería.',f'''
<section class="intro"><div class="intro-t"><h1>Presencia que conecta marcas con personas</h1>
<p class="lead">Soy Julivick Narváez, modelo promotora y creadora de contenido con experiencia en activaciones de marca, eventos y campañas en punto de venta.</p></div>
<div class="intro-f">{foto('retrato','',False)}</div></section>
<section class="dicho"><h2 class="oculto">Cómo trabajo</h2><p class="enciende">Acompaño a las marcas con una representación profesional, cercana y alineada a su identidad, y genero conexiones reales con el cliente final. Mi trabajo combina imagen, comunicación y estrategia comercial: desde la animación de un lanzamiento hasta el contenido que potencia la presencia digital de una marca.</p></section>
<section class="ficha"><h2>Ficha profesional</h2><dl><div><dt>Edad</dt><dd>26 años</dd></div><div><dt>Estatura</dt><dd>1,62 m<small>1,66 m con tacones</small></dd></div><div><dt>Zonas de trabajo</dt><dd>Barcelona, Puerto La Cruz y Lechería</dd></div><div><dt>Disponibilidad</dt><dd>Disponible para viajar</dd></div></dl></section>
{cierre('Trabajemos juntos')}''')
# ---------- Servicios
pagina('servicios.html','Servicios de promotora, UGC y animación de eventos','Imagen oficial de marca, promotora en punto de venta, animación de eventos, contenido UGC, impulso de ventas e inventario en Anzoátegui y toda Venezuela.',f'''
<section class="serv"><div class="serv-f" aria-hidden="true">{''.join(f'<img src="img/{k}.webp" alt="" data-k="{k}" width="{D[k][0]}" height="{D[k][1]}">' for k in('hero','donpedro','tva','suzuki'))}</div>
<div class="serv-t"><h1>Cómo puedo colaborar con tu marca</h1>
{''.join(f'<article id="s{i+1}" data-k="{k}"><h2>{t}</h2><p>{d}</p><a class="enl" target="_blank" rel="noopener" href="https://wa.me/584120835874?text={"Hola%20Julivick%2C%20me%20interesa%3A%20"+__import__("urllib.parse").parse.quote(t)}">Pedir este servicio</a></article>' for i,(t,d,k) in enumerate(serv))}</div></section>
{cierre('Cuéntame qué necesita tu marca','amarillo')}''')
# ---------- Marcas
pagina('marcas.html','Marcas con las que ha trabajado Julivick Narváez','Mavesa, Mitsuki, Haojin, San Simón, TVA, Helados Cali, Salsas Don Pedro, Todo Hortalizas y La Dulcería Marie: el rol de Julivick en cada marca.',f'''
<section class="lista"><h1>Nueve marcas, cada una con su papel</h1><p class="lead">Estas son las marcas con las que he colaborado como promotora, imagen y creadora de contenido.</p>
<ul>{''.join(f'<li><span class="lg">{logo(l,"") if l else ""}</span><h2>{n}</h2><p>{r}</p></li>' for n,r,l in marcas)}</ul></section>
{cierre('La próxima puede ser la tuya','naranja')}''')
# ---------- Galería
gal=[('donpedro','Salsas Don Pedro','Punto de venta'),('tva','TVA USA','Evento automotriz'),('suzuki','Suzuki','Contenido automotriz'),('hero','Julivick Narváez','Imagen'),('retrato','Julivick Narváez','Retrato')]
pagina('galeria.html','Galería y videos de Julivick Narváez','Fotos y videos de activaciones, ferias y contenido de marca de Julivick Narváez, modelo promotora en Lechería, Barcelona y Puerto La Cruz.',f'''
<section class="gal"><h1>Activaciones, ferias y contenido real</h1><div class="gal-g">{''.join(f'<button type="button" class="g g-{k}" data-n="{n}" data-d="{d}" aria-label="Ampliar: {n}, {d}">{foto(k,"",i>1)}</button>' for i,(k,n,d) in enumerate(gal))}</div></section>
<section class="vid"><h2>Videos de marca en movimiento</h2><div class="vid-g">{''.join(f'<div class="v"><video src="video/julivick-{i}.mp4" poster="img/video-{i}.webp" preload="none" playsinline controls></video></div>' for i in(1,2))}</div></section>
<dialog class="visor" aria-label="Foto ampliada"><button type="button" class="cerrar">Cerrar</button><img alt=""><p></p></dialog>
{cierre('Hagamos algo así con tu marca','azul')}''')
# ---------- Contacto
pagina('contacto.html','Contacto y contrataciones de Julivick Narváez','Contrata a Julivick Narváez: arma tu solicitud y envíala por WhatsApp al +58 412-083-5874, o escribe a julivicknarvaez@gmail.com.',f'''
<section class="cont"><div class="cont-t"><h1>Pauta tu colaboración</h1><p class="lead">Llena lo que ya sepas y el mensaje se escribe solo. Al enviarlo se abre WhatsApp.</p>
<form id="pauta"><label>Tu marca<input name="marca" autocomplete="organization" maxlength="80"></label>
<label>Qué necesitas<select name="serv"><option value="">Elige un servicio</option>{''.join(f'<option>{t}</option>' for t,_,_ in serv)}</select></label>
<label>Ciudad<input name="ciudad" autocomplete="address-level2" maxlength="60"></label>
<label>Fecha<input name="fecha" type="date"></label></form></div>
<div class="cont-m"><p class="globo" id="mensaje" aria-live="polite">Hola Julivick, vi tu portafolio y me gustaría pautar una colaboración con mi marca.</p>
<a class="btn" id="enviar" href="{WA}" target="_blank" rel="noopener">{I["whatsapp"]}<span>Enviar por WhatsApp</span></a>
<p class="otros"><a class="enl" href="tel:+584120835874">+58 412-083-5874</a><a class="enl" href="mailto:julivicknarvaez@gmail.com">julivicknarvaez@gmail.com</a></p></div></section>''')
pagina('404.html','Página no encontrada | Julivick Narváez','Esta página no existe.',f'''<section class="cierre coral"><h1>Esta página no existe</h1><div class="acc"><a class="btn" href="index.html"><span>Volver al inicio</span></a></div></section>''')
open(S+'/CNAME','w').write('julivicknarvaez.qiuagency.com\n'); open(S+'/.nojekyll','w').close()
open(S+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {DOM}/sitemap.xml\n')
open(S+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{DOM}/{"" if h=="index.html" else h}</loc></url>' for h in ['index.html']+[n[0] for n in NAV])+'</urlset>\n')
open(S+'/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#F2A497"/><path d="M39 13v29c0 7-4.500 11-11.500 11-5 0-8.500-2.500-8.500-6.500 0-2.600 1.700-4.300 4.100-4.300 2.300 0 3.900 1.500 3.900 3.700 0 1.500-.7 2.600-1.900 3.200.6.500 1.400.7 2.300.7 3.100 0 4.600-2.300 4.600-7.300V18.500c0-2.300-.8-3-3.500-3.200V13z" fill="#10233F"/></svg>')
