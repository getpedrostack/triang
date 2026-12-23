"""O que fica preso na tela (barra do app em cima, barra de ações embaixo) nunca esconde o que se usa.

recusa: "Travar" recusado, em celular em pé e deitado, com letra normal e ampliada: a recusa e o "Ir para…" aparecem inteiros, a barra não toma a
tela, nenhum campo fica escondido atrás dela ao andar com o Tab, e "Ir para…" para com o campo à vista.
girar: virar o aparelho não tira a pessoa do ponto da página em que estava.
avisos: o aviso passageiro fica no pé da tela e não cobre a barra de ações, o relógio nem o título, em pé, deitado e no computador.
"""
import asyncio
from acesso import FOCO

BARRA = """()=>{ const b=document.querySelector('.acts-fixas'), r=b.getBoundingClientRect(), presa=getComputedStyle(b).position==='sticky', dentro=e=>{ if(!e) return false; const q=e.getBoundingClientRect(); return q.top>=-1&&q.bottom<=innerHeight+1&&q.height>0; };
  const cobre=[...document.querySelectorAll('.cab h1,.cab .lead,.cab .volta,.clock')].filter(e=>e.checkVisibility()).filter(e=>{ const q=e.getBoundingClientRect(); return presa&&scrollY<2&&q.bottom>r.top+1&&q.top<r.bottom&&q.left<r.right&&q.right>r.left&&r.width<innerWidth*.6; }).map(e=>e.className||e.tagName);
  return { presa, porcento:Math.round(r.height/innerHeight*100), lado:r.width<innerWidth*.6, cobre, recusa:dentro(document.querySelector('#setupErr')), ir:dentro(document.querySelector('[data-act="ir-falta"]')), acao:dentro(document.querySelector('#btnTravar')) }; }"""
# o campo a que "Ir para…" levou: com foco e livre das duas barras
CHEGOU = """()=>{ const e=document.activeElement, q=(e.closest('label')||e).getBoundingClientRect(), fixa=s=>{ const b=document.querySelector(s); if(!b||getComputedStyle(b).position!=='sticky') return null; const r=b.getBoundingClientRect(); return r.left<q.right&&r.right>q.left?r:null; }, t=fixa('#topbar'), b=fixa('.acts-fixas');
  const de=Math.max(0,t?t.bottom:0), ate=Math.min(innerHeight,b?b.top:innerHeight); return { quem:e.id||e.getAttribute('data-bench')&&'lembrete'||e.tagName, livre:q.top>=de-1&&q.top<ate-8&&(q.bottom<=ate+1||q.height>ate-de) }; }"""

