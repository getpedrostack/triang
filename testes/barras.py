"""O que fica preso na tela (barra do app em cima, barra de ações embaixo) nunca esconde o que se usa.

recusa: "Travar" recusado, em celular em pé e deitado, com letra normal e ampliada: a recusa e o "Ir para…" aparecem inteiros, a barra não toma a
tela, nenhum campo fica escondido atrás dela ao andar com o Tab, e "Ir para…" para com o campo à vista.
girar: virar o aparelho não tira a pessoa do ponto da página em que estava, bloco por bloco: no relatório e na configuração, com uma janela aberta, depois de uma escolha,
com um campo em uso e no meio de um parágrafo comprido. Até a v2.26 olhava um bloco só, que por acaso ficava à vista.
avisos: o aviso passageiro fica no pé da tela e não cobre a barra de ações, o relógio nem o título, em pé, deitado e no computador.
"""
import asyncio
from acesso import FOCO
from toques import PREPARA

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

QUADRO = "()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))"
PONTOS = "()=>{ document.querySelectorAll('#app details').forEach(d=>d.open=true); window.pontos=[...document.querySelectorAll('#app :is(h2,h3,summary,.rel-tit,label.f,p.small,li)')].filter(e=>e.checkVisibility()&&e.getBoundingClientRect().height>0); return pontos.length; }"
NO_ALTO = "i=>{ const t=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topo'))||0; scrollTo(0,scrollY+pontos[i].getBoundingClientRect().top-t-16); }"
ONDE = "i=>{ const t=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topo'))||0; const e=pontos[i].checkVisibility()?pontos[i]:pontos[i].closest('details')||pontos[i], r=e.getBoundingClientRect(); return [Math.round(r.top-t), document.documentElement.scrollHeight-innerHeight-Math.round(scrollY), r.left>innerWidth/2]; }"
EM_USO = """()=>{ const e=document.activeElement; if(!e||!e.closest('#app')) return null; const r=e.getBoundingClientRect(), s=getComputedStyle(document.documentElement), t=parseFloat(s.getPropertyValue('--topo'))||0, p=parseFloat(s.getPropertyValue('--pe'))||0;
  return {y:Math.round(r.top-t), livre:r.top>=t-1&&r.bottom<=innerHeight-p+1, quem:e.id||e.textContent.trim().slice(0,30)}; }"""

