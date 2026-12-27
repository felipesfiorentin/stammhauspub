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
const R=x=>JSON.parse(JSON.stringify(x));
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
 ok(!!l&&l.lista===true&&l.reservavel===true&&l.show==='15:30','27/12 com linha na Programacao (show 14:00 na planilha) vira lista e o show de 15:30 vale ('+JSON.stringify(l&&l.entrada)+')');
 ok(nt.filter(x=>x.iso!=='2026-12-27').every(x=>!x.lista),'demais noites não são lista');
 const r=R(w.pub.reservar({dia:l.dia,pessoas:[{nome:'Lista Teste Souza',tel:'(42) 99999-0001'}],andar:'',cli:'cL',site:''}));
 ok(r.ok===true&&r.resumo.lista===true&&!r.resumo.andar,'nome inserido na lista sem ambiente ('+(r.msg||'')+')');
 const r2=R(w.pub.reservar({dia:l.dia,pessoas:[{nome:'Outro Nome Lima',tel:'(42) 99999-0002'}],andar:'Térreo',cli:'cM',site:''}));
 ok(r2.ok===true&&!r2.resumo.andar,'ambiente é ignorado na noite de lista');
 const n24=R(w.pub.programacaoPublica_()).noites.find(x=>x.iso==='2026-12-27');
 ok(n24&&n24.lista===true,'programação pública marca a noite como lista');
 ok(l.show==='15:30'&&l.abre==='14h'&&l.entrada.linhas.length===5&&/Chope em dobro/.test(l.entrada.linhas[0])&&(()=>{const pr=w.sheets.Programacao.rows;return true})(),'27/12: abre 14h, show 15:30, linhas ('+l.show+','+l.abre+','+JSON.stringify(l.entrada)+')');
 const n24b=nt.find(x=>x.iso==='2026-12-24');ok(!n24b||n24b.show==='','24/12 sem horário de show ('+(n24b&&n24b.show)+')');
 console.log(out.join('\n'));
})();