async def recusa(nav, url, Tela, tams=((390, 844, None), (360, 800, 32), (390, 844, 32), (360, 640, 32), (320, 568, 24), (844, 390, None), (740, 360, None), (667, 375, None), (640, 360, None), (844, 390, 24), (768, 1024, 32))):
    async def um(l, a, fonte):
        async with Tela(nav, url, l, a) as t:
            t.fonte = fonte; onde = '%d×%d%s: ' % (l, a, ' letra a %d %%' % (fonte / .16) if fonte else ''); await t.abre()
            await t.js("(async()=>{ await tap('[data-act=\"nova\"]'); await tap(btn(/^Preparador dedicado/)); scrollTo(0,0); await tap('#btnTravar'); await w(400); })()"); m = await t.js(BARRA)
            t.ok(onde + 'a recusa aparece inteira, com o caminho e a ação', m['recusa'] and m['ir'] and (m['acao'] or not m['presa']), m)
            t.ok(onde + 'a barra deixa a tela para o conteúdo', not m['presa'] or (not m['cobre'] if m['lado'] else m['porcento'] <= 45), m)
            # Tab por toda a configuração, com a recusa na barra
            await t.js("()=>{ scrollTo(0,0); const h=document.querySelector('#app h1'); h.setAttribute('tabindex','-1'); h.focus({preventScroll:true}); }"); ruins, n = [], 0
            for _ in range(70):
                await t.pg.keyboard.press('Tab'); f = await t.js(FOCO)
                if not f: break
                n += 1
                if f['coberto'] or f['fora']: ruins.append(f['nome'])
            t.ok(onde + 'nenhum campo escondido em %d paradas de Tab' % n, n > 15 and not ruins, '%d: %s' % (len(ruins), ruins[:6]))
            # "Ir para…", de recusa em recusa, até não faltar nada
            foi, mal = [], []
            for conserta in ("setv('#fA','OCR 901')", "setv('#fB','OCR 902')", "setv('#fObjetivo','mais doçura')", "setv('#fAval','Ana')", "setv('#fPreparador','Bruno')", ''):
                await t.js("async()=>{ if(!document.querySelector('[data-act=\"ir-falta\"]')) await tap('#btnTravar'); await tap('[data-act=\"ir-falta\"]'); await w(500); }"); c = await t.js(CHEGOU); foi.append(c['quem'])
                if not c['livre']: mal.append(c['quem'])
                if conserta: await t.js("async()=>{ %s; await w(60); }" % conserta)
            t.ok(onde + '"Ir para…" para com o campo à vista', len(set(foi)) == 6 and not mal, [foi, mal]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return sum(await asyncio.gather(*[um(*x) for x in tams]), [])

async def tamanho(t, l, a):
    """Outro tamanho de tela, e a espera do quadro que leva a notícia à página: com o computador ocupado ele demora mais do que qualquer tempo fixo."""
    await t.pg.set_viewport_size({'width': l, 'height': a}); await t.js("a=>new Promise(r=>{ let n=0; const f=()=>innerHeight===a||++n>300?requestAnimationFrame(()=>requestAnimationFrame(r)):requestAnimationFrame(f); f(); })", a)

async def girar(nav, url, Tela):
    """Deitar e pôr em pé o celular no meio de uma ficha e do relatório: o que estava no meio da tela continua nela. E escrever com o aparelho deitado,
    em navegador que encolhe a página quando o teclado abre: a barra de ações sai da frente do campo e volta quando ele fecha."""
    async def escrever(fonte):
        async with Tela(nav, url, 844, 390) as t:
            t.fonte = fonte; await t.abre(); await t.js("tap('[data-act=\"nova\"]')"); onde = 'deitado%s: ' % (', letra a %d %%' % (fonte / .16) if fonte else '')
            le = "()=>{ const b=document.querySelector('#app .acts-fixas'), f=document.querySelector('#fObjetivo'); f.focus(); f.scrollIntoView({block:'nearest'}); const r=f.getBoundingClientRect(), k=b.getBoundingClientRect(); return {barra:getComputedStyle(b).position, livre:r.top>=0&&r.bottom<=innerHeight+1&&!(k.top<r.bottom&&k.bottom>r.top&&k.left<r.right&&k.right>r.left)}; }"; m = []
            for a in (390, 190, 390):
                await tamanho(t, 844, a); m.append(await t.js(le))
            t.ok(onde + 'a barra fica presa, sai com o teclado aberto e volta quando ele fecha', [x['barra'] for x in m] == ['sticky', 'static', 'sticky'], m); t.ok(onde + 'o campo em que se escreve fica livre', all(x['livre'] for x in m), m); return t.saida
    async with Tela(nav, url, 390, 844) as t:
        await t.abre(); await t.roda('cenario_ab_prev.js'); alvo = "()=>{ const h=[...document.querySelectorAll('#app h2,#app h3,#app summary')].filter(e=>e.checkVisibility()); const e=window.marca||(window.marca=h[Math.floor(h.length/2)]); const r=e.getBoundingClientRect(); return [Math.round(r.top), innerHeight, Math.round(scrollY)]; }"
        await t.js("()=>{ document.querySelectorAll('#app details').forEach(d=>d.open=true); }"); await t.js(alvo); await t.js("()=>window.marca.scrollIntoView({block:'start'})"); await t.pg.wait_for_timeout(150); passos = [await t.js(alvo)]
        for l, a in ((844, 390), (390, 844)):
            await tamanho(t, l, a); passos.append(await t.js(alvo))
        t.ok('virar o celular não tira a pessoa do lugar', all(-40 <= y <= h for y, h, _ in passos), passos); t.ok('console sem erros', not t.erros, t.erros); return t.saida + await escrever(None) + await escrever(24)

AVISO = """()=>{ const q=s=>{ const e=[...document.querySelectorAll(s)].find(e=>e.checkVisibility()); return e?e.getBoundingClientRect():null; }, t=q('.toast'); if(!t) return {}; const toca=r=>!!r&&r.left<t.right&&r.right>t.left&&r.top<t.bottom&&r.bottom>t.top, b=q('.acts-fixas'), presa=b&&getComputedStyle(document.querySelector('#app .acts-fixas')).position==='sticky';
  const embaixo=b&&presa&&b.left<t.right&&b.right>t.left&&b.top>=t.bottom-1; return { cobre:[['barra de ações',presa&&b],['relógio',q('.clock')],['título',q('.cab h1')],['barra do topo',q('#topbar')]].filter(x=>toca(x[1])).map(x=>x[0]), folga:Math.round((embaixo?b.top:innerHeight)-t.bottom), caixa:[t.left,t.top,t.right,t.bottom].map(Math.round), dentro:t.left>=0&&t.right<=innerWidth }; }"""
async def avisos(nav, url, Tela, tams=((390, 844, None), (390, 844, 32), (320, 568, None), (844, 390, None), (740, 360, None), (667, 375, None), (768, 1024, None), (1024, 768, None), (1300, 520, None), (1440, 900, None))):
    import toques
    async def um(l, a, fonte):
        async with Tela(nav, url, l, a) as t:
            t.fonte = fonte; onde = '%d×%d%s: ' % (l, a, ' letra a %d %%' % (fonte / .16) if fonte else ''); await t.abre(); await t.js(toques.PREPARA)
            await t.js("(async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnDescAgua'); await tap('#btnDescMontado'); await tap('#btnLivreOk'); await tap(prox()); await tap(prox()); setv('#descLivre','um termo comprido de se ler'); await tap('#btnDescLivre'); scrollTo(0,0); await tap('[data-act=\"rm-desc\"]'); scrollTo(0,0); await w(300); })()")
            # com a letra a 200 % o relógio rola com a página e pode estar em qualquer altura dela
            m = await t.js(AVISO); t.ok(onde + 'o aviso fica no pé da tela, sem cobrir a ação, o relógio nem o título', [x for x in m.get('cobre', ['?']) if not (fonte and x == 'relógio')] == [] and m['dentro'] and 0 <= m['folga'] <= 40, m); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return sum(await asyncio.gather(*[um(*x) for x in tams]), [])
