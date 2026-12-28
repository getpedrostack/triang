"""Escrever com o teclado do celular aberto.

digita: a página pede ao navegador que encolha junto com o teclado (interactive-widget=resizes-content; sem isso ele cobre o rodapé, e com ele a ação e os avisos). Com a página
encolhida, em cada lugar onde se escreve: o campo fica inteiro entre as barras, a ação continua à vista, o aviso que aparece enquanto se digita também, e fechar o teclado não tira
a pessoa do lugar. digitatablet e digitadeitado: o mesmo no tablet, em pé e deitado, e no celular deitado, onde a altura escolhe o desenho da página: abrir o teclado não pode trocá-lo
(o tablet deitado virava celular deitado, e o campo pulava de coluna). Onde o navegador não sabe encolher (Safari antes do 27.3), pelo menos o aviso sobe acima do teclado.
O teclado é imitado pelo tamanho da janela: o navegador do teste não tem um. Até a v2.27, a ação ficava atrás dele nos onze lugares.
"""
import asyncio
from barras import tamanho
from toques import PREPARA

P4 = "for(let i=0;i<3;i++) await tap(prox()); await tap(btn(/^Percebi algo/));"
ENTER = "document.querySelector('%s').dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true,cancelable:true}))"
RODADA = "await nova(/^Revezamento/,/^Só triângulo/,['Ana','Bruno']); await tap('#btnTravar'); await segue(3); await aProva(); await tap('.cup'); await tap('#btnConfirmar'); await tap('#btnProxima'); document.querySelectorAll('#app details').forEach(d=>d.open=true); await w();"
LUGARES = [  # onde · como chegar · campo · ação · o que provoca um aviso enquanto se digita
    ('configuração, código', "await tap('[data-act=\"nova\"]');", '#fA', '#btnTravar', ''),
    ('configuração, objetivo', "await tap('[data-act=\"nova\"]');", '#fObjetivo', '#btnTravar', ''),
    ('avaliador repetido', "await tap('[data-act=\"nova\"]'); setv('#fAval','Ana'); await tap('#btnAddAval'); setv('#fAval','Ana');", '#fAval', '#btnTravar', "document.querySelector('#btnAddAval').click()"),
    ('cheiro do pó, na bancada', "await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnDescMontado');", '#seco1', '#btnDescAgua', ''),
    ('cheiro da crosta, com o relógio', "await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnDescMontado'); await tap('#btnDescAgua');", '#crosta1', '#btnLivreOk', ''),
    ('impressão livre, com o relógio', "await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnDescMontado'); await tap('#btnDescAgua'); await aProva();", '#livre1', '#btnLivreOk', ''),
    ('janela de termos', "await passo1(); await tap(prox()); await tap(prox()); await tap('#btnTermo0');", '#lexBusca', '#lexFechar', ''),
    ('guia, com minhas palavras', "await passo1(); await tap(prox()); await tap(prox()); await tap('#btnGuia0'); await tap('.modal [data-g=\"onde\"][data-v=\"sabor\"]'); await tap('.modal [data-g=\"palavras\"]');", '#guiaPalavras', '#btnPalavras', ''),
    ('ao esfriar', "await passo1(); await tap(prox()); await tap(prox());", '#esfriar1', '#app .acts-fixas .btn.primary', ''),
    ('outro sinal, repetido', "await passo1(); " + P4 + " setv('#sinalOutro0','papelão molhado'); " + ENTER % '#sinalOutro0' + "; await w(700); setv('#sinalOutro0','papelão molhado');", '#sinalOutro0', '#btnFichaOk', ENTER % '#sinalOutro0'),
    ('por que escolheu', "await passo1(); for(let i=0;i<3;i++) await tap(prox()); await tap('#btnFichaOk'); await tap('[data-pref=\"0\"]');", '#prefJust', '#btnTravarFicha', ''),
    ('janela do desvio', RODADA + " await tap('[data-act=\"desvio\"]');", '#desvioTxt', '.modal :is(.actions,.actions-2):last-child .btn', ''),
    ('janela de invalidar', RODADA + " await tap('[data-act=\"invalidar\"]'); await tap([...document.querySelectorAll('.modal button')].find(b=>/^Outro/.test(b.textContent.trim())));", '#invMotivo', '.modal :is(.actions,.actions-2):last-child .btn', ''),
    ('prévia do .alog', "await tap('[data-act=\"nova\"]'); await put('OCR 349.alog','A');", '#alogCod', '#alogAplicar', '')]
