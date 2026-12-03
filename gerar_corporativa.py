# Gera corporativa/index.html a partir do index.html (rodar depois de qualquer mudança no index)
import io
s=io.open('index.html',encoding='utf-8').read()
B='https://acao-sonho.github.io/catalogo-natal/'
R=[('<head>','<head><base href="../"><script>window.MODO="corp"</script>'),
('<p class="sub">Sonho dos Pés · escolha o seu presente</p></header>','<p class="sub">Sonho dos Pés · escolha o seu presente</p><div class="excl">★ Preços exclusivos para venda corporativa ★</div></header>'),
('</style>','.excl{display:inline-block;margin-top:16px;padding:10px 18px;border-radius:999px;background:linear-gradient(90deg,#C9A24A,#E6CB86,#C9A24A);color:#5E0F16;font:700 16px Jost,sans-serif;letter-spacing:.4px;text-transform:uppercase;box-shadow:0 4px 14px #0004}\n</style>'),
('content="Natal dos Sonhos · Sonho dos Pés"','content="Venda Corporativa · Natal dos Sonhos"'),
('Catálogo de Natal 2026: escolha o seu presente na loja mais perto de você.','Preços exclusivos para venda corporativa: 30% off.'),
('Catálogo de Natal 2026: escolha o seu presente na loja mais perto de você.','Preços exclusivos para venda corporativa: 30% off.'),
('<meta property="og:url" content="'+B+'">','<meta property="og:url" content="'+B+'corporativa/">'),
('og-natal.jpg','og-corporativa.jpg'),
('<title>Natal dos Sonhos</title>','<title>Venda Corporativa · Natal dos Sonhos</title>')]
for a,b in R:
  assert a in s,a[:50]; s=s.replace(a,b,1)
io.open('corporativa/index.html','w',encoding='utf-8').write(s);print('corporativa ok')
