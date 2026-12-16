# 16/12 (Ramon): aplicativo instalável com botão grande e explicação no primeiro acesso. Roda uma vez sobre o index.html com o layout 3D.
import io, json, os
from playwright.sync_api import sync_playwright
AQ = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.dirname(AQ))
L = lambda n: io.open(n, encoding='utf-8').read()


def W(n, s):
    io.open(n, 'w', encoding='utf-8', newline='\n').write(s)


s = L('index.html'); assert 'id="app"' not in s, 'já aplicado'


def t(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)


t('<title>Natal dos Sonhos</title>', '<title>Natal dos Sonhos</title><link rel="manifest" id="mani" href="manifest.webmanifest"><link rel="icon" href="app-192.png"><link rel="apple-touch-icon" href="app-180.png"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Natal Sonho">')
i = s.index('</style>')
s = s[:i] + '''/* aplicativo */
#app{text-align:center;padding:24px 20px 20px;max-width:440px}#app img{width:104px;height:104px;border-radius:24px;display:block;margin:0 auto 14px;box-shadow:0 1px 1px #fff inset,0 4px 5px #4a352566,0 14px 22px -4px #4a352580}
#app h2{font-size:31px;line-height:1.05;margin-bottom:10px}#app p{font-size:17px;line-height:1.4;color:#4a3b30}
#app ul,#app ol{list-style:none;text-align:left;margin:16px 0 18px;display:grid;gap:9px}#app li{display:flex;gap:12px;align-items:center;min-height:50px;padding:9px 14px;border-radius:10px;background:#dfd5c8;border:1px solid #a59078;box-shadow:0 1px 0 #fffc inset,0 3px 5px -1px #4a352552;font-size:16px;line-height:1.3}
#app li b{font-weight:600}#app li svg{flex:none;width:26px;height:26px}#app ol{counter-reset:n}#app ol li:before{counter-increment:n;content:counter(n);flex:none;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;color:#fff;font-weight:600;background:radial-gradient(circle at 33% 26%,#d07a53,#a34825 60%,#7d3013);box-shadow:0 3px 4px #40201073}
.baixa{width:100%;border:0;min-height:66px;font-size:21px;display:flex;align-items:center;justify-content:center;gap:12px}.baixa svg.ic{stroke:#fff;width:28px;height:28px}
#appnao{border:0;background:none;min-height:48px;padding:8px 20px;margin-top:8px;font:500 16px Jost,sans-serif;color:var(--suave);text-decoration:underline;text-underline-offset:4px}
footer .baixa{max-width:340px;margin:0 auto 24px;min-height:56px;font-size:18px}[hidden]{display:none!important}
''' + s[i:]
BX = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 20h14"/></svg>'
t('<footer>', '<dialog id="app" aria-labelledby="apptit"><img src="app-180.png" alt=""><h2 id="apptit"></h2><div id="apptx"></div><button id="appsim" class="quero baixa" type="button">' + BX + '<span>Baixar aplicativo</span></button><button id="appnao" type="button">Agora não</button></dialog>\n<footer><button id="baixar" class="quero baixa" type="button">' + BX + '<span>Baixar aplicativo</span></button>')
t("if(q&&LOJAS.some(l=>l.n===q))LJ=q}catch(e){}", "if(q&&LOJAS.some(l=>l.n===q))LJ=q;else{const g=localStorage.getItem('natal-loja');if(LOJAS.some(l=>l.n===g))LJ=g}}catch(e){}")
t("LJ=selL.value;atual='Todos';try{", "LJ=selL.value;atual='Todos';try{localStorage.setItem('natal-loja',LJ)}catch(e){}try{")
t("\nrender();\n</script>", r'''
render();
/* 16/12 (Ramon): aplicativo no celular. Android instala pelo botão; iPhone só permite pelo menu Compartilhar, então o botão mostra o passo a passo */
{const UA=navigator.userAgent,ios=/iphone|ipad|ipod/i.test(UA)||(/macintosh/i.test(UA)&&navigator.maxTouchPoints>1),cel=ios||/android|mobile/i.test(UA),rede=/FBAN|FBAV|Instagram/i.test(UA);
let pedido=null;const tem=()=>matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
const sv=p=>'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="'+p+'"/></svg>',CP=sv('M12 15V3M8 7l4-4 4 4M7 11H5v10h14V11h-2'),MN=sv('M12 5h.1M12 12h.1M12 19h.1'),MH=sv('M5 12h.1M12 12h.1M19 12h.1'),MAIS=sv('M4 4h16v16H4zM12 8v8M8 12h8');
/* iPhone: sem o manifesto, o ícone guarda o endereço aberto, já com a loja escolhida */
if(ios)$('mani').remove();
const fala=(h,x,b)=>{$('apptit').textContent=h;$('apptx').innerHTML=x;$('appsim').hidden=!b;$('appnao').textContent=b?'Agora não':'Entendi'};
const convite=()=>fala('Baixe o aplicativo','<p>O catálogo fica no seu celular, com ícone na tela, como qualquer aplicativo.</p><ul><li>'+sv('M3 10l9-7 9 7v11H3zM9 21v-7h6v7')+'<span><b>Abre na sua loja</b>, sem procurar o link</span></li><li>'+sv('M4 12a8 8 0 0 1 14-5l2 2M20 4v5h-5M20 12a8 8 0 0 1-14 5l-2-2M4 20v-5h5')+'<span><b>Traz o último estoque publicado</b> sempre que você abre com internet</span></li><li>'+sv('M5 12l5 5L20 6')+'<span><b>É grátis</b> e não pede cadastro</span></li></ul>',true);
const passos=()=>{const li=(i,x)=>'<li><span style="flex:1">'+x+'</span>'+i+'</li>';
 if(rede)return fala('Abra no navegador','<p>Dentro do Instagram ou do Facebook não dá para baixar. É rápido:</p><ol>'+li(ios?MH:MN,'Toque nos <b>três pontinhos</b> no alto da tela')+li('','Toque em <b>Abrir no navegador</b>')+li('','Toque de novo em <b>Baixar aplicativo</b>')+'</ol>',false);
 if(ios)return fala('Falta pouco','<p>No iPhone, o aplicativo é colocado na tela em três toques:</p><ol>'+li(CP,'Toque em <b>Compartilhar</b>. Se não aparecer, toque antes nos três pontinhos')+li(MAIS,'Role e toque em <b>Adicionar à Tela de Início</b>')+li('','Toque em <b>Adicionar</b>')+'</ol>',false);
 fala('Falta pouco',cel?'<p>Conclua pelo menu do navegador:</p><ol>'+li(MN,'Toque nos <b>três pontinhos</b> no alto da tela')+li(MAIS,'Toque em <b>Instalar aplicativo</b> ou <b>Adicionar à tela inicial</b>')+li('','Confirme em <b>Instalar</b>')+'</ol>':'<p style="margin-bottom:12px">Abra este catálogo no celular para baixar. No computador, use a opção de instalar no menu do navegador.</p>',false)};
const abre=()=>{convite();if(!$('app').open)$('app').showModal()};const visto=()=>{try{localStorage.setItem('natal-app','1')}catch(e){}};
$('appsim').onclick=async()=>{visto();if(pedido){const p=pedido;pedido=null;$('app').close();p.prompt();await p.userChoice;return}
 if(ios)try{history.replaceState(null,'',location.pathname+'?loja='+LJ)}catch(e){}passos()};
$('appnao').onclick=()=>$('app').close();$('app').onclose=visto;$('baixar').onclick=abre;
addEventListener('beforeinstallprompt',e=>{e.preventDefault();pedido=e});
addEventListener('appinstalled',()=>{$('baixar').hidden=true;if($('app').open)$('app').close();msg('Aplicativo baixado! O ícone está na tela do seu celular.')});
if(tem())$('baixar').hidden=true;else if(cel){let v=null;try{v=localStorage.getItem('natal-app')}catch(e){}if(!v)abre()}
if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{})}
</script>''')
W('index.html', s)