# o campo entre as duas barras, com uma folga (vao), e nada por cima dele; a ação e o aviso inteiros na tela, e o aviso fora do campo
VE = """([campo,acao])=>{ const c=document.querySelector(campo), a=[...document.querySelectorAll(acao)].filter(e=>e.checkVisibility()).pop(), t=document.querySelector('#toastRoot').firstChild, dentro=e=>{ if(!e) return null; const r=e.getBoundingClientRect(); return r.top>=-1&&r.bottom<=innerHeight+1; }, r=c.getBoundingClientRect(), b=document.querySelector('#app .acts-fixas'), bar=c.closest('.modal')?document.querySelector('.modal .box > :is(.actions,.actions-2):last-child'):b, solta=!!bar&&getComputedStyle(bar).position!=='sticky', q=t&&t.getBoundingClientRect(),
    barra=solta?null:bar, k=barra&&barra.getBoundingClientRect(), pe=k&&k.left<r.right&&k.right>r.left?barra:null, vao=pe?Math.round(pe.getBoundingClientRect().top-r.bottom):99;
  const porCima=[.08,.5,.92].map(y=>document.elementFromPoint(r.left+Math.min(40,r.width/2),r.top+r.height*y)).filter(e=>!e||e!==c&&!c.contains(e)&&!e.contains(c)).map(e=>e?e.className||e.tagName:'fora'), cab=r.height<=innerHeight-160;
  return { campo:cab?dentro(c)&&!porCima.length&&vao>=8:true, porCima, vao, acao:dentro(a), solta, aviso:dentro(t), livre:!q||q.bottom<=r.top||q.top>=r.bottom||q.right<=r.left||q.left>=r.right, avisoEm:q&&[Math.round(q.top),Math.round(q.bottom)], foco:document.activeElement===c, y:Math.round(r.top), alto:Math.round(r.height), em:(k=>[r.left-(k?k.getBoundingClientRect().left:0), r.width, r.top+(k?k.scrollTop-k.getBoundingClientRect().top:scrollY)].map(Math.round))(c.closest('.modal .box')), vaos:Math.round(innerHeight-(bar?bar.offsetHeight:0)) }; }"""
QUADROS = "()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(r))))"
# o aviso dura 2,2 s: aparece e se mede na mesma chamada, porque com o computador ocupado a ida e volta ao navegador passa disso
ALTO = "s=>{ const e=document.querySelector(s); document.querySelectorAll('#app details').forEach(d=>{ if(d.contains(e)) d.open=true; }); e.scrollIntoView({block:'center'}); const r=e.getBoundingClientRect(); return [r.left+Math.min(60,r.width/2), r.top+r.height/2]; }"


