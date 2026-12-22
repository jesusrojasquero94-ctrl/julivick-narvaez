import re,os,html,json
S='sitio'; DOM='https://julivicknarvaez.qiuagency.com'
ic=lambda n: re.search(r'<path d="([^"]+)"',open(f'node_modules/simple-icons/icons/{n}.svg').read()).group(1)
I={n:f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{ic(n)}"/></svg>' for n in('whatsapp','instagram','tiktok')}
WA='https://wa.me/584120835874?text='+'Hola%20Julivick%2C%20vi%20tu%20portafolio%20y%20me%20gustar%C3%ADa%20pautar%20una%20colaboraci%C3%B3n%20con%20mi%20marca'
NAV=[('index.html','Inicio'),('sobre-mi.html','Sobre mí'),('servicios.html','Servicios'),('marcas.html','Marcas'),('galeria.html','Galería'),('video.html','Video'),('contacto.html','Contacto')]
from urllib.parse import quote
D={'hero':(960,1280,'Julivick Narváez, modelo promotora e imagen de marca'),
   'retrato':(896,672,'Retrato de Julivick Narváez'),
   'donpedro':(972,1280,'Julivick ofrece una salsa Don Pedro en un puesto de degustación frente al mar'),
   'tva':(887,1920,'Julivick sostiene un amortiguador TVA en una feria automotriz'),
   'mitsuki':(1008,1344,'Julivick con el uniforme azul de Mitsuki'),
   'camila':(960,1280,'Julivick ante el cartel del concierto de Camila en Lechería'),
   'petrofood':(975,1280,'Julivick con la camisa de Petrofood en su stand del EVE 2026'),
   'petrolero':(981,1280,'Julivick ante el mural de aliados de un evento petrolero'),
   'ajidulce':(1280,960,'Julivick muestra la pasta de ají dulce Don Pedro en un supermercado')}
def juego(k): return f'img/{k}-480.webp 480w, img/{k}-720.webp 720w, img/{k}.webp {min(D[k][0],960)}w'
def foto(k,lazy=True,tam='(max-width:1060px) 46vw, 352px'):
    w,h,a=D[k]; l='decoding="async" fetchpriority="low"' if lazy else 'fetchpriority="high"'
    if w>960: w,h=960,round(h*960/w)
    return f'<img class="f-{k}" src="img/{k}-720.webp" srcset="{juego(k)}" sizes="{tam}" data-g="img/{k}.webp" width="{w}" height="{h}" alt="{a}" {l}>'
def btn(t='Pautar por WhatsApp',c='btn',h=WA): return f'<a class="{c}" href="{h}" target="_blank" rel="noopener">{I["whatsapp"]}<span>{t}</span></a>'
def linea(t,h): return f'<a class="btn btn-l" href="{h}"><span>{t}</span></a>'
def enc(ceja,t,p='',n='h2'): return f'<div class="enc"><p class="ceja">{ceja}</p><{n}>{t}</{n}><i class="hilo"></i>{f"<p class=bajada>{p}</p>" if p else ""}</div>'
IG='https://www.instagram.com/julivicknarvaez'; TT='https://www.tiktok.com/@julivicknarvaez'
NOM={'sobre-mi.html':'Sobre mí','servicios.html':'Servicios','marcas.html':'Marcas','galeria.html':'Galería','video.html':'Video','contacto.html':'Contacto','preguntas.html':'Preguntas frecuentes','privacidad.html':'Política de privacidad','terminos.html':'Términos y condiciones'}
def pagina(f,titulo,desc,cuerpo,clase='',extra=''):
    url=DOM+'/'+('' if f=='index.html' else f)
    li=lambda L:''.join(f'<a href="{h}"{" aria-current=page" if h==f else ""}>{t}</a>' for h,t in L)
    migas=[('Inicio',DOM+'/')]+([] if f in('index.html','404.html') else [(NOM[f],url)])
    ld='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(migas)]},ensure_ascii=False)+'</script>' if len(migas)>1 else ''
    ld+=extra
    if f=='index.html':
        ld+='<script type="application/ld+json">{"@context":"https://schema.org","@type":"Person","name":"Julivick Narváez","jobTitle":"Modelo promotora y creadora de contenido","url":"'+DOM+'/","image":"'+DOM+'/img/compartir.jpg","email":"mailto:julivicknarvaez@gmail.com","telephone":"+584120835874","homeLocation":{"@type":"Place","name":"Lechería, Anzoátegui, Venezuela"},"sameAs":["'+IG+'","'+TT+'"]}</script>'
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
<meta property="og:image:alt" content="Julivick Narváez, modelo promotora, imagen de marca y creadora de contenido">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{titulo}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{DOM}/img/compartir.jpg"><meta name="theme-color" content="#0B2545">
<link rel="icon" href="favicon.ico" sizes="32x32"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="manifest" href="site.webmanifest">
<link rel="preload" href="fuentes/playfair-display.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fuentes/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/sitio.css?v=8">
<script>document.documentElement.classList.add('js');try{{localStorage.getItem('jn-cookies')||document.documentElement.classList.add('pide')}}catch(e){{}}</script>
<script src="js/sitio.js?v=5" defer></script>
<script type="speculationrules">{{"prefetch":[{{"where":{{"href_matches":"/*.html"}},"eagerness":"moderate"}}]}}</script>
{ld}
</head>
<body class="{clase}">
<a class="salto" href="#contenido">Ir al contenido</a>
<header class="cab"><div class="caja"><a class="firma" href="index.html" aria-label="Julivick, inicio">Julivick<b>.</b></a>
<nav class="nav" aria-label="Principal">{li(NAV)}</nav>
{btn('Pautar','btn btn-ch')}
<button class="abre" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menú"><i></i><i></i></button></div></header>
<div class="menu" id="menu" hidden><nav aria-label="Menú">{li(NAV+[('preguntas.html','Preguntas')])}</nav></div>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie"><div class="caja"><div class="pie-a"><a class="firma" href="index.html" aria-label="Julivick, inicio">Julivick<b>.</b></a>
<nav aria-label="Pie">{li(NAV[1:]+[('preguntas.html','Preguntas')])}</nav>
<div class="pie-r"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{I["instagram"]}</a><a href="{TT}" target="_blank" rel="noopener" aria-label="TikTok">{I["tiktok"]}</a></div></div>
<div class="pie-b"><p>© 2026 Julivick Narváez. Todos los derechos reservados.</p><p class="legal"><a href="privacidad.html">Privacidad</a><a href="terminos.html">Términos</a><button type="button" data-cookies>Cookies</button></p></div>
<p class="qiu"><a href="https://qiuagency.com" target="_blank" rel="noopener">Sitio desarrollado por <b>Qiu Agency</b>, de Qiu Capital Group C.A. RIF: J508801920</a></p></div></footer>
<section class="galletas" id="galletas" aria-label="Aviso de cookies" hidden><p>¿Nos dejas usar cookies de Google Analytics para contar las visitas? <a href="privacidad.html#cookies">Política de cookies</a></p><div><button type="button" class="btn" data-ck="si">Aceptar</button><button type="button" class="btn btn-l" data-ck="no">Rechazar</button></div></section>
<aside aria-label="Contacto rápido"><a class="flota" href="{WA}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp">{I["whatsapp"]}</a></aside>
</body></html>
""")
# ---------- datos
marcas=[('Todo Hortalizas Barcelona','Imagen oficial de marca, creación de contenido y representación','','TH'),('Mavesa','Promotora, animadora de eventos y creadora de contenido','mavesa',''),('Mitsuki','Promotora y activación de ventas','mitsuki',''),('Haojin','Promotora e impulso de ventas en activaciones','haojin',''),('Salsas Don Pedro','Promotora en punto de venta y supermercados, inventario e impulso de ventas','','DP'),('San Simón','Promotora y asesoría comercial','sansimon',''),('TVA','Promotora y presencia de marca','tva',''),('Helados Cali','Promotora y degustación','heladoscali',''),('La Dulcería Marie / Fracma','Asesora de ventas y atención al cliente','','LM'),('Petrofood','Representación de la empresa en el EVE 2026','','P'),('Topieca / Menorah Energy','Imagen de marca en el área petrolera','topieca+menorah',''),('Tu Entrada Web / FC Producciones','Protocolo en el concierto de Camila en Lechería','tuentradaweb+fcproducciones','')]
logos=lambda l,m:list(zip(l.split('+'),m.split(' / ') if '+' in l else [m]))
serv=[('Imagen oficial de marca','Representación visual y presencial como rostro oficial de tu marca.','hero'),
('Promotora y activaciones en punto de venta','Presencia estratégica en PDV para conectar con el cliente final.','donpedro'),
('Protocolo y animación de eventos','Atención al público, dinamismo y carisma en conciertos, ferias, lanzamientos y activaciones.','camila'),
('Creación de contenido UGC','Contenido auténtico y profesional para redes sociales.','mitsuki'),
('Impulso de ventas y asesoría comercial','Acompañamiento orientado a resultados y conversión.','ajidulce'),
('Gestión de inventario en punto de venta','Control y seguimiento de producto durante la activación.','tva')]
gal=[('camila','Protocolo','Concierto de Camila · Lechería'),('petrofood','Representación','Petrofood · EVE 2026'),('ajidulce','Impulso de ventas','Don Pedro · Pasta de ají dulce'),('donpedro','Activación de marca','Salsas Don Pedro · Punto de venta'),('tva','Feria automotriz','TVA USA · Evento automotriz'),('mitsuki','Contenido de marca','Mitsuki · Contenido automotriz')]
G={g[0]:g for g in gal}
# mosaico de 12 celdas: 'alta' ocupa dos filas y 'ancha' dos columnas
mos=[(*G['camila'],'alta'),G['tva'],G['petrofood'],G['donpedro'],('petrolero','Imagen de marca','Petrofood, Topieca y Menorah Energy'),(*G['ajidulce'],'ancha'),G['mitsuki'],('hero','Imagen de marca','Julivick Narváez'),('retrato','Retrato','Julivick Narváez','ancha')]
# ---------- secciones (las mismas del sitio original)
def s_sobre(n='h1'): return f"""<section class="sec claro"><div class="caja sobre"><div>{enc('Sobre mí','Presencia que conecta marcas con personas',n=n)}<div class="texto"><p>Soy Julivick Narváez, modelo promotora y creadora de contenido con experiencia en activaciones de marca, eventos y campañas en punto de venta. Acompaño a las marcas a través de una representación profesional, cercana y alineada a su identidad, generando conexiones reales con el cliente final.</p><p>Mi trabajo combina imagen, comunicación y estrategia comercial: desde la animación de un lanzamiento hasta la creación de contenido que potencia la presencia digital de una marca.</p></div></div><div class="marco"><div class="marco-f">{foto('retrato',False,'(max-width:700px) 60vw, 512px')}</div></div></div></section>"""
s_ficha=f"""<section class="sec marino" id="ficha"><div class="caja">{enc('Ficha profesional','Datos profesionales')}<dl class="datos"><div><dt>Edad</dt><dd>26 años</dd></div><div><dt>Estatura</dt><dd>1,62 m (1,66 m con tacones)</dd></div><div><dt>Zonas de trabajo</dt><dd>Barcelona · Puerto La Cruz · Lechería</dd></div><div><dt>Disponibilidad</dt><dd>Disponible para viajar</dd></div></dl></div></section>"""
def s_marcas(n='h2',t='h3'): return f"""<section class="sec marino"><div class="caja">{enc('Marcas','Colaboraciones','Marcas con las que he colaborado como promotora, imagen y creadora de contenido.',n)}<div class="tres">{''.join(f'<article class="mar"><div class="mar-l">'+(''.join(f'<img class="l-{x}" src="img/marca-{x}.webp" alt="Logo de {n}" decoding="async" fetchpriority="low">' for x,n in logos(l,m)) if l else f'<span aria-hidden="true">{ini}</span>')+f'</div><{t}>{m}</{t}><p class="rol">Rol</p><p>{r}</p></article>' for m,r,l,ini in marcas)}</div></div></section>"""
tarj=lambda k,et,tx,c='':f'<button type="button" class="g {c}" data-t="{tx}">{foto(k,tam="(max-width:1060px) 60vw, 728px" if c=="ancha" else "(max-width:1060px) 46vw, 352px")}<span class="g-t"><em>{et}</em><strong>{tx}</strong></span></button>'
visor='<dialog class="visor" aria-label="Foto ampliada"><button type="button" class="cerrar">Cerrar</button><img alt=""><p></p></dialog>'
s_vid=f"""<section class="sec marino primera"><div class="caja">{enc('Contenido audiovisual','Showreel','Selección de clips en movimiento de activaciones, eventos y contenido de marca.','h1')}<div class="vids">{''.join(f'<div class="vid"><video src="video/julivick-{i}.mp4" poster="img/video-{i}.webp" width="720" height="1280" preload="none" playsinline aria-label="Video {i}: Julivick presenta Todo Hortalizas Barcelona"></video><button type="button" class="play" aria-label="Reproducir el video {i} de Todo Hortalizas Barcelona"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg></button><p class="vid-t">Todo Hortalizas Barcelona</p></div>' for i in (1,2))}</div></div></section>"""
s_redes=f"""<section class="redes"><div class="caja cen">{enc('Redes sociales','Sígueme en <span>@julivicknarvaez</span>')}<div class="dos">{''.join(f'<a class="red" href="{u}" target="_blank" rel="noopener"><i>{I[k]}</i><span><small>{n}</small>@julivicknarvaez</span></a>' for k,n,u in (('instagram','Instagram',IG),('tiktok','TikTok',TT)))}</div></div></section>"""
s_cont=f"""<section class="sec marino luz"><div class="caja cen">{enc('Contacto','Trabajemos juntos','¿Listo para potenciar tu marca con una presencia profesional? Pauta una colaboración y conversemos sobre tu próximo proyecto.')}<div class="acc">{btn()}<a class="btn btn-l" href="mailto:julivicknarvaez@gmail.com"><span>julivicknarvaez@gmail.com</span></a></div><p class="tel"><a href="tel:+584120835874">+58 412-083-5874</a></p></div></section>"""
PREG=[('¿En qué zonas trabajas?','En Barcelona, Puerto La Cruz y Lechería, en el estado Anzoátegui. También estoy disponible para viajar.'),
('¿Qué tipo de trabajos haces?','Imagen oficial de marca, promoción y activaciones en punto de venta, protocolo y animación de eventos, contenido UGC para redes, impulso de ventas con asesoría comercial y gestión de inventario en punto de venta.'),
('¿Con qué marcas has trabajado?','Con Todo Hortalizas Barcelona, Mavesa, Mitsuki, Haojin, Salsas Don Pedro, San Simón, TVA, Helados Cali, La Dulcería Marie / Fracma, Petrofood, Topieca, Menorah Energy, Tu Entrada Web y FC Producciones.'),
('¿Cómo te contrato?','Escríbeme por WhatsApp o arma tu solicitud en la página de contacto con tu marca, el servicio, la ciudad y la fecha. Desde ahí conversamos los detalles.'),
('¿Cuánto cuesta una activación?','Depende del servicio, la duración, la ciudad y el material que necesites. Cuéntame qué tienes en mente y te paso una propuesta.'),
('¿Qué datos necesitas para cotizar?','El nombre de tu marca, el servicio, la ciudad y la fecha. Si todavía no tienes todo definido, escríbeme con lo que ya sepas.')]
FAQLD='<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in PREG]},ensure_ascii=False)+'</script>'
def s_preg(n='h2',L=PREG): return f"""<section class="sec claro{' primera' if n=='h1' else ''}"><div class="caja preg">{enc('Preguntas frecuentes','Antes de pautar',n=n)}<div>{''.join(f'<details  name="p"{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(L))}{'<p class="mas"><a class="enl" href="preguntas.html">Ver todas las preguntas</a></p>' if n=='h2' else ''}</div></div></section>"""
def cab(ceja,t,p,k): return f"""<section class="portada marino"><div class="portada-f">{foto(k,False,'(max-width:700px) 60vw, 58vw')}</div><div class="caja"><p class="ceja">{ceja}</p><h1>{t}</h1><i class="hilo"></i><p class="bajada">{p}</p></div></section>"""
puertas=[('sobre-mi.html','retrato','Sobre mí','Quién soy y mi ficha profesional'),('servicios.html','donpedro','Servicios','Seis formas de trabajar con tu marca'),('marcas.html','petrofood','Marcas','Con quién he trabajado y en qué rol'),('galeria.html','camila','Galería','Fotos de activaciones y eventos'),('video.html','','Video','Clips de contenido de marca'),('contacto.html','tva','Contacto','Arma tu solicitud en un minuto')]
s_puertas=f'''<section class="sec claro"><div class="caja">{enc('Explora','Conoce mi trabajo')}<div class="tres puertas">{''.join(f'<a class="g" href="{h}">'+(foto(k) if k else '<img src="img/video-1.webp" width="720" height="1280" alt="Julivick en un video de Todo Hortalizas Barcelona" decoding="async" fetchpriority="low">')+f'<span class="g-t"><strong>{t}</strong><small>{d}</small></span></a>' for h,k,t,d in puertas)}</div></div></section>'''
s_logos=f'''<section class="sec marino"><div class="caja cen">{enc('Marcas','Han confiado en mí')}<div class="logos">{''.join(f'<img class="l-{l}" src="img/marca-{l}.webp" alt="{n}" decoding="async" fetchpriority="low">' for m,_,z,_ in marcas if z for l,n in logos(z,m))}</div><p class="mas"><a class="enl" href="marcas.html">Ver todas las marcas</a></p></div></section>'''
# ---------- páginas
# ---------- inicio: más información y más movimiento, con datos reales
ciudades=['Barcelona','Puerto La Cruz','Lechería']
cifras=[(len(marcas),'marcas','con las que he trabajado'),(len(serv),'servicios','para tu marca'),(len(ciudades),'ciudades','en Anzoátegui, y viajo')]
s_cifras=f"""<section class="cifras"><div class="caja"><ul>{''.join(f'<li class="ve"><b data-n="{n}">{n}</b><span><strong>{t}</strong> {d}</span></li>' for n,t,d in cifras)}</ul></div></section>"""
s_hola=f"""<section class="sec claro"><div class="caja sobre"><div class="ve">{enc('Hola, soy Julivick','La cara amable de tu marca frente al cliente')}<div class="texto"><p>Tengo 26 años y vivo en Anzoátegui. Trabajo como modelo promotora, imagen de marca y creadora de contenido: me toca estar en el punto de venta, en la feria o en el concierto, hablando con la gente, ofreciendo el producto y cuidando que tu marca se vea y se sienta bien.</p><p>He representado a marcas de consumo masivo, automotrices, de alimentos y del área petrolera. Me adapto al uniforme, al guion y al ritmo de cada activación, y también grabo contenido para sus redes.</p><a class="enl" href="sobre-mi.html">Conóceme mejor</a></div></div><div class="marco ve"><div class="marco-f">{foto('retrato',True,'(max-width:700px) 60vw, 512px')}</div></div></div>
<div class="caja"><dl class="datos datos-c ve"><div><dt>Edad</dt><dd>26 años</dd></div><div><dt>Estatura</dt><dd>1,62 m</dd></div><div><dt>Zonas</dt><dd>Barcelona · Puerto La Cruz · Lechería</dd></div><div><dt>Viajes</dt><dd>Disponible para viajar</dd></div></dl></div></section>"""
hitos=[('Todo Hortalizas Barcelona','Imagen oficial y contenido para redes'),('Concierto de Camila · Lechería','Protocolo con Tu Entrada Web y FC Producciones'),('Petrofood · EVE 2026','Representación de la empresa en su stand'),('Salsas Don Pedro','Degustación e impulso de ventas en supermercados')]
tira=gal+[('petrolero','Imagen de marca','Evento del área petrolera')]
s_accion=f"""<section class="sec marino accion"><div class="caja accion-g"><div class="ve">{enc('En acción','Así se ve una activación conmigo','Clips y fotos reales de mi trabajo: sin estudio ni montajes, en el lugar donde tu marca se encuentra con la gente.')}<ul class="hitos">{''.join(f'<li><b>{m}</b><span>{r}</span></li>' for m,r in hitos)}</ul><div class="acc">{linea('Ver los videos','video.html')}{linea('Ver la galería','galeria.html')}</div></div>
<div class="vid vid-auto ve"><video src="video/julivick-1.mp4" poster="img/video-1.webp" width="720" height="1280" muted loop playsinline preload="none" aria-label="Julivick presenta Todo Hortalizas Barcelona"></video><p class="vid-t">Todo Hortalizas Barcelona</p></div></div>
<div class="tira" aria-label="Fotos de activaciones"><div class="tira-p">{''.join(f'<figure>{foto(k,tam="300px")}<figcaption><em>{et}</em>{tx}</figcaption></figure>' for k,et,tx in tira)}</div></div></section>"""
s_servc=f"""<section class="sec claro"><div class="caja">{enc('Servicios','Lo que puedo hacer por tu marca')}<ol class="lista-s">{''.join(f'<li class="ve"><a href="servicios.html#s{i+1}"><b>0{i+1}</b><span><strong>{t}</strong><small>{d}</small></span><i aria-hidden="true">→</i></a></li>' for i,(t,d,k) in enumerate(serv))}</ol></div></section>"""
logos_c=''.join(f'<img class="l-{l}" src="img/marca-{l}.webp" alt="{n}" decoding="async" fetchpriority="low">' for m,_,z,_ in marcas if z for l,n in logos(z,m))
s_cinta=f"""<section class="sec marino cinta-s"><div class="caja cen">{enc('Marcas','Han confiado en mí')}</div><div class="cinta" role="region" aria-label="Logos de marcas"><div class="cinta-p">{logos_c}</div></div><div class="caja cen"><p class="mas"><a class="enl" href="marcas.html">Ver todas las marcas y mi rol en cada una</a></p></div></section>"""
pagina('index.html','Julivick Narváez | Modelo promotora en Lechería y Barcelona','Modelo promotora, imagen de marca y creadora de contenido UGC en Barcelona, Puerto La Cruz y Lechería. Activaciones, ferias y eventos. Disponible para viajar.',f"""
<section class="hero"><div class="hero-f hero-vid"><video src="video/julivick-3.mp4" poster="img/video-3.webp" width="720" height="1280" autoplay muted loop playsinline disablepictureinpicture preload="auto" aria-label="Julivick camina hacia la cámara y te invita a trabajar juntos"></video></div><div class="caja"><p class="ceja">Portafolio</p><h1><span class="ln"><span>Julivick</span></span> <span class="ln"><span>Narváez</span></span></h1>
<p class="oficio">Modelo promotora <i>|</i> Imagen de marca <i>|</i> Creadora de contenido</p>
<p class="zona">Barcelona, Puerto La Cruz y Lechería — <b>Disponible para viajar</b></p>
<div class="acc">{btn()}{linea('Ver portafolio','galeria.html')}</div></div><span class="baja" aria-hidden="true"></span></section>
{s_cifras}{s_hola}{s_accion}{s_servc}{s_cinta}{s_preg('h2',PREG[:3])}{s_cont}""",'con-foto inicio')
pagina('sobre-mi.html','Sobre Julivick Narváez, modelo promotora','Quién es Julivick Narváez: 26 años, 1,62 m, modelo promotora y creadora de contenido en Barcelona, Puerto La Cruz y Lechería.',s_sobre().replace('sec claro','sec claro primera')+s_ficha+s_cont)
pagina('servicios.html','Promotora, protocolo y contenido UGC | Julivick Narváez','Promotora en punto de venta, protocolo y animación de eventos, contenido UGC, impulso de ventas e inventario en Anzoátegui y toda Venezuela.',
 cab('Servicios','Cómo puedo colaborar con tu marca','Seis formas de trabajar juntos, desde el rostro de tu marca hasta el control de producto en el punto de venta.','donpedro')+
 f"""<section class="sec claro"><div class="caja serv"><div class="serv-f" aria-hidden="true">{''.join(f'<img class="f-{k}" src="img/{k}.webp" srcset="{juego(k)}" sizes="(max-width:700px) 60vw, 500px" alt="" data-k="{k}" width="{D[k][0]}" height="{D[k][1]}" {"" if k=="hero" else "fetchpriority=low"}>' for k in dict.fromkeys(x[2] for x in serv))}</div><div>{''.join(f'<article id="s{i+1}" data-k="{k}"><b>0{i+1}</b><h2>{t}</h2><p>{d}</p><a class="enl" target="_blank" rel="noopener" href="https://wa.me/584120835874?text={quote("Hola Julivick, vi tu portafolio y me interesa: "+t)}">Pedir este servicio</a></article>' for i,(t,d,k) in enumerate(serv))}</div></div></section>"""+s_cont,'con-foto')
pagina('marcas.html','Marcas con las que ha trabajado Julivick Narváez','Mavesa, Mitsuki, Haojin, San Simón, TVA, Helados Cali, Salsas Don Pedro, Petrofood, Topieca y Menorah Energy: el rol de Julivick en cada marca.',s_marcas('h1','h2').replace('sec marino','sec marino primera')+s_cont)
pagina('galeria.html','Galería de fotos de Julivick Narváez','Fotos de activaciones, ferias y contenido de marca de Julivick Narváez, modelo promotora en Lechería, Barcelona y Puerto La Cruz.',
 f"""<section class="sec claro primera"><div class="caja">{enc('Galería','Selección visual','Activaciones de marca, eventos y muestras de contenido real.','h1')}<div class="mosaico">{''.join(tarj(*g) for g in mos)}</div><p class="mas" id="video"><a class="enl" href="video.html">Ver los videos</a></p></div></section>"""+s_cont+visor)
pagina('video.html','Videos y showreel de Julivick Narváez','Videos de contenido de marca de Julivick Narváez, modelo promotora y creadora de contenido UGC en Lechería, Barcelona y Puerto La Cruz.',s_vid+s_redes+s_cont)
pagina('contacto.html','Contacto y contrataciones de Julivick Narváez','Contrata a Julivick Narváez: arma tu solicitud y envíala por WhatsApp al +58 412-083-5874, o escribe a julivicknarvaez@gmail.com.',f"""
<section class="sec marino luz primera"><div class="caja cont"><div>{enc('Contacto','Trabajemos juntos','Llena lo que ya sepas y el mensaje se escribe solo. Al enviarlo se abre WhatsApp.','h1')}
<form id="pauta" ><label>Tu marca<input name="marca" autocomplete="organization" maxlength="80"></label><label>Servicio<select name="serv"><option value="">Elige un servicio</option>{''.join(f'<option>{t}</option>' for t,_,_ in serv)}</select></label><label>Ciudad<input name="ciudad" autocomplete="address-level2" maxlength="60"></label><label>Fecha<input name="fecha" type="date"></label></form></div>
<div class="carta"><p class="rol">Tu mensaje</p><p id="mensaje" aria-live="polite">Hola Julivick, vi tu portafolio y me gustaría pautar una colaboración con mi marca.</p><a class="btn" id="enviar" href="{WA}" target="_blank" rel="noopener">{I["whatsapp"]}<span>Enviar por WhatsApp</span></a><p class="otros"><a href="mailto:julivicknarvaez@gmail.com">julivicknarvaez@gmail.com</a><a href="tel:+584120835874">+58 412-083-5874</a></p></div></div></section>{s_redes}""")
pagina('preguntas.html','Preguntas frecuentes para contratar a Julivick Narváez','Zonas de trabajo, servicios, marcas, cómo contratar y qué datos hacen falta para cotizar una activación con Julivick Narváez en Anzoátegui.',s_preg('h1')+s_cont,'',FAQLD)
def legal(f,t,d,L): pagina(f,t+' | Julivick Narváez',d,f"""<section class="sec claro primera"><div class="caja legales"><div class="enc"><h1>{t}</h1><i class="hilo"></i><p class="bajada">Última actualización: 22 de diciembre de 2026</p></div>{''.join(f'<h2{f' id="{i}"' if i else ''}>{h}</h2>{c}' for h,c,i in L)}</div></section>""")
CO='<a href="mailto:julivicknarvaez@gmail.com">julivicknarvaez@gmail.com</a>'
legal('privacidad.html','Política de privacidad','Qué datos usa el sitio de Julivick Narváez, para qué, con quién se comparten y cómo ejercer tus derechos.',[
('Quién es responsable',f'<p>Julivick Narváez es responsable de los datos que recibe por este sitio. Para cualquier consulta, escribe a {CO}. Qiu Agency, de Qiu Capital Group C.A. (RIF: J508801920), desarrolla y mantiene el sitio.</p>',''),
('Qué datos se usan','<p>El sitio no tiene cuentas de usuario ni guarda formularios.</p><ul><li><b>Solicitud de contacto:</b> lo que escribes (marca, servicio, ciudad y fecha) se usa en tu navegador para armar un mensaje. Solo sale de tu equipo si tú lo envías por WhatsApp.</li><li><b>Mensajes y correos:</b> si escribes por WhatsApp o correo, Julivick recibe tu número o dirección y lo que le cuentes.</li><li><b>Estadísticas:</b> si aceptas las cookies, Google Analytics registra páginas vistas, tipo de dispositivo, ubicación aproximada y cómo llegaste al sitio.</li><li><b>Registros técnicos:</b> GitHub, que aloja el sitio, puede registrar la dirección IP por seguridad.</li></ul>',''),
('Para qué se usan','<p>Para responder tu solicitud, coordinar una colaboración y entender cómo se usa el sitio. No se venden datos.</p>',''),
('Con quién se comparten','<p>Con los servicios que hacen funcionar el sitio y el contacto: GitHub (alojamiento), Google (estadísticas, solo si aceptas) y WhatsApp, de Meta (mensajes que envías). Qiu Agency administra la cuenta de estadísticas. Estas empresas pueden procesar datos fuera de Venezuela, según sus propias políticas.</p>',''),
('Cookies','<p>Sin tu permiso no se instala ninguna cookie de estadísticas. Tu elección se guarda en tu navegador para no preguntarte de nuevo.</p><ul><li><b>_ga y _ga_*:</b> cookies de Google Analytics que distinguen visitantes. Duran hasta 2 años y solo se crean si aceptas.</li></ul><p><button type="button" class="enl" data-cookies>Cambiar mi elección</button></p>','cookies'),
('Cuánto tiempo se conservan','<p>Los mensajes se conservan mientras dure la conversación o la relación de trabajo, y lo que exijan las obligaciones legales. Puedes pedir que se borren.</p>',''),
('Tus derechos',f'<p>Puedes pedir acceso a tus datos, corregirlos, borrarlos u oponerte a su uso escribiendo a {CO}.</p>',''),
('Cambios','<p>Si esta política cambia, se publicará aquí con su nueva fecha.</p>','')])
legal('terminos.html','Términos y condiciones','Condiciones de uso del sitio de Julivick Narváez: contrataciones, uso de imágenes, marcas de terceros y responsabilidad.',[
('Sobre este sitio',f'<p>Este sitio muestra el portafolio profesional de Julivick Narváez y permite contactarla. Al usarlo aceptas estas condiciones. Si tienes dudas, escribe a {CO}.</p>',''),
('Contrataciones','<p>La información del sitio es una referencia y no una oferta cerrada. Enviar una solicitud no crea un contrato: fechas, alcance, tarifas, traslados y uso de imagen se acuerdan directamente y por escrito para cada trabajo.</p>',''),
('Fotos, videos y textos','<p>Las imágenes, los videos y los textos no se pueden copiar, editar ni usar con fines comerciales sin autorización escrita. Eso incluye usar la imagen de Julivick en publicidad, perfiles falsos o contenido generado con inteligencia artificial. Sí puedes compartir el enlace al sitio.</p>',''),
('Marcas de terceros','<p>Los nombres y logos de las marcas pertenecen a sus dueños. Aparecen para describir trabajos realizados y no implican patrocinio ni una relación vigente.</p>',''),
('Enlaces externos','<p>El sitio enlaza a WhatsApp, Instagram, TikTok y Qiu Agency. Cada servicio tiene sus propias condiciones.</p>',''),
('Responsabilidad','<p>Se procura que la información esté al día y el sitio disponible, pero no se garantiza que nunca haya errores o interrupciones.</p>',''),
('Ley aplicable','<p>Estas condiciones se rigen por las leyes de la República Bolivariana de Venezuela.</p>',''),
('Desarrollo del sitio','<p>Sitio desarrollado por <a href="https://qiuagency.com" target="_blank" rel="noopener">Qiu Agency</a>, de Qiu Capital Group C.A. RIF: J508801920.</p>','')])
pagina('404.html','Página no encontrada | Julivick Narváez','Esta página no existe.',f"""<section class="sec marino luz primera"><div class="caja cen">{enc('Error 404','Esta página no existe','Puede que el enlace haya cambiado. Desde el inicio llegas a todo.','h1')}<div class="acc">{linea('Volver al inicio','index.html')}</div></div></section>""")
open(S+'/CNAME','w').write('julivicknarvaez.qiuagency.com\n'); open(S+'/.nojekyll','w').close()
open(S+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {DOM}/sitemap.xml\n')
open(S+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{DOM}/{"" if h=="index.html" else h}</loc><lastmod>2026-12-22</lastmod></url>' for h in ['index.html']+list(NOM))+'</urlset>\n')
open(S+'/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0B2545"/><path d="M39 13v29c0 7-4.500 11-11.500 11-5 0-8.500-2.500-8.500-6.500 0-2.600 1.700-4.300 4.100-4.300 2.300 0 3.900 1.500 3.900 3.700 0 1.500-.7 2.600-1.900 3.200.6.500 1.400.7 2.300.7 3.100 0 4.600-2.300 4.600-7.300V18.500c0-2.300-.8-3-3.500-3.200V13z" fill="#C9A86A"/></svg>')

open(S+'/site.webmanifest','w',encoding='utf8').write(json.dumps({"name":"Julivick Narváez","short_name":"Julivick","lang":"es","start_url":"./","display":"browser","background_color":"#0B2545","theme_color":"#0B2545","icons":[{"src":"icono-192.png","sizes":"192x192","type":"image/png"},{"src":"icono-512.png","sizes":"512x512","type":"image/png"}]},ensure_ascii=False))
