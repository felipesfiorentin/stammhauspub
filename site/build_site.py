#!/usr/bin/env python3
"""Gera o site institucional (GitHub Pages). Uso: python3 build_site.py <pasta do repo stammhauspub.github.io>"""
import sys, os, shutil
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/site'
HERE = os.path.dirname(os.path.abspath(__file__))
PX = lambda i, w=1600: f'https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w={w}'
VID = lambda f: f'https://videos.pexels.com/video-files/{f.split("/")[0]}/{f.split("/")[1]}.mp4'
APP_PUB = 'https://script.google.com/macros/s/AKfycbxeidgTI_xPhbrBp2pAlgO0bFWjYilPLFq0VpeSGMhlrtVagLyR4FKXpYa4qPX6xZxD/exec'
APP = 'https://script.google.com/macros/s/AKfycbx3wEPWFrKRAjefiG9RLPOqeLPZHeCSnlu551adkqPNJHWbzldQOuhEFcSiqq6ylf-RDw/exec'

CSS = r'''
:root{--verde:#113325;--verde2:#0D5B1D;--ouro:#B47E00;--ouro2:#d9a62e;--laranja:#E04E27;--marrom:#471600;--carvao:#190E0D;--off:#EAE7DA;--escuro:#0b2217}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--escuro);color:var(--off);font:17px/1.65 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}a{color:inherit}
h1,h2,h3{font-family:'Playfair Display',Georgia,serif;font-weight:700;line-height:1.15;margin:0 0 .5em}
h1{font-size:clamp(34px,6vw,68px)}h2{font-size:clamp(28px,4vw,44px)}h3{font-size:22px}
p{margin:0 0 1em}
.wrap{max-width:1180px;margin:0 auto;padding:0 22px}
.eb{font:700 12px/1 Inter,sans-serif;letter-spacing:.24em;text-transform:uppercase;color:var(--ouro2);margin:0 0 14px;display:block}
.lead{font-size:clamp(18px,2.2vw,22px);opacity:.92;max-width:62ch}
.mut{opacity:.72}
.btn{display:inline-block;background:var(--ouro);color:#11251b;font-weight:700;text-decoration:none;padding:15px 28px;border-radius:10px;border:2px solid var(--ouro);transition:.2s;font-size:16px}
.btn:hover{background:var(--ouro2);border-color:var(--ouro2)}
.btn.o{background:transparent;color:var(--off);border-color:rgba(234,231,218,.55)}.btn.o:hover{border-color:var(--ouro2);color:var(--ouro2)}
.row{display:flex;gap:14px;flex-wrap:wrap}
/* nav */
header.nav{position:fixed;top:0;left:0;right:0;z-index:50;transition:background .25s,box-shadow .25s}
header.nav.sol{background:rgba(11,34,23,.96);box-shadow:0 2px 18px rgba(0,0,0,.4);backdrop-filter:blur(6px)}
.nv{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);column-gap:32px;align-items:center;height:84px;max-width:1280px;margin:0 auto;padding:0 22px}
.nv ul{display:flex;align-items:center;justify-content:space-between;gap:6px;list-style:none;margin:0;padding:0}.nv ul:not(.r) li:first-child a.l{padding-left:0}
.nv a.l{display:block;white-space:nowrap;padding:10px 12px;text-decoration:none;font:600 13px/1 Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;opacity:.9}
.nv a.l:hover,.nv a.l.on{color:var(--ouro2);opacity:1}
.nv a.int{border:1px solid rgba(234,231,218,.35);border-radius:8px;font-size:12px}
.logo img{height:28px;width:auto;display:block}
.burger{display:none;background:none;border:0;color:var(--off);width:44px;height:44px;cursor:pointer;justify-self:end}
.burger span{display:block;width:26px;height:2px;background:currentColor;margin:6px auto;transition:.2s}
@media(min-width:941px) and (max-width:1180px){.nv{padding:0 16px;column-gap:20px}.nv ul{gap:2px}.nv a.l{padding:10px 6px;font-size:12px;letter-spacing:.06em}.nv a.int{font-size:11px}}
@media(max-width:940px){
 .nv{grid-template-columns:auto 1fr;padding:0 22px;height:68px}.logo img{height:20px}
 .nv ul{display:none}.burger{display:block}
 header.nav.open{background:rgba(11,34,23,.98)}
 header.nav.open .menu{display:flex}
 .menu{display:none;position:absolute;top:68px;left:0;right:0;background:rgba(11,34,23,.98);flex-direction:column;padding:8px 22px 22px;border-top:1px solid rgba(180,126,0,.4)}
 .menu a{display:block;padding:15px 4px;text-decoration:none;font:600 15px/1 Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;border-bottom:1px solid rgba(234,231,218,.1)}
}
@media(min-width:941px){.menu{display:none!important}}
/* hero */
.hero{position:relative;min-height:100vh;display:flex;align-items:center;justify-content:center;text-align:center;overflow:hidden;background:#06130c}
.hero video,.hero .poster{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,19,12,.55) 0,rgba(6,19,12,.25) 40%,rgba(11,34,23,1) 100%)}
.hero .in{position:relative;z-index:2;padding:130px 22px 90px;max-width:900px}
.hero .sel{display:inline-block;border:1px solid var(--ouro);color:var(--ouro2);padding:9px 18px;border-radius:99px;font:700 12px/1 Inter,sans-serif;letter-spacing:.2em;text-transform:uppercase;margin-bottom:26px;text-decoration:none;background:rgba(11,34,23,.5)}
.hero h1{text-shadow:0 2px 24px rgba(0,0,0,.6)}.hero h1 em{color:var(--ouro2);font-style:italic}
.hero .lead{margin:0 auto 32px;text-shadow:0 1px 12px rgba(0,0,0,.6)}
.hero .row{justify-content:center}
.scroll{position:absolute;bottom:26px;left:50%;transform:translateX(-50%);z-index:2;opacity:.7;font-size:12px;letter-spacing:.2em;text-transform:uppercase}
.pagehero{position:relative;padding:170px 0 80px;text-align:center;background:linear-gradient(rgba(6,19,12,.7),rgba(11,34,23,1)),var(--bg) center/cover}
.pagehero p{margin-left:auto;margin-right:auto}
/* sections */
section{padding:90px 0}
.alt{background:var(--verde)}
.center{text-align:center}.center .lead{margin-left:auto;margin-right:auto}
.quote{font:italic 600 clamp(24px,3.4vw,38px)/1.3 'Playfair Display',Georgia,serif;text-align:center;color:var(--off);max-width:26ch;margin:0 auto}
.quote small{display:block;margin-top:18px;font:700 12px/1 Inter,sans-serif;letter-spacing:.24em;text-transform:uppercase;color:var(--ouro2);font-style:normal}
.split{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.split.rev .ph{order:2}
.ph.tall{aspect-ratio:4/5;max-width:460px;margin:0 auto;width:100%}
.ph{aspect-ratio:4/3;border-radius:14px;background:#000 center/cover;box-shadow:0 18px 50px rgba(0,0,0,.5);position:relative;overflow:hidden}
.ph:after{content:"";position:absolute;inset:10px;border:1px solid rgba(217,166,46,.55);border-radius:8px;pointer-events:none}
@media(max-width:860px){.split{grid-template-columns:1fr;gap:28px}.split.rev .ph{order:0}section{padding:64px 0}}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;margin-top:44px}
.card{background:rgba(7,28,18,.55);border:1px solid rgba(180,126,0,.45);border-radius:14px;padding:28px 24px}
.card .n{font:700 13px/1 Inter,sans-serif;letter-spacing:.2em;color:var(--ouro2);margin-bottom:14px;display:block}
.card p{margin:0;opacity:.88;font-size:16px}
.card h3{margin-bottom:.4em;color:var(--ouro2)}
.parc{border-top:1px solid rgba(180,126,0,.5);border-bottom:1px solid rgba(180,126,0,.5);padding:46px 0;text-align:center;background:linear-gradient(90deg,transparent,rgba(180,126,0,.12),transparent)}
.parc h2{margin-bottom:.3em}
.parc{text-align:left}.pgrid{display:grid;grid-template-columns:.8fr 1.2fr;gap:48px;align-items:center}
.pbadge{background:#eae7da;border-radius:16px;padding:48px 30px;text-align:center;box-shadow:0 18px 50px rgba(0,0,0,.45);border:1px solid rgba(180,126,0,.6)}
.pbadge img{width:100%;max-width:340px;height:auto;display:block;margin:0 auto 16px}
.pbadge span{font:700 12px/1 Inter,sans-serif;letter-spacing:.22em;text-transform:uppercase;color:#8a5f00}
.pl{list-style:none;margin:18px 0 0;padding:0}.pl li{padding:11px 0 11px 28px;position:relative;border-top:1px solid rgba(234,231,218,.12)}
.pl li:before{content:"★";position:absolute;left:0;top:11px;color:#e04e27}
@media(max-width:860px){.pgrid{grid-template-columns:1fr;gap:26px}}
.wab{display:inline-flex;align-items:center;gap:12px;background:#25d366;color:#06301a!important;font-weight:700;padding:13px 22px;border-radius:12px;text-decoration:none;opacity:1!important;box-shadow:0 8px 22px rgba(0,0,0,.4)}
.wab img{height:30px!important;width:30px!important;margin:0!important}.wab small{display:block;font-weight:600;font-size:12px;opacity:.8}
.wafl{position:fixed;right:18px;bottom:18px;z-index:60;width:58px;height:58px;border-radius:50%;background:#25d366;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 24px rgba(0,0,0,.5)}
.wafl img{width:34px;height:34px}
/* programação */
.days{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px;margin-top:40px}
.day{background:#efe8d4;color:#16241b;border-radius:10px;padding:0;overflow:hidden;position:relative;box-shadow:0 10px 26px rgba(0,0,0,.45)}
.day .d{display:flex;align-items:baseline;gap:10px;padding:18px 20px 0}
.day .d b{font:800 46px/1 'Playfair Display',Georgia,serif}
.day .d span{font:800 11px/1.2 Inter,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:#7a5400}
.day .a{padding:10px 20px 4px;font:700 20px/1.2 'Playfair Display',Georgia,serif}
.day .s{padding:0 20px 20px;font-style:italic;opacity:.8}
.ent{display:grid;grid-template-columns:1fr 1fr;gap:16px;max-width:860px;margin:0 auto}
.ent .t{position:relative;border-radius:16px;padding:22px 22px 20px;border:1px solid rgba(180,126,0,.5);background:linear-gradient(160deg,rgba(13,91,29,.55),rgba(7,28,18,.8));overflow:hidden;transition:transform .25s}
.ent .t.c{background:linear-gradient(160deg,rgba(71,22,0,.85),rgba(25,14,13,.9))}
.ent .t:hover{transform:translateY(-4px) rotate(-.4deg)}
.ent .ic{font-size:30px;display:inline-block;animation:bob 2.8s ease-in-out infinite}
.ent .t.c .ic{animation-delay:.6s}
.ent .dd{font:800 12px/1 Inter,sans-serif;letter-spacing:.2em;color:var(--ouro2);margin:10px 0 6px}
.ent .bg2{font:800 clamp(26px,4vw,34px)/1.05 'Playfair Display',Georgia,serif;color:var(--off)}
.ent .sm{margin-top:6px;font-size:14.5px;opacity:.85}
.ent-note{max-width:860px;margin:14px auto 0;text-align:center;font-size:15px;opacity:.9}
.ent-note b{color:var(--ouro2)}
@keyframes bob{0%,100%{transform:translateY(0) rotate(-4deg)}50%{transform:translateY(-6px) rotate(4deg)}}
@media(max-width:620px){.ent{grid-template-columns:1fr}}
.day .d{justify-content:space-between;align-items:flex-start}
.day .d .l{display:flex;align-items:baseline;gap:10px}
.day .d .h{text-align:right;font:800 11px/1.5 Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#7a5400;white-space:nowrap;padding-top:4px}
.day .d .h b{font:800 12px/1.5 Inter,sans-serif;color:#16241b;letter-spacing:.1em}
.day .a{padding:14px 20px 12px;text-align:center;font:700 22px/1.2 'Playfair Display',Georgia,serif}
.day .ch{display:block;margin:0 20px 20px;padding:10px 8px;border-radius:8px;font:800 13px/1.2 Inter,sans-serif;letter-spacing:.03em;text-align:center;white-space:nowrap;overflow:hidden;background:#2a8a3f;color:#fff}
.day .ch.c{background:#113325;color:#e8c25a}
.day .ln{margin:-8px 20px 20px;padding:0;list-style:none;font:500 13px/1.4 Inter,sans-serif;color:#d9d4c3;text-align:left}.day .ln li{padding:6px 0;border-top:1px solid rgba(180,126,0,.3)}
.day .ch.v{background:#0b2217;color:#e8c25a}
.day .ch.x{background:transparent;color:#113325;border:1.5px dashed #113325;margin-top:-10px}
.day:after{content:"";position:absolute;inset:6px;border:1.5px solid rgba(22,36,27,.6);border-radius:6px;pointer-events:none}
/* teasers */
.tz{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;margin-top:40px}
.tz a{position:relative;display:flex;align-items:flex-end;min-height:320px;border-radius:14px;overflow:hidden;text-decoration:none;background:#000 center/cover;border:1px solid rgba(180,126,0,.45)}
.tz a:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,19,12,.1),rgba(6,19,12,.9));transition:.25s}
.tz a:hover:before{background:linear-gradient(180deg,rgba(6,19,12,.25),rgba(6,19,12,.95))}
.tz div{position:relative;padding:24px}.tz h3{margin-bottom:.2em}.tz p{margin:0;opacity:.85;font-size:15px}
.tz .go{display:inline-block;margin-top:10px;color:var(--ouro2);font:700 12px/1 Inter,sans-serif;letter-spacing:.18em;text-transform:uppercase}
.blur{filter:blur(9px) brightness(.55);transform:scale(1.08)}
/* suspense */
.sus{min-height:80vh;display:flex;align-items:center;justify-content:center;text-align:center;position:relative;overflow:hidden;padding:150px 22px 90px}
.sus .bg{position:absolute;inset:0;background:var(--bg) center/cover;filter:blur(14px) brightness(.4);transform:scale(1.1)}
.sus .in{position:relative;max-width:620px}
.sus .lock{width:64px;height:64px;border:1.5px solid var(--ouro);border-radius:50%;margin:0 auto 26px;display:flex;align-items:center;justify-content:center;font-size:26px;color:var(--ouro2)}
.fnd{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:22px;margin-top:40px}
.fnd .card{padding:32px 28px}
.fnd .pf{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:10px;border:1px solid rgba(217,166,46,.55);margin-bottom:20px;box-shadow:0 12px 30px rgba(0,0,0,.45)}
.fnd .av{width:84px;height:84px;border-radius:50%;border:1.5px solid var(--ouro);background:rgba(180,126,0,.14);display:flex;align-items:center;justify-content:center;font:700 28px/1 'Playfair Display',serif;color:var(--ouro2);margin-bottom:18px}
.fnd .role{font:700 12px/1.4 Inter,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:var(--ouro2);margin-bottom:12px}
.team{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:20px;margin-top:40px}
.team .m{border:1.5px dashed rgba(217,166,46,.5);border-radius:14px;padding:46px 20px;text-align:center;opacity:.8}
.team .m i{display:block;width:70px;height:70px;border-radius:50%;background:rgba(234,231,218,.08);margin:0 auto 14px}
.tl{border-left:2px solid rgba(180,126,0,.6);margin:34px 0 0 8px;padding-left:28px}
.tl figure{margin:16px 0 0}.tl figure img{width:100%;border-radius:10px;display:block;filter:sepia(.45) contrast(1.05);border:1px solid rgba(217,166,46,.35)}.tl figcaption{font-size:12px;color:var(--mut,#9fb3a6);margin-top:6px;line-height:1.5}
.tl .ind{margin:14px 0 0;padding-left:18px}.tl .ind li{margin:6px 0}.tl .ind a{color:var(--ouro2)}.tl .t{position:relative;margin-bottom:34px}.tl .t:before{content:"";position:absolute;left:-37px;top:7px;width:14px;height:14px;border-radius:50%;background:var(--ouro);border:3px solid var(--escuro)}
.draft{border:1px dashed rgba(217,166,46,.6);border-radius:10px;padding:14px 18px;font-size:14.5px;background:rgba(180,126,0,.1);margin-bottom:34px}
.cta{background:linear-gradient(135deg,#0D5B1D,#113325);text-align:center;border-top:1px solid rgba(180,126,0,.5);border-bottom:1px solid rgba(180,126,0,.5)}
.cta .row{justify-content:center}
footer{background:var(--carvao);padding:64px 0 34px;font-size:15px}
.ft{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:36px}
.ft h4{font:700 12px/1 Inter,sans-serif;letter-spacing:.22em;text-transform:uppercase;color:var(--ouro2);margin:0 0 16px}
.ft ul{list-style:none;margin:0;padding:0}.ft li{margin-bottom:9px}.ft a{text-decoration:none;opacity:.85}.ft a:hover{color:var(--ouro2);opacity:1}
.ft img{height:70px;width:auto;margin-bottom:14px}
.copy{border-top:1px solid rgba(234,231,218,.12);margin-top:40px;padding-top:22px;font-size:13px;opacity:.6;display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap}
@media(max-width:760px){.ft{grid-template-columns:1fr}}
.rv{opacity:0;transform:translateY(22px);transition:opacity .8s,transform .8s}.rv.in{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){.rv{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}.hero video{display:none}}
'''

