(()=>{const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
// cabecera y menú
const cab=$('.cab'),mira=()=>cab.classList.toggle('baj',scrollY>40);addEventListener('scroll',mira,{passive:true});mira();
const b=$('.abre'),m=$('#menu'),pon=v=>{m.hidden=!v;b.setAttribute('aria-expanded',v);b.setAttribute('aria-label',v?'Cerrar menú':'Abrir menú');document.body.style.overflow=v?'hidden':'';$$('main,footer,.flota').forEach(e=>e.inert=v)};
b.onclick=()=>pon(m.hidden);m.onclick=e=>{if(e.target.closest('a'))pon(false)};addEventListener('keydown',e=>{if(e.key==='Escape'&&!m.hidden){pon(false);b.focus()}});matchMedia('(min-width:1061px)').addEventListener('change',()=>pon(false));
// servicios: la foto acompaña a cada servicio
const f=$('.serv-f');if(f){const pone=k=>$$('img',f).forEach(i=>i.classList.toggle('on',i.dataset.k===k));pone('hero');const o=new IntersectionObserver(v=>v.forEach(x=>x.isIntersecting&&pone(x.target.dataset.k)),{rootMargin:'-50% 0px -45% 0px'});$$('.serv article').forEach(a=>o.observe(a))}
// galería y videos
const v=$('.visor');if(v){const i=$('img',v);$$('button.g').forEach(g=>g.onclick=()=>{const o=$('img',g);i.src=o.dataset.g;i.alt=o.alt;$('p',v).textContent=g.dataset.t;v.showModal()});v.onclick=e=>{if(e.target!==i)v.close()}}
const vs=$$('.vid:not(.vid-auto)');vs.forEach(d=>{const a=$('video',d),p=$('.play',d);p.onclick=()=>{a.controls=true;a.play();a.focus()};a.addEventListener('play',()=>{p.hidden=true;vs.forEach(o=>o!==d&&$('video',o).pause())});a.addEventListener('ended',()=>{a.controls=false;a.load();p.hidden=false})});
// contacto: el mensaje se escribe solo
const p=$('#pauta');if(p){const h=new Date();p.fecha.min=new Date(h-h.getTimezoneOffset()*6e4).toISOString().slice(0,10);const arma=()=>{const g=n=>p[n].value.trim();let s=`Hola Julivick, vi tu portafolio y me gustaría pautar una colaboración con ${g('marca')||'mi marca'}.`;if(g('serv'))s+=` Necesito: ${g('serv').charAt(0).toLowerCase()+g('serv').slice(1)}.`;const d=g('fecha')&&new Date(g('fecha')+'T12:00').toLocaleDateString('es-VE',{day:'numeric',month:'long',year:'numeric'});
if(g('ciudad')&&d)s+=` Sería en ${g('ciudad')}, el ${d}.`;else if(g('ciudad'))s+=` Sería en ${g('ciudad')}.`;else if(d)s+=` Sería el ${d}.`;$('#mensaje').textContent=s;$('#enviar').href='https://wa.me/584120835874?text='+encodeURIComponent(s)};p.addEventListener('input',arma);p.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.tagName==='INPUT'){e.preventDefault();$('#enviar').click()}});p.onsubmit=e=>{e.preventDefault();$('#enviar').click()};arma()}
// inicio: aparece al hacer scroll, cifras que cuentan, cintas que se mueven y video que se reproduce solo
const quieto=matchMedia('(prefers-reduced-motion: reduce)').matches;
const ves=$$('.ve');if(ves.length){if(quieto||!('IntersectionObserver'in window))ves.forEach(e=>e.classList.add('vis'));else{const ov=new IntersectionObserver(v=>v.forEach(x=>{if(x.isIntersecting){x.target.classList.add('vis');ov.unobserve(x.target)}}),{rootMargin:'0px 0px -10% 0px'});ves.forEach(e=>ov.observe(e))}}
const nums=$$('[data-n]');if(nums.length&&!quieto&&'IntersectionObserver'in window){const on=new IntersectionObserver(v=>v.forEach(x=>{if(!x.isIntersecting)return;on.unobserve(x.target);const n=+x.target.dataset.n,t0=performance.now(),d=1100;const paso=t=>{const k=Math.min(1,(t-t0)/d);x.target.textContent=Math.round(n*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(paso)};x.target.textContent='0';requestAnimationFrame(paso)}),{threshold:.6});nums.forEach(e=>on.observe(e))}
if(!quieto)$$('.cinta,.tira').forEach(c=>{const p=c.firstElementChild;p.append(...[...p.children].map(n=>{const k=n.cloneNode(true);k.setAttribute('aria-hidden','true');$$('img',k).concat(k.tagName==='IMG'?[k]:[]).forEach(i=>i.alt='');return k}));c.classList.add('anda')});
const va=$('.vid-auto video');if(va&&!quieto&&'IntersectionObserver'in window){const ob=new IntersectionObserver(v=>v.forEach(x=>{if(x.isIntersecting){va.preload='auto';va.play().catch(()=>{})}else va.pause()}),{threshold:.35});ob.observe(va)}
// portada: el video sin sonido se detiene si la persona prefiere menos movimiento
const hv=$('.hero-vid video');if(hv){hv.muted=true;if(quieto){hv.removeAttribute('autoplay');hv.pause()}else hv.play().catch(()=>{})}
// cookies: Google Analytics solo carga si la persona acepta
const GA='G-0NBP2VQ3X8',ck=$('#galletas'),lee=()=>{try{return localStorage.getItem('jn-cookies')}catch(e){return null}},guarda=x=>{try{localStorage.setItem('jn-cookies',x)}catch(e){}};
const mide=()=>{if(window.gtag||location.hostname!=='julivicknarvaez.qiuagency.com')return;window.dataLayer=[];window.gtag=function(){dataLayer.push(arguments)};gtag('js',new Date());gtag('config',GA,{cookie_domain:location.hostname});const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+GA;document.head.append(s)};
const borra=()=>{window['ga-disable-'+GA]=true;document.cookie.split(';').map(x=>x.split('=')[0].trim()).filter(x=>/^_ga/.test(x)).forEach(x=>document.cookie=x+'=;max-age=0;path=/;domain='+location.hostname)};
if(lee()==='si')mide();else if(!lee())ck.hidden=false;
$$('[data-ck]').forEach(x=>x.onclick=()=>{guarda(x.dataset.ck);ck.hidden=true;document.documentElement.classList.remove('pide');if(x.dataset.ck==='si'){window['ga-disable-'+GA]=false;mide()}else borra()});
$$('[data-cookies]').forEach(x=>x.onclick=()=>{ck.hidden=false;$('[data-ck]').focus()});
document.addEventListener('click',e=>{const a=e.target.closest('a[href*="wa.me"]');if(a&&window.gtag)gtag('event','contacto_whatsapp',{pagina:location.pathname})});
})();