ic = [{'src': 'app-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'app-512.png', 'sizes': '512x512', 'type': 'image/png'}, {'src': 'app-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}]
m = {'id': './', 'name': 'Natal dos Sonhos · Sonho dos Pés', 'short_name': 'Natal Sonho', 'lang': 'pt-BR', 'start_url': './', 'scope': './', 'display': 'standalone', 'background_color': '#e5ddd2', 'theme_color': '#f3ede4', 'icons': ic}
W('manifest.webmanifest', json.dumps(m, ensure_ascii=False))
m = dict(m, name='Venda Corporativa · Sonho dos Pés', short_name='Sonho Corporativo', icons=[dict(x, src='../' + x['src']) for x in ic])
W('corporativa/manifest.webmanifest', json.dumps(m, ensure_ascii=False))
W('sw.js', '''// Rede primeiro (estoque sempre o último publicado); a cópia guardada só entra sem internet
const C='catalogo-natal-1';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('catalogo-natal-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
 const k=u.origin+u.pathname;e.respondWith(fetch(e.request).then(r=>{if(r.ok){const c=r.clone();e.waitUntil(caches.open(C).then(x=>x.put(k,c)).catch(()=>{}))}return r}).catch(()=>caches.open(C).then(x=>x.match(k)).then(r=>r||Response.error())))});
''')
g = L('gerar_corporativa.py'); a = "('<title>Natal dos Sonhos</title>'"; assert g.count(a) == 1
W('gerar_corporativa.py', g.replace(a, "('href=\"manifest.webmanifest\"','href=\"corporativa/manifest.webmanifest\"'),\n('content=\"Natal Sonho\"','content=\"Sonho Corporativo\"'),\n" + a))

