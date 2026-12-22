(()=>{const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
// menú
const b=$('.abre'),m=$('#menu');const cierra=()=>{m.hidden=true;b.setAttribute('aria-expanded','false');b.textContent='Menú';document.body.style.overflow=''};
b.onclick=()=>{if(!m.hidden)return cierra();m.hidden=false;b.setAttribute('aria-expanded','true');b.textContent='Cerrar';document.body.style.overflow='hidden'};
addEventListener('keydown',e=>{if(e.key==='Escape'&&!m.hidden){cierra();b.focus()}});matchMedia('(min-width:961px)').addEventListener('change',cierra);
// lectura del scroll, una vez por cuadro
const tareas=[];let pide=0;const corre=()=>{pide=0;tareas.forEach(f=>f())};addEventListener('scroll',()=>{pide||=requestAnimationFrame(corre)},{passive:true});addEventListener('resize',corre);
// inicio: la escena toma el color de cada marca
const col=$('.colores');if(col){const e=$('.escena',col),q=$$('.cuadro',col),l=$$('.rol li',col);let act=-1;
tareas.push(()=>{const r=col.getBoundingClientRect(),p=Math.min(.999,Math.max(0,-(r.top-72)/(r.height-innerHeight))),i=Math.floor(p*q.length);if(i===act)return;act=i;
q.forEach((c,j)=>c.classList.toggle('on',j<=i));l.forEach((c,j)=>c.classList.toggle('on',j===i));const c=q[i].dataset.c;e.style.setProperty('--f',`var(--${c})`);e.classList.toggle('es-azul',c==='azul')})}
// sobre mí: el texto se enciende al leer
const t=$('.enciende');if(t&&!matchMedia('(prefers-reduced-motion:reduce)').matches){const w=t.textContent.split(' ');t.setAttribute('aria-label',t.textContent);t.setAttribute('role','text');t.innerHTML=w.map(x=>`<span aria-hidden="true">${x}</span>`).join(' ');const s=$$('span',t);
tareas.push(()=>{const r=t.getBoundingClientRect(),p=(innerHeight*.82-r.top)/(r.height+innerHeight*.25);s.forEach((x,i)=>x.classList.toggle('on',i/s.length<p))})}
// servicios: la foto acompaña a cada servicio
const f=$('.serv-f');if(f){const im=$$('img',f);let k='hero';const io=new IntersectionObserver(v=>v.forEach(x=>{if(!x.isIntersecting||x.target.dataset.k===k)return;im.forEach(i=>{i.classList.toggle('fue',i.dataset.k===k);i.classList.toggle('on',i.dataset.k===x.target.dataset.k)});k=x.target.dataset.k}),{rootMargin:'-55% 0px -40% 0px'});$$('.serv-t article').forEach(a=>io.observe(a))}
// galería
const v=$('.visor');if(v){const i=$('img',v);$$('.g').forEach(g=>g.onclick=()=>{const o=$('img',g);i.src=o.src;i.alt=o.alt;$('p',v).textContent=`${g.dataset.n}, ${g.dataset.d.toLowerCase()}`;v.showModal()});v.onclick=e=>{if(e.target!==i)v.close()};
const vs=$$('video');vs.forEach(a=>a.addEventListener('play',()=>vs.forEach(o=>o!==a&&o.pause())))}
// contacto: el mensaje se escribe solo
const p=$('#pauta');if(p){const h=new Date(),iso=new Date(h-h.getTimezoneOffset()*6e4).toISOString().slice(0,10);p.fecha.min=iso;const arma=()=>{const g=n=>p[n].value.trim();let s=`Hola Julivick, vi tu portafolio y me gustaría pautar una colaboración con ${g('marca')||'mi marca'}.`;if(g('serv'))s+=` Necesito: ${g('serv').charAt(0).toLowerCase()+g('serv').slice(1)}.`;const d=g('fecha')&&new Date(g('fecha')+'T12:00').toLocaleDateString('es-VE',{day:'numeric',month:'long',year:'numeric'});
if(g('ciudad')&&d)s+=` Sería en ${g('ciudad')}, el ${d}.`;else if(g('ciudad'))s+=` Sería en ${g('ciudad')}.`;else if(d)s+=` Sería el ${d}.`;$('#mensaje').textContent=s;$('#enviar').href='https://wa.me/584120835874?text='+encodeURIComponent(s)};p.addEventListener('input',arma);p.onsubmit=e=>{e.preventDefault();$('#enviar').click()};arma()}
corre()})();
