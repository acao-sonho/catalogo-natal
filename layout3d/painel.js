/* 16/12 (Ramon): layout em pedra, com relevo. Disco = faixa de preço; teclas = categorias; barras = filtros */
const IC={Todos:'<circle cx="24" cy="24" r="8.5"/><path d="M24 4v6M24 38v6M4 24h6M38 24h6M10 10l4 4M34 34l4 4M38 10l-4 4M14 34l-4 4"/>',
'Tênis':'<path d="M5 33V17c3 3 8 3 11-1l11 10c3 3 8 2 12 4 3 1 4 3 4 6v2H7c-2 0-2-2-2-5zM5 32h37M20 24l3-3M24 28l3-3"/>',
Sapatilhas:'<path d="M4 20c3-1 5 1 8 5 4 5 12 4 17 1 3-2 6-1 9 2 4 3 7 4 6 7-1 2-4 2-7 2H9c-5 0-6-9-5-17zM31 26l4-4M31 26l-1-5"/>',
Mocassins:'<path d="M4 19c3-2 6-1 8 1 3 3 7 2 10 0 4 5 10 6 16 8 4 1 6 4 6 8H8c-4 0-5-9-4-17zM5 36h39M21 21c-1 4 1 7 4 8l5-4"/>',
Scarpins:'<path d="M5 11c4 0 7 3 11 8 5 6 11 8 18 9 6 1 10 3 10 8H33c-7 0-11-6-17-11-3-2-6-2-7 1L8 38H6c1-9-2-18-1-27z"/>',
Rasteirinhas:'<path d="M24 4c8 0 10 7 9 14-1 5-2 8-2 14 0 7-2 12-7 12s-7-5-7-12c0-6-1-9-2-14C14 11 16 4 24 4z"/><path d="M24 11v8M24 19c-3 2-6 4-8 8M24 19c3 2 6 4 8 8"/>',
Papetes:'<path d="M24 4c8 0 10 7 9 14-1 5-2 8-2 14 0 7-2 12-7 12s-7-5-7-12c0-6-1-9-2-14C14 11 16 4 24 4z"/><path d="M15 13h18M15 19h18M17 31h14"/>',
'Sandálias e Saltos':'<path d="M8 24c5 0 9 2 13 6 4 3 9 4 15 4 5 0 8 1 8 4H30c-6 0-10-5-15-8l-1 10H8zM8 24V10M8 12c5-2 9-1 11 2M28 33c1-5 5-8 10-8 2 3 3 6 3 9"/>',
Plataformas:'<path d="M5 25c9 0 14 6 24 6h14c2 4 1 8-1 10H8c-3-4-4-10-3-16zM5 25c0-6 2-11 5-14M10 13c5-1 8 2 8 14M29 31c0-6 4-9 9-9 3 2 4 6 5 9"/>',
Chinelos:'<path d="M24 4c8 0 10 7 9 14-1 5-2 8-2 14 0 7-2 12-7 12s-7-5-7-12c0-6-1-9-2-14C14 11 16 4 24 4z"/><path d="M24 12c-2 5-5 8-8 10M24 12c2 5 5 8 8 10"/>',
Botas:'<path d="M12 4h14v19c3 4 8 4 13 6 4 2 5 5 5 9H30l-4-3-3 3v4h-8c-5 0-4-5-4-9 0-9 2-17 1-29zM12 11h14"/>',
Bolsas:'<path d="M7 19h34l3 21c0 2-1 3-3 3H7c-2 0-3-1-3-3zM15 23v-8c0-6 4-10 9-10s9 4 9 10v8"/>',
'Carteiras e Acessórios':'<path d="M5 13h35c2 0 3 1 3 3v22c0 2-1 3-3 3H8c-2 0-3-1-3-3zM5 13c0-3 2-5 5-5h26v5M43 23H33c-5 0-5 8 0 8h10M34 27h.1"/>',
Cintos:'<path d="M3 17h12M3 31h12M33 17h12M33 31h12M45 17v14"/><rect x="15" y="11" width="18" height="26" rx="5"/><path d="M15 24h14"/>'};
const ic=n=>'<svg class="ic" viewBox="0 0 48 48" aria-hidden="true">'+(IC[n]||IC.Todos)+'</svg>';
const ES=[0,50,80,100,120,150,180,200,250,300,400,600],NE=ES.length-1;let PA=0,PB=NE,SD=false,SN=false;
const LIM=(()=>{const d=new Date();d.setDate(d.getDate()-30);return d.toISOString().slice(0,10)})();
const livre=()=>PA===0&&PB===NE;
const passa=(p,c)=>{if(BQ)return true;if(SD&&!(c.de>c.preco))return false;if(SN&&!(p.ch>=LIM))return false;if(livre())return true;if(!c.preco)return false;const v=CORP()?c.preco*.7:c.preco;return v>=ES[PA]&&(PB===NE||v<=ES[PB])};
const faixa=()=>livre()?'Todos os preços':PA===0?'Até R$ '+ES[PB]:PB===NE?'Acima de R$ '+ES[PA]:'R$ '+ES[PA]+' a R$ '+ES[PB];
const topoLista=()=>document.querySelector('.painel').getBoundingClientRect().bottom+scrollY+1;
const A0=128,AS=284,ang=i=>(A0+AS*i/NE)*Math.PI/180;
function trilho(){const d=$('disco'),cv=d.querySelector('canvas'),w=d.clientWidth;if(!w)return;const r=Math.min(3,devicePixelRatio||1);if(cv.width!==Math.round(w*r))cv.width=cv.height=Math.round(w*r);
 const x=cv.getContext('2d');x.setTransform(r,0,0,r,0,0);x.clearRect(0,0,w,w);const c=w/2,R=w*.378,L=w*.088,i0=ang(0),i1=ang(NE),a=ang(PA),b=ang(PB);
 const cor=t=>{const K=[[255,243,209],[250,208,138],[232,143,87],[190,78,40],[143,48,20]],k=Math.min(3.999,Math.max(0,t)*4),j=Math.floor(k),f=k-j;return 'rgb('+K[j].map((v,q)=>Math.round(v+(K[j+1][q]-v)*f)).join()+')'};
 const banda=()=>{x.beginPath();x.arc(c,c,R+L/2,i0,i1);x.arc(c+R*Math.cos(i1),c+R*Math.sin(i1),L/2,i1,i1+Math.PI);x.arc(c,c,R-L/2,i1,i0,true);x.arc(c+R*Math.cos(i0),c+R*Math.sin(i0),L/2,i0+Math.PI,i0+2*Math.PI);x.closePath()};
 x.lineCap='round';x.save();x.strokeStyle='#fffaf0';x.lineWidth=L+4;x.shadowColor='#fff';x.shadowBlur=5*r;x.beginPath();x.arc(c+1.5,c+2,R,i0,i1);x.stroke();x.restore();
 const N=80,seg=(lw,bl)=>{for(let k=0;k<N;k++){const t0=PA/NE+(PB-PA)/NE*k/N,t1=PA/NE+(PB-PA)/NE*(k+1)/N,f=(t0+t1)/2;x.strokeStyle=cor(f);if(bl){x.shadowColor=f>.55?'#ff9a4d':'#ffcf85';x.shadowBlur=bl*r}x.lineWidth=lw;x.lineCap=k===0||k===N-1?'round':'butt';x.beginPath();x.arc(c,c,R,ang(NE*t0),ang(NE*t1)+.012);x.stroke()}};
 let cg=null;if(x.createConicGradient){const z=(b-a)/(2*Math.PI);cg=x.createConicGradient(a,c,c);for(let k=0;k<=12;k++){const f=k/12;cg.addColorStop(z*f,cor(PA/NE+(PB-PA)/NE*f))}cg.addColorStop((1+z)/2,cor(PB/NE));cg.addColorStop(Math.min(1,(1+z)/2+.001),cor(PA/NE))}
 const faz=(lw,bl)=>{if(!cg)return seg(lw,bl);x.strokeStyle=cg;x.lineWidth=lw;x.lineCap='round';if(bl){x.shadowColor='#ffb765';x.shadowBlur=bl*r}x.beginPath();x.arc(c,c,R,a,b);x.stroke()};
 x.save();faz(L,16);x.restore();
 x.save();banda();x.clip();x.fillStyle='#bfb09d';x.fillRect(0,0,w,w);faz(L+1,0);
 x.lineCap='round';x.strokeStyle='#fff0c8';x.globalAlpha=.75;x.lineWidth=3;x.shadowColor='#ffd995';x.shadowBlur=9*r;for(const q of [R+L/2,R-L/2]){x.beginPath();x.arc(c,c,q,a,b);x.stroke()}
 x.globalAlpha=1;x.shadowColor='#3a1a08cc';x.shadowBlur=9*r;x.shadowOffsetX=3*r;x.shadowOffsetY=6*r;x.strokeStyle='#6b4a3440';x.lineWidth=1.5;banda();x.stroke();x.restore();
 for(const[e,i]of[['emin',PA],['emax',PB]]){const s=$(e).style;s.left=50+37.8*Math.cos(ang(i))+'%';s.top=50+37.8*Math.sin(ang(i))+'%'}}