JS = r'''
(function(){
var h=document.querySelector('header.nav');
function sc(){h.classList.toggle('sol',window.scrollY>40||document.body.hasAttribute('data-sol'))}
sc();addEventListener('scroll',sc,{passive:true});
var b=document.querySelector('.burger');if(b)b.addEventListener('click',function(){var o=h.classList.toggle('open');b.setAttribute('aria-expanded',o)});
document.querySelectorAll('.menu a').forEach(function(a){a.addEventListener('click',function(){h.classList.remove('open')})});
var v=document.querySelector('.hero video');
if(v){var small=innerWidth<720;v.src=small?v.dataset.sm:v.dataset.lg;var p=v.play();if(p&&p.catch)p.catch(function(){})}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});document.querySelectorAll('.rv').forEach(function(e){io.observe(e)})}else{document.querySelectorAll('.rv').forEach(function(e){e.classList.add('in')})}
})();
'''

NAV = [('/', 'Início', 'home'), ('/historia/', 'História', 'historia'), ('/equipe/', 'Equipe', 'equipe'), ('/programacao/', 'Programação', 'programacao'),
       ('/cardapio/', 'Cardápio', 'cardapio'), ('/fotos/', 'Fotos', 'fotos'), ('/reservas/', 'Reservas', 'reservas'),
       ('/painel/', 'Gestão', 'painel')]

