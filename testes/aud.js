window.w=(ms=window.PASSO||200)=>new Promise(r=>setTimeout(r,ms));
window.tap=async e=>{ if(typeof e==='string') e=document.querySelector(e); if(!e) throw new Error('sem alvo'); e.click(); await w(); };
window.setv=(id,v)=>{ const i=document.querySelector(id); i.value=v; i.dispatchEvent(new Event('input',{bubbles:true})); };
window.btn=re=>[...document.querySelectorAll('#app button, [role=dialog] button')].find(b=>b.checkVisibility()&&re.test(b.textContent.trim()));
window.desc=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):'')+(e.textContent.trim()?' "'+e.textContent.trim().replace(/\s+/g,' ').slice(0,24)+'"':'');
window.audit=nome=>{ const vw=document.documentElement.clientWidth; const probs=[]; const fora=new Set();
  for (const e of [...document.querySelectorAll('#app *, #modalRoot *, #topbar *')].filter(e=>e.checkVisibility() && !(e.closest('svg') && e.tagName.toLowerCase()!=='svg'))){ const b=e.getBoundingClientRect(); if(!b.width) continue;
    if(!e.closest('.tscroll') && (b.right>vw+1||b.left<-1)) fora.add(e);
    if(e.matches('.tscroll, .modal .box') && e.scrollWidth>e.clientWidth+1) probs.push('rola de lado: '+desc(e)); }
  [...fora].filter(e=>!fora.has(e.parentElement)).forEach(e=>probs.push('fora: '+desc(e)));
  const bx=document.querySelector('.modal .box'); if(bx){ const bs=[...bx.querySelectorAll('.actions:last-child button, .acts-fixas button, .actions-2 button')].filter(b=>b.checkVisibility()); const lb=bs[bs.length-1]; const r=lb&&lb.getBoundingClientRect(), rb=bx.getBoundingClientRect(); if(!lb||r.bottom>rb.bottom+1||r.top<rb.top) probs.push('ação da janela fora: '+(lb?lb.textContent.trim():'?')); }
  const dw=document.documentElement.scrollWidth; return nome+': '+(dw>vw?'PÁGINA '+dw+'/'+vw+' · ':'')+(probs.length?[...new Set(probs)].slice(0,6).join(' | '):'ok'); };
window.limpar=()=>Object.keys(localStorage).filter(k=>/^triangulo_/.test(k)).forEach(k=>localStorage.removeItem(k));
window.put=async (nome, alvo, onde='draft')=>{ const b=await (await fetch('/logs/'+encodeURIComponent(nome))).blob(); const dt=new DataTransfer(); dt.items.add(new File([b], nome)); const i=document.querySelector('[data-alogfile="'+alvo+'"][data-alvo="'+onde+'"]'); i.files=dt.files; i.dispatchEvent(new Event('change',{bubbles:true})); await w(700); };
window.prox=()=>[...document.querySelectorAll('[data-act="ficha-passo"]')].filter(e=>e.checkVisibility()&&!/Voltar/.test(e.textContent))[0];
