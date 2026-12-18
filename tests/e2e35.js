const {chromium}=require('playwright');const fs=require('fs');const out=[];const ok=(c,m)=>out.push((c?'PASS ':'FAIL ')+m);
(async()=>{
const br=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const pg=await br.newPage({viewport:{width:900,height:900}});const errs=[];pg.on('pageerror',e=>errs.push(String(e)));
await pg.setContent(fs.readFileSync('/tmp/out/convidados/Painel.html','utf8'),{waitUntil:'domcontentloaded'});
await pg.waitForTimeout(500);
const r=await pg.evaluate(()=>{
 window.S={reservas:[{prot:'R1',dia:'2026-12-18',mesa:'1+2',pessoas:[{nome:'A'}],andar:'Térreo'},{prot:'R2',dia:'2026-12-18',mesa:'15',pessoas:[{nome:'B'}]},{prot:'R3',dia:'2026-12-19',mesa:'3',pessoas:[{nome:'C'}]}]};
 var mk=function(n,andar){var p=[];for(var i=0;i<n;i++)p.push({nome:'P'+i});return{prot:'RX',dia:'2026-12-18',andar:andar,mesa:'',pessoas:p}};
 var o={};
 o.capNA=mzCap(['1','3']);o.s6all=mzSugerir({prot:'RX',dia:'2026-12-18',andar:'Térreo',pessoas:[1,2,3,4,5,6].map(i=>({nome:'p'+i}))},{}).map(s=>s.ids.join('+'));o.cap1=mzCap(['1']);o.cap2=mzCap(['1','2']);o.cap3=mzCap(['2','3','4']);o.cap4=mzCap(['1','2','3','4']);o.capNaoAdj=mzCap(['1','8']);
 o.oc=mzOcupadas(mk(2));
 var sg=function(n,a){return mzSugerir(mk(n,a),mzOcupadas(mk(n,a))).map(function(s){return s.ids.join('+')})};
 o.s2t=sg(2,'Térreo');o.s4sup=sg(4,'Andar superior');o.s6t=sg(6,'Térreo');o.s7sup=sg(7,'Andar superior');o.s12=sg(12,'Térreo');o.s20=sg(20,'');
 return o});
console.log(JSON.stringify(r));
ok(r.cap1.max===5&&r.cap2.min===7&&r.cap2.max===8&&r.cap3.min===10&&r.cap3.max===11&&r.cap4.min===13&&r.cap4.max===14,'capacidades 1 a 4 (1:4–5, 2:7–8, 3:10–11, 4:13–14)');
ok(r.capNaoAdj.max===13&&!r.capNaoAdj.juntas,'mesa 8 + mesa 1 somam sem regra de junção');
ok(r.oc['1']==='R1'&&r.oc['2']==='R1'&&r.oc['15']==='R2'&&!r.oc['3'],'ocupação só da mesma noite');
ok(r.s2t.indexOf('1')<0&&r.s2t.indexOf('Sofá')>=0,'grupo de 2 no térreo: não sugere mesa ocupada, sugere menor adequada');
ok(r.s4sup.indexOf('15')<0&&r.s4sup.length>0,'andar superior: ignora a 15 ocupada');
ok(r.s6t.some(x=>x.indexOf('+')>0&&x==='3+4')||r.s6t.indexOf('8')>=0,'grupo de 6 no térreo: sugere mesa 8 e/ou juntar mesas livres adjacentes (3+4)');
ok(r.s7sup.indexOf('16')>=0&&r.s7sup.indexOf('17')>=0,'grupo de 7 no superior: 16 e 17');
ok(r.s12.length===0,'grupo de 12 com mesas 1 e 2 ocupadas: só 3+4 livres (máx 8), sem sugestão');
ok(r.s20.length===0,'grupo de 20: sem sugestão automática');
ok(JSON.stringify(r.s6all.filter(x=>x.indexOf('+')>0))===JSON.stringify(['1+2','2+3','3+4']),'grupo de 6, térreo livre: sugere 1+2, 2+3 e 3+4 ('+r.s6all+')');
ok(r.capNA.max===10&&!r.capNA.juntas,'mesas 1 e 3 (não vizinhas) não contam como juntas');
// UI
await pg.evaluate(()=>{window.run=function(fn,a,cb){window.__ran=[fn,a];cb&&cb({ok:true})};window.SES='tok';window.val=window.val||function(i){return document.getElementById(i).value};abrirMesa({prot:'RX',dia:'2026-12-18',andar:'Térreo',mesa:'',obs:'teste',pessoas:[{nome:'Zé'},{nome:'Ana'},{nome:'Lu'}]})});
const nb=await pg.$$eval('.mz',b=>b.length);ok(nb===22,'22 marcadores no croqui ('+nb+')');
ok(await pg.$eval('.mz[data-id="1"]',b=>b.classList.contains('oc')),'mesa 1 marcada ocupada');
await pg.click('.mz[data-id="5"]');
ok((await pg.inputValue('#f1'))==='5'&&/Selecionado/.test(await pg.textContent('#mzInf')),'clique seleciona e preenche o campo');
await pg.click('.mz[data-id="1"]',{force:true});ok((await pg.inputValue('#f1'))==='5','mesa ocupada não é selecionável');
await pg.click('#mzSg button[data-i="0"]');ok((await pg.inputValue('#f1')).length>0,'clique na sugestão preenche o campo ('+await pg.inputValue('#f1')+')');
await pg.screenshot({path:'/tmp/mesa.png'});
ok(errs.length===0,'sem erros de JS '+errs.join('|').slice(0,200));
await br.close();console.log(out.join('\n'))})();