def nav(cur):
    def li(h, t, k):
        cls = 'l' + (' on' if k == cur else '') + (' int' if k == 'painel' else '')
        lab = t + (' · interno' if k == 'painel' else '')
        return f'<li><a class="{cls}" href="{h}">{lab}</a></li>'
    L = ''.join(li(*x) for x in NAV[:4]); R = ''.join(li(*x) for x in NAV[4:])
    menu = ''.join(f'<a href="{h}">{t}{" (acesso interno)" if k=="painel" else ""}</a>' for h, t, k in NAV)
    return f'''<header class="nav"><div class="nv"><ul>{L}</ul><a class="logo" href="/" aria-label="Das Stammhaus Pub"><img src="/assets/site/logo-horizontal.png" alt="Das Stammhaus Pub"></a><ul class="r">{R}</ul>
<button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button></div><nav class="menu">{menu}</nav></header>'''

FOOT = '''<footer><div class="wrap"><div class="ft">
<div><img src="/assets/site/logo-padrao.png" alt="Das Stammhaus Pub"><p class="mut">Um pub europeu no coração de Canoinhas - SC</p><p style="font-style:italic;font-family:'Playfair Display',serif;color:#d9a62e">O que é bom resiste ao tempo.</p></div>
<div><h4>A casa</h4><ul><li><a href="/historia/">História</a></li><li><a href="/equipe/">Equipe</a></li><li><a href="/programacao/">Programação</a></li><li><a href="/cardapio/">Cardápio</a></li><li><a href="/fotos/">Fotos</a></li></ul></div>
<div><h4>Visite</h4><ul><li>Rua Getúlio Vargas, 839<br>Canoinhas · SC</li><li><a href="https://www.google.com/maps/dir/?api=1&destination=Rua+Get%C3%BAlio+Vargas+839+Canoinhas+SC" target="_blank" rel="noopener">Como chegar? →</a></li><li style="margin-top:14px"><a class="wab" href="https://wa.me/5547992505290" target="_blank" rel="noopener"><img src="https://upload.wikimedia.org/wikipedia/commons/6/6b/WhatsApp.svg" alt=""><span>Fale conosco no WhatsApp<small>(47) 99250-5290</small></span></a></li><li><a href="/reservas/">Reservar minha noite</a></li><li><a href="/painel/">Gestão (acesso interno)</a></li></ul></div>
</div><div class="copy"><span>© 2026 Das Stammhaus Pub · Canoinhas, SC</span><span>Imagens ilustrativas de banco de imagens (Pexels) · fotos reais em breve</span></div></div></footer>'''

def page(cur, title, desc, body, hero_sol=True):
    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:image" content="{PX(5858067,1200)}">
<meta name="theme-color" content="#113325">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,700;1,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site/site.css?v=16"></head><body{'' if cur=='home' else ' data-sol'}>
{nav(cur)}
{body}
{FOOT}
<a class="wafl" href="https://wa.me/5547992505290" target="_blank" rel="noopener" aria-label="Falar no WhatsApp"><img src="https://upload.wikimedia.org/wikipedia/commons/6/6b/WhatsApp.svg" alt=""></a>
<script src="/assets/site/site.js"></script></body></html>'''

def ph(i, w=1200): return f"background-image:url('{PX(i,w)}')"

HOME = f'''
<section class="hero"><img class="poster" alt="" src="{PX(5858067,1600)}">
<video muted loop playsinline autoplay preload="metadata" poster="{PX(5858067,1600)}" data-lg="{VID('4752641/4752641-hd_1280_720_25fps')}" data-sm="{VID('4752641/4752641-sd_960_540_25fps')}"></video>
<div class="in"><a class="sel" href="/programacao/">Música ao vivo · Veja a programação</a>
<h1>O que é bom <em>resiste ao tempo.</em></h1>
<p class="lead">Um pub de estilo europeu clássico em um casarão histórico de Canoinhas. Chopp de qualidade, música ao vivo e conversa sem pressa.</p>
<div class="row"><a class="btn" href="/reservas/">Reservar minha noite</a><a class="btn o" href="#casa">Conhecer a casa</a></div></div>
<span class="scroll">role</span></section>

<section class="center rv"><div class="wrap"><span class="eb">Nossa proposta</span>
<p class="quote">Há lugares que nascem para a pressa. Outros, para permanecer.<small>Das Stammhaus Pub</small></p></div></section>

<section class="alt" id="proposta"><div class="wrap">
<div class="center rv"><span class="eb">Proposta de valor</span><h2>Um refúgio com curadoria em cada detalhe</h2>
</div>
<div class="cards rv">
<div class="card"><span class="n">01</span><h3>Chopp bem tirado</h3><p>Chopp gelado, no ponto, e bebidas bem servidas.</p></div>
<div class="card"><span class="n">02</span><h3>Música de qualidade</h3><p>Som profissional em volume que convida à conversa.</p></div>
<div class="card"><span class="n">03</span><h3>Gastronomia descomplicada</h3><p>Especialidades alemãs com eficiência e qualidade. Veja o cardápio completo.</p></div>
<div class="card"><span class="n">04</span><h3>Casarão com história</h3><p>Arquitetura preservada e herança madeireira em cada canto.</p></div>
</div></div></section>

<section id="casa"><div class="wrap split">
<div class="ph tall rv" style="background-image:url('/assets/site/casa-arcos.jpg')" role="img" aria-label="Nichos em arco de tijolo à vista, com iluminação quente, sobre painel de madeira"></div>
<div class="rv"><span class="eb">O casarão</span><h2>Dois andares de herança madeireira</h2>
<p class="lead">Um casarão restaurado que preserva a arquitetura e a cultura madeireira e europeia que formaram Canoinhas.</p>
<p class="mut" style="font-size:14px">Tijolo à vista, madeira e luz quente: o casarão restaurado por dentro.</p><div class="row"><a class="btn o" href="/historia/">Nossa história</a><a class="btn o" href="/fotos/">Ver fotos da casa</a></div></div></div></section>

<section class="parc rv"><div class="wrap"><div class="pgrid">
<div class="pbadge"><img src="https://upload.wikimedia.org/wikipedia/commons/2/24/Heineken_logo.svg" alt="Heineken" loading="lazy"><span>Parceria exclusiva</span></div>
<div class="ptxt"><span class="eb">Parceria</span><h2>Chopp Heineken, com exclusividade</h2>
<p class="lead">O chopp daqui é Heineken, tirado do jeito certo.</p></div></div></div></section>

<section><div class="wrap split">
<div class="rv"><span class="eb">Para quem recebemos</span><h2>Para quem valoriza uma boa conversa</h2>
<p class="lead">Casais, famílias e amigos que querem chopp gelado, boa música e tempo para conversar.</p></div>
<div class="ph rv" style="{ph(1089930)}" role="img" aria-label="Brinde com chopp (imagem ilustrativa)"></div></div></section>

<section><div class="wrap"><div class="center rv"><span class="eb">Explore</span><h2>Conheça a casa</h2></div>
<div class="tz rv">
<a href="/cardapio/" style="{ph(5858067,900)}"><div><h3>Cardápio</h3><p>Petiscos, chopp e drinks da casa.</p><span class="go">Ver →</span></div></a>
<a href="/fotos/" style="background-image:url('/assets/site/casa-salao-t.jpg')"><div><h3>Fotos</h3><p>A casa por dentro.</p><span class="go">Ver →</span></div></a>
<a href="/equipe/" style="background-image:url('/assets/site/equipe-card.jpg')"><div><h3>Equipe</h3><p>Quem faz a casa acontecer.</p><span class="go">Ver →</span></div></a>
</div></div></section>

