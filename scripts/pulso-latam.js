/* No account, no tracking. Read and validate one small same-origin JSON snapshot. */
(function() {
  'use strict';
  const root=document.getElementById('pulso-latam');
  if(!root)return;
  const status=document.getElementById('gp-fresh'), state=document.getElementById('gp-state'), stamp=document.getElementById('gp-date');
  let data=null,failed=false;
  function en(){return document.documentElement.lang==='en'}
  function choose(es,enText){return en()?enText:es}
  function fmt(n){return new Intl.NumberFormat(en()?'en-US':'es-MX').format(n)}
  const yearAt=time=>Number(new Intl.DateTimeFormat('en-US',{year:'numeric',timeZone:'America/Mexico_City'}).format(new Date(time)));
  function valid(d){
    if(!d||d.schema!==1||!Number.isInteger(d.year)||d.year<2020||d.year>2100) return false;
    const time=Date.parse(d.checked_at);
    if(!Number.isFinite(time)||time>Date.now()+86400000||!d.annual||!d.studios) return false;
    if(d.year!==yearAt(time)||d.year>yearAt(Date.now())||d.annual.source!==`https://devuego.lat/ano/${d.year}`||d.studios.source!=='https://devuego.lat/termometro-estudios')return false;
    const a=d.annual,s=d.studios, vals=[a.total,a.first,a.ports,s.total,s.solid,s.stable,s.weak,s.none];
    return vals.every(v=>Number.isSafeInteger(v)&&v>=0&&v<10000000)&&s.total>0&&a.total===a.first+a.ports&&s.total===s.solid+s.stable+s.weak+s.none;
  }
  function render(){
    const time=Date.parse(data?data.checked_at:stamp.getAttribute('datetime'));
    if(data){
      document.getElementById('gp-year').textContent=data.year;
      document.getElementById('gp-year-source').href=data.annual.source;
      root.querySelectorAll('[data-gp]').forEach(e=>{const [group,key]=e.dataset.gp.split('.');e.textContent=fmt(data[group][key])});
      root.querySelectorAll('[data-gp-bar]').forEach(e=>e.style.flexGrow=data.studios[e.dataset.gpBar]);
      stamp.dateTime=data.checked_at;
    }
    stamp.textContent=new Intl.DateTimeFormat(en()?'en-US':'es-MX',{dateStyle:'medium',timeZone:'America/Mexico_City'}).format(new Date(time))+' · CDMX';
    const rollover=yearAt(time)!==yearAt(Date.now());
    const stale=(Date.now()-time)>8*86400000||rollover;
    status.dataset.expired=String(stale||failed);
    let message=failed?choose('Sin lectura del JSON; mostramos el último corte incluido. Consulta la fuente.','Could not read JSON; showing the included snapshot. Check the original.'):rollover?choose('Año anterior: esperamos un corte verificado del nuevo año.','Previous year: awaiting a verified snapshot for the new year.'):stale?choose('Corte atrasado: consulta las fuentes en vivo.','Snapshot overdue: check the live sources.'):choose('Fecha de lectura de cifras (no fecha de lanzamiento).','Date figures were checked (not a release date).');
    state.removeAttribute('data-es');state.removeAttribute('data-en');state.textContent=message;
  }
  document.addEventListener('gamedev:lang',render); 
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',render,{once:true});else render();
  const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),8000);
  fetch('/data/pulso-latam.json',{signal:controller.signal,cache:'no-cache'}).then(r=>{if(!r.ok)throw new Error('HTTP');return r.json()}).then(obj=>{if(!valid(obj))throw new Error('invalid');data=obj}).catch(()=>failed=true).finally(()=>{clearTimeout(timer);render()});
})();
