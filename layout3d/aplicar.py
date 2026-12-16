# Aplica o layout em pedra/relevo ao index.html original (uma vez) e ajusta o gerar_corporativa.py.
import io, os
AQ = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.dirname(AQ))
L = lambda n: io.open(n, encoding='utf-8').read()
s = L('index.html'); assert 'id="disco"' not in s, 'layout já aplicado'
css = L('layout3d/estilo.css'); js = L('layout3d/painel.js')


def t(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)


i, f = s.index('<style>') + 7, s.index('</style>'); s = s[:i] + '\n' + css + s[f:]
i, f = s.index('<header>'), s.index('<main id="lista">')
s = s[:i] + '''<header><div class="topo"><button id="menu" type="button" aria-label="Ver todas as categorias"><i></i><i></i></button><h1>Natal dos <em>Sonhos</em></h1><button id="enviar" type="button" aria-label="Compartilhar este catálogo"><svg class="ic" viewBox="0 0 24 24"><path d="M12 15V3M8 7l4-4 4 4M5 12v8h14v-8"/></svg></button></div><label class="pl">Loja<select id="loja"></select><svg class="ic" viewBox="0 0 24 24"><path d="M5 9l7 7 7-7"/></svg></label><span class="selo" id="selo"></span><p class="sub">Sonho dos Pés · escolha o seu presente</p></header>
<section class="painel" aria-label="Faixa de preço"><div class="disco" id="disco"><canvas aria-hidden="true"></canvas><button id="prato" class="prato" type="button" title="Toque para trocar a faixa de preço"><span id="pic"></span><b id="pfx"></b><small id="pqt"></small><span class="pip"><i></i><i></i><i></i></span></button><button class="esf" id="emin" type="button" role="slider" aria-label="Preço mínimo" aria-valuemin="0" aria-valuemax="600"></button><button class="esf" id="emax" type="button" role="slider" aria-label="Preço máximo" aria-valuemin="0" aria-valuemax="600"></button></div></section>
<nav><div class="bq" id="bq" hidden><input id="q" type="search" inputmode="numeric" enterkeyhint="search" autocomplete="off" aria-label="Buscar pela referência" placeholder="Buscar pela referência"><button id="abrecam" type="button" aria-label="Ler o código de barras com a câmera">Ler código</button></div><div class="chips" id="chips"></div></nav>
<div class="ct"><label class="barra"><span>Só com desconto</span><input type="checkbox" role="switch" id="fdesc"></label><label class="barra"><span>Novidades <small>últimos 30 dias</small></span><input type="checkbox" role="switch" id="fnovo"></label></div>
<dialog id="mcat" aria-label="Categorias"><h2>Categorias</h2><div class="todas" id="mtodas"></div><button class="fx" id="mfx" type="button">Fechar</button></dialog>
''' + s[f:]
t("const PV=()=>(IGC()?P:PALL).map(p=>Object.assign({},p,{cores:cor(p)}))", "const PV=()=>(IGC()?P:PALL).map(p=>Object.assign({},p,{cores:cor(p).filter(c=>passa(p,c))}))")
t("(CORP()?'Venda Corporativa · ':'Natal 2026 · ')+LOJAS.find(l=>l.n===LJ).nome}selo();", "CORP()?'Venda Corporativa':'Natal 2026'}selo();")
t("const h=document.querySelector('header').offsetHeight;if(scrollY>h)scrollTo(0,h)", "const h=topoLista();if(scrollY>h)scrollTo(0,h)")
t("scrollTo(0,document.querySelector('header').offsetHeight);", "scrollTo(0,topoLista());")
i, f = s.index('function chip(n,q){'), s.index('const mx=p=>'); s = s[:i] + js + s[f:]
t("if(BQ)atual='Todos';const cs=cats.filter(c=>V.some(p=>p.cat===c));if(atual!=='Todos'&&!cs.includes(atual))atual='Todos';chips.innerHTML='';chip('Todos',V.length);cs.forEach(c=>chip(c,V.filter(p=>p.cat===c).length));", "if(BQ)atual='Todos';const cs=cats.filter(c=>c===atual||V.some(p=>p.cat===c));teclas(V,cs);")
t("lista.innerHTML='';if(BQ&&!V.length)lista.append(vazio());(atual==='Todos'?cs:[atual])", "lista.innerHTML='';if(!V.some(p=>atual==='Todos'||p.cat===atual)){lista.append(BQ?vazio():semNada());return}(atual==='Todos'?cs:[atual])")
t("el.querySelector('.cor').textContent=c.cor;", "el.querySelector('.cor').textContent=c.cor.toLowerCase();")
t('<span class="por" style="font-size:22px">', '<span class="por" style="font-size:20px">')
t('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="theme-color" content="#f3ede4">')
io.open('index.html', 'w', encoding='utf-8', newline='\n').write(s)
g = L('gerar_corporativa.py')
if 'Jost,sans-serif;box-shadow:0 1px 1px' not in g:
    a = g.index("'.excl{"); b = g.index("\\n</style>'", a)
    g = g[:a] + "'.excl{display:inline-block;margin-top:10px;padding:8px 16px;border-radius:99px;background:linear-gradient(#b5532f,#8a351b);color:#fff;font:600 15px Jost,sans-serif;box-shadow:0 1px 1px #fff7 inset,0 4px 8px #40201073}" + g[b:]
    g = g.replace('★ Preços exclusivos para venda corporativa ★', 'Preços exclusivos para venda corporativa')
    io.open('gerar_corporativa.py', 'w', encoding='utf-8', newline='\n').write(g)
print('aplicado')
