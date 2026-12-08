# Atualiza estoque (coleta da Central de Giro, só leitura) e preços do site nos dois catálogos. NÃO publica.
# Uso: python -I -X utf8 atualizar_estoque.py   (lojas com queda fora do normal ficam com o estoque anterior)
import json,re,os,sys,time,urllib.request,concurrent.futures as cf,collections,tempfile
AQ=os.path.dirname(os.path.abspath(__file__));J=lambda n:os.path.join(AQ,n)
CP=r'C:\Users\sac wollner\Desktop\Brain\Sonho\Central de Giro\dados\_coleta.json'
assert time.strftime('%Y%m%d',time.localtime(os.path.getmtime(CP)))==time.strftime('%Y%m%d'),'coleta não é de hoje'
C=json.load(open(CP,encoding='utf-8'));dec=json.JSONDecoder()
def ler(s,k):
  i=s.index(k)+len(k);o,n=dec.raw_decode(s[i:]);return o,i,i+n
st=open(J('todos.js'),encoding='utf-8').read();PA,_,_=ler(st,'window.PALL=');E0,_,_=ler(st,'window.EST=')
sl=open(J('lojas.js'),encoding='utf-8').read();LO,_,le=ler(sl,'window.LOJAS=')
H=open(J('index.html'),encoding='utf-8').read();P,pi,pf=ler(H,'const P=')
K=[('RASTEIRA','Rasteirinhas'),('CHINELO','Chinelos'),('TENIS','Tênis'),('PAPETE','Papetes'),('TAMANCO','Sandálias e Saltos'),('SANDALIA','Sandálias e Saltos'),('ANABELA','Sandálias e Saltos'),('MULE','Sandálias e Saltos'),('SAPATILHA','Sapatilhas'),('MOCASSIM','Mocassins'),('ALPARGATA','Sapatilhas'),('SCARPIN','Scarpins'),('BOTA','Botas'),('PLATAFORMA','Plataformas'),('BOLSA','Bolsas'),('CARTEIRA','Carteiras e Acessórios'),('PORTA','Carteiras e Acessórios'),('CHAVEIRO','Carteiras e Acessórios'),('CINTO','Cintos')]
cat=lambda s:next((v for k,v in K if k in s.upper()),None)
L={l['num']:l['cod'] for l in C['L']};E={};info={};rel={}
pc=lambda e:sum(q for t in e.values() for _,q in t)
for l in LO:
  n=l['n'];e={}
  for it in C['J']['est'].get(L.get(n),{}).get('items',[]):
    t=[['Único' if x['s']=='U' else x['s'],x['q']] for x in it['tams'] if x['q']>0];c=cat(it['sub'])
    if t and c:
      r=it['ref']+it['cor'];e[r]=t;info.setdefault(r,(it['ref'],c,it['desc'],it['corDesc']))
  a,b=pc(E0[n]),pc(e);seg=b<a*.6 or len(e)<len(E0[n])*.7
  E[n]=E0[n] if seg else e
  print(n,l['nome'],C['J']['giro'].get(L.get(n),{}).get('estoqueDe'),'| cores',len(E0[n]),'>',len(e),'| peças',a,'>',b,'| saiu',len(set(E0[n])-set(e)),'entrou',len(set(e)-set(E0[n])),'*** SEGURADA' if seg else '')