'''

HIST = f'''
<section class="pagehero" style="--bg:url('https://upload.wikimedia.org/wikipedia/commons/d/dd/Contestado_tropa_Ex%C3%A9rcito.jpg')"><div class="wrap"><span class="eb">História</span><h1>Raízes que resistem ao tempo</h1>
<p class="lead">Da erva-mate e das serrarias do Planalto Norte ao casarão da Getúlio Vargas: uma história de madeira, imigrantes e gente que constrói para durar.</p></div></section>
<section><div class="wrap" style="max-width:860px">
<div class="tl rv">
<div class="t"><span class="eb">A terra</span><h3>Erva-mate e madeira: a economia que fez Canoinhas</h3><p>Canoinhas fica no Planalto Norte de Santa Catarina, onde a economia nasceu do extrativismo da erva-mate e, depois, da madeira. A força da erva-mate foi tamanha que a cidade ficou conhecida como a Capital Mundial da Erva-mate, e hoje uma grande cuia na praça Lauro Müller lembra essa herança.</p></div>
<div class="t"><span class="eb">1910</span><h3>A maior serraria da América do Sul</h3><p>Em 1910, a Southern Brazil Lumber and Colonization Company, a famosa Lumber, instalou em Três Barras, vizinha de Canoinhas, uma serraria que chegou a ser apontada como a maior da América do Sul. A empresa também trouxe imigrantes europeus para a região, entre eles poloneses e ucranianos, que ajudaram a formar a identidade local.</p></div>
<div class="t"><span class="eb">1912 a 1916</span><h3>O Contestado</h3><p>Canoinhas e Três Barras estiveram no cenário da Guerra do Contestado, um dos conflitos mais marcantes da história do sul do Brasil. A serraria da Lumber chegou a ser guarnecida por tropas do Exército durante os ataques, e a vila de Canoinhas foi retratada na imprensa da época.</p>
<figure><img src="https://upload.wikimedia.org/wikipedia/commons/d/dd/Contestado_tropa_Ex%C3%A9rcito.jpg" alt="Tropa do Exército guarnecendo a serraria em Três Barras" loading="lazy"><figcaption>Tropa do Exército guarnecendo a serraria durante ataque rebelde em Três Barras. Foto: Claro Jansson / Acervo Dorothy Jansson Moretti (Senado Federal), CC BY-SA 4.0.</figcaption></figure>
<figure><img src="https://upload.wikimedia.org/wikipedia/commons/5/51/FON-FON%21_NO_CONTESTADO%21_-_Villa_de_Canoinhas.jpg" alt="Militares na vila de Canoinhas, 1915" loading="lazy"><figcaption>Militares na vila de Canoinhas, revista Fon-Fon!, 9 de janeiro de 1915. Domínio público.</figcaption></figure></div>
<div class="t"><span class="eb">Depois da guerra</span><h3>A madeira volta a mover a cidade</h3><p>Terminados os combates, as empresas permaneceram e a economia local foi reativada pela erva-mate e pela madeira. A Lumber operou em Três Barras até 1940, quando foi estatizada.</p>
</div>
<div class="t"><span class="eb">Modernização</span><h3>Da serraria à indústria: madeira, compensados e papel</h3><p>Nos anos 1940, a madeira de Canoinhas já passava por serrarias e laminadoras: o município somava 62 serrarias e 3 laminadoras em 1940. A Irmãos Procopiak, de 1942, foi a primeira indústria de madeira compensada do sul do Brasil. A Madeireira Zaniolo, de 1924, passou de mil funcionários em 1945 e exportava para a Europa e a África. A Olsen, em Marcílio Dias, tinha mais de 700 funcionários no fim da década. A Fuck, iniciada em 1943 a partir de serrarias da família, chegou a 1.158 empregados em 2007 e a cerca de 70 mil portas por mês.</p>
<p>Com a exploração intensa das matas nativas, entraram o pinus elliottii e o taeda, estudados para papel e celulose. A Rigesa comprou terras em Três Barras, numa região empobrecida pelo corte sem reposição dos anos 1920, e inaugurou ali, em 1974, a fábrica de papel hoje operada pela Smurfit Westrock, a maior produtora de kraftliner da América Latina. Em 1983, a Cia Canoinhas de Papel assumiu as antigas instalações da Safelca e hoje emprega cerca de 720 pessoas.</p>
<p><b>Por que isso importa.</b> A madeira foi o eixo da economia regional: em 1962, ela respondia por 62,2% do produto industrial de Santa Catarina. O ciclo continua: em 2021, a Westrock colocou em operação, em Três Barras, um investimento de US$ 345 milhões. No auge das serrarias, a vida social da cidade também se organizou: surgiram a Rádio Canoinhas (1948), o Hospital Santa Cruz (1950) e a Associação Comercial e Industrial (1956). Segundo o município de Três Barras, a economia local é movida pela agricultura e pelas indústrias madeireira e papeleira, e a Smurfit Westrock é a maior empresa de lá.</p>
<ul class="ind">
<li><a href="https://www.smurfitkappa.com/newsroom/2024/smurfit-westrocks-tres-barras-mill-celebrates-50-years-of-sustainable-innovation" target="_blank" rel="noopener">Smurfit Westrock (ex-Rigesa)</a>, Três Barras: papel kraftliner, fábrica de 1974.</li>
<li><a href="https://canoinhas.com.br/nossa-historia/" target="_blank" rel="noopener">Cia Canoinhas de Papel</a>: papéis descartáveis, desde 1983.</li>
<li><a href="https://www.solutudo.com.br/empresas/sc/canoinhas/artefatos-de-madeira/empresa-industrial-e-comercial-fuck-ltda-9370087" target="_blank" rel="noopener">Empresa Industrial e Comercial Fuck</a>: portas e compensados, desde 1943.</li>
<li><a href="http://www.lavrasul.com.br" target="_blank" rel="noopener">Compensados e Laminados Lavrasul</a>: compensados e laminados; herdeira da linha de serrarias da família Zugman, de Canoinhas.</li>
<li><a href="https://panjiva.com/Brasnile-Industrial-Ltda/37616027" target="_blank" rel="noopener">Brasnile Industrial</a>, Três Barras (Rodovia SC-303): produtos de madeira exportados aos Estados Unidos.</li>
<li><a href="https://www.livrosgratis.com.br/ler-livro-online-101418/desenvolvimento-do-setor-madeireiro-no-municipio-de-canoinhas-sc-periodo-1940-a-2007" target="_blank" rel="noopener">Marcas históricas</a>: Irmãos Procopiak, Zaniolo, Olsen, Lumber, Urano, Dietrich Siems.</li>
</ul>
<p class="mut" style="font-size:13px">Lista baseada nas fontes consultadas, não exaustiva. Fontes: dissertação “Desenvolvimento do setor madeireiro no município de Canoinhas (1940 a 2007)”, Cia Canoinhas, Smurfit Westrock, NSC Total e Trellis.</p></div>
<div class="t"><span class="eb">O casarão</span><h3>Um casarão de dois andares na Rua Getúlio Vargas</h3><p>É dessa herança que o Das Stammhaus tira a madeira nobre, a marcenaria fina e o respeito pelo que dura. O casarão histórico de dois andares foi restaurado para abrigar o pub e preservar o caráter da casa.</p>
<figure><img src="/assets/site/canoinhas-antiga.jpg" alt="O casarão em foto de arquivo, de data não identificada" loading="lazy"><figcaption>O casarão em foto de arquivo, de data não identificada.</figcaption></figure></div>
<div class="t"><span class="eb">Hoje</span><h3>Um pub europeu no coração de Canoinhas</h3><p>Canoinhas tinha poucas opções de lazer com substância para o público maduro, que muitas vezes viaja para outras cidades ou deixa de sair. O Das Stammhaus nasce para ser o ponto de encontro: chopp Heineken tirado do jeito certo, música ao vivo e um menu pensado para trazer as melhores especialidades alemãs, com eficiência e qualidade. Daí o nome: Stammhaus, a casa-raiz, o lugar de quem se reconhece.</p></div>
</div>
<div class="split rv" style="margin-top:56px"><div class="ph tall" style="background-image:url('/assets/site/casarao-pre-obra.jpg')" role="img" aria-label="O casarão há nove meses, antes da obra"></div><div><span class="eb">Ponto de partida</span><h3>O casarão há nove meses</h3><p>Assim ele estava antes da obra. Hoje está todo reformado, com tijolo à vista, madeira e luz quente por dentro.</p><div class="row"><a class="btn" href="/reservas/">Reservar minha noite</a><a class="btn o" href="/fotos/">Ver fotos da casa</a></div></div></div>
<p class="quote rv" style="margin-top:50px">Honre suas raízes, embriague-se aqui.<small>Nosso brinde</small></p>
</div></section>
<section class="cta rv"><div class="wrap"><h2>Venha fazer parte dessa história.</h2><div class="row"><a class="btn" href="/reservas/">Reservar minha noite</a></div></div></section>
'''

EQ = f'''
<section class="pagehero" style="--bg:url('{PX(30148777,1600)}')"><div class="wrap"><span class="eb">Equipe</span><h1>Quem faz a casa acontecer</h1>
<p class="lead">Atendimento atento, conversa de verdade e capricho em cada chopp.</p></div></section>
<section><div class="wrap center"><div class="draft rv" style="max-width:620px;margin:0 auto 10px"><b>Em construção.</b> Vamos apresentar a nossa equipe aqui, em breve.</div>
<div class="team rv"><div class="m"><i></i>Em breve</div><div class="m"><i></i>Em breve</div><div class="m"><i></i>Em breve</div><div class="m"><i></i>Em breve</div></div>
<p class="lead rv" style="margin:44px auto 0">Enquanto isso, conheça <a href="/historia/" style="color:#d9a62e">a história da casa</a>.</p></div></section>
'''

def sus(cur_img, title, text, icon='✦'):
    return f'''<section class="sus" style="--bg:url('{PX(cur_img,1600)}')"><div class="bg"></div><div class="in rv"><div class="lock">{icon}</div>
