import re,os,html
S='sitio'; DOM='https://julivicknarvaez.qiuagency.com'
ic=lambda n: re.search(r'<path d="([^"]+)"',open(f'node_modules/simple-icons/icons/{n}.svg').read()).group(1)
I={n:f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{ic(n)}"/></svg>' for n in('whatsapp','instagram','tiktok')}
WA='https://wa.me/584120835874?text='+'Hola%20Julivick%2C%20vi%20tu%20portafolio%20y%20me%20gustar%C3%ADa%20pautar%20una%20colaboraci%C3%B3n%20con%20mi%20marca'
NAV=[('sobre-mi.html','Sobre mí'),('sobre-mi.html#ficha','Ficha'),('servicios.html','Servicios'),('marcas.html','Marcas'),('galeria.html','Galería'),('galeria.html#video','Video'),('contacto.html','Contacto')]
from urllib.parse import quote
D={'hero':(960,1280,'Julivick Narváez, modelo promotora e imagen de marca'),
   'retrato':(896,672,'Retrato de Julivick Narváez'),
   'donpedro':(972,1280,'Julivick ofrece una salsa Don Pedro en un puesto de degustación frente al mar'),
   'tva':(887,1920,'Julivick sostiene un amortiguador TVA en una feria automotriz'),
   'suzuki':(1008,1344,'Julivick con uniforme azul de marca automotriz')}
def foto(k,lazy=True):
    w,h,a=D[k]; l='loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"'
    return f'<img class="f-{k}" src="img/{k}.webp" width="{w}" height="{h}" alt="{a}" {l}>'
def btn(t='Pautar por WhatsApp',c='btn',h=WA): return f'<a class="{c}" href="{h}" target="_blank" rel="noopener">{I["whatsapp"]}<span>{t}</span></a>'
def linea(t,h): return f'<a class="btn btn-l" href="{h}"><span>{t}</span></a>'
def enc(ceja,t,p='',n='h2'): return f'<div class="enc rev"><p class="ceja">{ceja}</p><{n}>{t}</{n}><i class="hilo"></i>{f"<p class=bajada>{p}</p>" if p else ""}</div>'
IG='https://www.instagram.com/julivicknarvaez'; TT='https://www.tiktok.com/@julivicknarvaez'
def pagina(f,titulo,desc,cuerpo,clase=''):
    url=DOM+'/'+('' if f=='index.html' else f)
    li=lambda L:''.join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a>' for h,t in L)
    ld=''
    if f=='index.html':
        ld='<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Julivick Narváez","jobTitle":"Modelo promotora y creadora de contenido","url":"'+DOM+'/","image":"'+DOM+'/img/compartir.jpg","email":"mailto:julivicknarvaez@gmail.com","telephone":"+584120835874","homeLocation":{"@type":"Place","name":"Lechería, Anzoátegui, Venezuela"},"sameAs":["'+IG+'","'+TT+'"]}</script>'
    robots='<meta name="robots" content="noindex">' if f=='404.html' else f'<link rel="canonical" href="{url}">'
    base='<base href="/">' if f=='404.html' else ''
    open(f'{S}/{f}','w',encoding='utf8').write(f"""<!DOCTYPE html>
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
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0B2545">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fuentes/playfair-display.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/sitio.css">
<script>document.documentElement.classList.add('js')</script>
<script src="js/sitio.js" defer></script>
{ld}
</head>
<body class="{clase}">
<a class="salto" href="#contenido">Ir al contenido</a>
<header class="cab"><div class="caja"><a class="firma" href="index.html" aria-label="Julivick, inicio">Julivick<b>.</b></a>
<nav class="nav" aria-label="Principal">{li(NAV)}</nav>
{btn('Pautar','btn btn-ch')}
<button class="abre" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menú"><i></i><i></i></button></div></header>
<div class="menu" id="menu" hidden><nav aria-label="Menú">{li([('index.html','Inicio')]+NAV)}</nav></div>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie"><div class="caja"><div class="pie-a"><a class="firma" href="index.html" aria-label="Julivick, inicio">Julivick<b>.</b></a>
<nav aria-label="Pie">{li([n for n in NAV if n[1]!='Ficha'])}</nav>
<div class="pie-r"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{I["instagram"]}</a><a href="{TT}" target="_blank" rel="noopener" aria-label="TikTok">{I["tiktok"]}</a></div></div>
<div class="pie-b"><p>© 2026 Julivick Narváez. Todos los derechos reservados.</p><p>Sitio desarrollado por <a href="https://qiuagency.com" target="_blank" rel="noopener">Qiu Agency</a> — Qiu Capital Group C.A.</p></div></div></footer>
<a class="flota" href="{WA}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp">{I["whatsapp"]}</a>
</body></html>
""")
# ---------- datos
marcas=[('Todo Hortalizas Barcelona','Imagen oficial de marca, creación de contenido y representación','','TH'),('Mavesa','Promotora, animadora de eventos y creadora de contenido','mavesa',''),('Mitsuki','Promotora y activación de ventas','mitsuki',''),('Haojin','Promotora e impulso de ventas en activaciones','haojin',''),('Salsas Don Pedro','Promotora en punto de venta, inventario e impulso de ventas','','DP'),('San Simón','Promotora y asesoría comercial','sansimon',''),('TVA','Promotora y presencia de marca','tva',''),('Helados Cali','Promotora y degustación','heladoscali',''),('La Dulcería Marie / Fracma','Asesora de ventas y atención al cliente','','LM')]
serv=[('Imagen oficial de marca','Representación visual y presencial como rostro oficial de tu marca.','hero'),
('Promotora y activaciones en punto de venta','Presencia estratégica en PDV para conectar con el cliente final.','donpedro'),
('Animación de eventos','Dinamismo y carisma para activaciones, lanzamientos y ferias.','tva'),
('Creación de contenido UGC','Contenido auténtico y profesional para redes sociales.','suzuki'),
('Impulso de ventas y asesoría comercial','Acompañamiento orientado a resultados y conversión.','donpedro'),
('Gestión de inventario en punto de venta','Control y seguimiento de producto durante la activación.','tva')]
gal=[('donpedro','Activación de marca','Salsas Don Pedro · Punto de venta'),('tva','Feria automotriz','TVA USA · Evento automotriz'),('suzuki','Lifestyle','Suzuki · Contenido automotriz')]
# ---------- secciones (las mismas del sitio original)
def s_sobre(n='h2',mas=True): return f"""<section class="sec claro"><div class="caja sobre"><div>{enc('Sobre mí','Presencia que conecta marcas con personas',n=n)}<div class="texto rev"><p>Soy Julivick Narváez, modelo promotora y creadora de contenido con experiencia en activaciones de marca, eventos y campañas en punto de venta. Acompaño a las marcas a través de una representación profesional, cercana y alineada a su identidad, generando conexiones reales con el cliente final.</p><p>Mi trabajo combina imagen, comunicación y estrategia comercial: desde la animación de un lanzamiento hasta la creación de contenido que potencia la presencia digital de una marca.</p>{'<a class="enl" href="sobre-mi.html">Conóceme</a>' if mas else ''}</div></div><div class="marco"><div class="marco-f">{foto('retrato',mas)}</div></div></div></section>"""
s_ficha=f"""<section class="sec marino" id="ficha"><div class="caja">{enc('Ficha profesional','Datos profesionales')}<dl class="datos rev"><div><dt>Edad</dt><dd>26 años</dd></div><div><dt>Estatura</dt><dd>1,62 m (1,66 m con tacones)</dd></div><div><dt>Zonas de trabajo</dt><dd>Barcelona · Puerto La Cruz · Lechería</dd></div><div><dt>Disponibilidad</dt><dd>Disponible para viajar</dd></div></dl></div></section>"""
s_serv=f"""<section class="sec claro"><div class="caja">{enc('Servicios','Cómo puedo colaborar con tu marca')}<div class="tres">{''.join(f'<a class="tar rev" href="servicios.html#s{i+1}"><b>0{i+1}</b><h3>{t}</h3><p>{d}</p></a>' for i,(t,d,_) in enumerate(serv))}</div></div></section>"""
def s_marcas(n='h2'): return f"""<section class="sec marino"><div class="caja">{enc('Marcas','Colaboraciones','Marcas con las que he colaborado como promotora, imagen y creadora de contenido.',n)}<div class="tres">{''.join(f'<article class="mar rev"><div class="mar-l">'+(f'<img class="l-{l}" src="img/marca-{l}.webp" alt="Logo de {m}" loading="lazy">' if l else f'<span aria-hidden="true">{ini}</span>')+f'</div><h3>{m}</h3><p class="rol">Rol</p><p>{r}</p></article>' for m,r,l,ini in marcas)}</div></div></section>"""
tarj=lambda k,et,tx,c='':f'<button type="button" class="g rev {c}" data-t="{tx}">{foto(k)}<span class="g-t"><em>{et}</em><strong>{tx}</strong></span></button>'
visor='<dialog class="visor" aria-label="Foto ampliada"><button type="button" class="cerrar">Cerrar</button><img alt=""><p></p></dialog>'
s_gal=f"""<section class="sec claro"><div class="caja">{enc('Galería','Selección visual','Activaciones de marca, eventos y muestras de contenido real.')}<div class="tres">{''.join(tarj(*g) for g in gal)}</div><p class="mas rev"><a class="enl" href="galeria.html">Ver la galería completa</a></p></div></section>"""
s_vid=f"""<section class="sec marino" id="video"><div class="caja">{enc('Contenido audiovisual','Showreel','Selección de clips en movimiento de activaciones, eventos y contenido de marca.')}<div class="vids">{''.join(f'<div class="vid rev"><video src="video/julivick-{i}.mp4" poster="img/video-{i}.webp" width="720" height="1280" preload="none" playsinline></video><button type="button" class="play" aria-label="Reproducir video {i}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg></button></div>' for i in (1,2))}</div></div></section>"""
s_redes=f"""<section class="redes"><div class="caja cen">{enc('Redes sociales','Sígueme en <span>@julivicknarvaez</span>')}<div class="dos rev">{''.join(f'<a class="red" href="{u}" target="_blank" rel="noopener"><i>{I[k]}</i><span><small>{n}</small>@julivicknarvaez</span></a>' for k,n,u in (('instagram','Instagram',IG),('tiktok','TikTok',TT)))}</div></div></section>"""
s_cont=f"""<section class="sec marino luz"><div class="caja cen">{enc('Contacto','Trabajemos juntos','¿Listo para potenciar tu marca con una presencia profesional? Pauta una colaboración y conversemos sobre tu próximo proyecto.')}<div class="acc rev">{btn()}<a class="btn btn-l" href="mailto:julivicknarvaez@gmail.com"><span>julivicknarvaez@gmail.com</span></a></div><p class="tel rev"><a href="tel:+584120835874">+58 412-083-5874</a></p></div></section>"""
def cab(ceja,t,p,k): return f"""<section class="portada marino"><div class="portada-f">{foto(k,False)}</div><div class="caja"><p class="ceja">{ceja}</p><h1>{t}</h1><i class="hilo"></i><p class="bajada">{p}</p></div></section>"""
# ---------- páginas
pagina('index.html','Julivick Narváez · Modelo promotora, imagen de marca y creadora de contenido','Modelo promotora, imagen de marca y creadora de contenido UGC en Barcelona, Puerto La Cruz y Lechería. Activaciones, ferias y eventos. Disponible para viajar.',f"""
<section class="hero"><div class="hero-f">{foto('hero',False)}</div><div class="caja"><p class="ceja">Portafolio</p><h1><span class="ln"><span>Julivick</span></span> <span class="ln"><span>Narváez</span></span></h1>
<p class="oficio">Modelo promotora <i>|</i> Imagen de marca <i>|</i> Creadora de contenido</p>
<p class="zona">Barcelona, Puerto La Cruz y Lechería — <b>Disponible para viajar</b></p>
<div class="acc">{btn()}{linea('Ver portafolio','galeria.html')}</div></div><span class="baja" aria-hidden="true"></span></section>
{s_sobre()}{s_ficha.replace(' id="ficha"','')}{s_serv}{s_marcas()}{s_gal}{s_vid.replace(' id="video"','')}{s_redes}{s_cont}{visor}""",'con-foto')
pagina('sobre-mi.html','Sobre Julivick Narváez, modelo promotora','Quién es Julivick Narváez: 26 años, 1,62 m, modelo promotora y creadora de contenido en Barcelona, Puerto La Cruz y Lechería.',s_sobre('h1',False).replace('sec claro','sec claro primera')+s_ficha+s_redes+s_cont)
pagina('servicios.html','Servicios de promotora, UGC y animación de eventos | Julivick Narváez','Imagen oficial de marca, promotora en punto de venta, animación de eventos, contenido UGC, impulso de ventas e inventario en Anzoátegui y toda Venezuela.',
 cab('Servicios','Cómo puedo colaborar con tu marca','Seis formas de trabajar juntos, desde el rostro de tu marca hasta el control de producto en el punto de venta.','donpedro')+
 f"""<section class="sec claro"><div class="caja serv"><div class="serv-f" aria-hidden="true">{''.join(f'<img class="f-{k}" src="img/{k}.webp" alt="" data-k="{k}" width="{D[k][0]}" height="{D[k][1]}">' for k in('hero','donpedro','tva','suzuki'))}</div><div>{''.join(f'<article id="s{i+1}" data-k="{k}"><b>0{i+1}</b><h2>{t}</h2><p>{d}</p><a class="enl" target="_blank" rel="noopener" href="https://wa.me/584120835874?text={quote("Hola Julivick, vi tu portafolio y me interesa: "+t)}">Pedir este servicio</a></article>' for i,(t,d,k) in enumerate(serv))}</div></div></section>"""+s_cont,'con-foto')
pagina('marcas.html','Marcas con las que ha trabajado Julivick Narváez','Mavesa, Mitsuki, Haojin, San Simón, TVA, Helados Cali, Salsas Don Pedro, Todo Hortalizas y La Dulcería Marie: el rol de Julivick en cada marca.',s_marcas('h1').replace('sec marino','sec marino primera')+s_gal+s_cont+visor)
pagina('galeria.html','Galería y showreel de Julivick Narváez','Fotos y videos de activaciones, ferias y contenido de marca de Julivick Narváez, modelo promotora en Lechería, Barcelona y Puerto La Cruz.',
 f"""<section class="sec claro primera"><div class="caja">{enc('Galería','Selección visual','Activaciones de marca, eventos y muestras de contenido real.','h1')}<div class="mosaico">{''.join(tarj(*g) for g in gal)}{tarj('retrato','Retrato','Julivick Narváez','ancha')}{tarj('hero','Imagen de marca','Julivick Narváez')}</div></div></section>"""+s_vid+s_redes+s_cont+visor)
pagina('contacto.html','Contacto y contrataciones de Julivick Narváez','Contrata a Julivick Narváez: arma tu solicitud y envíala por WhatsApp al +58 412-083-5874, o escribe a julivicknarvaez@gmail.com.',f"""
<section class="sec marino luz primera"><div class="caja cont"><div>{enc('Contacto','Trabajemos juntos','Llena lo que ya sepas y el mensaje se escribe solo. Al enviarlo se abre WhatsApp.','h1')}
<form id="pauta" class="rev"><label>Tu marca<input name="marca" autocomplete="organization" maxlength="80"></label><label>Servicio<select name="serv"><option value="">Elige un servicio</option>{''.join(f'<option>{t}</option>' for t,_,_ in serv)}</select></label><label>Ciudad<input name="ciudad" autocomplete="address-level2" maxlength="60"></label><label>Fecha<input name="fecha" type="date"></label></form></div>
<div class="carta rev"><p class="rol">Tu mensaje</p><p id="mensaje" aria-live="polite">Hola Julivick, vi tu portafolio y me gustaría pautar una colaboración con mi marca.</p><a class="btn" id="enviar" href="{WA}" target="_blank" rel="noopener">{I["whatsapp"]}<span>Enviar por WhatsApp</span></a><p class="otros"><a href="mailto:julivicknarvaez@gmail.com">julivicknarvaez@gmail.com</a><a href="tel:+584120835874">+58 412-083-5874</a></p></div></div></section>{s_redes}""")
pagina('404.html','Página no encontrada | Julivick Narváez','Esta página no existe.',f"""<section class="sec marino luz primera"><div class="caja cen">{enc('Error 404','Esta página no existe','Puede que el enlace haya cambiado.','h1')}<div class="acc">{linea('Volver al inicio','index.html')}</div></div></section>""")
open(S+'/CNAME','w').write('julivicknarvaez.qiuagency.com\n'); open(S+'/.nojekyll','w').close()
open(S+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {DOM}/sitemap.xml\n')
open(S+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{DOM}/{"" if h=="index.html" else h}</loc></url>' for h in ['index.html']+[n[0] for n in NAV if '#' not in n[0]])+'</urlset>\n')
open(S+'/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0B2545"/><path d="M39 13v29c0 7-4.500 11-11.500 11-5 0-8.500-2.500-8.500-6.500 0-2.600 1.700-4.300 4.100-4.300 2.300 0 3.900 1.500 3.900 3.700 0 1.500-.7 2.600-1.900 3.200.6.500 1.400.7 2.300.7 3.100 0 4.600-2.300 4.600-7.300V18.500c0-2.300-.8-3-3.500-3.200V13z" fill="#C9A86A"/></svg>')
