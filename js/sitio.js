(()=>{const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
// cabecera y menú
const cab=$('.cab'),mira=()=>cab.classList.toggle('baj',scrollY>40);addEventListener('scroll',mira,{passive:true});mira();
const b=$('.abre'),m=$('#menu'),pon=v=>{m.hidden=!v;b.setAttribute('aria-expanded',v);b.setAttribute('aria-label',v?'Cerrar menú':'Abrir menú');document.body.style.overflow=v?'hidden':'';$$('main,footer,.flota').forEach(e=>e.inert=v)};
b.onclick=()=>pon(m.hidden);m.onclick=e=>{if(e.target.closest('a'))pon(false)};addEventListener('keydown',e=>{if(e.key==='Escape'&&!m.hidden){pon(false);b.focus()}});matchMedia('(min-width:1061px)').addEventListener('change',()=>pon(false));
// aparición al bajar; las tarjetas de una fila entran una tras otra
$$('.tres,.mosaico,.vids').forEach(g=>[...g.children].forEach((c,i)=>c.style.setProperty('--d',(i%3)*.09+'s')));
const io=new IntersectionObserver(v=>v.forEach(x=>{if(!x.isIntersecting&&x.boundingClientRect.top>0)return;const e=x.target;e.classList.add('vis');io.unobserve(e);setTimeout(()=>e.classList.add('quieto'),1300)}),{rootMargin:'0px 0px -8% 0px'});$$('.rev,.marco').forEach(e=>io.observe(e));
// servicios: la foto acompaña a cada servicio
const f=$('.serv-f');if(f){const pone=k=>$$('img',f).forEach(i=>i.classList.toggle('on',i.dataset.k===k));pone('hero');const o=new IntersectionObserver(v=>v.forEach(x=>x.isIntersecting&&pone(x.target.dataset.k)),{rootMargin:'-50% 0px -45% 0px'});$$('.serv article').forEach(a=>o.observe(a))}
// galería y videos
const v=$('.visor');if(v){const i=$('img',v);$$('.g').forEach(g=>g.onclick=()=>{const o=$('img',g);i.src=o.src;i.alt=o.alt;$('p',v).textContent=g.dataset.t;v.showModal()});v.onclick=e=>{if(e.target!==i)v.close()}}
const vs=$$('.vid');vs.forEach(d=>{const a=$('video',d),p=$('.play',d);p.onclick=()=>{a.controls=true;a.play();a.focus()};a.addEventListener('play',()=>{p.hidden=true;vs.forEach(o=>o!==d&&$('video',o).pause())});a.addEventListener('ended',()=>{a.controls=false;a.load();p.hidden=false})});
// contacto: el mensaje se escribe solo
const p=$('#pauta');if(p){const h=new Date();p.fecha.min=new Date(h-h.getTimezoneOffset()*6e4).toISOString().slice(0,10);const arma=()=>{const g=n=>p[n].value.trim();let s=`Hola Julivick, vi tu portafolio y me gustaría pautar una colaboración con ${g('marca')||'mi marca'}.`;if(g('serv'))s+=` Necesito: ${g('serv').charAt(0).toLowerCase()+g('serv').slice(1)}.`;const d=g('fecha')&&new Date(g('fecha')+'T12:00').toLocaleDateString('es-VE',{day:'numeric',month:'long',year:'numeric'});
if(g('ciudad')&&d)s+=` Sería en ${g('ciudad')}, el ${d}.`;else if(g('ciudad'))s+=` Sería en ${g('ciudad')}.`;else if(d)s+=` Sería el ${d}.`;$('#mensaje').textContent=s;$('#enviar').href='https://wa.me/584120835874?text='+encodeURIComponent(s)};p.addEventListener('input',arma);p.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.tagName==='INPUT'){e.preventDefault();$('#enviar').click()}});p.onsubmit=e=>{e.preventDefault();$('#enviar').click()};arma()}
// cookies: Google Analytics solo carga si la persona acepta
const GA='G-0NBP2VQ3X8',ck=$('#galletas'),lee=()=>{try{return localStorage.getItem('jn-cookies')}catch(e){return null}},guarda=x=>{try{localStorage.setItem('jn-cookies',x)}catch(e){}};
const mide=()=>{if(window.gtag||location.hostname!=='julivicknarvaez.qiuagency.com')return;window.dataLayer=[];window.gtag=function(){dataLayer.push(arguments)};gtag('js',new Date());gtag('config',GA,{cookie_domain:location.hostname});const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+GA;document.head.append(s)};
const borra=()=>{window['ga-disable-'+GA]=true;document.cookie.split(';').map(x=>x.split('=')[0].trim()).filter(x=>/^_ga/.test(x)).forEach(x=>document.cookie=x+'=;max-age=0;path=/;domain='+location.hostname)};
if(lee()==='si')mide();else if(!lee())ck.hidden=false;
$$('[data-ck]').forEach(x=>x.onclick=()=>{guarda(x.dataset.ck);ck.hidden=true;document.documentElement.classList.remove('pide');if(x.dataset.ck==='si'){window['ga-disable-'+GA]=false;mide()}else borra()});
$$('[data-cookies]').forEach(x=>x.onclick=()=>{ck.hidden=false;$('[data-ck]').focus()});
document.addEventListener('click',e=>{const a=e.target.closest('a[href*="wa.me"]');if(a&&window.gtag)gtag('event','contacto_whatsapp',{pagina:location.pathname})});
})();
