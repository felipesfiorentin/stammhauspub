const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:1100}});
const noites=[{dia:20270108,iso:'2027-01-08',label:'Sexta-feira, 08/01',atracao:'Banda Asgard - Curitiba/PR',estilo:'Pop Rock',show:'22:00',abre:'18h',ate:'20h',valor:20,entrada:{tipo:'couvert',valor:20,consumacao:100},reservavel:true,semReserva:true,encerrada:false,lotado:false,vagas:10},{dia:20261227,iso:'2026-12-27',label:'Domingo, 27/12',atracao:'',estilo:'',show:'',lista:true,abre:'18h',ate:'20h',valor:0,entrada:{tipo:'lista',valor:0},reservavel:true,encerrada:false,lotado:false,vagas:10},
{dia:20261228,iso:'2026-12-28',label:'Segunda, 28/12',atracao:'X',estilo:'',show:'22:00',abre:'18h',ate:'20h',valor:20,entrada:{tipo:'couvert',valor:20,consumacao:100},reservavel:true,encerrada:false,lotado:false,vagas:10}];
await p.addInitScript(n=>{
 const mk=()=>{const st={};const o=new Proxy({},{get(t,k){
  if(k==='withSuccessHandler')return f=>{st.f=f;return o};
  if(k==='withFailureHandler')return g=>{st.g=g;return o};
  return function(){const a=[].slice.call(arguments);setTimeout(()=>{let r;
   if(k==='dados')r={ok:true,info:{ate:'20h',max:10,corte:'18:00',dias:30},noites:n,hoje:'2026-12-21',fechados:['2026-12-28','2026-12-29','2027-01-01'],promoters:[{slug:'fabi',nome:'Fabi',ig:'fabi_azaff'}]};
   else if(k==='reservar'){window.__sent=a[0];r={ok:true,resumo:{promoter:'Fabi',protocolo:'P1',dia:a[0].dia,diaLabel:'Domingo, 27/12',atracao:'',pessoas:a[0].pessoas,lista:true,ate:'20h',andar:''}}}
   else r={ok:true};
   st.f&&st.f(r)},10)}}});return o};
 window.google={script:{get run(){return mk()}}}},noites);
await p.goto('file:///tmp/out/publico/Index.html');await p.waitForTimeout(1200);
const r=await p.evaluate(()=>({fch:[...document.querySelectorAll('.cd.fch')].map(e=>e.textContent),sem:[...document.querySelectorAll('.cd.ev')].map(e=>e.textContent+'|'+e.disabled)}));
console.log(JSON.stringify(r));console.log(r.fch.length===2&&r.fch[0].includes('Fechado')?'PASS fechados no calendário':'FAIL fechados');
const a=r.sem.find(x=>/Asgard/.test(x));console.log(a&&/Sem reserva online/.test(a)&&/\|true$/.test(a)?'PASS banda sem reserva aparece, desabilitada':'FAIL semReserva '+a);
await p.screenshot({path:'/tmp/cal.png'});await b.close()})();