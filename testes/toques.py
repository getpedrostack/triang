"""O dedo e a tela: o toque repetido não passa para a tela seguinte, e nada sai do lugar sozinho.

toques: toques de verdade no celular, três seguidos no mesmo ponto (dedo molhado, pressa, tela que demora a responder). O segundo não pode
cair na tela seguinte nem no que estava atrás de uma janela: a ação principal fica sempre no mesmo lugar, e é isso que faz o toque repetido
acertar o botão da próxima tela. O lugar dela também é conferido, tela por tela.
rajadas: o mesmo, em outros ritmos (de cinco toques em um segundo a dois separados por 0,6 s, também num aparelho lento), onde passar adiante
custa caro: travar o plano, a rodada seguinte do triângulo, que mostra o mapa, e revelar. E o outro lado: a trava não engole o toque de quem
está com pressa e sabe o que quer (marcar as caixas logo depois de uma escolha, descer uma lista com o polegar parado no mesmo lugar).
anotar: rolar a ficha com o dedo começando em cima de uma régua não dá nem muda nota, e ampliar a tela com dois dedos também não; tocar e
arrastar para o lado, sim. O toque que sobra ao
mudar de passo também não dá nota. O termo livre vai para a xícara escolhida, e o que ficou digitado sem "Anotar" entra ao sair do passo. E tudo
o que se escreveu e marcou chega inteiro à ficha travada, mesmo indo e voltando, saindo do app e recarregando.
relogio: o relógio muda de fase no meio da prova (crosta, janela aberta, fora da janela). Título, xícaras, réguas, campos e botões não podem
andar com isso, nem o texto dele ir para o lado quando os minutos passam a ter dois algarismos.
"""
import asyncio, json, time

PONTO = """s=>{ const e=[...document.querySelectorAll(s)].filter(x=>x.checkVisibility()).pop(); if(!e) throw new Error('sem alvo: '+s);
  const r=e.getBoundingClientRect(); return [r.left+r.width/2, r.top+r.height/2, Math.round(r.top), Math.round(r.bottom)]; }"""
# a hora em que a tela pedida pelo último toque ficou desenhada. O ouvinte roda depois do ouvinte do app: a tela que ele marca nunca é anterior à que o app marca, por mais ocupado que o computador esteja
VISTA = "()=>addEventListener('click',()=>requestAnimationFrame(()=>requestAnimationFrame(()=>{ window.vista=performance.timeOrigin+performance.now(); })))"
DESENHADA = "()=>new Promise(r=>{ let n=0; const f=()=>window.vista||++n>120?r(window.vista||performance.timeOrigin+performance.now()):requestAnimationFrame(f); f(); })"
TITULO = "()=>{ const m=document.querySelector('.modal h2'); return (m?'janela: '+m.textContent:document.querySelector('#app h1').textContent).replace(/\\s+/g,' '); }"
PROXIMO = '[data-act="ficha-passo"]:not(.icone)'

async def toca_em(c, h, x, y, dedo=True):
    """um toque (ou clique) com hora marcada: com o computador ocupado ele chega tarde, mas o app conta pela hora do toque, e a medida vale do mesmo jeito"""
    await asyncio.sleep(max(0, h - time.time()))
    if dedo: await c.send('Input.dispatchTouchEvent', {'type': 'touchStart', 'touchPoints': [{'x': x, 'y': y}], 'timestamp': h}); await c.send('Input.dispatchTouchEvent', {'type': 'touchEnd', 'touchPoints': [], 'timestamp': h + .03})
    else:
        for tipo, q in (('mousePressed', h), ('mouseReleased', h + .03)): await c.send('Input.dispatchMouseEvent', {'type': tipo, 'x': x, 'y': y, 'button': 'left', 'clickCount': 1, 'timestamp': q})

async def toques(nav, url, Tela, l=390, a=844):
    async with Tela(nav, url, l, a) as t:
        lugar = {}; c = await t.ctx.new_cdp_session(t.pg)
        async def toca(alvo, espera, vezes=3):
            """três toques em 200 ms no mesmo ponto; a tela que fica tem de ser a primeira que o toque abriu"""
            x, y, topo, pe = await t.js(PONTO, alvo)
            if await t.js("s=>!!document.querySelector(s).closest('.acts-fixas')", alvo): lugar[await t.js(TITULO)] = (topo, pe)
            h = time.time()
            for i in range(vezes): await toca_em(c, h + .1 * i, x, y)
            await t.pg.wait_for_timeout(620)   # passa o tempo em que toques são ignorados
            ficou = await t.js(TITULO); t.ok('três toques → %s' % espera, ficou == espera or espera == 'Relatório' and ficou.startswith('Relatório de '), 'ficou em "%s"' % ficou)
        sessoes = lambda: t.js("()=>(JSON.parse(localStorage.getItem('triangulo_ocr_v3')||'{\"sessoes\":[]}').sessoes||[]).length")
        await t.abre(); await toca('[data-act="nova"]', 'Nova comparação')
        await t.js("async()=>{ setv('#fA','OCR 349'); setv('#fB','OCR 350'); setv('#fObjetivo','Mais doçura'); await tap(btn(/^Embaralhar/)); document.querySelectorAll('[data-bench]').forEach(c=>c.click()); }")
        # a janela fecha e deixa o botão de travar exatamente embaixo do dedo
        await t.js("()=>put('OCR 349.alog','A')"); await toca('#alogAplicar', 'Nova comparação')
        await t.js("()=>document.querySelector('.cab [data-act=\"home\"]').click()"); await toca('.modal .actions-2 .btn:first-child', 'Nova comparação')
        t.ok('fechar a janela com toques repetidos não travou o plano', await sessoes() == 0, await sessoes())
        await toca('#btnTravar', 'Monte as duas xícaras'); t.ok('uma sessão só', await sessoes() == 1, await sessoes())
        # na bancada, o botão do pé fica no mesmo lugar em toda etapa: o toque a mais não pode dizer que a água foi servida nem seguir sem a impressão
        await toca('[data-act="desc-montado"]', 'Cheire o pó das duas'); await toca('#btnDescAgua', 'Espere a infusão'); await t.js("(async()=>{ await tap('#btnProvarJa'); await tap('#btnProvarJaOk'); await w(800); })()")
        await toca('#btnLivreOk', 'Primeira prova'); t.ok('sem a impressão, o primeiro toque pergunta, e os outros não respondem', await t.js("!!aVista('#btnNada')")); await t.js("(async()=>{ setv('#livre0','mel'); setv('#livre1','limão'); await w(800); })()"); await toca('#btnLivreOk', 'Acidez, doçura e corpo')
        await toca(PROXIMO, 'Finalização, complexidade e limpeza'); await toca(PROXIMO, 'Descritores, do quente ao frio'); await toca(PROXIMO, 'Sinais observáveis')
        await toca('[data-act="ficha-ok"]', 'Qual xícara serve melhor ao objetivo?'); await t.js("()=>tap(btn(/^Esquerda$/))")
        await toca('#btnTravarFicha', 'Levante a xícara da esquerda'); t.ok('e nenhum código ficou escolhido', not await t.js("document.querySelectorAll('[data-lado][aria-pressed=true]').length")); await t.js("()=>tap('[data-lado=\"A\"]')"); await toca('#btnLadoOk', 'Relatório')
        s = json.loads(await t.js("()=>localStorage.getItem('triangulo_ocr_v3')"))['sessoes'][0]; t.ok('a xícara da esquerda é a que se escolheu', s['desc']['fichas'][0]['alocacao'] == ['A', 'B'], s['desc']['fichas'][0].get('alocacao')); t.ok('uma ficha só', len(s['desc']['fichas']) == 1, len(s['desc']['fichas']))
        pes = {p for _, p in lugar.values()}; tops = {x for x, _ in lugar.values()}
        t.ok('a ação principal não sai do lugar em %d telas' % len(lugar), len(pes) == 1 and len(tops) == 1, lugar); t.ok('console sem erros', not t.erros, t.erros)
        return t.saida

