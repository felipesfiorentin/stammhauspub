// Política de entrada: qua/qui livre; sex/sáb couvert R$ 20 ou consumação R$ 100, show 22h; exceção por noite; site e programação
const fs=require('fs'),vm=require('vm');
let out=[];const ok=(c,m)=>{out.push((c?'PASS ':'FAIL ')+m);if(!c)process.exitCode=1};
const src=fs.readFileSync('/tmp/out/publico/Code.gs','utf8').replace("'__SHEET_ID__'","'X'");
const ctx=vm.createContext({console,Date,Utilities:{},CacheService:{getScriptCache:()=>({get:()=>null,put(){},remove(){}})},PropertiesService:{},SpreadsheetApp:{}});
vm.runInContext(src,ctx);
const cfg={valor:40,couvert:20,consumacao:100};
const e=(iso,vc)=>ctx.entradaInfo_(cfg,{iso,valorCustom:vc===undefined?'':vc});
// 2026-12-09 qua, 10 qui, 11 sex, 12 sáb, 13 dom
ok(e('2026-12-09').tipo==='livre'&&e('2026-12-09').valor===0,'quarta: entrada livre');
ok(e('2026-12-10').tipo==='livre','quinta: entrada livre');
let f=e('2026-12-11');ok(f.tipo==='couvert'&&f.valor===20&&f.consumacao===100,'sexta: couvert R$ 20 ou consumação R$ 100');
f=e('2026-12-12');ok(f.tipo==='couvert'&&f.valor===20&&f.consumacao===100,'sábado: couvert R$ 20 ou consumação R$ 100');
ok(e('2026-12-13').tipo==='valor'&&e('2026-12-13').valor===40,'domingo (evento sem valor próprio): valor da Config');
f=e('2026-12-12',55);ok(f.tipo==='valor'&&f.valor===55&&f.custom===true&&f.consumacao===undefined,'sábado com valor próprio (evento especial) prevalece');
f=e('2026-12-12',0);ok(f.tipo==='livre'&&f.custom===true,'sábado com valor 0 = entrada livre');
f=e('2026-12-10',30);ok(f.tipo==='valor'&&f.valor===30,'quinta com valor próprio prevalece');
ok(ctx.valorDe_(cfg,{iso:'2026-12-11',valorCustom:''})===20&&ctx.valorDe_(cfg,{iso:'2026-12-09',valorCustom:''})===0,'valorDe_ segue a regra da casa');
ok(ctx.showPadrao_('2026-12-11')==='22:00'&&ctx.showPadrao_('2026-12-12')==='22:00'&&ctx.showPadrao_('2026-12-10')==='20:30','show padrão: sex/sáb 22h; qui 20h30');
// config sem as chaves novas → padrões 20/100
const c0=ctx.cfg_?1:0;ok(c0===1,'cfg_ existe');
// página Programação do site
const {execSync}=require('child_process');execSync('rm -rf /tmp/site32 && python3 /home/claude/stammhauspub/site/build_site.py /tmp/site32 >/dev/null');
const pg=fs.readFileSync('/tmp/site32/programacao/index.html','utf8');
ok(/QUARTA &amp; QUINTA/.test(pg)&&/Sem couvert/.test(pg)&&/id="pcv"/.test(pg)&&/Sem couvert/.test(pg)&&/SHOW 22H/.test(pg),'página Programação traz os quadros da política de entrada');
ok(/function chip\(n\)/.test(pg)&&/d\.politica/.test(pg)&&/e\.extra/.test(pg)&&/Abertura <b>'\+esc\(n\.abre\|\|'18h'\)/.test(pg),'cards mostram abertura/show, entrada e adicional opcional');
console.log(out.join('\n'));
