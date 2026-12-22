window.w=(ms=window.PASSO||200)=>new Promise(r=>setTimeout(r,ms));
window.tap=async e=>{ if(typeof e==='string') e=document.querySelector(e); if(!e) throw new Error('sem alvo'); e.click(); await w(); };
window.setv=(id,v)=>{ const i=document.querySelector(id); i.value=v; i.dispatchEvent(new Event('input',{bubbles:true})); };
window.btn=re=>[...document.querySelectorAll('#app button, [role=dialog] button')].find(b=>b.checkVisibility()&&re.test(b.textContent.trim()));
window.desc=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):'')+(e.textContent.trim()?' "'+e.textContent.trim().replace(/\s+/g,' ').slice(0,24)+'"':'');
window.audit=nome=>{ const vw=document.documentElement.clientWidth; const probs=[]; const fora=new Set(); const grande=parseFloat(getComputedStyle(document.documentElement).fontSize)>20; /* letra a 150 %: tabela de dados pode rolar dentro da caixa dela */
  for (const e of [...document.querySelectorAll('#app *, #modalRoot *, #topbar *')].filter(e=>e.checkVisibility() && !(e.closest('svg') && e.tagName.toLowerCase()!=='svg'))){ const b=e.getBoundingClientRect(); if(!b.width) continue;
    if(!e.closest('.tscroll') && (b.right>vw+1||b.left<-1)) fora.add(e);
    if(e.matches('.tscroll, .modal .box') && e.scrollWidth>e.clientWidth+1 && !(grande && e.matches('.tscroll'))) probs.push('rola de lado: '+desc(e)); }
  [...fora].filter(e=>!fora.has(e.parentElement)).forEach(e=>probs.push('fora: '+desc(e)));
  /* texto que não cabe: reticências e placeholder maior que o campo */
  for (const e of document.querySelectorAll('#app *, #modalRoot *')){ if(!e.checkVisibility()||e.closest('.sr-only')) continue; const c=getComputedStyle(e);
    if(c.textOverflow==='ellipsis'&&e.scrollWidth>e.clientWidth+1) probs.push('cortado: '+desc(e));
    if(e.tagName==='INPUT'&&e.placeholder&&!e.value){ const k=(window._cv||(window._cv=document.createElement('canvas').getContext('2d'))); k.font=c.fontWeight+' '+c.fontSize+' '+c.fontFamily; if(k.measureText(e.placeholder).width>e.clientWidth-parseFloat(c.paddingLeft)-parseFloat(c.paddingRight)+1) probs.push('placeholder cortado: '+e.placeholder); } }
  /* alvo de toque: 52 px de altura (44 para o que fica dentro de uma linha de campo ou aviso) e 44 de largura; o rótulo conta como alvo do que marca */
  const raiz=document.querySelector('.modal .box')||document.body;
  for (const e of raiz.querySelectorAll('button,a[href],input:not([type=hidden]),select,textarea,summary,[role=radio]')){ if(!e.checkVisibility()||e.closest('.sr-only')||e.matches('.sr-only')) continue;
    const a=e.matches('input[type=checkbox],input[type=radio]')&&e.closest('label')||e, b=a.getBoundingClientRect(); if(!b.width) continue; if(b.height<(e.closest('.toast,.chip')?44:51.5)||b.width<43.5) probs.push('alvo pequeno '+Math.round(b.width)+'×'+Math.round(b.height)+': '+desc(e)); }
  /* linha de leitura: texto corrido de duas linhas ou mais não passa de 90 letras por linha */
  for (const e of raiz.querySelectorAll('p,li,dd,small,span,div,figcaption')){ if(!e.checkVisibility()||e.closest('.sr-only,table,button,.faixa')) continue; const n=[...e.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim().length>100)[0]; if(!n) continue;
    const g=document.createRange(); g.selectNodeContents(n); const ys=new Set([...g.getClientRects()].map(r=>Math.round(r.top))), k=n.textContent.trim().length/ys.size; if(k>90) probs.push('linha longa ('+Math.round(k)+' letras): '+desc(e)); }
  /* palavra partida no meio: coluna estreita demais (termo de até 20 letras; código e nome de arquivo longos podem quebrar) */
  const cam=document.createTreeWalker(raiz,NodeFilter.SHOW_TEXT); for(let n=cam.nextNode();n;n=cam.nextNode()){ const e=n.parentElement; if(!n.data.trim()||!e.checkVisibility()||e.closest('.sr-only,svg,option,textarea')) continue; const g=document.createRange(); g.selectNodeContents(n); if(new Set([...g.getClientRects()].map(r=>Math.round(r.top))).size<2) continue;
    for(const m of n.data.matchAll(/[\p{L}\d]{2,20}/gu)){ g.setStart(n,m.index); g.setEnd(n,m.index+m[0].length); if(new Set([...g.getClientRects()].filter(r=>r.width>0).map(r=>Math.round(r.top))).size>1){ probs.push('palavra partida: '+m[0]+' em '+desc(e)); break; } } }
  /* lista de opções: o texto escolhido cabe no campo */
  for (const e of raiz.querySelectorAll('select')){ if(!e.checkVisibility()||!e.selectedOptions[0]) continue; const c=getComputedStyle(e), k=(window._cv||(window._cv=document.createElement('canvas').getContext('2d'))); k.font=c.fontWeight+' '+c.fontSize+' '+c.fontFamily; const t=e.selectedOptions[0].textContent.trim(); if(k.measureText(t).width>e.clientWidth-parseFloat(c.paddingLeft)-parseFloat(c.paddingRight)+1) probs.push('opção cortada: '+t); }
  const bx=document.querySelector('.modal .box'); if(bx){ const bs=[...bx.querySelectorAll('.actions:last-child button, .acts-fixas button, .actions-2 button')].filter(b=>b.checkVisibility()); const lb=bs[bs.length-1]; const r=lb&&lb.getBoundingClientRect(), rb=bx.getBoundingClientRect(); if(!lb||r.bottom>rb.bottom+1||r.top<rb.top) probs.push('ação da janela fora: '+(lb?lb.textContent.trim():'?')); if(bx.scrollTop>4&&!window.rolei) probs.push('janela abriu rolada '+Math.round(bx.scrollTop)+' px'); }
  const dw=document.documentElement.scrollWidth; return nome+': '+(dw>vw?'PÁGINA '+dw+'/'+vw+' · ':'')+(probs.length?[...new Set(probs)].slice(0,6).join(' | '):'ok'); };
window.limpar=()=>Object.keys(localStorage).filter(k=>/^triangulo_/.test(k)).forEach(k=>localStorage.removeItem(k));
window.put=async (nome, alvo, onde='draft')=>{ const b=await (await fetch('/logs/'+encodeURIComponent(nome))).blob(); const dt=new DataTransfer(); dt.items.add(new File([b], nome)); const i=document.querySelector('[data-alogfile="'+alvo+'"][data-alvo="'+onde+'"]'); i.files=dt.files; i.dispatchEvent(new Event('change',{bubbles:true})); await w(700); };
window.prox=()=>[...document.querySelectorAll('[data-act="ficha-passo"]')].filter(e=>e.checkVisibility()&&!/Voltar/.test(e.textContent))[0];