# cada ponto: como chegar perto dele, o que falta depois de recarregar, o botão e a tela em que os toques têm de parar
PREPARA = """()=>{ window.confere=()=>document.querySelectorAll('#app [data-bench]').forEach(c=>{ if(!c.checked) c.click(); });
  window.nova=async(modo,mod,nomes)=>{ await tap('[data-act="nova"]'); setv('#fA','OCR 349'); setv('#fB','OCR 350'); setv('#fObjetivo','Mais doçura'); for(const n of nomes){ setv('#fAval',n); await tap('#btnAddAval'); }
    await tap(btn(modo)); await tap(btn(mod)); const p=document.querySelector('[data-nset],[data-parset]'); if(p) await tap(p); confere(); await w(); };
  window.segue=async n=>{ for(let i=0;i<n;i++) await tap([...document.querySelectorAll('#app .btn.primary')].filter(x=>x.checkVisibility()).pop()); };
  /* anota um termo pela janela (desde a v2.27 o campo da página saiu): na xícara p, com o nome escrito ou o do léxico que só difere na caixa */
  window.escolheTermo=x=>[...document.querySelectorAll('.modal [data-termo]')].find(b=>b.dataset.termo.toLowerCase()===x.toLowerCase());
  window.anotaTermo=async(x,p=0)=>{ await tap('#btnTermo'+p); setv('#lexBusca',x); await tap(escolheTermo(x)); await tap('#lexFechar'); };
  window.passo1=async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnDescMontado'); await aFicha(); }; }"""
PONTOS = [
    ('travar o plano', "nova(/^Embaralhar/,/^Comparação cega/,[])", "confere()", '#btnTravar', 'Monte as duas xícaras'),
    ('ir para a outra rodada', "(async()=>{ await nova(/^Revezamento/,/^Só triângulo/,['Ana','Bruno']); await tap('#btnTravar'); await segue(3); })()", "(async()=>{ await segue(1); await aProva(); await tap('.cup'); await tap('#btnConfirmar'); })()", '#btnProxima', 'Quem faz o quê'),
    ('seguir na ficha', "passo1()", "tap('#btnDescPronto')", PROXIMO, 'Finalização, complexidade e limpeza'),
    ('servir a água', "(async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); })()", "0", '#btnDescMontado', 'Cheire o pó das duas'),
    ('levantar a xícara', "(async()=>{ await passo1(); for(let i=0;i<3;i++) await tap(prox()); await tap('#btnFichaOk'); })()", "(async()=>{ await tap('#btnDescPronto'); await tap('[data-pref=\"0\"]'); })()", '#btnTravarFicha', 'Levante a xícara da esquerda'),
    ('revelar', "(async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,['Ana','Bruno']); await tap('#btnTravar'); await tap('#btnDescVerMapa'); await tap('#btnDescMontado'); await aFicha(); for(let i=0;i<3;i++) await tap(prox()); await tap('#btnFichaOk'); await tap('[data-pref=\"0\"]'); await tap('#btnTravarFicha'); await tap('#btnVirarJa'); await esquerda('A'); })()", "0", '#btnRevelar', 'janela: Revelar os resultados?'),
    ('pares: ver o mapa', "(async()=>{ await nova(/^Revezamento/,/^Prova em pares/,['Ana','Bruno']); await tap('#btnTravar'); })()", "0", '#btnPreparar', 'Monte a mesa assim'),
    ('pares: ir para o próximo', "(async()=>{ await nova(/^Embaralhar/,/^Prova em pares/,[]); await tap('#btnTravar'); await segue(2); await aProva(); })()", "tap('.cup')", '#btnConfirmar', 'Par 2 de 3: qual é a mais doce?'),
    ('pares: fechar a última mesa', "(async()=>{ await nova(/^Embaralhar/,/^Prova em pares/,[]); await tap('#btnTravar'); for(let m=0;m<2;m++){ if(m) await tap('#btnProxima'); await segue(2); await aProva(); for(let j=0;j<3;j++){ await tap('.cup'); await tap('#btnConfirmar'); } if(!m){ for(const j of [0,1,2]) await tap('[data-fundo=\"'+j+':0\"]'); await tap('#btnFundosOk'); } } })()", "(async()=>{ for(const j of [0,1,2]) await tap('[data-fundo=\"'+j+':0\"]'); })()", '#btnFundosOk', 'Mesas concluídas')]
RITMOS = [('três toques, um a cada 0,28 s', 3, 280, 1), ('cinco toques, um a cada 0,2 s', 5, 200, 1), ('dois toques, com 0,6 s entre eles', 2, 600, 1), ('três toques, um a cada 0,3 s, com o aparelho seis vezes mais lento', 3, 300, 6)]