<h1 style="font-size:clamp(34px,5vw,56px)">{title}</h1><p class="lead">{text}</p><div class="row" style="justify-content:center;margin-top:26px"><a class="btn" href="/reservas/">Reservar minha noite</a><a class="btn o" href="/">Voltar ao início</a></div></div></section>'''


MENU_DATA = [
 ('compartilhar','Para compartilhar','🍻',[
  ('Bruschetta Germânica','Pão colonial tostado na chapa, coberto com ragu de linguiça Blumenau, tomate fresco e parmesão maçaricado, finalizado com molho de mostarda e mel.'),
  ('Petisco Alemão','Weisswurst grelhada na chapa e cortada em rodelas (300 g), servida com batatas (300 g) e mostarda.'),
  ('Alcatra Dourada','Tiras de alcatra douradas na chapa (400 g), servidas com nossa maionese de alho defumada à parte.'),
  ('Hackepeter','Carne bovina crua finamente picada e temperada (200 g), acompanhada de pão de centeio.'),
  ('Bolinhos do Lenhador','Bolinhos de carne suína, dourados e crocantes, finalizados com mostarda e geleia de pimenta. Porção com 6 unidades.'),
  ('Pork Bites','Tiras de lombo suíno douradas na chapa (400 g), acompanhadas do nosso Molho Stamm.'),
  ("Fish 'n' Chips",'Iscas de peixe empanadas e crocantes (300 g), servidas com batata palito frita (250 g) e nossa maionese de alho defumada.'),
  ('Batata Frita','Porção de batata palito dourada e crocante (400 g), acompanhada de nossa maionese de alho defumada.'),
  ('Batata Rústica','Gomos de batata com casca, dourados e crocantes (400 g), acompanhados do nosso Molho Stamm.')]),
 ('saladas','Saladas','🥗',[
  ('Caesar Salad','Alface americana fresca, cubos de frango empanado, croutons crocantes e queijo parmesão ralado, finalizada com nosso molho Caesar.'),
  ('Haussalad','Mix de folhas verdes, chucrute, picles de pepino agridoce, tomate fresco e cebola roxa, finalizada com molho de mostarda e mel.')]),
 ('alemas','Especialidades alemãs','🥨',[
  ('Dogue Alemão','Pão artesanal com salsicha Frankfurt grelhada, molho Currywurst e chucrute.','★'),
  ('Jäger Schnitzel','Lombo suíno empanado em panko, dourado e crocante, coberto com molho cremoso de cogumelos (Jägersauce). Acompanha batatas rústicas e chucrute.','★'),
  ('Kaiser Chicken','Peito de frango empanado em panko, dourado e crocante, servido com molho Blue Cheese. Acompanha batatas rústicas e chucrute.'),
  ('Weisswurst Teller','Três salsichas Weisswurst grelhadas no char broiler, servidas com mostarda escura. Acompanha batatas rústicas e chucrute.'),
  ('Stamm Steak','Steak de alcatra grelhado no char broiler, coberto com nosso molho cremoso de cogumelos. Acompanha batatas rústicas e chucrute.'),
  ('Chicken Kids','Peito de frango empanado crocante, acompanhado de batata palito frita e ketchup.')]),
 ('hamburgueres','Hambúrgueres','🍔',[
  ('American Burger','Pão brioche, hambúrguer de 180 g grelhado no char broiler, queijo prato fatiado, tomate fresco, picles agridoce, alface americana e nosso Molho Stamm. Acompanha batatas rústicas crocantes.'),
  ('Meister Burger','Pão brioche, hambúrguer de 180 g grelhado, queijo prato, bacon crocante, espinafre grelhado na manteiga e molho Blue Cheese. Acompanha batatas rústicas crocantes.'),
  ('Panzer Burger','Pão brioche, hambúrguer de 180 g grelhado, queijo prato fatiado, fatias de linguiça Blumenau chapeadas, rúcula fresca, cebola caramelizada e nossa exclusiva maionese de alho defumada. Acompanha batatas rústicas crocantes.')]),
 ('sobremesas','Sobremesas','🍫',[
  ('Mini Churros com Doce de Leite','Mini churros crocantes, envolvidos em açúcar e canela, acompanhados de doce de leite. Porção com 12 unidades, ideal para compartilhar.'),
  ('Brownie Floresta Negra','Brownie de chocolate meio amargo servido quente com bola de sorvete de creme, cereja e calda de morango.'),
  ('Schnecke Split','Torta folhada caracol de coco e canela aquecida, acompanhada de sorvete de creme e calda rica de caramelo.')]),
 ('chopp','Chopp e long necks','🍺',[
  ('Heineken','Lager · 250 ml'),('Amstel','Lager · 350 ml'),
  ('Long neck · Heineken','Lager'),('Long neck · Heineken Ultimate','3,5% · sem glúten'),('Long neck · Heineken Zero','Sem álcool'),
  ('Long neck · Lagunitas IPA','American IPA · Califórnia (EUA) · 6,2%'),('Long neck · Blue Moon','Witbier · laranja valência e coentro · 5,4%')]),
 ('classicos','Drinks clássicos','🍸',[
  ('Caipirinha / Caipiroska','Cachaça (caipirinha) ou vodka Smirnoff (caipiroska), limão, açúcar e gelo.'),
  ('Gin Tônica Tradicional','Gin Verve, água tônica e limão taiti.'),
  ('Cosmopolitan','Vodka, triple sec, suco de framboesa e limão.'),
  ('Negroni','Gin Tanqueray, Campari e Martini Rosso.'),
  ('Boulevardier','Whisky bourbon, Campari e Martini Rosso.'),
  ('Aperol Spritz','Aperol, espumante Salton e água com gás.'),
  ('Mojito','Rum branco, limão, açúcar, hortelã e água com gás.'),
  ('Moscow Mule','Vodka, suco de limão, xarope de gengibre e espuma.'),
  ('Expresso Martini','Vodka, licor de café e café expresso.'),
  ('Penicillin','Whisky escocês, suco de gengibre, mel e limão siciliano. Criado por Sam Ross, em Nova York (2005).')]),
 ('autorais','Drinks autorais','🥃',[
  ('Água Verde','Vodka, vermute seco Martini, xarope de maçã verde e limão siciliano.'),
  ('Hamrys (clarificado)','Gim, Cynar, limão siciliano, suco de framboesa e iogurte grego.'),
  ('Banzeiro','Cachaça de amburana, limão taiti, xarope simples, vinho tinto e espuma de gengibre.'),
  ('Lumberjack Lemonade','Whisky bourbon, suco de limão e de laranja, triple sec e água com gás.'),
  ('Ouro Verde','Steinhäger, erva-mate, triple sec, limão taiti e suco de abacaxi.'),
  ('Imbuia','Vermute rosso, vermute seco, triple sec e laranja.'),
  ('Maria Fumaça','Rum branco, limão taiti, xarope de morango, carvão vegetal e espuma de gengibre.'),
  ('Contestado','Whisky escocês, Licor 43, polpa de maracujá e limão siciliano.'),
  ('Capelas','Steinhäger, flor de sabugueiro, vermute bianco e limão siciliano.')]),
 ('combos','Combos de garrafa','🍾',[
  ('Red Label + 5 energéticos','Johnnie Walker Red Label 1 L · 5 energéticos Monster'),
  ("Jack Daniel's + 5 Monster","Jack Daniel's Old No. 7 1 L · 5 Monster"),
  ('Absolut + 5 energéticos','Absolut 1 L · 5 energéticos Monster'),
  ('Bombay + 5 tônicas','Gin Bombay Sapphire · 5 águas tônicas'),
  ('Black Label + 5 energéticos','Johnnie Walker Black Label 1 L · 5 energéticos Monster'),
  ('Smirnoff + 5 energéticos','Smirnoff 1 L · 5 energéticos ou Citrus'),
  ('Verve + 5 tônicas','Gin Verve · 5 águas tônicas'),
  ('Jägermeister + 5 Monster','Jägermeister 700 ml · 5 Monster'),
  ('Grey Goose + 5 energéticos','Grey Goose · 5 energéticos Monster')]),
]
MENU_LISTS = [
 ('destilados','Destilados e licores','🥂','Dose de 50 ml',[
  ('Bourbon & Tennessee · EUA',['Jim Beam White · bourbon · Kentucky',"Jack Daniel's Old No. 7 · Tennessee whiskey","Jack Daniel's Flavors · linha aromatizada"]),
  ('Scotch blended · Escócia',['Cutty Sark','Johnnie Walker Red Label','Johnnie Walker Black Label','Chivas Regal · 12 anos']),
  ('Scotch single malt · Escócia',['Glenfiddich · Speyside','Singleton · 12 anos']),
  ('Vodka',['Smirnoff · triplamente destilada','Absolut · Suécia','Grey Goose · França']),
  ('Gin',['Verve · Brasil','Bombay Sapphire · London dry · Inglaterra']),
  ('Alemanha',['Jägermeister · licor de ervas','Steinhäger · destilado de zimbro']),
  ('Vermute · Itália',['Martini Rosso','Martini Bianco']),
  ('Aperitivos · Itália',['Aperol · 11% vol.','Campari · 24% vol.']),
  ('Rum · Porto Rico',['Bacardi Gold','Bacardi Silver']),
  ('Licores',['Licor 43 · Espanha'])]),
 ('vinhos','Vinhos e espumantes','🍷','Garrafa de 750 ml',[
  ('Tintos',['3 Medalhas Cabernet Sauvignon · Chile','3 Medalhas Merlot · Chile','Arrivo 31 Syrah · Chile','Cordero con Piel de Lobo · Malbec · Mendoza','Pata Negra · Espanha','Promessa Merlot','Promessa Carmenere','Luigi Bosca Cabernet Sauvignon · Mendoza','DV Catena Malbec-Malbec · Mendoza']),
  ('Rosés',['Arrivo 31 Rosé · Chile','Rosé Seco Miolo Seleção · Brasil','Freixenet Rosé · Espanha']),
  ('Brancos',['3 Medalhas Sauvignon Blanc · Chile','Arrivo 31 Chardonnay · Chile','Arrivo 31 Sauvignon Blanc · Chile','Miolo Seleção Chardonnay/Riesling · Brasil','Freixenet Sauvignon Blanc · Espanha']),
  ('Espumantes',['Chandon Brut Réserve','Terra Nova Demi-Sec','Veuve Clicquot · Champagne · França'])]),
 ('semalcool','Sem álcool','🧃','',[
  ('Drinks sem álcool',['Ginger Mule · limão taiti, xarope simples, suco de gengibre, água com gás e espuma cítrica','Mojito Virgem · limão, xarope de mel, folhas de hortelã e água com gás','Franjá · suco de framboesa, limão siciliano, xarope simples, maracujá fruta e água tônica','Soda Italiana · limão taiti, xarope de sabor, água com gás e espuma cítrica']),
  ('Bebidas',['Coca-Cola','Coca-Cola Zero','Fys Guaraná','Fys Limão','Fys Laranja','Fys Tônica','Água sem gás','Água com gás','Suco de laranja (copo)','Energético Monster','Fichas para o Fliperama'])]),
]

def build_menu():
    from html import escape as e
    chips = ''.join(f'<a href="#{k}">{i} {e(t)}</a>' for k,t,i,_ in MENU_DATA) + ''.join(f'<a href="#{k}">{i} {e(t)}</a>' for k,t,i,_,_ in MENU_LISTS)
    out = [f'''<section class="pagehero" style="--bg:url('{PX(5530258,1600)}')"><div class="wrap"><span class="eb">Honre suas raízes</span><h1>Cardápio</h1>