function prato(n){$('pic').innerHTML=ic(atual);$('pfx').textContent=faixa();$('pqt').textContent=(atual==='Todos'?'':atual+' · ')+n+(n===1?' modelo':' modelos');const q=livre()?-1:PA===0&&PB===3?0:PA===3&&PB===7?1:PA===7&&PB===NE?2:-1;document.querySelectorAll('.pip i').forEach((e,i)=>e.classList.toggle('on',i===q));
 const A=$('emin'),B=$('emax');A.setAttribute('aria-valuenow',ES[PA]);A.setAttribute('aria-valuetext','a partir de R$ '+ES[PA]);B.setAttribute('aria-valuenow',ES[PB]);B.setAttribute('aria-valuetext',PB===NE?'sem limite':'até R$ '+ES[PB])}
const conta=()=>PV().filter(p=>atual==='Todos'||p.cat===atual).length;
function poe(q,i){if(q==='emin')PA=Math.max(0,Math.min(i,PB-1));else PB=Math.min(NE,Math.max(i,PA+1));trilho();prato(conta())}
const doPonto=e=>{const b=$('disco').getBoundingClientRect();let g=Math.atan2(e.clientY-b.top-b.height/2,e.clientX-b.left-b.width/2)*180/Math.PI-A0;g=(g+720)%360;if(g>AS)g=g>AS+(360-AS)/2?0:AS;return Math.round(g/AS*NE)};
for(const q of ['emin','emax']){const e=$(q);e.onpointerdown=v=>{v.preventDefault();e.focus({preventScroll:true});e.setPointerCapture(v.pointerId);e.classList.add('pega');e.mv=true};e.onpointermove=v=>{if(!e.mv)return;const i=doPonto(v),at=q==='emin'?PA:PB;if(Math.abs(i-at)<NE*.6&&i!==at)poe(q,i)};
 e.onpointerup=e.onpointercancel=()=>{if(!e.mv)return;e.mv=false;e.classList.remove('pega');render()};
 e.onkeydown=v=>{const s={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1}[v.key];if(s){v.preventDefault();poe(q,(q==='emin'?PA:PB)+s);render()}}}
