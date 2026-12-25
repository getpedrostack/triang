"""O relatório no papel (A4 com margem de 14 mm = 688 px úteis). O que a tela não mostra: texto sobre texto, coluna além da folha e
tabela que perde o cabeçalho na folha seguinte (só um <thead> se repete)."""
MEDE = r"""async()=>{ window.dispatchEvent(new Event('beforeprint')); await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))); const p=[], app=document.querySelector('#app'), larg=document.documentElement.clientWidth, cx=[];
  const g=document.createRange(), w=document.createTreeWalker(app,NodeFilter.SHOW_TEXT); for(let n;(n=w.nextNode());){ const e=n.parentElement; if(!n.data.trim()||e.closest('.sr-only,option,textarea')||!e.checkVisibility({visibilityProperty:true})) continue; g.selectNodeContents(n); for(const r of g.getClientRects()) if(r.width>1) cx.push([r,n.data.trim().slice(0,24)]); }
  for(const e of app.querySelectorAll('.escudo')) if(e.checkVisibility()) cx.push([e.getBoundingClientRect(),'escudo da marca']);
  cx.sort((a,b)=>a[0].top-b[0].top); for(let i=0;i<cx.length;i++) for(let j=i+1;j<cx.length&&cx[j][0].top<cx[i][0].bottom-3;j++){ const a=cx[i][0], b=cx[j][0]; if(Math.min(a.right,b.right)-Math.max(a.left,b.left)>2) p.push('"'+cx[i][1]+'" sobre "'+cx[j][1]+'"'); }
  for(const [r,x] of cx) if(r.right>larg+1||r.left<-1) p.push('além da folha: "'+x+'"');
  for(const t of app.querySelectorAll('table')) if(t.checkVisibility()&&t.rows.length>1&&[...t.rows[0].cells].every(c=>c.tagName==='TH')&&!t.tHead) p.push('cabeçalho que não se repete: '+t.rows[0].textContent.slice(0,30));
  window.dispatchEvent(new Event('afterprint')); return [cx.length, [...new Set(p)]]; }"""

async def papel(nav, url, Tela):
    async with Tela(nav, url, 768, 1024) as t:
        folhas = []
        async def ver(_, nome):
            if not nome.startswith(('relatório', 'demonstração')): return
            await t.pg.emulate_media(media='print'); await t.pg.set_viewport_size({'width': 688, 'height': 971}); n, p = await t.js(MEDE); folhas.append(nome)
            await t.pg.emulate_media(media='screen'); await t.pg.set_viewport_size({'width': 768, 'height': 1024}); t.ok('%s no papel: %d trechos de texto' % (nome, n), n > 60 and not p, ' · '.join(p[:8]))
        await t.ctx.expose_binding('ver', ver); await t.abre(); await t.js("()=>{ window.audit=async n=>{ await window.ver(n); return n+': ok'; }; }"); await t.roda('walk.js')
        t.ok('os cinco relatórios foram ao papel', len(folhas) == 5, folhas); t.ok('console sem erros', not t.erros, t.erros); return t.saida