<p class="lead">Do petisco ao drink autoral, feito para dividir à mesa e esticar a noite.</p></div></section>
<div class="mnav"><div class="wrap"><div class="mchips">{chips}</div></div></div>
<section style="padding-top:34px"><div class="wrap mwrap">''']
    n = 0
    for k,t,i,items in MENU_DATA:
        out.append(f'<div class="mcat rv" id="{k}"><h2><span>{i}</span> {e(t)}</h2><div class="mgrid">')
        for it in items:
            n += 1; star = f'<em class="star" title="Especialidade da casa">{it[2]}</em>' if len(it) > 2 else ''
            out.append(f'<div class="mi"><div class="mh"><b class="mn">{n:02d}</b><h3>{e(it[0])}</h3>{star}</div><p>{e(it[1])}</p></div>')
        out.append('</div></div>')
    for k,t,i,sub,groups in MENU_LISTS:
        out.append(f'<div class="mcat rv" id="{k}"><h2><span>{i}</span> {e(t)}</h2>' + (f'<p class="msub">{e(sub)}</p>' if sub else '') + '<div class="mgrid">')
        for g, names in groups:
            lis = ''
            for x in names:
                n += 1; lis += f'<li><b class="mn">{n:02d}</b><span>{e(x)}</span></li>'
            out.append(f'<div class="mi ml"><h3>{e(g)}</h3><ul>{lis}</ul></div>')
        out.append('</div></div>')
    out.append('''<p class="mfoot">★ Especialidade da casa · Taxa de serviço opcional de 10% sobre o consumo.</p>