async def rajadas(nav, url, Tela, l=390, a=844):
    async def aparelho(prepara):
        """o que o aparelho guarda no ponto de partida; cada ritmo parte daqui, recarregando"""
        async with Tela(nav, url, l, a) as t:
            await t.abre(); await t.js(PREPARA); await t.js("x=>eval(x)", prepara); await t.pg.wait_for_timeout(500)
            return await t.js("()=>{ window.dispatchEvent(new Event('pagehide')); return Object.entries(localStorage); }")
    partida = await asyncio.gather(*[aparelho(p[1]) for p in PONTOS])
    async def ritmo(nome, vezes, ms, lento):
        async with Tela(nav, url, l, a) as t:
            await t.pg.goto(url + '/icon.svg'); cdp = await t.ctx.new_cdp_session(t.pg); fora = []; freio = lambda n: cdp.send('Emulation.setCPUThrottlingRate', {'rate': n})
            for (ponto, _, chega, alvo, espera), guardado in zip(PONTOS, partida):
                await t.pg.goto(url + '/icon.svg'); await t.js("g=>{ localStorage.clear(); g.forEach(([k,v])=>localStorage.setItem(k,v)); }", guardado)
                await t.abre(); await t.js(PREPARA); await t.js("x=>eval(x)", chega); await t.pg.wait_for_timeout(300); x, y, _, _ = await t.js(PONTO, alvo); await freio(lento); h = time.time()
                for i in range(vezes): await toca_em(cdp, h + i * ms / 1000, x, y)
                await t.pg.wait_for_timeout(600); await freio(1); ficou = await t.js(TITULO)
                if ficou != espera: fora.append('%s: foi até "%s"' % (ponto, ficou))
            t.ok('%s: param na primeira tela, nos %d pontos' % (nome, len(PONTOS)), not fora, ' · '.join(fora)); t.ok('console sem erros', not t.erros, t.erros)
            return t.saida
    async def cedo():
        """logo depois de trocar de tela, abrir ou fechar uma janela, nenhum ponto responde: nem onde o dedo estava, nem em outro lugar"""
        async with Tela(nav, url, l, a) as t:
            await t.pg.goto(url + '/icon.svg'); await t.js("g=>{ localStorage.clear(); g.forEach(([k,v])=>localStorage.setItem(k,v)); }", partida[0]); await t.abre(); await t.js(PREPARA); await t.js("confere()"); c = await t.ctx.new_cdp_session(t.pg)
            x, y, _, _ = await t.js(PONTO, '#btnTravar'); h = time.time(); await toca_em(c, h, x, y); x, y, _, _ = await t.js(PONTO, '#btnMarcas'); await t.pg.wait_for_timeout(400); await toca_em(c, h + .25, x, y); await t.pg.wait_for_timeout(200)   # espera a tela nova aparecer: antes disso o app já não ouve toque nenhum
            t.ok('0,25 s depois de trocar de tela, um toque noutro lugar também não vale', await t.js("document.querySelector('#marcasBox').matches('.hide')"), await t.js(TITULO)); saida = t.saida
        async with Tela(nav, url, l, a) as t:
            await t.pg.goto(url + '/icon.svg'); await t.js("g=>{ localStorage.clear(); g.forEach(([k,v])=>localStorage.setItem(k,v)); }", partida[0]); await t.abre(); await t.js(PREPARA); await t.js("confere()"); await t.pg.wait_for_timeout(800); c = await t.ctx.new_cdp_session(t.pg)
            async def dois(um, outro, atraso=0):
                """um toque e, na tela que ele abriu, outro noutro lugar 0,25 s depois. atraso: quanto o aparelho demora a dar conta do segundo; vale a hora do toque"""
                x, y, _, _ = await t.js(PONTO, um); h = time.time(); await toca_em(c, h, x, y); await t.pg.wait_for_timeout(200); x2, y2, _, _ = await t.js(PONTO, outro); assert abs(x2 - x) + abs(y2 - y) > 80, (um, outro)
                await t.pg.wait_for_timeout(atraso); await toca_em(c, h + .25, x2, y2); await t.pg.wait_for_timeout(200); r = await t.js(TITULO); await t.pg.wait_for_timeout(800); return r
            janela = 'janela: Descartar a configuração?'
            for um, outro, atraso, fica, diz in (('.cab [data-act="home"]', '#homeDescartar', 0, janela, '0,25 s depois de abrir uma janela, um toque num botão dela não vale'), ('#homeCont', '#helpBtn', 0, 'Nova comparação', '0,25 s depois de fechar a janela, um toque na página não vale'),
                                                 ('.cab [data-act="home"]', '#homeDescartar', 1000, janela, 'nem com o aparelho dando conta dele só 1 s depois')):
                r = await dois(um, outro, atraso); t.ok(diz, r == fica, r)
                if r != fica: return saida + t.saida   # o que falta parte de onde este devia ter ficado
            await t.js("document.querySelector('#homeCont').click()"); await t.pg.wait_for_timeout(800)
            x, y, _, _ = await t.js(PONTO, '#helpBtn'); await toca_em(c, time.time(), x, y); await t.pg.wait_for_timeout(200); r = await t.js(TITULO); t.ok('passado esse tempo, o mesmo toque vale', r.startswith('janela: '), r); return saida + t.saida
    async def no_mesmo_ponto(l, a, nome, espera, gesto):
        """da configuração em diante, sempre em cima da ação: gesto(t, c, h, x, y) faz os toques"""
        async with Tela(nav, url, l, a) as t:
            await t.pg.goto(url + '/icon.svg'); await t.js("g=>{ localStorage.clear(); g.forEach(([k,v])=>localStorage.setItem(k,v)); }", partida[0]); await t.abre(); await t.js(PREPARA); await t.js("confere()"); await t.pg.wait_for_timeout(300)
            c = await t.ctx.new_cdp_session(t.pg); x, y, _, _ = await t.js(PONTO, '#btnTravar'); await gesto(t, c, time.time(), x, y); await t.pg.wait_for_timeout(250); ficou = await t.js(TITULO); t.ok('%d×%d: %s' % (l, a, nome), ficou == espera, 'ficou em "%s"' % ficou); return t.saida
    async def insiste(t, c, h, x, y):
        await t.js(VISTA); await toca_em(c, h, x, y); fim = await t.js(DESENHADA) / 1000 + 3; i = 1   # 3 s contados da tela desenhada, como o app conta
        while h + i * .25 <= fim: await toca_em(c, h + i * .25, x, y); i += 1
    async def desliza(t, c, h, x, y):
        dedo = t.pg.viewport_size['width'] < 768; await toca_em(c, h, x, y, dedo)
        if dedo: await arrasta(t, 60, 420, 0, -60, 100, 5, 90, 0, h + .1)   # o dedo para antes de sair: com a página deslizando, o navegador gastaria o toque em fazê-la parar
        else: await t.pg.mouse.wheel(0, 60)
        await toca_em(c, h + .45, x, y, dedo)
    async def decidido():
        """quem viu a tela nova não pode ficar preso: noutro lugar 0,6 s bastam, e no mesmo lugar, 0,85 s. A hora vai marcada no toque e conta da tela desenhada, como o app conta: esperar no
        relógio daqui dava falha falsa com o computador ocupado e, com folga, deixava passar uma trava de 0,9 s"""
        async with Tela(nav, url, l, a) as t:
            await t.pg.goto(url + '/icon.svg'); await t.js("g=>{ localStorage.clear(); g.forEach(([k,v])=>localStorage.setItem(k,v)); }", partida[0]); await t.abre(); await t.js(PREPARA); await t.js("confere()"); c = await t.ctx.new_cdp_session(t.pg)
            await t.js(VISTA)
            async def toca(alvo, ms=0):
                h = (await t.js(DESENHADA) + ms) / 1000 if ms else time.time()
                x, y, *_ = await t.js(PONTO, alvo); await t.js("()=>{ window.vista=0; }"); await toca_em(c, h, x, y)
            async def chegou(cond):
                try: await t.pg.wait_for_function(cond, timeout=2500); return True
                except Exception: return False
            await toca('#btnTravar'); await toca('#btnMarcas', 600); vale = await chegou("!document.querySelector('#marcasBox').matches('.hide')"); t.ok('0,6 s depois, um toque noutro botão vale', vale, await t.js(TITULO)); await t.pg.wait_for_timeout(300)
            if not vale: return t.saida
            await toca('#btnDescMontado'); await toca('#btnDescAgua', 850); vale = await chegou("!!document.querySelector('#clock')")
            if vale: await t.js("aFicha()"); await t.pg.wait_for_timeout(800); await toca(PROXIMO); await toca(PROXIMO, 850)
            t.ok('e, perto de 1 s depois, no mesmo lugar também', vale and await chegou("document.querySelector('#app h1').textContent.startsWith('Descritores')"), await t.js(TITULO)); return t.saida
    async def marcas(l, a):
        """o toque no texto de uma caixa chega duas vezes, a do dedo e a que o navegador repassa à caixa: a segunda não é toque repetido"""
        async with Tela(nav, url, l, a) as t:
            c = await t.ctx.new_cdp_session(t.pg); await t.abre(); await t.js("async()=>{ await tap('[data-act=\"nova\"]'); await tap(btn(/^Só triângulo/)); }")
            x, y = await t.js("()=>{ const e=document.querySelector('[data-nset]'); e.scrollIntoView({block:'center'}); const r=e.getBoundingClientRect(); return [r.left+r.width/2, r.top+r.height/2]; }"); await t.pg.wait_for_timeout(800); h = time.time(); await toca_em(c, h, x, y, l < 768)
            # as quatro caixas inteiras na tela, e a primeira longe de onde o dedo estava
            pts = await t.js("y=>{ const q=()=>[...document.querySelectorAll('.bench label')].map(e=>{ const r=e.getBoundingClientRect(); return [r.left+r.width*.6, r.top+r.height/2]; }); let v=q(); if(v[3][1]>innerHeight-180||v[0][1]<90) scrollBy(0, v[0][1]-innerHeight*.3); v=q(); if(Math.abs(v[0][1]-y)<48) scrollBy(0,-64); return q(); }", y)
            for i, q in enumerate(pts): await toca_em(c, h + .15 + .1 * i, *q, l < 768)
            await t.pg.wait_for_timeout(200); m = await t.js("[...document.querySelectorAll('[data-bench]')].map(c=>c.checked)"); t.ok('%d×%d: marcar o lembrete logo depois de escolher o plano vale, nas quatro caixas' % (l, a), m == [True] * 4, m); return t.saida
    async def polegar(l, a):
        """o dedo parado no mesmo lugar e a página andando embaixo dele: quem rolou já escolheu de novo o que vai tocar"""
        async with Tela(nav, url, l, a) as t:
            LINHAS = "()=>{ const r=[...document.querySelectorAll('[data-prev][data-dir=\"mais\"]')].map(e=>{ const b=e.getBoundingClientRect(); return [b.left+b.width/2, b.top+b.height/2, e.getAttribute('aria-pressed')]; }); return r.filter(x=>x[0]===r[0][0]); }"   # as da mesma coluna
            c = await t.ctx.new_cdp_session(t.pg); await t.abre(); await t.js("async()=>{ await tap('[data-act=\"nova\"]'); document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(); }"); v = await t.js(LINHAS); passo = v[1][1] - v[0][1]
            await t.js("y=>scrollBy(0, y-innerHeight/2)", v[0][1]); await t.pg.wait_for_timeout(800); x, y, _ = (await t.js(LINHAS))[0]; h = time.time(); await toca_em(c, h, x, y, l < 768)
            if l < 768: await arrasta(t, 40, y + 90, 0, -passo - 16, 120, 6, 90, 0, h + .1)
            else: await t.pg.mouse.wheel(0, passo); await t.pg.wait_for_timeout(150)
            await t.js("d=>scrollBy(0,d)", (await t.js(LINHAS))[1][1] - y); await toca_em(c, h + .45, x, y, l < 768); await t.pg.wait_for_timeout(200); m = [z[2] for z in (await t.js(LINHAS))[:3]]
            t.ok('%d×%d: rolar e tocar de novo no mesmo lugar marca a linha seguinte' % (l, a), m == ['true', 'true', 'false'], m); return t.saida
    return sum(await asyncio.gather(*[ritmo(*r) for r in RITMOS], cedo(), decidido(), no_mesmo_ponto(l, a, 'quem insiste por mais de 2 s é atendido, uma tela por vez', 'Cheire o pó das duas', insiste), *[no_mesmo_ponto(*x, 'rolar logo depois de trocar de tela não faz valer o toque repetido', 'Monte as duas xícaras', desliza) for x in ((390, 844), (1024, 768))], marcas(l, a), marcas(1440, 900), polegar(l, a), polegar(1440, 900)), [])

