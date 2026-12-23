const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:420,height:900}});
const noites=[{dia:20261227,iso:'2026-12-27',label:'Domingo, 27/12',atracao:'',estilo:'',show:'',lista:true,abre:'18h',ate:'20h',valor:0,entrada:{tipo:'lista',valor:0},reservavel:true,encerrada:false,lotado:false,vagas:10},
{dia:20261228,iso:'2026-12-28',label:'Segunda, 28/12',atracao:'X',estilo:'',show:'22:00',abre:'18h',ate:'20h',valor:20,entrada:{tipo:'couvert',valor:20,consumacao:100},reservavel:true,encerrada:false,lotado:false,vagas:10}];
await p.addInitScript(n=>{
 const mk=()=>{const st={};const o=new Proxy({},{get(t,k){
  if(k==='withSuccessHandler')return f=>{st.f=f;return o};
  if(k==='withFailureHandler')return g=>{st.g=g;return o};
  return function(){const a=[].slice.call(arguments);setTimeout(()=>{let r;
   if(k==='dados')r={ok:true,info:{ate:'20h',max:10,corte:'18:00',dias:30},noites:n,hoje:'2026-12-21',promoters:[{slug:'fabi',nome:'Fabi',ig:'fabi_azaff'}]};
   else if(k==='reservar'){window.__sent=a[0];r={ok:true,resumo:{promoter:'Fabi',protocolo:'P1',dia:a[0].dia,diaLabel:'Domingo, 27/12',atracao:'',pessoas:a[0].pessoas,lista:true,ate:'20h',andar:''}}}
   else r={ok:true};
   st.f&&st.f(r)},10)}}});return o};
 window.google={script:{get run(){return mk()}}}},noites);
await p.goto('file:///tmp/out/publico/Index.html?lista=fabi');await p.waitForTimeout(900);
p.on('pageerror',e=>console.log('ERR',e.message));const out=[];const ok=(c,m)=>out.push((c?'PASS ':'FAIL ')+m);
const vis=async s=>await p.evaluate(s=>{const e=document.querySelector(s);return !!e&&e.offsetParent!==null},s);
ok(await vis('#s-form'),'link ?lista=fabi abre o formulário direto');
ok(/Fabi/.test(await p.innerText('#pro'))&&/fabi_azaff/.test(await p.innerText('#pro')),'cabeçalho com nome e Instagram');
ok(await vis('#pro .av'),'avatar visível');
await p.fill('#pn0','Maria da Silva');await p.fill('#pt0','(42) 99999-0001');await p.click('#btn-res');await p.waitForTimeout(500);
ok(await p.evaluate(()=>window.__sent&&window.__sent.promoter==='fabi'),'envia promoter=fabi');
ok(/Fabi/.test(await p.innerText('#ok-sum')),'resumo mostra a lista da Fabi');
await p.goto('file:///tmp/out/publico/Index.html?lista=naoexiste');await p.waitForTimeout(800);
ok(await vis('#s-home')&&!(await vis('#s-form')),'slug inválido cai na página normal');
await p.evaluate(()=>{const b=[].slice.call(document.querySelectorAll('#noites button, #cal button')).find(x=>/Lista de nomes/.test(x.textContent));b.click()});await p.waitForTimeout(300);
ok((await p.$$('#pk-av .pl')).length===1&&/Fabi/.test(await p.innerText('#pk-av')),'clicar no card do dia 27 mostra a lista de promoters');
ok(!(await vis('#s-form')),'formulário só abre depois de escolher');
await p.click('#pk-av .pl');await p.waitForTimeout(400);
ok(await vis('#s-form')&&/Fabi/.test(await p.innerText('#pro .nm')),'botão do promoter abre o formulário com o nome em destaque');
console.log(out.join('\n'));await b.close()})();