async def digita(nav, url, Tela, parte='celular'):
    sem = asyncio.Semaphore(6)   # páginas abertas ao mesmo tempo, somando os tamanhos: com o dobro o navegador do teste caiu

    async def lugar(qual, fonte, tams):
        """chega ao lugar uma vez e escreve nele em cada tamanho de tela: [tamanho, o que deu, as medidas]"""
        onde, chega, campo, acao, avisa = qual; R = []
        t = Tela(nav, url, *tams[0][:2]); t.dedo = True
        async with t:
            t.fonte = fonte; await t.abre(); await t.js(PREPARA); await t.js("(async()=>{ " + chega + " })()"); valor = await t.js("s=>document.querySelector(s).value", campo); ve = lambda: t.js(VE, [campo, acao])
            for l, a, teclado in tams:
                await tamanho(t, l, a); await t.js("()=>{ document.activeElement.blur(); return w(760); }"); await t.pg.touchscreen.tap(*await t.js(ALTO, campo)); await t.js("([s,v])=>{ setv(s,v); return w(60); }", [campo, valor]); z = (await ve())['em']   # o valor, depois do toque: sair do campo põe na lista o nome que ficou nele
                await tamanho(t, l, a - teclado); await t.js(QUADROS); m = await ve(); aviso, em = True, None
                if avisa: x = await t.js("([x,a])=>{ eval(x); return (" + QUADROS + ")().then(()=>(" + VE + ")(a)); }", [avisa, [campo, acao]]); aviso = x['aviso'] and x['livre']; em = x['avisoEm'], x['y']; await t.js("()=>{ document.querySelector('#toastRoot').innerHTML=''; }")
                await t.pg.keyboard.type('a'); await t.js(QUADROS); d = await ve(); await tamanho(t, l, a); await t.js(QUADROS); f = await ve()
                R.append(((l, a, teclado), onde, {'campo': m['campo'] and d['campo'], 'ação': m['acao'] or m['solta'] and m['vaos'] < 160, 'aviso': aviso, 'foco': m['foco'] and f['foco'], 'fechou': f['campo'], 'desenho': all(abs(p - q) <= 2 for o in (m, d, f) for p, q in zip(z, o['em']))}, dict(d, era=z, avisoCampo=em)))
            return R, t.erros

    async def telas(fonte, *tams):
        async def cada(x):
            async with sem: return await lugar(x, fonte, tams)
        T = await asyncio.gather(*[cada(x) for x in LUGARES]); saida = []
        for tam in tams:
            R = [r for v, _ in T for r in v if r[0] == tam]; nome = '%d×%d%s, teclado de %d: ' % (tam[0], tam[1], ' com letra a %d %%' % (fonte / .16) if fonte else '', tam[2])
            for q, diz in (('campo', 'o campo em uso fica inteiro entre as barras, sem encostar nelas'), ('ação', 'a ação continua à vista'), ('aviso', 'o aviso aparece acima do teclado e não cobre o campo'), ('foco', 'o campo não perde o foco'), ('fechou', 'fechar o teclado deixa o campo à vista'), ('desenho', 'abrir o teclado não troca o desenho da página: o campo na mesma coluna, com a mesma largura e a mesma altura do texto acima')):
                ruins = [(o, {k: d[k] for k in (('era', 'em') if q == 'desenho' else ('avisoCampo', 'alto', 'vaos') if q == 'aviso' else ('y', 'alto', 'porCima', 'vao', 'vaos', 'solta', 'avisoEm'))}) for _, o, v, d in R if not v[q]]; saida.append(('ok     ' if not ruins else 'FALHA  ') + nome + diz + ('' if not ruins else ' · %d de %d: %s' % (len(ruins), len(R), ruins[:6])))
        er = [e for _, x in T for e in x]; return saida + [('ok     ' if not er else 'FALHA  ') + 'console sem erros' + ('' if not er else ' · ' + str(er[:3]))]

    TABLETS = ((768, 1024, 330), (1024, 768, 380), (1180, 820, 400), (800, 1280, 380), (1280, 800, 400))
    partes = {'celular': [lambda: meta(), lambda: cobre(), lambda: telas(None, (390, 844, 336), (360, 640, 260), (320, 568, 216)), lambda: telas(32, (390, 844, 336))], 'tablet': [lambda: telas(None, *TABLETS), lambda: solta(), lambda: regras()], 'deitado': [lambda: telas(None, (844, 390, 200), (740, 360, 190))]}

    async def meta():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); m = await t.js("document.querySelector('meta[name=viewport]').content"); t.ok('a página pede para encolher junto com o teclado', 'interactive-widget=resizes-content' in m, m); return t.saida

    async def solta():
        """o desenho só fica preso enquanto se escreve: virar, fechar o teclado ou sair do campo devolve o do tamanho em que a tela ficou"""
        FORMA = "()=>{ const c=getComputedStyle(document.querySelector('#app .tela')), x=document.querySelector('#livre1').getBoundingClientRect(); return [c.display, c.gridTemplateColumns, getComputedStyle(document.querySelector('#topbar')).top!=='0px', Math.round(x.left), Math.round(x.width)]; }"
        t = Tela(nav, url, 1024, 768); t.dedo = True
        async with t:
            await t.abre(); await t.js(PREPARA); await t.js("(async()=>{ " + next(x[1] for x in LUGARES if x[2] == '#livre1' and '#btnDescAgua' in x[1]) + " })()"); livre, certo = {}, {}
            for x in ((1024, 768), (768, 1024), (844, 390), (844, 190)): await tamanho(t, *x); livre[x] = await t.js(FORMA)
            async def escreve(l, a, teclado): await tamanho(t, l, a); await t.js("()=>w(760)"); await t.pg.touchscreen.tap(*await t.js(ALTO, '#livre1')); await tamanho(t, l, a - teclado); await t.js(QUADROS)
            sai = lambda: t.js("()=>document.activeElement.blur()"); quem = lambda: t.js("document.activeElement.id")
            await escreve(1024, 768, 380); certo['escrevendo'] = await t.js(FORMA) == livre[1024, 768] and await quem() == 'livre1'
            await tamanho(t, 768, 694); await tamanho(t, 768, 1024); certo['virou com o teclado aberto e o fechou'] = await t.js(FORMA) == livre[768, 1024]
            await sai(); await escreve(768, 1024, 330); await tamanho(t, 1024, 388); await tamanho(t, 1024, 768); certo['virou para deitado, ainda no campo'] = await t.js(FORMA) == livre[1024, 768] and await quem() == 'livre1'
            await sai(); await escreve(768, 1024, 330); await sai(); await tamanho(t, 768, 1024); await tamanho(t, 844, 390); certo['fechou e virou'] = await t.js(FORMA) == livre[844, 390]
            await escreve(844, 390, 200); preso = await t.js(FORMA) == livre[844, 390]; await sai(); await t.js("()=>w(1200)"); certo['saiu do campo e a altura não voltou'] = preso and await t.js(FORMA) == livre[844, 190]
            t.ok('o desenho fica como estava só enquanto se escreve', all(certo.values()) and len({str(v) for v in livre.values()}) == 4, [certo, livre]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def regras():
        """segurar o desenho custa: refaz o estilo da página inteira. Entrar num campo não paga por isso, e abrir o teclado só mexe nas regras que iam mudar. A v2.28 em obras mexia em todas a cada campo, e num aparelho lento entrar num campo ia de 22 a 116 ms"""
        PRESAS = "()=>[...document.querySelector('style').sheet.cssRules].filter(r=>r.media&&/^(not )?all$/.test(r.media.mediaText)).length"; VALEM = "()=>[...document.querySelector('style').sheet.cssRules].filter(r=>r.media&&/height|orientation/.test(r.media.mediaText)).map(r=>matchMedia(r.media.mediaText).matches)"; L = {}
        for l, a, teclado in ((390, 844, 336), (1024, 768, 380)):
            t = Tela(nav, url, l, a); t.dedo = True
            async with t:
                await t.abre(); await t.js(PREPARA); await t.js("tap('[data-act=\"nova\"]')"); await t.js("()=>w(760)"); v = []
                for h in (a - teclado, a): await tamanho(t, l, h); v.append(await t.js(VALEM))
                mudam = sum(x != y for x, y in zip(*v)); await t.js("()=>w(760)"); await t.pg.touchscreen.tap(*await t.js(ALTO, '#fObjetivo')); campo = await t.js("document.activeElement.id"); entrou = await t.js(PRESAS)
                await tamanho(t, l, a - teclado); await t.js(QUADROS); abriu = await t.js(PRESAS); await tamanho(t, l, a); await t.js(QUADROS); L[l] = [campo, entrou, abriu, await t.js(PRESAS), mudam, len(v[0])]; er = t.erros
        t.ok('entrar num campo não mexe nas regras da página; o teclado, só nas que iam mudar, e fechá-lo as devolve', all(x[:4] == ['fObjetivo', 0, x[4], 0] and 0 < x[4] < x[5] for x in L.values()), L); t.ok('console sem erros', not er, er); return t.saida

    async def cobre():
        """o teclado que cobre a página: só a parte vista encolhe, e ampliar com dois dedos não é teclado"""
        async with Tela(nav, url, 390, 844) as t:
            await t.ctx.add_init_script("(()=>{ const v=new EventTarget(); Object.assign(v,{width:390,height:844,offsetTop:0,offsetLeft:0,scale:1}); Object.defineProperty(window,'visualViewport',{value:v}); window.vista=(h,o,e)=>{ Object.assign(v,{height:h,offsetTop:o||0,scale:e||1}); v.dispatchEvent(new Event('resize')); v.dispatchEvent(new Event('scroll')); }; })()")
            await t.abre(); await t.js(PREPARA); await t.js("(async()=>{ await tap('[data-act=\"nova\"]'); setv('#fAval','Ana'); await tap('#btnAddAval'); })()"); L = []
            for h, o, e in ((844, 0, 1), (508, 0, 1), (508, 120, 1), (600, 0, 1.4), (844, 0, 1)):
                await t.js("async ([h,o,e])=>{ document.querySelector('#toastRoot').innerHTML=''; await w(760); vista(h,o,e); setv('#fAval','Ana'); document.querySelector('#btnAddAval').click(); await w(60); }", [h, o, e]); L.append(await t.js("()=>Math.round(document.querySelector('.toast').getBoundingClientRect().bottom)"))
            t.ok('teclado que cobre: o aviso sobe acima dele, acompanha a parte vista e volta ao pé quando ele fecha; ampliar não o move', L[0] == L[3] == L[4] and L[1] <= 508 and 508 < L[2] <= 628 and L[1] > 380, L); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    return sum(await asyncio.gather(*[f() for f in partes.get(parte, [])]), [])
