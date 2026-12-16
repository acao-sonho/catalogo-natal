# Gera corporativa/index.html a partir do index.html (rodar depois de qualquer mudança no index)
import io
s=io.open('index.html',encoding='utf-8').read()
B='https://acao-sonho.github.io/catalogo-natal/'
R=[('<head>','<head><base href="../"><script>window.MODO="corp"</script>'),
('<p class="sub">Sonho dos Pés · escolha o seu presente</p></header>','<p class="sub">Sonho dos Pés · escolha o seu presente</p><div class="excl">Preços exclusivos para venda corporativa</div></header>'),
('</style>','.excl{display:inline-block;margin-top:10px;padding:8px 16px;border-radius:99px;background:linear-gradient(#b5532f,#8a351b);color:#fff;font:600 15px Jost,sans-serif;box-shadow:0 1px 1px #fff7 inset,0 4px 8px #40201073}\n</style>'),
('content="Natal dos Sonhos · Sonho dos Pés"','content="Venda Corporativa · Natal dos Sonhos"'),
('Catálogo de Natal 2026: escolha o seu presente na loja mais perto de você.','Preços exclusivos para venda corporativa: 30% off.'),
('Catálogo de Natal 2026: escolha o seu presente na loja mais perto de você.','Preços exclusivos para venda corporativa: 30% off.'),
('<meta property="og:url" content="'+B+'">','<meta property="og:url" content="'+B+'corporativa/">'),
('og-natal.jpg','og-corporativa.jpg'),
('href="manifest.webmanifest"','href="corporativa/manifest.webmanifest"'),
('content="Natal Sonho"','content="Sonho Corporativo"'),
('<title>Natal dos Sonhos</title>','<title>Venda Corporativa · Natal dos Sonhos</title>')]
for a,b in R:
  assert a in s,a[:50]; s=s.replace(a,b,1)
io.open('corporativa/index.html','w',encoding='utf-8').write(s);print('corporativa ok')
