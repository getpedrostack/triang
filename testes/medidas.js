// Medidas de desenho da tela atual, só do que está visível: eixos à esquerda, fontes, raios, contraste e alvos de toque.
window.medidas=()=>{
  const vw=document.documentElement.clientWidth, R={}, vis=e=>e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true}), raiz=document.querySelector('.modal .box')||document.querySelector('#app');
  const els=[...raiz.querySelectorAll('*')].filter(e=>vis(e)&&!e.closest('svg')&&!e.closest('.sr-only'));
  const px=v=>Math.round(parseFloat(v)*10)/10, conta=(o,k)=>{o[k]=(o[k]||0)+1;};
  /* texto próprio do elemento (não o dos filhos) */
  const proprio=e=>[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
  const textos=els.filter(proprio), fs={}, fw={}, raio={}, eixo={};
  textos.forEach(e=>{const c=getComputedStyle(e); conta(fs,px(c.fontSize)); conta(fw,c.fontWeight);});
  els.forEach(e=>{const c=getComputedStyle(e), r=px(c.borderTopLeftRadius); if(r>0&&(c.borderTopWidth!=='0px'||(c.backgroundColor!=='rgba(0, 0, 0, 0)'))) conta(raio,/%/.test(c.borderTopLeftRadius)||r>=Math.min(e.offsetWidth,e.offsetHeight)/2-1?'círculo':r);});
  /* eixo esquerdo de cada bloco de texto alinhado à esquerda: onde a primeira letra começa */
  textos.forEach(e=>{const c=getComputedStyle(e); if(/center|right|end/.test(c.textAlign)||e.closest('button,.cup,.mapcell,td.num,th.num')) return; const n=[...e.childNodes].find(n=>n.nodeType===3&&n.textContent.trim()), g=document.createRange(); g.selectNodeContents(n); const b=g.getClientRects()[0]; if(b&&b.width) conta(eixo,Math.round(b.left));});
  /* onde as linhas começam: o eixo só do que não tem nada antes, na mesma linha (o segundo item de uma fila não é um eixo novo) */
  const inicio={}, antes=e=>{for(let x=e;x&&x!==raiz;x=x.parentElement){const r=x.getBoundingClientRect(); for(let s=x.previousElementSibling;s;s=s.previousElementSibling){if(!vis(s)) continue; const q=s.getBoundingClientRect(); if(q.width&&q.height&&q.right<=r.left+1&&q.top<r.bottom-2&&q.bottom>r.top+2) return true;}} return false;};
  textos.forEach(e=>{const c=getComputedStyle(e); if(/center|right|end/.test(c.textAlign)||e.closest('button,.cup,.mapcell,.am,.mk,td.num,th.num')||antes(e)) return; const n=[...e.childNodes].find(n=>n.nodeType===3&&n.textContent.trim()), g=document.createRange(); g.selectNodeContents(n); const b=g.getClientRects()[0]; if(b&&b.width&&n===e.firstChild) conta(inicio,Math.round(b.left));});
  /* contraste do texto sobre o fundo real (compõe as camadas com transparência) */
  const cor=s=>{const m=s.match(/[\d.]+/g).map(Number); return {r:m[0],g:m[1],b:m[2],a:m.length>3?m[3]:1};}, lum=c=>{const f=x=>{x/=255; return x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4);}; return .2126*f(c.r)+.7152*f(c.g)+.0722*f(c.b);};
  const fundo=e=>{const p=[]; for(let x=e;x;x=x.parentElement){const c=cor(getComputedStyle(x).backgroundColor); if(c.a>0) p.push(c); if(c.a>=1) break;} let b={r:255,g:255,b:255}; if(p.length&&p[p.length-1].a>=1) b=p.pop(); p.reverse().forEach(c=>{b={r:c.r*c.a+b.r*(1-c.a),g:c.g*c.a+b.g*(1-c.a),b:c.b*c.a+b.b*(1-c.a)};}); return b;};
  const baixo=[]; textos.forEach(e=>{const c=getComputedStyle(e), b=fundo(e), f=cor(c.color), o=[...(function*(){for(let x=e;x;x=x.parentElement) yield parseFloat(getComputedStyle(x).opacity);})()].reduce((a,x)=>a*x,1), a=f.a*o, t={r:f.r*a+b.r*(1-a),g:f.g*a+b.g*(1-a),b:f.b*a+b.b*(1-a)}, l1=lum(t), l2=lum(b), k=(Math.max(l1,l2)+.05)/(Math.min(l1,l2)+.05), g=parseFloat(c.fontSize)>=24||(parseFloat(c.fontSize)>=18.66&&+c.fontWeight>=700); if(k<(g?3:4.5)&&!e.closest(':disabled')) baixo.push(k.toFixed(2)+' '+desc(e));});
  /* alvos de toque: botão, campo, resumo de details, item com data-act */
  const alvos=[...raiz.querySelectorAll('button,a[href],input:not([type=hidden]),select,textarea,summary,[role=radio]')].filter(e=>vis(e)&&!e.matches('.sr-only')&&!(e.matches('input[type=checkbox],input[type=radio]')&&e.closest('label'))), peq=alvos.filter(e=>{const b=e.getBoundingClientRect(); return b.width<44||b.height<44;}).map(e=>{const b=e.getBoundingClientRect(); return Math.round(b.width)+'x'+Math.round(b.height)+' '+desc(e);});
  return {fs,fw,raio,eixo,inicio,contraste:baixo,alvosPequenos:peq,altura:document.documentElement.scrollHeight,vw,bordas:els.filter(e=>{const c=getComputedStyle(e);return ['Top','Right','Bottom','Left'].filter(l=>parseFloat(c['border'+l+'Width'])>0&&cor(c['border'+l+'Color']).a>0).length===4;}).length,textos:textos.length};
};