# preços do site
D=os.path.join(tempfile.gettempdir(),'vt_'+time.strftime('%Y%m%d'));os.makedirs(D,exist_ok=True)
M=sorted({m for m,*_ in info.values()}|{p['modelo'] for p in P});bad=[]
def f(m):
  p=os.path.join(D,m+'.json')
  if os.path.exists(p) and os.path.getsize(p):return
  for k in range(4):
    try:
      b=urllib.request.urlopen(urllib.request.Request('https://www.sonhodospesoficial.com.br/api/catalog_system/pub/products/search?fq=alternateIds_RefId:'+m+'*',headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read();json.loads(b);open(p,'wb').write(b);return
    except Exception:time.sleep(1+k)
  bad.append(m)
with cf.ThreadPoolExecutor(6) as ex:list(ex.map(f,M))
V={}
for m in M:
  try:
    for x in json.load(open(os.path.join(D,m+'.json'),encoding='utf-8')):
      if (x.get('productReference') or '').startswith(m):V[x['productReference']]=x
  except Exception:pass
def of(r):
  x=V.get(r)
  if not x:return None
  o=x['items'][0]['sellers'][0]['commertialOffer'];return (o['Price'],o['ListPrice'] or o['Price']) if o['Price'] else None
mud=collections.OrderedDict()
def preco(c):
  o=of(c['ref'])
  if o and (o[0]!=c['preco'] or o[1]!=c['de']):
    if o[0]!=c['preco']:mud[c['ref']]=(c['preco'],o[0])
    c['preco'],c['de']=o;c.pop('sem',None)
for p in PA+P:
  for c in p['cores']:preco(c)
B={p['modelo']:p for p in PA};tem={c['ref'] for p in PA for c in p['cores']};nm=nc=0
for r,(m,c,d,cd) in info.items():
  if r in tem:continue
  x=V.get(r);p=B.get(m)
  if not p:
    nome=x['productName'].split(' - ')[0] if x else re.sub(r'\s+(SDP\d+|[A-Z]{1,3}\d[\w-]*|\d[\d\s/-]*)$','',d).strip().title()
    p=B[m]={'modelo':m,'cat':c,'nome':nome,'cores':[],'ch':time.strftime('%Y-%m-%d')};PA.append(p);nm+=1
  if x:
    o=x['items'][0]['sellers'][0]['commertialOffer'];u=x['items'][0]['images'][0]['imageUrl'].split('?')[0].replace(' ','%20')
    k={'ref':r,'cor':x['productName'].split(' - ')[-1].upper(),'preco':o['Price'] or o['ListPrice'],'de':o['ListPrice'] or o['Price'],'img':re.sub(r'/ids/(\d+)/',r'/ids/\1-600-600/',u)}
  else:
    irm=next((z for z in p['cores'] if z['preco']),None);k={'ref':r,'cor':cd,'preco':irm['preco'] if irm else 0,'de':irm['de'] if irm else 0,'img':'','sem':1}
  p['cores'].append(k);nc+=1
# lista da corporativa na Iguatemi
ig=E['049'];gan=[];zer=[]
for p in P:
  for c in p['cores']:
    if c.get('cd') or c.get('cd0'):
      if c['ref'] in ig:
        if c.get('cd'):gan.append(c['ref'])
        c['est']=ig[c['ref']];c.pop('cd',None);c['cd0']=1
      elif not c.get('cd'):c['est']=[[str(t),0] for t in range(34,41)];c['cd']=1;c.pop('cd0')
    else:
      if c['est'] and c['ref'] not in ig:zer.append(c['ref'])
      c['est']=ig.get(c['ref'],[])
dj=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
open(J('todos.js'),'w',encoding='utf-8').write('window.PALL='+dj(PA)+';window.EST='+dj(E)+';')
open(J('lojas.js'),'w',encoding='utf-8').write(sl[:le]+';window.EST={};')
open(J('index.html'),'w',encoding='utf-8').write(H[:pi]+dj(P)+H[pf:])
print('modelos novos',nm,'cores novas',nc,'| preços mudados',len(mud),list(mud.items())[:15],'| sem resposta do site',len(bad))
sv=[c['ref'] for r in info for p in [B[info[r][0]]] for c in p['cores'] if c['ref']==r and not c['preco']];print('com estoque e sem preço',len(sv),sv[:20],'| sem foto',sum(1 for r in info for c in B[info[r][0]]['cores'] if c['ref']==r and not c['img']))
print('Iguatemi corp: consultar > com estoque',gan,'| zerou e sai',zer)
