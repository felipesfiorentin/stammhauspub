const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:420,height:900}});
const noites=[{dia:20261227,iso:'2026-12-27',label:'Domingo, 27/12',atracao:'',estilo:'',show:'',lista:true,abre:'18h',ate:'20h',valor:0,entrada:{tipo:'lista',valor:0},reservavel:true,encerrada:false,lotado:false,vagas:10},
{dia:20261228,iso:'2026-12-28',label:'Segunda, 28/12',atracao:'X',estilo:'',show:'22:00',abre:'18h',ate:'20h',valor:20,entrada:{tipo:'couvert',valor:20,consumacao:100},reservavel:true,encerrada:false,lotado:false,vagas:10}];
await p.addInitScript(n=>{
 const mk=()=>{const st={};const o=new Proxy({},{get(t,k){
  if(k==='withSuccessHandler')return f=>{st.f=f;return o};
  if(k==='withFailureHandler')return g=>{st.g=g;return o};
  return function(){const a=[].slice.call(arguments);setTimeout(()=>{let r;
   if(k==='dados')r={ok:true,info:{ate:'20h',max:10,corte:'18:00',dias:30},noites:n,hoje:'2026-12-21'};
   else if(k==='reservar')r={ok:true,resumo:{protocolo:'P1',dia:a[0].dia,diaLabel:'Domingo, 27/12',atracao:'',pessoas:a[0].pessoas,lista:true,ate:'20h',andar:''}};
   else r={ok:true};
   st.f&&st.f(r)},10)}}});return o};
 window.google={script:{get run(){return mk()}}}},noites);
await p.goto('file:///tmp/out/publico/Index.html');await p.waitForTimeout(800);
const vis=async s=>await p.evaluate(s=>{const e=document.querySelector(s);return !!e&&e.offsetParent!==null},s);
p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CE',m.text())});const out=[];const ok=(c,m)=>out.push((c?'PASS ':'FAIL ')+m);
await p.evaluate(()=>{const bs=[].slice.call(document.querySelectorAll('#noites button, #cal button'));window.__bs=bs.length});
const clicked=await p.evaluate(()=>{const bs=[].slice.call(document.querySelectorAll('#noites button, #cal button, .cd.ev'));const b=bs.find(x=>/Lista de nomes/.test(x.textContent));if(b){b.click();return true}return false});
ok(clicked,'card da noite de lista mostra "Lista de nomes"');await p.waitForTimeout(400);
ok(await vis('#s-form'),'formulário aberto');
ok(!(await vis('#andar')),'ambiente oculto na lista');
ok(/Coloque o seu nome na lista/.test(await p.innerText('#s-form h1')),'título de lista');
ok((await p.innerText('#btn-res'))==='Inserir nome na lista','botão "Inserir nome na lista"');
await p.fill('#pn0','Maria da Silva');await p.fill('#pt0','(42) 99999-0001');await p.click('#btn-res');await p.waitForTimeout(500);
ok(await vis('#s-ok'),'tela de sucesso sem exigir ambiente');
ok(/Nome na lista/.test(await p.innerText('#s-ok h1')),'sucesso: "Nome na lista!"');
ok(!/Reserva válida até/.test(await p.innerText('#ok-sum')),'sem validade de reserva no resumo');
await p.click('#ok-home');await p.waitForTimeout(300);
ok(!(await p.evaluate(()=>document.body.classList.contains('lst'))),'voltar ao início limpa o modo lista');
console.log(out.join('\n'));await b.close()})();