$('disco').querySelector('canvas').onclick=v=>{const i=doPonto(v);poe(Math.abs(i-PA)<Math.abs(i-PB)?'emin':'emax',i);render()};
$('prato').onclick=()=>{const Q=[[0,3],[3,7],[7,NE],[0,NE]],k=Q.findIndex(q=>q[0]===PA&&q[1]===PB);[PA,PB]=Q[(k+1)%4];render()};
$('fdesc').onchange=e=>{SD=e.target.checked;render()};$('fnovo').onchange=e=>{SN=e.target.checked;render()};
function limpa(){PA=0;PB=NE;SD=SN=false;$('fdesc').checked=$('fnovo').checked=false;render()}
$('menu').onclick=()=>$('mcat').showModal();$('mcat').onclick=e=>{if(e.target===$('mcat'))$('mcat').close()};$('mfx').onclick=()=>$('mcat').close();
$('enviar').onclick=async()=>{const u=location.href.split('#')[0],t=document.title+' · '+LOJAS.find(l=>l.n===LJ).nome;try{if(navigator.share)await navigator.share({title:t,url:u});else{await navigator.clipboard.writeText(u);msg('Link do catálogo copiado.')}}catch(e){if(e.name!=='AbortError')msg('Não consegui copiar o link.')}};
function tecla(n,q,onde){const b=document.createElement('button');b.type='button';b.className='tecla'+(n===atual?' on':'');if(n===atual)b.setAttribute('aria-current','true');b.innerHTML='<div class="k">'+ic(n)+'</div><span>'+n+' <small>'+q+'</small></span>';b.onclick=()=>{atual=n;BQ='';campoQ.value='';if($('mcat').open)$('mcat').close();render();scrollTo({top:topoLista(),behavior:'smooth'})};onde.append(b);return b}
function teclas(V,cs){const x=chips.scrollLeft,T=$('mtodas');let o;chips.innerHTML=T.innerHTML='';for(const[n,q]of[['Todos',V.length],...cs.map(c=>[c,V.filter(p=>p.cat===c).length])]){const b=tecla(n,q,chips);tecla(n,q,T);if(n===atual)o=b}chips.scrollLeft=x;if(o)chips.scrollTo({left:o.offsetLeft-(chips.clientWidth-o.offsetWidth)/2,behavior:'smooth'});
 trilho();prato(atual==='Todos'?V.length:V.filter(p=>p.cat===atual).length)}
function semNada(){const d=document.createElement('div');d.className='vazio';d.append('Nenhum produto com esses filtros nesta loja.');const g=document.createElement('div'),k=document.createElement('button');k.className='chip';k.textContent='Limpar filtros';k.onclick=limpa;g.append(k);d.append(g);return d}
addEventListener('resize',trilho);