# ícone: o disco de pedra com o trilho aceso e um presente no centro
H = '''<body style="margin:0"><div style="width:512px;height:512px;background:radial-gradient(circle at 30% 20%,#f3ede4,#d8ccbc);display:grid;place-items:center">
<div style="width:404px;height:404px;border-radius:50%;background:linear-gradient(140deg,#f1eae0,#cbbeac);box-shadow:0 0 0 3px #6e5642,4px 6px 5px #fff inset,10px 20px 28px #4a352599;display:grid;place-items:center">
<div style="width:348px;height:348px;border-radius:50%;background:conic-gradient(from 215deg,#fff3d1,#fad08a 22%,#e88f57 45%,#be4e28 68%,#8f3014 80%,#8f3014 88%,#fff3d1 89%);-webkit-mask:radial-gradient(circle,#0000 126px,#000 127px);grid-area:1/1"></div>
<div style="width:236px;height:236px;border-radius:50%;background:linear-gradient(150deg,#fffefb,#ddd5c9);box-shadow:0 0 0 3px #574333,0 4px 4px #fff inset,8px 14px 20px #4a3525aa;display:grid;place-items:center;grid-area:1/1">
<svg width="150" height="150" viewBox="0 0 48 48" fill="none" stroke="#8a351b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M8 22h32v19H8zM5 14h38v8H5zM24 14v27M24 14c-4-9-14-9-13-3 1 3 7 3 13 3zM24 14c4-9 14-9 13-3-1 3-7 3-13 3z"/></svg></div></div></div></body>'''
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); k = b.new_page(viewport={'width': 512, 'height': 512}); k.set_content(H); k.screenshot(path='app-512.png'); b.close()
from PIL import Image
im = Image.open('app-512.png').convert('RGB')
for n in (192, 180): im.resize((n, n), Image.LANCZOS).save(f'app-{n}.png', optimize=True)
im.save('app-512.png', optimize=True); print('aplicativo pronto')
