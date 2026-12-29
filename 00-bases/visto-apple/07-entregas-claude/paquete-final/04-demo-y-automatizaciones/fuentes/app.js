(function(){'use strict';
const $=s=>document.querySelector(s),raiz=document.documentElement;
const eur=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.')+' €';
/* ---- día y noche ---- */
const bt=$('#tema'),mt=document.querySelector('meta[name=theme-color]');
function pinta(){const n=raiz.dataset.tema==='noche';bt.setAttribute('aria-checked',n);mt.content=n?'#081730':'#4C9FE3'}
bt.onclick=()=>{raiz.dataset.tema=raiz.dataset.tema==='noche'?'dia':'noche';try{localStorage.setItem('visto-tema',raiz.dataset.tema)}catch(e){}pinta()};pinta();
let tf;function flot(t){const f=$('#flot');f.textContent=t;f.classList.add('ver');clearTimeout(tf);tf=setTimeout(()=>f.classList.remove('ver'),2600)}
/* ---- papel de la portada ---- */
const visto='<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M7 22 29 37.5V59L7 43.5Z" fill="#5DB1EE"/><path d="M35 37.5 57 7V28.5L35 59Z" fill="#1373CC"/></svg>';
const papel=$('#papel');
function papel0(foco){papel.innerHTML='<header><span>V-014, ejemplo ficticio</span><span>Salón y dormitorio</span></header><div class="cifra">6.200 €</div><span class="pendiente">Enviado hace 11 días. ¿Y ahora?</span><div class="fila"><button data-r="si">Dijo sí</button><button data-r="no">Dijo no</button><button data-r="fecha">Poner fecha</button></div>';if(foco)papel.querySelector('button').focus()}
papel.onclick=e=>{const b=e.target.closest('button');if(!b)return;const r=b.dataset.r;if(r==='otra')return papel0(true);
 const t={si:'Sí. Ya se puede encargar el material.',no:'No. Deja de ocupar sitio en tu cabeza.',fecha:'Luis llama el jueves a las diez.'}[r];
 papel.innerHTML='<header><span>V-014, ejemplo ficticio</span><span>Salón y dormitorio</span></header><div class="cifra">6.200 €</div><div class="hecho">'+visto+'<span>'+t+'</span></div><div class="fila"><button data-r="otra">Probar otra respuesta</button></div>';papel.querySelector('button').focus()};papel0();
/* ---- fachada ---- */
const bajadas=new Set([1,3,6,9,10,13,17,18,21,24]),pisos=$('#pisos');
for(let i=0;i<25;i++){const v=document.createElement(bajadas.has(i)?'button':'div');v.className='vent'+(bajadas.has(i)?' baja':'');if(bajadas.has(i)){v.type='button';v.dataset.i=i;v.setAttribute('aria-label','Subir persiana, planta '+(5-Math.floor(i/5))+', ventana '+(i%5+1))}v.innerHTML='<span></span>';pisos.append(v)}
function cuentaB(){const n=pisos.querySelectorAll('.baja').length;$('#bajas').textContent=n;$('#bajas-t').textContent=n?'de 25 siguen sin próximo paso':'pendientes. Todos tienen próximo paso';$('#subir').textContent=n?'Subir las persianas':'Volver a bajarlas'}
pisos.onclick=e=>{const v=e.target.closest('.baja');if(v){v.classList.remove('baja');cuentaB()}};
$('#subir').onclick=()=>{const q=[...pisos.querySelectorAll('.baja')];if(q.length)q.forEach((v,i)=>setTimeout(()=>{v.classList.remove('baja');cuentaB()},i*90));else{pisos.querySelectorAll('button.vent').forEach(v=>v.classList.add('baja'));cuentaB()}};
/* ---- tablero ---- */
const DIA=864e5,INI=Date.UTC(2027,0,19),GENTE=['Luis','Marta','Nuria'],MOT=['Precio','Eligió otra empresa','Aplaza la obra','No responde'];
const base=()=>[['V-009','Cerramiento de terraza',8400,16],['V-014','Salón y dormitorio',6200,11],['V-017','Vivienda completa',11750,9],['V-021','Dos ventanas de cocina',1980,8],['V-023','Mirador de esquina',5300,4],['V-026','Baño y galería',2450,1]].map(x=>({id:x[0],t:x[1],e:x[2],env:INI-x[3]*DIA,col:'ab'})).concat([
 {id:'V-006',t:'Ático, seis ventanas',e:9600,env:INI-19*DIA,col:'es',quien:'Marta',f:INI+DIA},{id:'V-012',t:'Puerta corredera',e:3850,env:INI-12*DIA,col:'es',quien:'Luis',f:INI+3*DIA},
 {id:'V-004',t:'Tres dormitorios',e:5100,env:INI-21*DIA,col:'si'},{id:'V-011',t:'Ventanas de salón',e:4200,env:INI-13*DIA,col:'no',mot:'Precio'}]);
let P,hoy,abre=null;const fmt=(d,o)=>new Intl.DateTimeFormat('es-ES',Object.assign({timeZone:'UTC'},o)).format(d);
const corto=d=>fmt(d,{weekday:'short',day:'numeric',month:'short'}),largo=d=>fmt(d,{weekday:'long',day:'numeric',month:'long',year:'numeric'}),iso=d=>new Date(d).toISOString().slice(0,10);
const dias=p=>Math.round((hoy-p.env)/DIA),vencida=p=>p.col==='es'&&p.f<hoy,alerta=p=>(p.col==='ab'&&dias(p)>=7)||vencida(p);
const suma=a=>a.reduce((s,p)=>s+p.e,0),de=c=>P.filter(p=>p.col===c),haceD=n=>n===0?'hoy':n===1?'hace 1 día':'hace '+n+' días';
const laborable=n=>{let d=hoy;while(n){d+=DIA;const w=new Date(d).getUTCDay();if(w&&w<6)n--}return d};
function ficha(p){let h='<li class="ficha'+(alerta(p)?' vence':'')+'" data-id="'+p.id+'"><div class="l1"><span>'+p.id+'</span><b>'+eur(p.e)+'</b></div><div>'+p.t+'</div>';
 if(p.col==='ab')h+='<div class="est">'+(alerta(p)?'<span class="pendiente">'+dias(p)+' días sin próximo paso</span>':'Enviado '+haceD(dias(p)))+'</div>';
 if(p.col==='es')h+='<div class="est">'+(vencida(p)?'<span class="pendiente">La fecha ya pasó</span><br>':'')+p.quien+' llama el '+corto(p.f)+'</div>';
 if(p.col==='si')h+='<div class="est t-si">Aceptado</div>';if(p.col==='no')h+='<div class="est t-no">'+p.mot+'</div>';
 if(abre&&abre.id===p.id){if(abre.m==='fecha')h+='<form data-f="fecha"><label>Responsable<select name="q">'+GENTE.map(g=>'<option'+(p.quien===g?' selected':'')+'>'+g+'</option>').join('')+'</select></label><label>Próxima fecha<input type="date" name="d" required min="'+iso(hoy)+'" value="'+iso(p.f>=hoy?p.f:laborable(1))+'"></label><div class="bot"><button class="mini paso">Guardar fecha</button><button type="button" class="mini" data-a="cancela">Cancelar</button></div></form>';
  else h+='<form data-f="no"><label>¿Por qué no?<select name="m">'+MOT.map(m=>'<option>'+m+'</option>').join('')+'</select></label><div class="bot"><button class="mini paso">Cerrar con no</button><button type="button" class="mini" data-a="cancela">Cancelar</button></div></form>'}
 else if(p.col==='ab'||p.col==='es')h+='<div class="bot tres"><button class="mini paso" data-a="fecha">'+(p.col==='ab'?'Poner fecha':'Nueva fecha')+'</button><button class="mini" data-a="si" aria-label="'+p.id+' dijo sí">Sí</button><button class="mini" data-a="no" aria-label="'+p.id+' dijo no">No</button></div>';
 else h+='<div class="bot"><button class="mini" data-a="reabre">Reabrir</button></div>';return h+'</li>'}
const COL=[['ab','Abierto','Ninguno abierto sin fecha.'],['es','Esperando fecha','Pon una fecha a un presupuesto y aparecerá aquí.'],['si','Cerrado: sí','Todavía no hay ninguno aceptado.'],['no','Cerrado: no','Todavía no hay ninguno rechazado.']];
function dibuja(foco){const vivos=de('ab').concat(de('es')),al=P.filter(alerta);
 $('#cab').innerHTML='<div class="dato"><b>'+eur(suma(vivos))+'</b><span>en '+vivos.length+' presupuestos abiertos</span></div><div class="dato'+(al.length?' alerta':'')+'"><b>'+al.length+'</b><span>'+(al.length===1?'aviso':'avisos')+'</span></div><div class="dato"><b style="font-size:1.15rem;line-height:1.75;letter-spacing:-.01em">'+largo(hoy)+'</b><span>Hoy, en este ejemplo</span></div><div class="der"><button class="btn claro" data-g="dia">Pasar un día</button><button class="btn claro" data-g="cero">Reiniciar</button><button class="btn" data-g="inf">Informe del viernes</button></div>';
 const cs=$('#cols'),x=cs.scrollLeft;cs.innerHTML=COL.map(c=>{const l=de(c[0]).sort((a,b)=>(alerta(b)-alerta(a))||(a.f||a.env)-(b.f||b.env));return '<section class="col"><h3>'+c[1]+' <span>'+l.length+'</span></h3>'+(l.length?'<ul>'+l.map(ficha).join('')+'</ul>':'<p class="vacio">'+c[2]+'</p>')+'</section>'}).join('');cs.scrollLeft=x;
 if(foco){const f=$(foco);if(f)f.focus({preventScroll:true})}}
const di=t=>{$('#voz').textContent=t};
$('#cab').onclick=e=>{const b=e.target.closest('[data-g]');if(!b)return;if(b.dataset.g==='cero'){inicia();dibuja('[data-g=cero]');di('Tablero reiniciado')}
 if(b.dataset.g==='dia'){do hoy+=DIA;while([0,6].includes(new Date(hoy).getUTCDay()));abre=null;dibuja('[data-g=dia]');di(largo(hoy)+'. Avisos: '+P.filter(alerta).length)}if(b.dataset.g==='inf')informe()};
$('#cols').onclick=e=>{const b=e.target.closest('[data-a]');if(!b)return;const p=P.find(x=>x.id===b.closest('.ficha').dataset.id),a=b.dataset.a,yo='[data-id='+p.id+'] ';
 if(a==='fecha'||a==='no'){abre={id:p.id,m:a};return dibuja(yo+'select')}abre=null;
 if(a==='si'){p.col='si';di(p.id+' cerrado con un sí')}if(a==='reabre'){p.col='ab';delete p.f;delete p.quien;delete p.mot;di(p.id+' vuelve a Abierto')}dibuja(yo+'button')};
$('#cols').onsubmit=e=>{e.preventDefault();const f=e.target,p=P.find(x=>x.id===f.closest('.ficha').dataset.id);abre=null;
 if(f.dataset.f==='fecha'){p.col='es';p.quien=f.q.value;p.f=Date.parse(f.d.value+'T00:00:00Z');di(p.id+': '+p.quien+' llama el '+corto(p.f))}else{p.col='no';p.mot=f.m.value;di(p.id+' cerrado con un no. Motivo: '+p.mot)}dibuja('[data-id='+p.id+'] button')};
const dlg=$('#informe');
function informe(){let v=hoy;while(new Date(v).getUTCDay()!==5)v+=DIA;const vivos=de('ab').concat(de('es')),sin=P.filter(alerta).sort((a,b)=>b.e-a.e),l=(c)=>c.length+' ('+eur(suma(c))+')',m={};de('no').forEach(p=>m[p.mot]=(m[p.mot]||0)+1);
 dlg.innerHTML='<div class="informe"><h2 id="inf-t">Informe del viernes</h2><p>'+largo(v)+'. Empresa y datos ficticios.</p><dl><dt>Siguen abiertos</dt><dd>'+l(vivos)+'</dd><dt>Con responsable y fecha</dt><dd>'+l(de('es').filter(p=>!vencida(p)))+'</dd><dt>Con aviso</dt><dd>'+l(sin)+'</dd><dt>Han dicho sí</dt><dd>'+l(de('si'))+'</dd><dt>Han dicho no</dt><dd>'+l(de('no'))+'</dd></dl>'+(sin.length?'<h3>Lo primero del lunes</h3><ol>'+sin.slice(0,3).map(p=>'<li><strong>'+p.id+', '+eur(p.e)+'.</strong> '+p.t+'. '+(vencida(p)?'La fecha de '+p.quien+' ya pasó.':dias(p)+' días sin próximo paso.')+'</li>').join('')+'</ol>':'<h3>No hay avisos</h3><p>Todos los presupuestos abiertos tienen próximo paso o llevan menos de siete días.</p>')+(de('no').length?'<p style="margin-top:16px"><strong>Motivos de los no:</strong> '+Object.keys(m).map(k=>k.toLowerCase()+' ('+m[k]+')').join(', ')+'.</p>':'')+'<div class="fila"><button class="btn" data-c="x">Cerrar</button><button class="btn claro" data-c="p">Imprimir</button></div></div>';dlg.showModal();dlg.scrollTop=0}
dlg.onclick=e=>{const c=e.target.dataset.c;if(c==='x'||e.target===dlg)dlg.close();if(c==='p')print()};
function inicia(){P=base();hoy=INI;abre=null}inicia();dibuja();
/* ---- cuenta ---- */
const v=i=>+$('#c-'+i).value;let texto='';
function calcula(){const a=v('ab'),i=v('im'),m=v('ma'),d=v('di'),r=a*i*m/100*.04/2;$('#o-ab').textContent=a;$('#o-im').textContent=eur(i);$('#o-ma').textContent=m+' %';$('#o-di').textContent=d;
 let t,x;if(a<15){t='Son pocos para pagarnos.';x='Con menos de 15 abiertos, una hoja y una tarde deberían bastarte.'}else if(d>60){t='Ahora no es el momento.';x='Tardas más de 60 días en instalar. Más ventas te darían más retrasos.'}else if(r<290){t='La cuenta no sale.';x='El margen estimado no cubre los 290 €. Con estos números no te lo recomendamos.'}else{t='Merece una conversación.';x='El margen estimado cubre la puesta al día. No es una promesa: es una razón para mirarlo juntos.'}
 $('#res').innerHTML='<p>Margen en juego, cálculo prudente</p><div class="precio">'+eur(r)+'</div><h3>'+t+'</h3><p style="margin-top:10px">'+x+'</p><p>Las citas de 20 minutos todavía no están abiertas.</p>';
 texto='Mi cuenta en VISTO: '+a+' presupuestos abiertos, '+eur(i)+' de media, '+m+' % de margen y '+d+' días hasta instalar. Margen en juego estimado: '+eur(r)+'. '+t}
$('#calc').oninput=calcula;calcula();
$('#copiar').onclick=()=>{const mal=()=>flot('No se ha podido copiar. Selecciona el texto a mano.');try{navigator.clipboard.writeText(texto).then(()=>flot('Cuenta copiada'),mal)}catch(e){mal()}};
})();