<div class="center" style="margin-top:30px"><div class="row" style="justify-content:center"><a class="btn" href="/reservas/">Reservar minha noite</a></div></div></div></section>''')
    return '\n'.join(out), n

MENU, MENU_N = build_menu()
MENU_CSS = """
.mnav{position:sticky;top:64px;z-index:20;background:rgba(11,34,23,.96);border-bottom:1px solid rgba(180,126,0,.35);backdrop-filter:blur(6px)}
.mchips{display:flex;gap:8px;overflow-x:auto;padding:12px 0;scrollbar-width:none}.mchips::-webkit-scrollbar{display:none}
.mchips a{white-space:nowrap;text-decoration:none;color:var(--off);font:700 13px/1 Inter,sans-serif;padding:9px 14px;border:1px solid rgba(180,126,0,.5);border-radius:999px;transition:.2s}
.mchips a:hover{background:var(--ouro);color:#11251b}
.mcat{margin-bottom:54px;scroll-margin-top:130px}
.mcat h2{font-size:clamp(26px,3.6vw,36px);color:var(--ouro2);margin-bottom:6px;display:flex;align-items:center;gap:12px;padding-bottom:12px;border-bottom:1px solid rgba(180,126,0,.4)}
.mcat h2 span{font-size:.9em}
.msub{margin:10px 0 0;opacity:.75;font-style:italic}
.mgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px 22px;margin-top:20px}
.mi{background:rgba(7,28,18,.55);border:1px solid rgba(180,126,0,.28);border-radius:12px;padding:16px 18px;transition:transform .2s,border-color .2s}
.mi:hover{transform:translateY(-3px);border-color:rgba(217,166,46,.7)}
.mi h3{font:700 19px/1.2 'Playfair Display',Georgia,serif;color:var(--off);margin:0}
.mi p{margin:8px 0 0;font-size:15px;opacity:.85;line-height:1.5}
.mh{display:flex;align-items:baseline;gap:10px}
.mn{font:800 12px/1 Inter,sans-serif;color:var(--ouro2);letter-spacing:.08em;min-width:22px}
.star{font-style:normal;color:var(--ouro2);margin-left:auto}
.ml h3{color:var(--ouro2);font-size:15px;letter-spacing:.14em;text-transform:uppercase;font-family:Inter,sans-serif;font-weight:800;margin-bottom:10px}
.ml ul{list-style:none;margin:0;padding:0}.ml li{display:flex;gap:10px;padding:6px 0;border-top:1px solid rgba(234,231,218,.08);font-size:15px;line-height:1.4}
.mfoot{text-align:center;opacity:.8;font-size:14.5px;margin-top:6px}
@media(max-width:760px){.mgrid{grid-template-columns:1fr}.mnav{top:56px}}
"""


GAL_CSS = """
.porta{max-width:860px;margin:0 auto 16px;background:rgba(234,231,218,.07);border-left:3px solid #B47E00;border-radius:8px;padding:14px 18px;font-size:15px;line-height:1.5}.porta .pnota{display:block;margin-top:8px;font-size:13.5px;opacity:.85}.porta b{display:block;font:700 17px/1.2 'Playfair Display',Georgia,serif;color:#d9a62e;margin-bottom:4px}
.gal{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}.gal a{display:block;border-radius:12px;overflow:hidden;aspect-ratio:9/14;border:1px solid rgba(234,231,218,.12)}.gal img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .5s}.gal a:hover img{transform:scale(1.04)}
.gal.ev{grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}.gal.ev a{aspect-ratio:2/3}
.evs{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}.evs a{display:block;border-radius:12px;overflow:hidden;border:1px solid rgba(234,231,218,.12);color:#EAE7DA;text-decoration:none}.evs img{width:100%;aspect-ratio:3/4;object-fit:cover;display:block}.evs .vazio{display:flex;align-items:center;justify-content:center;aspect-ratio:3/4;background:#113325}.evs .vazio img{width:60%;aspect-ratio:auto;object-fit:contain}.evs span{display:block;padding:14px 16px;font:700 18px/1.3 'Playfair Display',Georgia,serif}.evs small{display:block;margin-top:4px;font:500 13px Inter,sans-serif;color:#d9a62e}
"""
CARD_OLD = sus(5530258, 'Cardápio', 'Vamos compartilhar o cardápio depois da inauguração. Por ora, vamos manter o suspense para surpreender a todos 😉', '🍺')
FOTOS = """<section class="pagehero" style="--bg:url('/assets/site/casa-salao.jpg')"><div class="wrap"><span class="eb">Fotos</span><h1>A casa por dentro</h1>
<p class="lead">Tijolo à vista, madeira e luz quente no casarão restaurado.</p></div></section>
@@EVENTOS@@
<section class="cta rv"><div class="wrap"><h2>Venha conhecer de perto.</h2><div class="row"><a class="btn" href="/reservas/">Reservar minha noite</a></div></div></section>"""


# Álbuns de fotos: cada álbum é uma pasta site/eventos/<slug>/ com os JPGs originais (sem redimensionar nem recomprimir).
# Para incluir fotos, coloque os JPGs na pasta do álbum. Álbum sem fotos aparece como "Fotos em breve".
# Novo evento: acrescente uma linha em EVENTOS (em ordem cronológica). Data None = álbum fixo (não é evento).
ALBUNS = [('o-casarao', 'O Casarão', None)]
EVENTOS = [('inauguracao-18-11-26', 'Lonesome Capitain · Inauguração', '18.11.26'),
           ('inauguracao-19-11-26', 'Os Bauretz · Inauguração', '19.11.26'),
           ('inauguracao-20-11-26', 'Hardways · Inauguração', '20.11.26'),
           ('pagode-no-casarao-27-12-26', 'Pagode no Casarão', '27.12.26')]

# Álbuns grandes ficam em fotos.stammhauspub.com.br (originais em <slug>/, miniaturas em <slug>/t/);
# aqui fica só a lista de nomes em eventos/<slug>.json.
FOTOS_HOST = 'https://fotos.stammhauspub.com.br'

def externo(slug):
    return os.path.isfile(os.path.join(HERE, 'eventos', slug + '.json'))

def fotos_evento(slug):
    if externo(slug):
        import json
        with open(os.path.join(HERE, 'eventos', slug + '.json'), encoding='utf-8') as j: return json.load(j)
    d = os.path.join(HERE, 'eventos', slug)
    return sorted(f for f in os.listdir(d) if f.lower().endswith('.jpg')) if os.path.isdir(d) else []

def evento_url(slug, f=''):
    return f'{FOTOS_HOST}/{slug}/{f}' if externo(slug) else f'/assets/eventos/{slug}/{f}'

def mini_url(slug, f):
    return f'{FOTOS_HOST}/{slug}/t/{f}' if externo(slug) else evento_url(slug, f)

def cartao(s, n, d):
    fs = fotos_evento(s)
    capa = (f'<img src="{mini_url(s, fs[0])}" alt="Álbum {n}" loading="lazy">' if fs else
            '<i class="vazio"><img src="/assets/site/logo-padrao.png" alt="" loading="lazy"></i>')
    qtd = f'{len(fs)} fotos' if fs else 'Fotos em breve'
    return f'<a href="/fotos/{s}/">{capa}<span>{n}<small>{d + " · " if d else ""}{qtd}</small></span></a>'

def secao(ident, eb, titulo, itens):
    return (f'<section id="{ident}"><div class="wrap"><div class="center rv"><span class="eb">{eb}</span><h2>{titulo}</h2></div><div class="evs rv">'
            + ''.join(cartao(*i) for i in itens) + '</div></div></section>')

FOTOS = FOTOS.replace('@@EVENTOS@@', secao('albuns', 'Álbuns', 'A casa', ALBUNS) + secao('eventos', 'Eventos', 'Eventos no Casarão', EVENTOS))

def pagina_evento(slug, nome, data):
    fs = fotos_evento(slug)
    gal = ''.join(f'<a href="{evento_url(slug, f)}" target="_blank" rel="noopener"><img src="{mini_url(slug, f)}" alt="{nome}, foto {i}" loading="lazy" decoding="async"></a>' for i, f in enumerate(fs, 1))
    body = f'''<section class="pagehero" style="--bg:url('/assets/site/casa-salao.jpg')"><div class="wrap"><span class="eb">{"Eventos · " + data if data else "Álbum"}</span><h1>{nome}</h1>