# rolar a página com o dedo: o navegador só decide que é rolagem depois que o dedo anda, e aí a régua já respondeu
async def arrasta(t, x, y, dx, dy, ms=260, n=12, para=0, resto=700, h=None):
    """para: quanto o dedo fica parado antes de sair. Sem isso a página segue deslizando, e o navegador gasta o toque seguinte em fazê-la parar. h: a hora em que o dedo desce"""
    h = h or time.time(); c = await t.ctx.new_cdp_session(t.pg)
    async def ev(tipo, pts, q): await asyncio.sleep(max(0, h + q / 1000 - time.time())); await c.send('Input.dispatchTouchEvent', {'type': tipo, 'touchPoints': pts, 'timestamp': h + q / 1000})
    await ev('touchStart', [{'x': x, 'y': y}], 0)
    for i in range(1, n + 1): await ev('touchMove', [{'x': x + dx * i / n, 'y': y + dy * i / n}], ms * i / n)
    await ev('touchEnd', [], ms + para); await t.pg.wait_for_timeout(resto)
REGUA = """id=>{ const e=document.getElementById(id), [,p,k]=id.split('_'), s=JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0], c=s.desc.fichas.slice(-1)[0].eixos[p][k];
  return { gravado:c.estado+' '+c.v, tela:document.getElementById('val_'+p+'_'+k).textContent, regua:e.classList.contains('unset')?'sem nota':e.value, lido:e.getAttribute('aria-valuetext'), limpar:!document.querySelector('[data-eixo="'+k+'"][data-pos="'+p+'"]').disabled, falta:document.querySelector('#fichaFalta').textContent, y:Math.round(scrollY) }; }"""

