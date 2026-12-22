/* problemas de semântica da tela atual (lista de textos; vazia = nenhum). Usado por testes/acesso.py */
()=>{ const P=[], vis=e=>e.checkVisibility({checkVisibilityCSS:true}), q=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/)[0]:'')+' "'+(e.textContent||'').trim().replace(/\s+/g,' ').slice(0,30)+'"';
  const raiz=document.querySelector('.modal')||document.body;
  const texto=e=>{ let s=''; const f=n=>{ if(n.nodeType===3){ s+=n.textContent; return; } if(n.nodeType!==1||n.getAttribute('aria-hidden')==='true') return; if(n.getAttribute('aria-label')){ s+=n.getAttribute('aria-label'); return; } n.childNodes.forEach(f); }; f(e); return s.trim(); };
  const nome=e=>{ const l=e.getAttribute('aria-labelledby'); if(l) return l.split(/\s+/).map(i=>(document.getElementById(i)||{}).textContent||'').join(' ').trim(); if(e.getAttribute('aria-label')) return e.getAttribute('aria-label').trim(); if(e.labels&&e.labels.length) return [...e.labels].map(texto).join(' ').trim(); return /^(input|select|textarea)$/i.test(e.tagName)?'':texto(e); };
  /* tudo o que se opera tem nome, e todo grupo diz de quê */
  for(const e of raiz.querySelectorAll('button,a[href],input:not([type=hidden]):not([type=file]),select,textarea,summary,[role=radio],[role=button],[role=radiogroup],[role=group],[role=dialog]')){ if(!vis(e)) continue; if(e.matches('[role=group]')&&!e.getAttribute('aria-label')&&!e.getAttribute('aria-labelledby')){ P.push('grupo sem nome: '+q(e)); continue; } if(!nome(e)) P.push('sem nome: '+q(e)); }
  /* ligações entre elementos */
  const ids={}; document.querySelectorAll('[id]').forEach(e=>{ ids[e.id]=(ids[e.id]||0)+1; }); Object.entries(ids).filter(x=>x[1]>1).forEach(x=>P.push('id repetido: '+x[0]));
  document.querySelectorAll('[for]').forEach(e=>{ if(!document.getElementById(e.htmlFor)) P.push('rótulo solto: '+q(e)+' for='+e.htmlFor); });
  for(const a of ['aria-describedby','aria-labelledby','aria-controls']) document.querySelectorAll('['+a+']').forEach(e=>e.getAttribute(a).split(/\s+/).filter(Boolean).forEach(i=>{ if(!document.getElementById(i)) P.push(a+' sem alvo: '+i); }));
  /* estrutura: um h1, sem pular nível; listas e tabelas bem formadas */
  const hs=[...document.querySelectorAll('#app h1,#app h2,#app h3,#app h4,#app h5')].filter(vis); let ant=0; hs.forEach(h=>{ const n=+h.tagName[1]; if(n>ant+1) P.push('título pula nível: h'+ant+' → '+q(h)); ant=n; }); const h1=hs.filter(h=>h.tagName==='H1').length; if(h1!==1) P.push('h1: '+h1);
  document.querySelectorAll('#app [aria-hidden=true] button,#app [aria-hidden=true] a,#app [aria-hidden=true] input').forEach(e=>P.push('foco dentro do que está escondido: '+q(e)));
  document.querySelectorAll('#app ul,#app ol').forEach(l=>{ if([...l.children].some(c=>c.tagName!=='LI')) P.push('lista com filho que não é item: '+q(l)); }); document.querySelectorAll('#app dl').forEach(l=>{ if([...l.children].some(c=>!/^(DT|DD|DIV)$/.test(c.tagName))) P.push('dl com filho errado: '+q(l)); });
  document.querySelectorAll('#app table').forEach(t=>{ if(!t.querySelector('th')) P.push('tabela sem cabeçalho: '+q(t)); });
  document.querySelectorAll('img').forEach(i=>{ if(!i.hasAttribute('alt')) P.push('imagem sem alt'); }); document.querySelectorAll('svg').forEach(i=>{ if(vis(i)&&!i.closest('[aria-hidden=true]')&&!i.getAttribute('aria-label')&&i.getAttribute('role')!=='presentation') P.push('svg sem nome: '+q(i.parentElement)); });
  /* WCAG 2.5.3: o nome acessível contém o texto que se vê */
  const norm=s=>s.toLowerCase().normalize('NFD').replace(/[^a-z0-9]+/g,' ').trim(), visto=e=>{ let s=''; const f=n=>{ if(n.nodeType===3){ s+=' '+n.textContent; return; } if(n.nodeType!==1||n.getAttribute('aria-hidden')==='true'||n.matches('svg,.sr-only')||!vis(n)) return; n.childNodes.forEach(f); }; f(e); return norm(s); };
  for(const e of raiz.querySelectorAll('button[aria-label],a[aria-label],summary[aria-label],[role=radio][aria-label]')){ if(!vis(e)) continue; const v=visto(e), n=norm(e.getAttribute('aria-label')); if(v&&!n.includes(v)) P.push('nome não contém o texto visto: "'+v+'" em "'+n+'"'); }
  return [...new Set(P)]; }
