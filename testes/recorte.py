"""Recorte da câmera, cantos arredondados e a barra do sistema (env(safe-area-inset-*)): nenhum texto nem controle embaixo deles.

recorte: as 55 telas com as áreas de um iPhone de recorte, em pé e deitado. O que fica preso na tela (barras, janela, aviso) respeita os quatro lados; o que rola, os dois lados e o fim da
página. As áreas são impostas ao navegador do teste (Emulation.setSafeAreaInsetsOverride); não é um iPhone. Até a v2.27, deitado, o aviso passageiro ficava sob o recorte da direita.
"""
import asyncio
from rodar import TELAS

APARELHOS = {'em pé': (390, 844, {'top': 47, 'right': 0, 'bottom': 34, 'left': 0}), 'deitado': (844, 390, {'top': 0, 'right': 47, 'bottom': 21, 'left': 47})}
VE = r"""R=>{ const orig=window.audit; window.sob=[]; window.avisos=0;
  const nome=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+' "'+(e.textContent.trim()||e.placeholder||'').replace(/\s+/g,' ').slice(0,26)+'"', pega=(n,fim)=>{ const vw=document.documentElement.clientWidth, vh=innerHeight, raiz=document.querySelector('.modal .box'), L=new Set(); if(document.querySelector('.toast')) window.avisos++;
    const preso=e=>e.closest('#topbar,.acts-fixas:not(.solta),#toastRoot,.box > :is(.actions,.actions-2):last-child');   /* o resto rola, também dentro da janela */
    for(const e of document.querySelectorAll('#topbar *,#app *,#modalRoot *,#toastRoot *')){ if(!e.checkVisibility({visibilityProperty:true})||e.closest('.sr-only')||(raiz&&!raiz.contains(e)&&!e.closest('#toastRoot'))) continue; const ctl=e.matches('button,a[href],input:not([type=hidden]),select,textarea,summary,svg,.toast'), letras=[...e.childNodes].filter(x=>x.nodeType===3&&x.data.trim()); if(!ctl&&!letras.length) continue;
      const g=document.createRange(), caixa=e.matches('input,select,textarea,svg,.toast')||ctl&&getComputedStyle(e).backgroundColor!=='rgba(0, 0, 0, 0)';
      const rs=(caixa?[e.getBoundingClientRect()]:letras.flatMap(x=>{ g.selectNodeContents(x); return [...g.getClientRects()]; })).filter(r=>r.width>1&&r.height>1&&r.bottom>0&&r.top<vh).filter(r=>{ const a=document.elementFromPoint(Math.min(vw-1,Math.max(0,r.left+r.width/2)),Math.min(vh-1,Math.max(0,r.top+r.height/2))); return a&&(a===e||e.contains(a)||a.contains(e)); });
      if(rs.some(r=>r.left<R.left-.5)) L.add('esquerda: '+nome(e)); if(rs.some(r=>r.right>vw-R.right+.5)) L.add('direita: '+nome(e)); if((preso(e)||fim)&&rs.some(r=>r.bottom>vh-R.bottom+.5)) L.add('embaixo: '+nome(e)); if(R.top&&preso(e)&&rs.some(r=>r.top<R.top-.5)) L.add('em cima: '+nome(e)); }
    L.forEach(x=>window.sob.push(n+' · '+x)); };
  window.audit=async n=>{ await Promise.all(document.getAnimations().map(x=>x.finished.catch(()=>0))); const r=orig(n), y=scrollY; if(document.querySelector('.modal')) pega(n,false); else { scrollTo(0,0); await w(30); pega(n,false); scrollTo(0,1e6); await w(50); pega(n,true); scrollTo(0,y); await w(30); } return r; }; }"""


async def recorte(nav, url, Tela):
    async def um(nome, l, a, areas):
        async with Tela(nav, url, l, a) as t:
            cdp = await t.ctx.new_cdp_session(t.pg); await cdp.send('Emulation.setSafeAreaInsetsOverride', {'insets': {**areas, **{k + 'Max': v for k, v in areas.items()}}}); await t.abre(); lidas = await t.js("()=>{ const e=document.createElement('i'); e.style.cssText='position:fixed;padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)'; document.body.append(e); const c=getComputedStyle(e), r=['Top','Right','Bottom','Left'].map(k=>parseFloat(c['padding'+k])); e.remove(); return r; }")
            t.ok(nome + ': as áreas do aparelho valem no navegador do teste', lidas == [areas[k] for k in ('top', 'right', 'bottom', 'left')], lidas); await t.js(VE, areas); r = await t.roda('walk.js'); sob = await t.js('window.sob')
            await t.js("async()=>{ await tap('[data-act=\"home\"]'); const s=[...document.querySelectorAll('.modal button')].find(b=>/^Descartar/.test(b.textContent)); if(s) await tap(s); await tap('[data-act=\"nova\"]'); const x=document.querySelector('#fAval'); setv('#fAval','Zeca'); await tap('#btnAddAval'); setv('#fAval','Zeca'); await tap('#btnAddAval'); await w(260); await audit('aviso na configuração'); }")
            sob = await t.js('window.sob'); t.ok(nome + ': nada sob o recorte, os cantos nem a barra do sistema, nas %d telas e no aviso' % len(TELAS), not sob and str(len(TELAS)) in ' '.join(r) and await t.js('window.avisos>0'), [len(sob), sob[:6], r[:1]]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return sum(await asyncio.gather(*[um(n, *v) for n, v in APARELHOS.items()]), [])