async def anotar(nav, url, Tela, tams=((360, 640), (740, 360))):
    async def um(l, a):
        async with Tela(nav, url, l, a) as t:
            await t.abre(); await t.js(PREPARA); await t.js("passo1()"); le = lambda i: t.js(REGUA, i); onde = lambda i, v: t.js("([i,v])=>{ const r=document.getElementById(i).getBoundingClientRect(); return [r.left+12+(r.width-24)*v/10, r.top+r.height/2]; }", [i, v]); sem_y = lambda m: {k: v for k, v in m.items() if k != 'y'}
            x, y = await onde('ax_0_docura', 3); await t.pg.touchscreen.tap(x, y); await t.pg.wait_for_timeout(500); m = await le('ax_0_docura'); t.ok('%d×%d: tocar na régua dá a nota' % (l, a), m['gravado'] == 'valor 3' and m['tela'] == '3', m)
            for i, nome in (('ax_0_acidez', 'sem nota'), ('ax_0_docura', 'com nota 3')):
                await t.js('scrollTo(0,0)'); await t.pg.wait_for_timeout(150); antes = await le(i); x, y = await onde(i, 8); await arrasta(t, x, y, 4, -140); m = await le(i)
                t.ok('%d×%d: rolar com o dedo na régua %s não mexe nela' % (l, a, nome), m['y'] > 40 and sem_y(m) == sem_y(antes), [antes, m])
            await t.js('scrollTo(0,0)'); await t.pg.wait_for_timeout(800); px, py, _, _ = await t.js(PONTO, PROXIMO); x, y = await onde('ax_0_acidez', 8); c = await t.ctx.new_cdp_session(t.pg); h = time.time(); await toca_em(c, h, px, py); await toca_em(c, h + .2, x, y); await t.pg.wait_for_timeout(700)
            m = await t.js("()=>{ const c=JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0].desc.fichas.slice(-1)[0].eixos, r=[]; for(const p of [0,1]) for(const k of ['finalizacao','complexidade','limpeza']) if(c[p][k].estado!=='nao_avaliado') r.push(p+k+c[p][k].v); return r; }")
            t.ok('%d×%d: o toque que sobra ao mudar de passo não dá nota na tela nova' % (l, a), await t.js(TITULO) == 'Finalização, complexidade e limpeza' and not m, [await t.js(TITULO), m]); x, y = await onde('ax_0_finalizacao', 4); await t.pg.touchscreen.tap(x, y); await t.pg.wait_for_timeout(500); m = await le('ax_0_finalizacao')
            t.ok('%d×%d: e o toque seguinte, sim' % (l, a), m['gravado'] == 'valor 4' and m['tela'] == '4', m); await t.js("(async()=>{ await tap('[data-act=\"ficha-passo\"].icone'); await w(700); })()")
            await t.js('scrollTo(0,0)'); await t.pg.wait_for_timeout(150); x, y = await onde('ax_0_acidez', 2); await arrasta(t, x, y, (await onde('ax_0_acidez', 7))[0] - x, 3); m = await le('ax_0_acidez')
            t.ok('%d×%d: arrastar para o lado dá a nota' % (l, a), m['gravado'] == 'valor 7' and m['tela'] == '7' and m['y'] == 0, m)
            # cada xícara tem o seu botão, e na janela a escolhida continua escolhida depois de anotar, pelo botão e pelo Enter
            await t.js("(async()=>{ await tap(prox()); await tap(prox()); })()"); termos = lambda: t.js("JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0].desc.fichas.slice(-1)[0].descritores.map(x=>'ED'[x.pos]+' '+x.termo)")
            await t.js("(async()=>{ await tap('#btnTermo1'); setv('#lexBusca','seco'); await tap(escolheTermo('seco')); })()"); await t.pg.fill('#lexBusca', 'kiwi'); await t.pg.press('#lexBusca', 'Enter'); await t.pg.keyboard.press('Enter'); await t.pg.wait_for_timeout(500)
            t.ok('%d×%d: a xícara do termo fica escolhida' % (l, a), await termos() == ['D seco', 'D kiwi'], await termos())
            # quem escreve o termo e fecha a janela sem "Anotar" não pode perdê-lo calado: a ficha trava e não muda mais. Na janela o texto também é busca, então o app avisa e oferece
            aviso = lambda: t.js("(document.querySelector('.toast')||{}).textContent||''"); await t.js("(async()=>{ await tap('#lexFechar'); await tap('#btnTermo0'); setv('#lexBusca','caramelo'); await tap('#lexFechar'); })()"); av = await aviso(); await t.js("tap('#btnDesfazer')"); await t.pg.wait_for_timeout(500)
            t.ok('%d×%d: termo digitado e não anotado: o app diz, com a xícara, e anota num toque' % (l, a), await termos() == ['D seco', 'D kiwi', 'E Caramelo'] and 'Caramelo' in av and 'Esquerda' in av, [await termos(), av])
            sinais = lambda: t.js("async()=>{ await w(500); const f=JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0].desc.fichas.slice(-1)[0]; return [0,1].map(p=>f.sinais[p].estado+' '+f.sinais[p].itens.map(x=>x.sinal).join(',')); }")
            await t.js("(async()=>{ await tap(prox()); setv('[data-sinaloutro=\"1\"]','adstringente no fim'); await tap('#btnFichaOk'); })()"); av = await aviso(); t.ok('%d×%d: o sinal digitado e não anotado entra ao seguir, na xícara dele' % (l, a), await sinais() == ['nao_avaliado ', 'registrado adstringente no fim'] and 'adstringente' in av, [await sinais(), av])
            await t.js("(async()=>{ await tap('[data-act=\"voltar-ficha\"]'); setv('[data-sinaloutro=\"1\"]','Adstringente no FIM'); await tap('[data-act=\"ficha-passo\"].icone'); document.querySelector('#toastRoot').innerHTML=''; await tap('#btnTermo0'); setv('#lexBusca',' CARAMELO '); await tap('#lexFechar'); })()"); av = await aviso()
            t.ok('%d×%d: repetido não entra de novo, também voltando' % (l, a), await termos() == ['D seco', 'D kiwi', 'E Caramelo'] and (await sinais())[1] == 'registrado adstringente no fim' and not av, [await termos(), await sinais(), av])
            await t.js("(async()=>{ await tap(prox()); setv('[data-sinaloutro=\"0\"]','gosto de giz'); await tap('#btnHome'); })()"); t.ok('%d×%d: sair do app pelo topo também não perde o sinal' % (l, a), await sinais() == ['registrado gosto de giz', 'registrado adstringente no fim'], await sinais()); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def dois_dedos(l, a):
        """ampliar a tela com dois dedos em cima das réguas: o navegador não avisa que é gesto (não há pointercancel), e cada dedo deixava uma nota"""
        async with Tela(nav, url, l, a) as t:
            await t.abre(); await t.js(PREPARA); await t.js("passo1()"); await t.pg.wait_for_timeout(900); c = await t.ctx.new_cdp_session(t.pg)
            notas = lambda: t.js("async()=>{ await w(500); const e=JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0].desc.fichas.slice(-1)[0].eixos; return ['0_acidez','1_docura'].map(k=>[e[k[0]][k.slice(2)].v, document.getElementById('val_'+k).textContent]); }")
            async def gesto(v, andar, ids=('ax_0_acidez', 'ax_1_docura')):
                q = await t.js("([v,ids])=>ids.map((i,n)=>{ const r=document.getElementById(i).getBoundingClientRect(); return [r.left+12+(r.width-24)*v[n]/10, r.top+r.height/2]; })", [v, ids]); pts = lambda k: [{'x': q[n][0] + andar[n][0] * k, 'y': q[n][1] + andar[n][1] * k, 'id': n} for n in (0, 1)]
                for tipo, p in [('touchStart', pts(0)[:1]), ('touchStart', pts(0))] + [('touchMove', pts(i / 8)) for i in range(1, 9)] + [('touchEnd', [])]: await c.send('Input.dispatchTouchEvent', {'type': tipo, 'touchPoints': p}); await asyncio.sleep(.02)
                return await notas()
            r = await gesto((3, 7), ((-6, -70), (6, 70))); t.ok('%d×%d: ampliar com dois dedos em cima das réguas não dá nota' % (l, a), r == [[None, '–'], [None, '–']], r)
            passo = (await t.js("document.getElementById('ax_0_acidez').clientWidth") - 24) / 10; r = await gesto((2, 5), ((passo * 2, 3), (passo, -4))); t.ok('%d×%d: um polegar em cada régua, para o lado, dá as duas' % (l, a), r == [[4, '4'], [6, '6']], r)
            r = await gesto((8, 1), ((4, -70), (-4, -70))); t.ok('%d×%d: e rolar com dois dedos não muda as que já estavam' % (l, a), r == [[4, '4'], [6, '6']], r)
            r = await gesto((6, 9), ((-60, 2), (40, -2)), ('ax_0_acidez', 'ax_0_acidez')); t.ok('%d×%d: nem abrir dois dedos na mesma régua' % (l, a), r == [[4, '4'], [6, '6']], r); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def chega():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(PREPARA)
            ficha = lambda: t.js("""async()=>{ await w(500); const f=JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0].desc.fichas.slice(-1)[0], v=Object.values;
              return { livre:v(f.livre), eixos:[0,1].map(p=>v(f.eixos[p]).map(c=>c.estado==='valor'?c.v:c.estado)), descritores:f.descritores.map(x=>[x.pos,x.termo,x.fase,x.intensidade].join('|')), esfriar:v(f.esfriar), sinais:[0,1].map(p=>f.sinais[p].itens.map(x=>[x.sinal,x.fase,x.intensidade].join('|'))), preferencia:f.preferencia, travada:!!f.travada }; }""")
            await t.js("""async()=>{ const notas=v=>[...document.querySelectorAll('#app input[type=range]')].filter(e=>e.checkVisibility()).forEach((e,i)=>{ e.value=v[i]; e.dispatchEvent(new Event('input',{bubbles:true})); }), escolhe=(q,i)=>{ const e=document.querySelector(q); e.selectedIndex=i; e.dispatchEvent(new Event('change',{bubbles:true})); };
              await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnDescMontado'); await aProva(); setv('#livre0','caramelo, fim longo'); setv('#livre1','seco; papel'); await tap('#btnLivreOk'); window.notas=notas; window.escolhe=escolhe; }"""); livre = (await ficha())['livre']
            if not t.ok('seguir para a ficha guarda a impressão livre', livre == ['caramelo, fim longo', 'seco; papel'], livre): return t.saida
            await t.js("""async()=>{ notas([6,5,7,4,6,5]); await tap(prox()); notas([5,6,0,4,6,7]); await tap(prox());
              await tap('[data-livresug="caramelo"]'); setv('#esfriar0','mais doce'); setv('#esfriar1','amarga no fim'); await tap(prox()); await tap('[data-sinal][data-pos="1"]'); escolhe('[data-sigfase="0"][data-pos="1"]',2); escolhe('[data-sigint="0"][data-pos="1"]',1); await tap('#btnFichaOk'); await tap('[data-pref="0"]'); setv('#prefJust','menos seca'); }"""); antes = await ficha()
            t.ok('a ficha guarda o que se escreveu e marcou', antes['livre'] == ['caramelo, fim longo', 'seco; papel'] and antes['esfriar'] == ['mais doce', 'amarga no fim'] and len(antes['descritores']) == 1 and len(antes['sinais'][1]) == 1 and antes['preferencia']['justificativa'] == 'menos seca' and antes['preferencia']['escolha'] is not None and all(x != 'nao_avaliado' for e in antes['eixos'] for x in e), antes)
            await t.js("""async()=>{ await tap('[data-act="voltar-ficha"]'); for(let i=0;i<3;i++) await tap('[data-act="ficha-passo"].icone'); await tap('#btnHome'); await tap('#app [data-act="retomar"]'); }"""); await t.abre()
            await t.js("""async()=>{ if(document.querySelector('#btnDescPronto')) await tap('#btnDescPronto'); for(let i=0;i<3;i++) await tap(prox()); await tap('#btnFichaOk'); await tap('#btnTravarFicha'); }"""); depois = await ficha()
            t.ok('ir e voltar entre os passos, sair do app e recarregar: tudo chega inteiro à ficha travada', depois.pop('travada') and not antes.pop('travada') and depois == antes, [k for k in antes if antes[k] != depois.get(k)] + [antes, depois]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return sum(await asyncio.gather(*[um(*x) for x in tams], chega(), dois_dedos(390, 844), dois_dedos(600, 960)), [])

# o tique do relógio, para chamar na hora; e o que não pode andar, medido em cada fase
CAPTA = "{ const si=window.setInterval; window.setInterval=(f,ms,...r)=>{ if(f.name==='tickClock') window.tique=f; return si(f,ms,...r); }; }"
PARADO = """()=>{ const el=document.querySelector('#clock'); if(!el) return null; const t0=el.dataset.t0, y0=scrollY, r=[];
  for(const m of [1,5,9,12,15]){ el.dataset.t0=Date.now()-m*60000; window.tique();
    r.push([...document.querySelectorAll('#app :is(h1,.disc,.regua,textarea,.btn,.clock-l)')].filter(e=>e.checkVisibility()).map(e=>{ const b=e.getBoundingClientRect(); return [e.className.split(' ')[0]||e.tagName, Math.round(b.left), Math.round(b.top+y0)]; })); }
  el.dataset.t0=t0; window.tique(); const fora=new Set();
  r.slice(1).forEach((x,i)=>x.forEach((e,k)=>{ const a=r[0][k]; if(Math.abs(e[1]-a[1])>1||Math.abs(e[2]-a[2])>1) fora.add(e[0]+' '+(e[1]-a[1])+','+(e[2]-a[2])+' aos '+[5,9,12,15][i]+' min'); }));
  return [...fora].slice(0,3); }"""

async def relogio(nav, url, Tela, tams=((320, 568, None), (390, 844, None), (390, 844, 32), (844, 390, None), (1024, 768, None))):
    async def um(l, a, fonte):
        async with Tela(nav, url, l, a) as t:
            t.fonte = fonte; vistas, fora = [], []
            async def ve(_, nome):
                m = await t.js(PARADO)
                if m is not None: vistas.append(nome)
                if m: fora.append(nome + ': ' + ', '.join(m))
            await t.ctx.add_init_script(CAPTA); await t.ctx.expose_binding('ve', ve); await t.abre()
            await t.js("()=>{ window.audit=async n=>{ await window.ve(n); return n+': ok'; }; }"); await t.roda('walk.js')
            t.ok('%d×%d%s: o relógio muda de fase e nada anda, em %d telas' % (l, a, ' com letra a 200 %' if fonte else '', len(vistas)), not fora and len(vistas) >= 12, ' · '.join(fora) or vistas)
            return t.saida
    return sum(await asyncio.gather(*[um(*x) for x in tams]), [])

# aparelho falso: conta os pedidos de tela acesa e os sons
APARELHO = """{ window.tela=0; window.pedidos=0; window.sons=0; Object.defineProperty(navigator,'wakeLock',{value:{request:async()=>{ window.tela++; window.pedidos++; const l=new EventTarget(); l.released=false; l.release=async()=>{ if(!l.released){ l.released=true; window.tela--; l.dispatchEvent(new Event('release')); } }; return l; }}});
  window.AudioContext=class{ constructor(){ window.sons++; this.state='running'; this.currentTime=0; this.destination={}; } resume(){ return Promise.resolve(); } createOscillator(){ return {frequency:{},connect(){},start(){ window.bipes=(window.bipes||0)+1; },stop(){}}; } createGain(){ return {gain:{},connect(){}}; } }; }"""

async def saidas(nav, url, Tela):
    """toque errado e passo pulado têm volta curta: a montagem, o relógio, quem ainda não preencheu, a ficha a mais; e com o relógio andando a tela não apaga"""
    async def cria(t): await t.abre(); await t.js(PREPARA); return (lambda: t.js("document.querySelector('#app h1').textContent")), (lambda: t.js("async()=>{ await w(500); return JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0]; }")), (lambda q: t.js("s=>{ const e=document.querySelector(s); return !!e&&e.checkVisibility({visibilityProperty:true}); }", q))
    async def duplo(t, alvo, ms=200):
        x, y = await t.js("s=>{ const e=document.querySelector(s); e.scrollIntoView({block:'center'}); const r=e.getBoundingClientRect(); return [r.left+r.width/2, r.top+r.height/2]; }", alvo); c = await t.ctx.new_cdp_session(t.pg); h = time.time()
        for q in (h, h + ms / 1000): await toca_em(c, q, x, y)
        await t.pg.wait_for_timeout(400)
    async def sozinho():
        async with Tela(nav, url, 390, 844) as t:
            await t.ctx.add_init_script(APARELHO); h1, sessao, ve = await cria(t); desc = lambda s: s['desc']
            await t.js("(async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnDescMontado'); await tap('#btnDescAgua'); })()"); d = desc(await sessao()); tela = await t.js('window.tela'); t.ok('com o relógio andando, a tela não apaga', d['aguaEm'] and tela == 1, [d['aguaEm'], tela])
            r = await t.js("async()=>{ const c=document.querySelector('#clock'), t0=c.dataset.t0; c.dataset.t0=Date.now()-29*60000; await w(1200); const antes=window.tela; c.dataset.t0=Date.now()-31*60000; await w(1200); const depois=window.tela; c.dataset.t0=t0; return [antes,depois]; }"); t.ok('a tela fica acesa até 30 min depois da água, e não mais', r == [1, 0], r)
            await t.js("tap('#btnRelogio')"); t.ok('o relógio iniciado sem querer se desfaz a dois toques, sem prazo', await ve('#btnZerar') and not await ve('.toast'), await t.js("document.querySelector('.modal').innerText.slice(0,160)")); await t.js("tap('#btnZerar')"); d = desc(await sessao())
            t.ok('e o par volta a não ter hora', not d['aguaEm'] and not d['sorteios'][-1].get('aguaEm') and await t.js("document.querySelector('#clock .clock-t').textContent") == '0:00' and await h1() == 'Cheire o pó das duas' and await ve('#btnDescAgua'), [d['aguaEm'], d['sorteios'][-1], await h1()])
            await t.js('w(800)'); await duplo(t, '#btnDescAgua'); t.ok('dois toques seguidos em "Comecei a servir a água" valem um', desc(await sessao())['aguaEm'] and await h1() == 'Espere a infusão' and not await ve('.modal'), await h1()); await t.js("(async()=>{ await tap('#btnRelogio'); await tap('#btnZerar'); })()")
            await t.js('w(1200)'); r = [await t.js('window.tela'), await t.js("async()=>{ document.querySelector('[data-monta]').dataset.monta=Date.now()-16*60000; await w(1200); return window.tela; }")]; t.ok('sem relógio, a tela espera a água por 15 min, e depois pode apagar', r == [1, 0], r)
            r = await t.js("async()=>{ const b=aVista('#btnRemontar'); if(b) await tap(b); return !!b; }"); t.ok('antes da água se volta à montagem', r and await h1() == 'Monte as duas xícaras', [r, await h1()]); await t.js("tap('#btnDescMontado')")
            # embaralhar de novo depois de escrever trocaria o cheiro de xícara: com texto, a volta sai, e o que se escreve não anda por isso
            y = "Math.round(document.querySelector('#seco1').getBoundingClientRect().top)"; y0 = await t.js(y); await t.js("(async()=>{ setv('#seco0','castanha'); await w(); })()"); t.ok('escreveu, a montagem não volta', not await ve('#btnRemontar') and await t.js(y) == y0, [y0, await t.js(y)])
            await t.js("(async()=>{ setv('#seco0',''); await w(); })()"); t.ok('apagou o que escreveu, volta', await ve('#btnRemontar')); await t.js("tap('#btnDescAgua')"); d = desc(await sessao()); f = d['fichas'][0]
            t.ok('a ficha é a mesma, com o relógio novo, e nada diz que já se provou', len(d['fichas']) == 1 and len(d['sorteios']) == 1 and d['aguaEm'] and f.get('minInicio') is None and not f.get('provaEm'), [len(d['fichas']), d['aguaEm'], f.get('minInicio'), f.get('provaEm')]); t.ok('com a água servida, embaralhar de novo derramaria: a montagem não volta', not await ve('#btnRemontar'))
            await t.js("(async()=>{ await aProva(); setv('#livre0','caramelo'); await w(); })()"); f = desc(await sessao())['fichas'][0]; t.ok('o minuto da prova é o da primeira palavra sobre o gole', f.get('minInicio') == 0 and f.get('provaEm'), [f.get('minInicio'), f.get('provaEm')]); await t.js("aFicha()"); t.ok('na ficha, a montagem não volta', not await ve('#btnRemontar'))
            await cria(t); n0 = await t.js('window.sons'); await t.pg.touchscreen.tap(200, 200); await t.pg.wait_for_timeout(1200); n1 = await t.js('window.sons'); t.ok('recarregar com o relógio andando: o primeiro toque devolve o som', [n0, n1] == [0, 1] and await t.js('window.tela') == 1, [n0, n1, await t.js('window.tela')])
            # o aviso com "Desfazer" vale na tela em que apareceu: na seguinte ele não desfaz nada, ou traz a pessoa de volta sem pedir
            await t.js("(async()=>{ await tap('#btnDescPronto'); await tap(prox()); await tap(prox()); await anotaTermo('mel'); await tap('[data-act=\"rm-desc\"]'); })()"); a = await ve('#btnDesfazer'); await t.js("tap(prox())"); t.ok('mudou de tela, "Desfazer" sai', a and not await ve('#btnDesfazer'), [a, await h1()])
            await duplo(t, '[data-sinal]'); t.ok('toque duplo num sinal não o desmarca', await t.js("document.querySelector('[data-sinal]').getAttribute('aria-pressed')") == 'true'); await t.js('w(800)'); await t.js("(async()=>{ await tap('[data-act=\"sinal-rm\"]'); await tap('#btnFichaOk'); })()"); await t.pg.keyboard.press('Control+z'); await t.js('w()')
            t.ok('e Ctrl+Z também não traz de volta a tela anterior', await h1() == 'Qual xícara serve melhor ao objetivo?' and not await ve('#btnDesfazer'), await h1())
            await t.js('w(800)'); await duplo(t, '[data-pref="0"]'); t.ok('toque duplo na xícara escolhida não a desmarca', await t.js("document.querySelector('[data-pref=\"0\"]').getAttribute('aria-pressed')") == 'true'); await t.js('w(800)'); await t.js("tap('[data-pref=\"0\"]')"); t.ok('um toque depois, sim', await t.js("document.querySelector('[data-pref=\"0\"]').getAttribute('aria-pressed')") == 'false')
            # a segunda ficha de quem está sozinho também tem saída na montagem
            await t.js("(async()=>{ await tap('[data-pref=\"0\"]'); await tap('#btnTravarFicha'); await tap('[data-lado=\"A\"]'); await tap('#btnLadoMais'); setv('#fOutroAval','Bia'); await tap('#btnOutraFicha'); await tap('#btnDescVerMapa'); })()"); a = [await h1(), await ve('#btnDescDesistir'), await ve('#btnApagar')]
            t.ok('montagem da segunda ficha: dá para desistir dela, e não da sessão', a == ['Monte as duas xícaras', True, False], a); await t.js("(async()=>{ const b=document.querySelector('#btnDescDesistir'); if(b){ await tap(b); await tap('#btnFichaPendOk'); } })()"); d = desc(await sessao()); t.ok('e a sessão volta para onde estava', await h1() == 'Ficha travada' and len(d['fichas']) == 1, [await h1(), len(d['fichas'])])
            t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def remover():
        """tirar um item faz o de baixo subir para debaixo do dedo: o toque duplo tira um só, e "Desfazer" devolve tudo o que saiu"""
        async with Tela(nav, url, 390, 844) as t:
            await cria(t); await t.js("(async()=>{ await tap('[data-act=\"nova\"]'); for(const n of ['Ana','Eva','Ivo']){ setv('#fAval',n); await tap('#btnAddAval'); } await w(800); })()"); await duplo(t, '[data-act="rm-aval"]')
            r = await t.js("[...document.querySelectorAll('#app .chip')].map(c=>c.textContent.trim())"); t.ok('toque duplo no × de um nome tira um só', r == ['Eva', 'Ivo'], r); t.ok('console sem erros', not t.erros, t.erros)
        async with Tela(nav, url, 390, 844) as u:
            await cria(u); lista = lambda s: u.js("s=>[...document.querySelectorAll(s)].filter(e=>e.checkVisibility()).map(e=>e.parentElement.textContent.replace(/\\s+/g,' ').trim().slice(0,24))", s)
            await u.js("(async()=>{ await passo1(); await tap(prox()); await tap(prox()); for(const x of ['mel','uva','kiwi']) await anotaTermo(x); await w(800); })()"); D = '[data-act="rm-desc"]'; a = await lista(D); await duplo(u, D); b = await lista(D); await u.js("tap('#btnDesfazer')"); c = await lista(D)
            u.ok('toque duplo no × de um descritor tira um só, e "Desfazer" o devolve', len(a) == 3 and b == a[1:] and c == a, [a, b, c])
            await u.js("(async()=>{ await tap(prox()); for(const i of [0,1,2]) await tap(document.querySelectorAll('[data-sinal]')[i]); await w(800); })()"); D = '[data-act="sinal-rm"]'; a = await lista(D); await duplo(u, D); b = await lista(D); await u.js("tap('#btnDesfazer')"); c = await lista(D)
            u.ok('e no × de um sinal também', len(a) == 3 and b == a[1:] and c == a, [a, b, c]); u.ok('console sem erros', not u.erros, u.erros)
        return t.saida + u.saida
    async def repetido():
        """o segundo toque no mesmo lugar não vale em botão nenhum: nem desfaz o que o primeiro fez, nem reclama do campo que ele esvaziou, nem baixa outra vez. Só o − e o + respondem a toques seguidos"""
        async with Tela(nav, url, 390, 844) as t:
            baixou = []; t.pg.on('download', lambda d: baixou.append(d.suggested_filename)); h1, sessao, ve = await cria(t); erro = lambda: t.js("()=>{ const e=document.querySelector('#campoErr'); return e&&e.checkVisibility()?e.textContent:''; }")
            await t.js("(async()=>{ await tap('[data-act=\"nova\"]'); setv('#fAval','Ana'); await w(800); })()"); await duplo(t, '#btnAddAval'); r = [await erro(), await t.js("[...document.querySelectorAll('#app .chip')].map(c=>c.textContent.trim())")]; t.ok('toque duplo em "Adicionar" adiciona, sem reclamar do campo vazio', r == ['', ['Ana']], r)
            await t.js("(async()=>{ await tap('[data-act=\"rm-aval\"]'); await tap(btn(/^Embaralhar/)); await tap(btn(/^Só triângulo/)); await tap(document.querySelector('[data-nset]')); document.querySelector('#nPlus').scrollIntoView({block:'center'}); await w(800); })()"); n0 = int(await t.js("document.querySelector('#fN').value")); x, y, _, _ = await t.js(PONTO, '#nPlus')
            for _ in range(5): await t.pg.touchscreen.tap(x, y); await t.pg.wait_for_timeout(90)
            n1 = int(await t.js("document.querySelector('#fN').value")); t.ok('cinco toques seguidos no + somam cinco', n1 == n0 + 5, [n0, n1])
            await t.js("(async()=>{ await tap(btn(/^Comparação cega/)); setv('#fA','OCR 349'); setv('#fB','OCR 350'); setv('#fObjetivo','x'); confere(); await tap('#btnTravar'); await tap('#btnDescMontado'); await tap('#btnDescAgua'); await tap('#btnRelogio'); await w(800); })()"); await duplo(t, '#btnZerar'); r = (await sessao())['desc']['aguaEm']; t.ok('toque duplo em "Ainda não servi a água" zera, e não inicia de novo', not r and await ve('#btnDescAgua') and not await ve('.modal'), r)
            await t.js("(async()=>{ await aFicha(); await tap(prox()); await tap(prox()); await tap('#btnTermo0'); setv('#lexBusca','mel'); await w(800); })()"); await duplo(t, '.modal [data-termo="Mel"]'); r = [await erro(), len((await sessao())['desc']['fichas'][0]['descritores'])]; t.ok('toque duplo em "Anotar" anota uma vez: o segundo não tira o termo', r == ['', 1], r); await t.js("(async()=>{ await tap('#lexFechar'); await tap(prox()); setv('[data-sinaloutro=\"0\"]','giz'); await w(800); })()"); await duplo(t, '#btnSinalOutro0'); r = [await erro(), (await sessao())['desc']['fichas'][0]['sinais']['0']['itens']]; t.ok('e no do sinal também, sem reclamar do campo vazio', r[0] == '' and [x['sinal'] for x in r[1]] == ['giz'], r); await t.js("tap('[data-act=\"ficha-passo\"].icone')")
            await t.js("(async()=>{ await tap(prox()); await tap('#btnFichaOk'); await tap('[data-pref=\"0\"]'); await tap('#btnTravarFicha'); await esquerda('A'); await revela(); document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(800); })()"); await t.js("()=>{ for(const [id,re] of [['baixaCsv',/CSV/],['baixaJson',/JSON/]]) [...document.querySelectorAll('#app button')].find(b=>b.checkVisibility()&&re.test(b.textContent)).id=id; }")
            async with t.pg.expect_download(predicate=lambda d: d.suggested_filename.endswith('.json')): await duplo(t, '#baixaCsv'); await t.js("document.querySelector('#baixaJson').click()")   # o JSON sai por último: quando chega, os de antes já chegaram
            r = [n.rsplit('.', 1)[-1] for n in baixou]; t.ok('toque duplo em baixar traz um arquivo só', r == ['csv', 'json'], baixou); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def sozinho_triangulo():
        async with Tela(nav, url, 390, 844) as t:
            h1, sessao, ve = await cria(t); await t.js("(async()=>{ await nova(/^Embaralhar/,/^Só triângulo/,[]); await tap('#btnTravar'); await tap('#btnPreparar'); await tap('#btnMontado'); })()"); r = await ve('#btnRemontar')
            if r: await t.js("tap('#btnRemontar')")
            t.ok('sozinho no triângulo: antes da água, volta à montagem', r and await h1() == 'Monte as três xícaras', [r, await h1()]); await t.js("(async()=>{ await tap('#btnMontado'); await tap('#btnAgua'); await tap('#btnRelogio'); })()"); r = await ve('#btnZerar'); await t.js("(async()=>{ const b=document.querySelector('#btnZerar'); if(b) await tap(b); })()"); s = await sessao()
            t.ok('e o relógio da rodada também se zera', r and not s['tri']['etapa'].get('aguaEm') and await ve('#btnAgua'), [r, s['tri']['etapa']]); await t.js("tap('#btnAgua')"); a = [await h1(), await ve('.cup')]; await t.js("aProva()"); t.ok('até a hora de provar não há pergunta; liberada, ela aparece', a == ['Espere a infusão', False] and await h1() == 'Qual xícara é diferente?', [a, await h1()]); await t.js("tap('.cup')"); t.ok('marcou uma xícara, a montagem não volta', await h1() == 'Qual xícara é diferente?' and not await ve('#btnRemontar'), await h1())
            t.ok('uma rodada só no plano, nada registrado', not (await sessao())['tri']['rodadas']); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def revezamento():
        async with Tela(nav, url, 390, 844) as t:
            h1, sessao, ve = await cria(t); principal = lambda: t.js("[...document.querySelectorAll('#app .btn.primary')].filter(e=>e.checkVisibility()).map(e=>e.textContent.replace(/\\s+/g,' ').trim()).join('|')"); preenche = "await tap('#btnDescPronto'); await aFicha(); for(let i=0;i<4;i++) await tap(prox()||document.querySelector('#btnFichaOk')); await tap('[data-pref=\"0\"]'); await tap('#btnTravarFicha');"
            await t.js("(async()=>{ await nova(/^Revezamento/,/^Comparação cega/,['Ana','Bruno']); await tap('#btnTravar'); await tap('#btnDescVerMapa'); await tap('#btnDescMontado'); %s })()" % preenche)
            p, txt = await principal(), await t.js("document.querySelector('#app').innerText"); t.ok('falta gente do plano: a ação principal é a ficha que falta, e revelar fica ao lado', p == 'Bruno: nova ficha' and 'Falta: Bruno' in txt and await ve('#btnRevelar'), [p, txt[:260]])
            r = await t.js("async()=>{ await tap('#btnRevelar'); return document.querySelector('.modal').textContent; }"); t.ok('a janela de revelar diz quem ficou sem ficha', 'Bruno' in r and 'Ana' not in r, r); await t.js("tap('#revelarCancel')")
            await t.js("(async()=>{ setv('#fOutroAval',' bruno'); await tap('#btnOutraFicha'); })()"); txt = await t.js("document.querySelector('#app').innerText"); s = await sessao(); t.ok('"bruno" é o Bruno que montou: também recebe um par novo', await h1() == 'Ficha descritiva cega' and 'Bruno viu o mapa' in txt and len(s['desc']['fichas']) == 1, [await h1(), txt[:160]])
            if await h1() == 'Ficha descritiva cega': await t.js("tap('[data-act=\"prep-voltar\"]')")
            await t.js("(async()=>{ await tap('#app .btn.primary'); })()"); txt = await t.js("document.querySelector('#app').innerText"); t.ok('Bruno viu o mapa: recebe um par novo', await h1() == 'Ficha descritiva cega' and 'Bruno viu o mapa' in txt, txt[:200])
            await t.js("(async()=>{ await tap('#btnDescVerMapa'); await tap('#btnDescMontado'); %s })()" % preenche); p, s = await principal(), await sessao(); t.ok('todos com ficha: a ação principal é revelar', p == 'Revelar resultados' and [f['avaliador'] for f in s['desc']['fichas']] == ['Ana', 'Bruno'] and len(s['desc']['sorteios']) == 2, [p, [f['avaliador'] for f in s['desc']['fichas']]])
            t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def cego():
        """com quem prepara de um lado e quem prova do outro, a tela de prova nunca leva ao mapa"""
        async with Tela(nav, url, 390, 844) as t:
            h1, sessao, ve = await cria(t); await t.js("(async()=>{ await nova(/^Revezamento/,/^Só triângulo/,['Ana','Bruno']); await tap('#btnTravar'); await tap('#btnPreparar'); await tap('#btnMontado'); await tap('#btnProntoProvar'); })()"); volta = "!!document.querySelector('#btnRemontar,#btnVoltarMapa,[data-act=\"ver-mapa\"]')"; a = [await h1(), await t.js(volta)]; await t.js("aProva()"); b = [await h1(), await t.js(volta)]
            t.ok('no triângulo com quem prepara, a prova não volta à montagem', a == ['A água já foi servida?', False] and b == ['Qual xícara é diferente?', False], [a, b]); return t.saida
    return sum(await asyncio.gather(sozinho(), remover(), repetido(), sozinho_triangulo(), revezamento(), cego()), [])