async def girar(nav, url, Tela):
    """Virar o aparelho e desvirar: o que estava no alto da tela continua nele. E escrever com o aparelho deitado,
    em navegador que encolhe a página quando o teclado abre: a barra de ações sai da frente do campo e volta quando ele fecha."""
    async def escrever(fonte):
        async with Tela(nav, url, 844, 390) as t:
            t.fonte = fonte; await t.abre(); await t.js("tap('[data-act=\"nova\"]')"); onde = 'deitado%s: ' % (', letra a %d %%' % (fonte / .16) if fonte else '')
            le = "()=>{ const b=document.querySelector('#app .acts-fixas'), f=document.querySelector('#fObjetivo'); f.focus(); f.scrollIntoView({block:'nearest'}); const r=f.getBoundingClientRect(), k=b.getBoundingClientRect(); return {barra:getComputedStyle(b).position, livre:r.top>=0&&r.bottom<=innerHeight+1&&!(k.top<r.bottom&&k.bottom>r.top&&k.left<r.right&&k.right>r.left)}; }"; m = []
            for a in (390, 190, 390):
                await tamanho(t, 844, a); m.append(await t.js(le))
            t.ok(onde + 'a barra fica presa, sai com o teclado aberto e volta quando ele fecha', [x['barra'] for x in m] == ['sticky', 'static', 'sticky'], m); t.ok(onde + 'o campo em que se escreve fica livre', all(x['livre'] for x in m), m); return t.saida
    async def vira(nome, chega, ida, salto=1, abre=None, fecha=None):
        """cada título, rótulo e parágrafo da tela posto no alto; vira o aparelho e desvira: ele continua no alto, a menos que falte página para rolar. Com abre e fecha, vira com uma janela por cima"""
        async with Tela(nav, url, *ida[0]) as t:
            await t.abre(); await t.js(PREPARA); await chega(t); n = await t.js(PONTOS); fora = []; vistos = 0
            for i in range(0, n, salto):
                await t.js(NO_ALTO, i); await t.js(QUADRO); a = await t.js(ONDE, i)
                if abs(a[0] - 16) > 2 or a[2]: continue   # o fim da página não chega ao alto da tela; e, com A e B lado a lado, só um dos dois pode continuar nele: o primeiro
                vistos += 1; m = []
                if abre: await t.js(abre); await t.js(QUADRO)
                for l, h in ida[1:]: await tamanho(t, l, h); m.append(await t.js(ONDE, i))
                if fecha: await t.js(fecha); await t.js(QUADRO); m = [await t.js(ONDE, i)]
                if any(abs(y - 16) > 40 for y, resta, _ in m if resta > 2): fora.append([i] + [x[0] for x in m])
            t.ok('%s: virar o aparelho não tira a pessoa do lugar' % nome, vistos >= 8 and not fora, '%d de %d fora: %s' % (len(fora), vistos, fora[:6])); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def meio():
        """letra a 200 %, no meio de um parágrafo mais alto que o trecho à vista: a linha que estava no alto da tela continua nele"""
        async with Tela(nav, url, 390, 844) as t:
            t.fonte = 32; await t.abre(); await t.js(PREPARA); await relatorio(t); await t.js(PONTOS); n = await t.js("()=>{ window.longos=[...document.querySelectorAll('#app p')].filter(e=>e.checkVisibility()&&e.getBoundingClientRect().height>300); return longos.length; }"); fora = []; vistos = 0
            PARTE = "i=>{ const t=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topo'))||0, r=longos[i].getBoundingClientRect(); return +((t-r.top)/r.height).toFixed(2); }"
            for i in range(0, n, max(1, n // 8)):
                await t.js("i=>{ const t=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topo'))||0, r=longos[i].getBoundingClientRect(); scrollTo(0,scrollY+r.top+r.height/2-t); }", i); await t.js(QUADRO); m = [await t.js(PARTE, i)]
                for l, h in ((844, 390), (390, 844)): await tamanho(t, l, h); m.append(await t.js(PARTE, i))
                vistos += 1
                if abs(m[1] - m[0]) > .15 or abs(m[2] - m[0]) > .02: fora.append([i] + m)
            t.ok('celular com letra a 200 %, no meio de um parágrafo comprido: virar não tira a pessoa da linha', vistos >= 5 and not fora, '%d de %d fora: %s' % (len(fora), vistos, fora[:6])); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def usa(nome, alvos, faz, altura, salto=1):
        """cada controle da configuração posto numa altura da tela e usado (tocado, ou com o cursor nele); vira: ele continua à vista, sem barra por cima; desvira: volta para onde estava"""
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(PREPARA); await nova(t); await t.js(PONTOS); n = await t.js("s=>{ window.alvos=()=>[...document.querySelectorAll(s)].filter(e=>e.checkVisibility()); return alvos().length; }", alvos); fora = []; vistos = 0
            for i in range(0, n, salto):
                await t.js("([i,a])=>{ const e=alvos()[i]; if(!e) return; const t=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topo')); scrollTo(0,scrollY+e.getBoundingClientRect().top-t-a); }", [i, altura]); await t.js(QUADRO); await t.js(faz, i); await t.js(QUADRO); a = await t.js(EM_USO)
                if not a or not a['livre']: continue
                vistos += 1; await tamanho(t, 844, 390); b = await t.js(EM_USO); await tamanho(t, 390, 844); c = await t.js(EM_USO)
                if not b['livre'] or abs(c['y'] - a['y']) > 2: fora.append([a['quem'], a['y'], b['y'], c['y']])
            t.ok('%s: vira e continua à vista, desvira e volta ao lugar' % nome, vistos >= 8 and not fora, '%d de %d fora: %s' % (len(fora), vistos, fora[:6])); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    relatorio, nova = lambda t: t.roda('cenario_ab_prev.js'), lambda t: t.js("(async()=>{ await tap('[data-act=\"nova\"]'); await w(300); })()")
    async def suja(t): await nova(t); await t.js("()=>setv('#fObjetivo','Mais doçura')")
    C, T = [(390, 844), (844, 390), (390, 844)], [(768, 1024), (1024, 768), (768, 1024)]
    return sum(await asyncio.gather(meio(), vira('celular, relatório', relatorio, C, 4), vira('celular, configuração', nova, C, 2), vira('celular deitado, relatório', relatorio, C[1:] + C[1:2], 4), vira('tablet, relatório', relatorio, T, 4), vira('tablet deitado, relatório', relatorio, T[1:] + T[1:2], 4), vira('celular, configuração com uma janela aberta', suja, C, 6, "document.querySelector('#topbar [data-act=\"home\"]').click()", "document.querySelector('.modal').click()"),
        usa('celular, escolha tocada na configuração', '#app [aria-pressed="false"]', "i=>{ const e=alvos()[i]; e&&e.click(); }", 200, 2), usa('celular, campo em uso na configuração', '#app :is(input[type=text],input:not([type]),textarea)', "i=>{ const e=alvos()[i]; e&&e.focus({preventScroll:true}); }", 420, 2), escrever(None), escrever(24)), [])

AVISO = """()=>{ const q=s=>{ const e=[...document.querySelectorAll(s)].find(e=>e.checkVisibility()); return e?e.getBoundingClientRect():null; }, t=q('.toast'); if(!t) return {}; const toca=r=>!!r&&r.left<t.right&&r.right>t.left&&r.top<t.bottom&&r.bottom>t.top, b=q('.acts-fixas'), presa=b&&getComputedStyle(document.querySelector('#app .acts-fixas')).position==='sticky';
  const embaixo=b&&presa&&b.left<t.right&&b.right>t.left&&b.top>=t.bottom-1; return { cobre:[['barra de ações',presa&&b],['relógio',q('.clock')],['título',q('.cab h1')],['barra do topo',q('#topbar')]].filter(x=>toca(x[1])).map(x=>x[0]), folga:Math.round((embaixo?b.top:innerHeight)-t.bottom), caixa:[t.left,t.top,t.right,t.bottom].map(Math.round), dentro:t.left>=0&&t.right<=innerWidth }; }"""
async def avisos(nav, url, Tela, tams=((390, 844, None), (390, 844, 32), (320, 568, None), (844, 390, None), (740, 360, None), (667, 375, None), (768, 1024, None), (1024, 768, None), (1300, 520, None), (1440, 900, None))):
    import toques
    async def um(l, a, fonte):
        async with Tela(nav, url, l, a) as t:
            t.fonte = fonte; onde = '%d×%d%s: ' % (l, a, ' letra a %d %%' % (fonte / .16) if fonte else ''); await t.abre(); await t.js(toques.PREPARA)
            await t.js("(async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnDescAgua'); await tap('#btnDescMontado'); await tap('#btnLivreOk'); await tap(prox()); await tap(prox()); await anotaTermo('um termo comprido de se ler'); scrollTo(0,0); await tap('[data-act=\"rm-desc\"]'); scrollTo(0,0); await w(300); })()")
            # com a letra a 200 % o relógio rola com a página e pode estar em qualquer altura dela
            m = await t.js(AVISO); t.ok(onde + 'o aviso fica no pé da tela, sem cobrir a ação, o relógio nem o título', [x for x in m.get('cobre', ['?']) if not (fonte and x == 'relógio')] == [] and m['dentro'] and 0 <= m['folga'] <= 40, m); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def lento():
        """num aparelho lento, o redesenho da tela não come o tempo do aviso: os 2,2 s contam do quadro em que ele aparece. A tela que demora é imitada segurando a página por 2,5 s logo
        depois do toque (frear o processador dava resultado diferente conforme a carga do computador)"""
        async with Tela(nav, url, 1180, 820) as t:
            await t.abre(); await t.js(toques.PREPARA); await t.js("(async()=>{ await tap('[data-act=\"nova\"]'); setv('#fAval','Ana'); await tap('#btnAddAval'); setv('#fAval','Ana'); await w(900); })()")
            ms = await t.js("""async()=>{ const q=()=>document.querySelector('#toastRoot').firstChild, quadro=()=>new Promise(r=>requestAnimationFrame(r)); document.querySelector('#btnAddAval').click(); if(!q()) return -1;
              const t=performance.now(); while(performance.now()-t<2500); await quadro(); await quadro(); const t0=performance.now(); while(q()&&performance.now()-t0<9000) await quadro(); return Math.round(performance.now()-t0); }""")
            t.ok('numa tela que demora 2,5 s para aparecer, o aviso ainda fica o tempo de ler', 2000 <= ms < 9000, '%s ms à vista, de 2200' % ms); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return sum(await asyncio.gather(*[um(*x) for x in tams]), await lento())
