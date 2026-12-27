const {chromium}=require('playwright');const vm=require('vm'),fs=require('fs');
const G=require('./convidados.json');
const mkSheet=(rows)=>({rows,getLastRow(){return this.rows.length},getMaxRows(){return 5000},getMaxColumns(){return 18},insertColumnsAfter(){},getLastColumn(){return 12},insertRowsAfter(){},
 getRange(r,c,nr=1,nc=1){const s=this;return{getValues(){return s.rows.slice(r-1,r-1+nr).map(x=>Array.from({length:nc},(_,i)=>(x||[])[c-1+i]??''))},
  setValues(v){v.forEach((row,i)=>{s.rows[r-1+i]=s.rows[r-1+i]||[];row.forEach((x,j)=>s.rows[r-1+i][c-1+j]=x)})},
  setNumberFormat(){return this},clearContent(){for(let i=0;i<nr;i++)for(let j=0;j<nc;j++){if(s.rows[r-1+i])s.rows[r-1+i][c-1+j]=""}return this},setValue(v){s.rows[r-1]=s.rows[r-1]||[];s.rows[r-1][c-1]=v},getValue(){return (s.rows[r-1]||[])[c-1]??''}}},appendRow(a){this.rows.push(a)}});
function mundo(cfgExtra=[]){
 const sheets={Convidados:mkSheet([['id','nome','dia','estilo','grupo','acomp','x','x','x','tel'],['G001','Ana Convidada Silva',18,'','',1,'','','','(42) 99111-0001'],['G002','Bruno Convidado Souza',19,'','',0,'','','','(42) 99111-0002'],['G003','Carla Convidada Lima',20,'','',1,'','','','(42) 99111-0003'],['G004','Davi Convidado Reis',21,'','',0,'','','','']]),
  Confirmacoes:mkSheet([['data','id','conv','dia','titNome','titTel','acNome','acTel','pessoas','status'],[new Date('2026-11-10T10:00:00-03:00'),'G001','Ana Convidada Silva',18,'Ana Convidada Silva','(42) 99111-0001','Pedro Acompanhante Silva','(42) 99111-0009',2,'Confirmado'],[new Date('2026-11-10T11:00:00-03:00'),'G002','Bruno Convidado Souza',19,'Bruno Convidado Souza','(42) 99111-0002','','',1,'Confirmado'],[new Date('2026-11-10T12:00:00-03:00'),'G003','Carla Convidada Lima',20,'Carla Convidada Lima','','','',0,'Recusou'],[new Date('2026-11-09T12:00:00-03:00'),'G002','Bruno Convidado Souza',19,'Bruno X','','','',1,'Substituído']]),
  Programacao:mkSheet([['Dia','Data','Atração','Estilo','Instagram'],[18,new Date('2026-11-18T00:00:00-03:00'),'Lonesome Capitain · Country & Folk','Formal','@a'],[19,new Date('2026-11-19T00:00:00-03:00'),'Os Bauretz · Soul, Disco & MPB','MPB','@b'],[20,new Date('2026-11-20T00:00:00-03:00'),'Hardways · Classic Rock','Rock','@c'],[21,new Date('2026-11-21T00:00:00-03:00'),'Rodrigo Seidel e banda · Pop Rock','Pop Rock','@d']]),
  Config:mkSheet([['Parâmetro','Valor'],['capacidade_por_noite',74],['mesas',19],['whatsapp_contato',''],['horario',''],...cfgExtra])};
 const cache={};let uu=0;const triggers=[];
 const mkctx=(files)=>{const ctx={Date:global.Date,console,
  SpreadsheetApp:{flush(){},getActiveSpreadsheet:()=>ss,openById:()=>ss},
  CacheService:{getScriptCache:()=>({get:k=>(!global.__CACHE&&/^(dados|prog)_v2$/.test(k))?null:(cache[k]??null),put:(k,v)=>{cache[k]=v},remove:k=>{delete cache[k]}})},
  LockService:{getScriptLock:()=>({waitLock(){},tryLock(){return true},releaseLock(){}})},
  ScriptApp:{getService:()=>({getUrl:()=>'https://script.google.com/macros/s/TESTE/exec'}),getProjectTriggers:()=>triggers,newTrigger:(f)=>({timeBased:()=>({everyMinutes:()=>({create:()=>triggers.push({getHandlerFunction:()=>f})})})})},
  HtmlService:{},PropertiesService:{getScriptProperties:()=>({getProperty:k=>(global.__PROP||{})[k]||null,setProperty:(k,v)=>{(global.__PROP=global.__PROP||{})[k]=v}})},
  Utilities:{DigestAlgorithm:{SHA_256:'sha256'},Charset:{UTF_8:'utf8'},computeDigest:(a,v)=>Array.from(require('crypto').createHash('sha256').update(String(v),'utf8').digest()).map(x=>x>127?x-256:x),getUuid:()=>'u'+(++uu).toString(16).padStart(8,'0')+'-aaaa-bbbb-cccc-'+Math.random().toString(16).slice(2).padEnd(12,'0').slice(0,12),
   formatDate(d,tz,f){const p=new Intl.DateTimeFormat('en-CA',{timeZone:'America/Sao_Paulo',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts(d).reduce((a,x)=>(a[x.type]=x.value,a),{});
    if(f==='u')return String(new Date(Date.UTC(+p.year,+p.month-1,+p.day)).getUTCDay()||7);if(f==='yyyy-MM-dd')return p.year+'-'+p.month+'-'+p.day;if(f==='dd/MM')return p.day+'/'+p.month;const t=new Intl.DateTimeFormat('en-GB',{timeZone:'America/Sao_Paulo',hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23'}).format(d);const hm=t.slice(0,5);if(f==='HH:mm')return hm;if(f==='dd/MM/yyyy HH:mm')return p.day+'/'+p.month+'/'+p.year+' '+hm;if(f==='dd/MM/yyyy HH:mm:ss')return p.day+'/'+p.month+'/'+p.year+' '+t;return p.day+'/'+p.month+' 00:00'}}};
  vm.createContext(ctx);vm.runInContext(files.map(f=>fs.readFileSync(f,'utf8')).join('\n'),ctx);return ctx};
 const ss={getName:()=>'T',getId:()=>'ID',getUrl:()=>'x',getSheetByName:n=>sheets[n],insertSheet:n=>sheets[n]=mkSheet([]),getSpreadsheetTimeZone:()=>'America/Sao_Paulo'};
 return{sheets,guest:mkctx(['/tmp/out/convidados/Code.gs']),pub:mkctx(['/tmp/out/publico/Code.gs'].map(f=>f))}}
const R=x=>JSON.parse(JSON.stringify(x));const diaSem=x=>new Date(x+'T12:00:00Z').getUTCDay();
(async()=>{
 const out=[];const ok=(c,m)=>{out.push((c?'PASS ':'FAIL ')+m);if(!c)process.exitCode=1};
 let pubSrc=fs.readFileSync('/tmp/out/publico/Code.gs','utf8').replace("'__SHEET_ID__'","'ID_TESTE'");
 function W(cfg){const w=mundo(cfg);const ss=w.guest.SpreadsheetApp.getActiveSpreadsheet();
  const pctx=vm.createContext({Date:global.Date,console,SpreadsheetApp:{flush(){},openById:()=>ss,getActiveSpreadsheet:()=>ss},CacheService:w.guest.CacheService,LockService:w.guest.LockService,ScriptApp:w.guest.ScriptApp,HtmlService:{},Utilities:w.guest.Utilities});
  vm.runInContext(pubSrc,pctx);w.pub=pctx;w.guest.prepararReservas();return w}
 const usr=(w,perfil)=>{const u='u'+Math.random().toString(36).slice(2,6);w.sheets.Usuarios.rows.push([u,'Felipe',perfil||'GESTAO','SIM','Inicial@123','','','','']);const e=R(w.guest.entrar(u,'Inicial@123'));w.guest.trocarSenha(e.sessao,'Inicial@123','Senha@Nova1');return e.sessao};
 const mkSheetX=rows=>({rows:rows.map(x=>x.slice()),getLastRow(){return this.rows.length}});const w=W(),K=usr(w),rows=()=>w.sheets.Reservas.rows;
 w.sheets.Programacao.rows.push([20261227,'2026-12-27','Pagode no Casarão','Pagode','','SIM','','','','','','','','','14:00','25','','ABERTAS']);
 const nt=w.pub.dados().noites; const hoje=nt.find(x=>x.iso===new Date().toISOString().slice(0,10)||x.encerrada!==undefined&&false);
 const tz=s=>s; const isoHoje=(()=>{const d=new Date();const p=new Intl.DateTimeFormat('en-CA',{timeZone:'America/Sao_Paulo'}).format(d);return p})();
 const n0=nt.find(x=>x.iso===isoHoje);
 const l=nt.find(x=>x.iso==='2026-12-27');
 ok(Array.isArray(R(w.pub.dados().promoters))&&w.pub.dados().promoters.length===9&&w.pub.dados().promoters[0].slug==='fabi','dados traz os 9 promoters');
 const r=R(w.pub.reservar({dia:l.dia,pessoas:[{nome:'Cliente Da Fabi',tel:'(42) 99999-0101'}],promoter:'fabi',cli:'p1',site:''}));
 ok(r.ok&&r.resumo.promoter==='Fabi','reserva via link da Fabi registra o promoter ('+JSON.stringify(r.resumo&&r.resumo.promoter)+')');
 const last=rows()[rows().length-1];ok(last[16]==='fabi','coluna Q guarda o slug');
 const r2=R(w.pub.reservar({dia:l.dia,pessoas:[{nome:'Cliente Invalido',tel:'(42) 99999-0102'}],promoter:'xpto<script>',cli:'p2',site:''}));
 ok(r2.ok&&!r2.resumo.promoter,'promoter inexistente é ignorado');
 const r3=R(w.pub.reservar({dia:l.dia,pessoas:[{nome:'Cliente Da Mari',tel:'(42) 99999-0103'}],promoter:'Mari',cli:'p3',site:''}));
 ok(r3.ok&&r3.resumo.promoter==='Mari','slug é normalizado (Mari → mari)');
 const nn=nt.find(x=>x.lista!==true&&x.reservavel&&!x.encerrada);
 if(nn){const r4=R(w.pub.reservar({dia:nn.dia,pessoas:[{nome:'Cliente Normal Um',tel:'(42) 99999-0104'}],andar:'Térreo',promoter:'fabi',cli:'p4',site:''}));ok(r4.ok&&!r4.resumo.promoter,'promoter é ignorado em noite que não é lista')}
 const add=R(w.pub.adicionarPessoas_(r.resumo.protocolo,'Cliente Da Fabi','(42) 99999-0101',[{nome:'Amiga Da Fabi',tel:'(42) 99999-0105'}],'p1'));
 ok(add.ok&&add.resumo.promoter==='Fabi'&&rows().filter(x=>x[1]===r.resumo.protocolo).every(x=>x[16]==='fabi'),'pessoas adicionadas herdam o promoter ('+(add.code||'')+')');
 const sp=R(w.pub.reservar({dia:l.dia,pessoas:[{nome:'Titular Com Amiga',tel:'(42) 99999-0201'},{nome:'Amiga Sem Telefone',tel:''}],promoter:'fabi',cli:'p5',site:''}));
 ok(sp.ok===false&&sp.campo==='tel1','lista exige celular de todas as pessoas ('+sp.campo+')');
 const dn=R(w.pub.reservar({dia:l.dia,pessoas:[{nome:'Cliente Da Fabi',tel:'(42) 99999-0999'}],promoter:'mari',cli:'p6',site:''}));
 ok(dn.ok===false&&dn.campo==='nome0'&&/lista/.test(dn.msg),'mesmo nome em lista de outro promoter é bloqueado ('+dn.msg+')');
 const dt=R(w.pub.reservar({dia:l.dia,pessoas:[{nome:'Outro Nome Diferente',tel:'(42) 99999-0101'}],promoter:'vanessa',cli:'p7',site:''}));
 ok(dt.ok===false&&dt.campo==='tel0','mesmo celular em lista de outro promoter é bloqueado');
 const l2=nt.find(x=>x.iso==='2026-12-27');ok(/Pagonejo/.test(l2.entrada.linhas.join(' ')),'linha cita a banda Pagonejo');
 {const w3=W();w3.sheets.Programacao.rows.push([20270220,'2027-02-20','Pink Remember','Pop Rock','','SIM','','','','','','','','ABERTO']);w3.sheets.Programacao.rows.push([20261230,'2026-12-30','Gabriel','Pop Rock','','SIM','','','','','','','','ABERTO']);
  const pp=R(w3.pub.programacaoPublica_());ok(pp.noites.some(n=>n.iso==='2027-02-20'),'programação pública mostra noite além dos 30 dias de reserva ('+pp.noites.length+' noites)');
  const dd=R(w3.pub.dados());ok(!dd.noites.some(n=>n.iso==='2027-02-20'),'reservas continuam limitadas à janela de 30 dias')}
 {const w4=W();w4.sheets.Programacao.rows.push([20270108,'2027-01-08','Banda Asgard','Pop Rock','','NÃO','','','','','','','','ABERTO']);
  const d4=R(w4.pub.dados());const as=d4.noites.find(n=>n.iso==='2027-01-08');ok(as&&as.semReserva===true,'banda com reservas do público = NÃO aparece no calendário como semReserva');
  const rr=R(w4.pub.reservar({dia:as.dia,pessoas:[{nome:'Cliente Sem Reserva',tel:'(42) 99999-0301'}],andar:'Térreo',cli:'s1',site:''}));ok(rr.ok===false,'e o servidor continua recusando reserva nela');
  ok(Array.isArray(d4.fechados)&&d4.fechados.some(x=>diaSem(x)===1),'dados traz os dias fechados (segundas por padrão)')}
 // --- reservas online por noite (sistema aceitando/não aceitando) + padrão encerrado da noite do pagode ---
 {const w2=W();const K2=usr(w2);w2.sheets.Programacao.rows.push([20261227,'2026-12-27','Pagode no Casarão','Pagode','','SIM','','','','','','','','','14:00','25']);   // coluna R vazia → padrão da noite (encerrada)
  const a=w2.pub.dados().noites.find(x=>x.iso==='2026-12-27');ok(a&&a.encerrada===true&&a.manual===true,'27/12 sem marcação na planilha nasce encerrada (padrão da noite)');
  const ra=R(w2.pub.reservar({dia:a.dia,pessoas:[{nome:'Cliente Tardio Um',tel:'(42) 99999-0201'}],promoter:'fabi',cli:'q1',site:''}));ok(ra.ok===false&&/encerrada/.test(ra.msg||''),'servidor recusa nome na lista encerrada ('+(ra.msg||ra.code)+')');
  const sv=R(w2.guest.gDiaSalvar(K2,'2026-12-27','Pagode no Casarão','Pagode',true,{reservas:true}));ok(sv.ok,'gestão reabre as reservas da noite');ok(w2.sheets.Programacao.rows.find(r=>r[0]===20261227)[17]==='ABERTAS','coluna R recebe ABERTAS');
  w2.guest.cacheLimpa_&&w2.guest.cacheLimpa_();const b=w2.pub.dados().noites.find(x=>x.iso==='2026-12-27');ok(b.encerrada===false&&b.manual===false,'noite reaberta volta a aceitar');
  const rb=R(w2.pub.reservar({dia:b.dia,pessoas:[{nome:'Cliente Reaberto Dois',tel:'(42) 99999-0202'}],promoter:'fabi',cli:'q2',site:''}));ok(rb.ok,'reserva aceita após reabrir');
  const sv2=R(w2.guest.gDiaSalvar(K2,'2026-12-27','Pagode no Casarão','Pagode',true,{reservas:false}));ok(sv2.ok&&w2.sheets.Programacao.rows.find(r=>r[0]===20261227)[17]==='ENCERRADAS','gestão encerra as reservas (coluna R = ENCERRADAS)');
  const st=R(w2.guest.estadoGestao?w2.guest.estadoGestao(K2):{});
 }
 console.log(out.join('\n'));
})();