<p class="lead">{f"{len(fs)} fotos. Toque em uma foto para ampliar." if fs else "Fotos em breve."}</p></div></section>
<section><div class="wrap"><div class="gal ev">{gal}</div>
<div class="center" style="margin-top:38px"><div class="row" style="justify-content:center"><a class="btn o" href="/fotos/#eventos">Voltar para Fotos</a></div></div></div></section>'''
    h = page('fotos', f'{nome}{" " + data if data else ""} · Das Stammhaus Pub', f'Fotos: {nome}, Das Stammhaus Pub em Canoinhas-SC.', body)
    return h.replace('<span>Imagens ilustrativas de banco de imagens (Pexels) · fotos reais em breve</span>', '')


PROG = '''<section class="pagehero" style="--bg:url('@@IMG@@')"><div class="wrap"><span class="eb">Noites de música ao vivo</span><h1>Programação</h1>
<p class="lead">Música ao vivo, com vagas limitadas. Reserve a sua noite.</p></div></section>
<section style="padding-bottom:0"><div class="wrap" id="politica"><div class="porta rv"><b>A porta está aberta para todos.</b><span>Não precisa de reserva para entrar na casa: é só chegar. A reserva de mesa é uma solicitação opcional, para quem quer o seu canto favorito, pertinho do palco ou nas áreas do andar de cima. Ela não garante mesa automaticamente: depende da confirmação da nossa equipe e da disponibilidade.</span><span class="pnota">As reservas são atendidas por ordem de chegada, e a reserva e a escolha entre térreo e andar superior é uma preferência, sujeita à disponibilidade conforme a demanda da noite. Reservas online até as 18h do dia da noite; depois disso, fale conosco pelo WhatsApp (47) 99250-5290.</span></div><div class="ent rv"><div class="t"><span class="ic">🎶</span><div class="dd">QUARTA &amp; QUINTA</div><div class="bg2">Sem couvert</div><div class="sm">Chegou, sentou, curtiu.</div></div><div class="t c"><span class="ic">🎸</span><div class="dd">SEXTA &amp; SÁBADO · SHOW 22H</div><div class="bg2" id="pcv">Couvert R$&nbsp;20</div><div class="sm" id="pcs">Consumindo R$&nbsp;100 ou mais por pessoa, não paga o couvert</div></div></div>
<p class="ent-note rv">Saiu antes do show começar? <b>Sem couvert.</b> Eventos especiais têm valor próprio, sempre indicado na noite.</p></div></section>
<section><div class="wrap"><div class="days" id="prog"><p class="mut" id="progmsg">Carregando programação…</p></div>
<div class="center" style="margin-top:38px"><div class="row" style="justify-content:center"><a class="btn" href="/reservas/">Reservar minha noite</a></div></div></div></section>
<script>
(function(){var el=document.getElementById('prog'),msg=document.getElementById('progmsg');
function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function m0(v){return 'R$ '+String(Number(v)%1?Number(v).toFixed(2).replace('.',','):Number(v))}
function hh(t){return String(t||'').replace(/^0/,'').replace(':00','h').replace(':','h')}
function det(n){var e=n.entrada,L=e&&e.linhas;if(L&&L.length&&n.lista&&n.corte){var c=String(n.corte).replace(/^(\\d{1,2})[:hH](\\d{2})$/,function(_,h,m){return +h+'h'+(m==='00'?'':m)});L=L.concat(['Nomes na lista até as '+c+' do dia.'])}return L&&L.length?'<ul class="ln">'+L.map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ul>':''}
function chip(n){var e=n.entrada;if(!e)return '';var x=e.extra?'<span class="ch x">'+esc(e.extra)+'</span>':'';if(e.tipo==='lista')return '<span class="ch">Lista de nomes</span>'+x;if(e.tipo==='livre')return '<span class="ch">Sem couvert</span>'+x;if(e.tipo==='couvert')return '<span class="ch c">Couvert '+m0(e.valor)+'<br>Sem couvert se consumir '+m0(e.consumacao)+'+</span>'+x;return '<span class="ch v">Entrada '+m0(e.valor)+'</span>'+x}
fetch('@@APP@@?p=programacao').then(function(r){return r.json()}).then(function(d){
 var L=(d&&d.noites)||[];if(d&&d.politica){var P=d.politica,m0=function(v){return 'R$ '+String(Number(v)%1?Number(v).toFixed(2).replace('.',','):Number(v))};document.getElementById('pcv').textContent='Couvert '+m0(P.couvert);document.getElementById('pcs').textContent='Consumindo '+m0(P.consumacao)+' ou mais por pessoa, não paga o couvert'}if(!L.length){msg.textContent='Programação em breve.';return}
 var M=['','Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez'];
 el.innerHTML=L.map(function(n){var p=String(n.iso||'').split('-'),sem=String(n.label||'').split(',')[0].replace('-feira',''),a=String(n.atracao||'').split(' \u00b7 ');
  return'<div class="day"><div class="d"><div class="l"><b>'+esc(p[2])+'</b><span>'+esc(sem)+'<br>'+esc(M[+p[1]]||'')+'</span></div><div class="h">Abertura <b>'+esc(n.abre||'18h')+'</b>'+(n.show?'<br>Show <b>'+esc(hh(n.show))+'</b>':'')+'</div></div><div class="a">'+esc(a[0]||'A confirmar')+'</div>'+chip(n)+det(n)+'</div>'}).join('')
;[].forEach.call(el.querySelectorAll('.ch'),function(c){var f=13;while(c.scrollWidth>c.clientWidth&&f>8){f-=.5;c.style.fontSize=f+'px'}})}).catch(function(){msg.innerHTML='Não foi possível carregar a programação agora. <a href="/reservas/">Ver noites e reservar</a>.'})})();
</script>'''.replace('@@IMG@@', PX(5858067,1600)).replace('@@APP@@', APP_PUB)


def embed_nav(h):
    """Cabeçalho do site na página de reservas. Classes com prefixo 's' para não colidir com o CSS da página."""
    import re
    css = CSS[CSS.index('/* nav */'):CSS.index('/* hero */')]
    ren = [('header.nav', 'header.snav'), ('.nv', '.snv'), ('a.l', 'a.sl'), ('.on', '.son'), ('.int', '.sint'), ('ul.r', 'ul.sr'), ('.logo', '.slogo'), ('.burger', '.sburger'), ('.menu', '.smenu')]
    for a, b in ren: css = css.replace(a, b)
    css = 'header.snav{--ouro2:#d9a62e;--off:#EAE7DA}header.snav ul{margin:0;padding:0}header.snav a{color:var(--off)}header.snav.open .smenu a{color:var(--off)}\n' + css + 'body{padding-top:84px}@media(max-width:940px){body{padding-top:68px}}\n.wrap>img.logo{display:none}\n'
    html = nav('reservas')
    for a, b in (('class="nav"', 'class="snav"'), ('class="nv"', 'class="snv"'), ('class="l ', 'class="sl '), ('class="l"', 'class="sl"'), (' on"', ' son"'), (' int"', ' sint"'), ('<ul class="r">', '<ul class="sr">'), ('class="logo"', 'class="slogo"'), ('class="burger"', 'class="sburger"'), ('class="menu"', 'class="smenu"')): html = html.replace(a, b)
    js = """<script>(function(){var h=document.querySelector('header.snav'),b=document.querySelector('.sburger');function sc(){h.classList.toggle('sol',window.scrollY>40)}sc();addEventListener('scroll',sc,{passive:true});if(b)b.addEventListener('click',function(){var o=h.classList.toggle('open');b.setAttribute('aria-expanded',o)})})();</script>"""
    assert '</head>' in h and '<body>' in h
    h = h.replace('</head>', '<style>' + css + '</style></head>', 1).replace('<body>', '<body>' + html + js, 1)
    return h

os.makedirs(OUT + '/assets/site', exist_ok=True)
open(OUT + '/assets/site/site.css', 'w').write(CSS + MENU_CSS + GAL_CSS)
open(OUT + '/assets/site/site.js', 'w').write(JS)
for f in os.listdir(os.path.join(HERE, 'img')):
    shutil.copy(os.path.join(HERE, 'img', f), OUT + '/assets/site/' + f)
pages = {
 'index.html': page('home', 'Das Stammhaus Pub · Canoinhas, SC', 'Pub de estilo europeu em um casarão histórico de Canoinhas-SC. Chopp de qualidade, música ao vivo e conversa sem pressa. Música ao vivo e reservas online.', HOME),
 'historia/index.html': page('historia', 'História · Das Stammhaus Pub', 'A história do casarão e da cidade do Das Stammhaus Pub, em Canoinhas-SC.', HIST),
 'programacao/index.html': page('programacao', 'Programação · Das Stammhaus Pub', 'Programação de música ao vivo do Das Stammhaus Pub, em Canoinhas-SC.', PROG),
 'equipe/index.html': page('equipe', 'Equipe · Das Stammhaus Pub', 'Equipe do Das Stammhaus Pub: em construção.', EQ),
 'cardapio/index.html': page('cardapio', 'Cardápio · Das Stammhaus Pub', 'Cardápio do Das Stammhaus Pub: petiscos para compartilhar, especialidades alemãs, hambúrgueres, chopp, drinks clássicos e autorais, vinhos e destilados.', MENU),
 'fotos/index.html': page('fotos', 'Fotos · Das Stammhaus Pub', 'Fotos do casarão restaurado do Das Stammhaus Pub, em Canoinhas-SC: tijolo à vista, madeira e luz quente.', FOTOS),
}
for slug, nome, data in ALBUNS + EVENTOS:
    pages[f'fotos/{slug}/index.html'] = pagina_evento(slug, nome, data)
    if fotos_evento(slug) and not externo(slug):
        shutil.copytree(os.path.join(HERE, 'eventos', slug), os.path.join(OUT, 'assets/eventos', slug), dirs_exist_ok=True)
for p, h in pages.items():
    os.makedirs(os.path.dirname(os.path.join(OUT, p)) or OUT, exist_ok=True)
    open(os.path.join(OUT, p), 'w', encoding='utf-8').write(h)
# páginas de reservas e de confirmação de presença: HTML estático no GitHub Pages falando com o Apps Script por fetch.
# (o navegador embutido do Instagram/WhatsApp deixa em branco as páginas servidas pelo próprio script.google.com)
AS = os.path.join(HERE, '..', 'apps-script')
for dest, src, url in (('reservas/index.html', 'publico/Index.html', APP_PUB),):
    h = open(os.path.join(AS, src), encoding='utf-8').read()
    assert "var EXEC='';" in h
    os.makedirs(os.path.dirname(os.path.join(OUT, dest)), exist_ok=True)
    h = h.replace("var EXEC='';", "var EXEC='%s';" % url, 1)
    if dest == 'reservas/index.html':
        h = embed_nav(h)
    open(os.path.join(OUT, dest), 'w', encoding='utf-8').write(h)
# fotos dos promoters (site/promoters/<slug>.jpg); sem foto, a página mostra a inicial
_pd = os.path.join(HERE, 'promoters')
if os.path.isdir(_pd):
    os.makedirs(os.path.join(OUT, 'reservas/promoters'), exist_ok=True)
    for f in os.listdir(_pd):
        shutil.copy(os.path.join(_pd, f), os.path.join(OUT, 'reservas/promoters', f))
# a página de convidados foi desativada (só reservas): quem abrir o link antigo é levado para /reservas/
os.makedirs(os.path.join(OUT, 'convidados'), exist_ok=True)
open(os.path.join(OUT, 'convidados/index.html'), 'w', encoding='utf-8').write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Das Stammhaus Pub · Reservas</title><meta http-equiv="refresh" content="0;url=/reservas/"><link rel="canonical" href="/reservas/"></head><body style="background:#190E0D;color:#EAE7DA;font-family:sans-serif;text-align:center;padding:40px"><p>Redirecionando para as <a href="/reservas/" style="color:#B47E00">reservas</a>…</p><script>location.replace("/reservas/")</script></body></html>')
print('ok', list(pages))
