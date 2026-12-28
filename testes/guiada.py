"""A prova guiada pelo relógio (desde a v2.37): o que a tela manda fazer, o que ela deixa escrever e o que ela segura, minuto a minuto, com o relógio do aparelho adiantado de propósito.

guiada: quem prova sozinho monta, embaralha, cheira o pó, serve, cheira a crosta, quebra aos 4:00, espera até 8:00, prova e segue. Em cada minuto pedido (3:59, 4:00, 5:30, 7:59, 8:00, 8:01, 12:00) confere o título, os campos à vista,
a contagem nas duas xícaras, a linha de etapas e o botão; que nada abre a primeira prova antes dos 8:00; que o que se escreve não se perde nem sai do lugar quando a etapa muda; recarga, aparelho bloqueado e app fechado no meio;
os desvios (provar antes, sem relógio, relógio acertado), outro método de preparo, som e vibração, duas pessoas, triângulo e pares, e o que se escreveu no relatório, nas exportações e no backup.
GUIADA=minutos,recarga roda só essas partes. PAGINA=versoes/index_vX.html roda contra outra versão. GUIADA_FOTOS=pasta fotografa cada etapa.
"""
import asyncio, functools, json, os, re
from barras import tamanho
from toques import PREPARA, CAPTA
from direcional import RELOGIO
from identidade import MONTA

PAG = '/' + os.environ.get('PAGINA', 'index.html')
# conta o que o aparelho toca e vibra; o navegador do teste não tem alto-falante nem motor
AVISOS = """(()=>{ window.avisou=[]; Object.defineProperty(navigator,'vibrate',{configurable:true,value:p=>{ avisou.push('vibra '+[].concat(p).join('-')); return true; }}); const C=window.AudioContext; if(C){ const o=C.prototype.createOscillator; C.prototype.createOscillator=function(){ const x=o.call(this), s=x.start.bind(x); x.start=t=>{ avisou.push('bipe'); s(t); }; return x; }; } })()"""
JEITO = r"""()=>{ window.lim=t=>String(t||'').replace(/\u00a0/g,' ').replace(/\s+/g,' ').trim(); window.vis=e=>!!e&&e.checkVisibility({visibilityProperty:true});
  /* o relógio do aparelho vai para m:s depois da água, e o app dá um tique */
  window.em=(m,s,k=0)=>{ const t0=Number(document.querySelector('#clock').dataset.t0), j=Number(localStorage.getItem('teste_salto')||0); localStorage.setItem('teste_salto', j+t0+(m*60+s)*1000+k-Date.now()); window.tique(); };
  window.ve=()=>{ const q=s=>[...document.querySelectorAll(s)].filter(vis), b=q('#app .acts-fixas .btn.big')[0];
    return { k:(document.querySelector('#bancada')||{dataset:{}}).dataset.k||'', h1:lim(document.querySelector('#app h1').textContent), lead:lim(q('#app .lead, #app .lead span').map(e=>e.innerText).pop()), campos:q('#app textarea').map(e=>e.id).join(' '), relogio:lim(q('#clock .clock-l > .on, #clock .clock-l > p').map(e=>e.innerText)[0]), hora:lim((q('#clock .clock-t')[0]||{}).textContent),
      prazos:q('#bancada .prazo').map(e=>lim(e.textContent)), botao:b?lim(b.innerText):'', fechado:b?b.disabled:null, linha:[...document.querySelectorAll('.linha-e > li')].map(e=>e.classList.contains('feita')?'x':e.getAttribute('aria-current')==='step'?'o':'.').join('') }; };
  window.escreve=(id,t)=>{ const e=document.querySelector(id); e.focus({preventScroll:true}); e.value+=t; e.dispatchEvent(new Event('input',{bubbles:true})); };
  window.modal=()=>lim((document.querySelector('.modal')||{innerText:''}).innerText); }"""


async def guiada(nav, url, Tela, captura):
    fotos = os.environ.get('GUIADA_FOTOS')
    async def abre_em(minhas, l=393, a=791, prefs=None):
        T = type('Tela', (Tela,), {'prefs': prefs}) if prefs else Tela
        t = T(nav, url, l, a); t.dedo = True; await t.__aenter__(); minhas.append(t); await t.ctx.add_init_script(RELOGIO); await t.ctx.add_init_script(CAPTA); await t.ctx.add_init_script(AVISOS); await volta(t); return t
    async def volta(t): await t.abre(PAG); await t.js(PREPARA); await t.js(JEITO)
    async def fecha(t): t.ok('console sem erros', not t.erros, t.erros[:2]); await t.__aexit__(None, None, None); return t.saida
    async def foto(t, nome):
        if fotos: os.makedirs(fotos, exist_ok=True); await t.pg.wait_for_timeout(300); await t.pg.screenshot(path='%s/%dx%d_%s.png' % (fotos, *t.tam, nome))
    async def cabe(t, onde): r = await t.js("n=>audit(n)", onde); t.ok(onde + ' cabe e lê bem', r.endswith(': ok'), r)
    ultima = lambda st: st['sessoes'][-1]
    async def bancada(t, **o):
        await t.js(MONTA, dict({'a': 'OCR 369', 'b': 'OCR 370'}, **o)); await t.js("tap('#btnDescMontado')")
    AROMA = {'seco': ['nozes', 'grama'], 'crosta': ['cacau', 'milho'], 'quebra': ['flor', 'terra']}

    async def minutos(abre, l, a):
        t = await abre(l, a); t.tam = (l, a); await bancada(t); v = await t.js("ve()")
        t.ok('antes da água: cheirar o pó, com um campo por xícara e nada de gosto', v['k'] == 'po' and v['campos'] == 'seco0 seco1' and re.search('p[oó]', v['h1']), v)
        t.ok('a ação é servir a água, e o relógio espera', 'servir a água' in v['botao'] and v['fechado'] is False and v['hora'] == '0:00' and v['linha'] == 'o......', v)
        t.ok('as duas xícaras dizem quando se prova', len(v['prazos']) == 2 and v['prazos'][0] == v['prazos'][1] and '8 min' in v['prazos'][0], v['prazos'])
        await t.js("()=>{ escreve('#seco0','nozes'); escreve('#seco1','grama'); }"); await cabe(t, 'pó'); await foto(t, '1_po')
        await t.js("tap('#btnDescAgua')"); v = await t.js("ve()")
        t.ok('servida a água, a tela passa à infusão sozinha', v['k'] == 'infusao' and v['campos'] == 'crosta0 crosta1' and v['linha'] == 'xo.....', v)
        t.ok('diz o que vem e quanto falta', re.search(r'crosta em 3:5\d|crosta em 4:00', v['relogio']) and all(re.search(r'7:5\d|8:00', x) for x in v['prazos']) and len(v['prazos']) == 2, v)
        t.ok('e o botão diz por que espera', v['fechado'] is True and '8:00' in v['botao'], v['botao'])
        await t.js("()=>{ escreve('#crosta0','cacau'); escreve('#crosta1','milho'); }"); await cabe(t, 'infusão'); await foto(t, '2_infusao')
        v = await t.js("()=>{ em(3,59); return ve(); }"); t.ok('3:59: ainda não é hora de quebrar', v['k'] == 'infusao' and '0:01' in v['relogio'] and not re.search('Quebre', v['h1']), v)
        v = await t.js("()=>{ em(4,0); return ve(); }"); t.ok('4:00: quebre a crosta', v['k'] == 'quebra' and 'Quebre a crosta' in v['h1'] and 'colher' in v['lead'] and v['campos'] == 'quebra0 quebra1' and v['linha'] == 'xxo....', v); await cabe(t, 'quebra'); await foto(t, '3_quebra')
        await t.js("()=>{ escreve('#quebra0','flor'); escreve('#quebra1','terra'); }")
        v = await t.js("()=>{ em(5,30); return ve(); }"); t.ok('5:30: o nariz, enquanto esfria', v['k'] == 'aroma' and v['campos'] == 'quebra0 quebra1' and v['prazos'] == ['Prova em 2:30'] * 2 and v['fechado'] is True and v['linha'] == 'xxxo...', v); await cabe(t, 'aroma'); await foto(t, '4_aroma')
        v = await t.js("()=>{ em(7,59); return ve(); }"); t.ok('7:59: a primeira prova ainda não abriu', v['k'] == 'aroma' and 'livre' not in v['campos'] and 'nariz' not in v['campos'] and v['fechado'] is True and v['prazos'] == ['Prova em 0:01'] * 2, v)
        v = await t.js("()=>{ em(7,59); const b=document.querySelector('#btnLivreOk'); if(b){ b.disabled=false; b.dataset.nada='1'; b.click(); delete b.dataset.nada; } return ve(); }"); await t.js('w(600)'); s = ultima(await t.store()); t.ok('7:59: nem o botão forçado passa, dizendo que nada veio', s['desc']['etapa']['fase'] == 'livre' and v['k'] == 'aroma', [v['k'], s['desc']['etapa']])
        v = await t.js("()=>{ em(8,0); return ve(); }"); t.ok('8:00: a primeira prova abre sozinha', v['k'] == 'prova' and v['h1'] == 'Primeira prova' and v['campos'] == 'livre0 nariz0 livre1 nariz1' and v['fechado'] is False and v['linha'] == 'xxxxo..', v)
        t.ok('e manda conferir a temperatura', re.search('queima|confort', v['lead']), v['lead']); await cabe(t, 'primeira prova'); await foto(t, '5_prova')
        t.ok('nada do que se cheirou se perdeu', ultima(await t.store())['desc']['fichas'][0].get('aromas') == {str(p): {k: AROMA[k][p] for k in AROMA} for p in (0, 1)}, ultima(await t.store())['desc']['fichas'][0].get('aromas'))
        await t.js("()=>{ em(8,1); escreve('#livre0','mel'); escreve('#livre1','limão'); escreve('#nariz0','baunilha'); }"); await t.js('w(600)'); f = ultima(await t.store())['desc']['fichas'][0]
        t.ok('8:01: a impressão entra, com a hora em que se provou', f['livre'] == {'0': 'mel', '1': 'limão'} and f['aromas']['0'].get('nariz') == 'baunilha' and f.get('minInicio') == 8 and f.get('provaEm'), [f['livre'], f.get('minInicio')])
        await t.js("tap('#btnLivreOk')"); v = await t.js("()=>{ em(12,0); return ve(); }"); t.ok('12:00: a ficha continua, na reavaliação', '1 de 4' in await t.js("lim(document.querySelector('.sobre').textContent)") and v['linha'] == 'xxxxxo.', v); await cabe(t, 'ficha aos 12:00'); await foto(t, '6_ficha')
        f = ultima(await t.store())['desc']['fichas'][0]; t.ok('a hora da prova é a do primeiro gole, não a de agora', f['minInicio'] == 8, f['minInicio']); return await fecha(t)

    async def escrevendo(abre):
        """a etapa muda com a pessoa no meio da palavra"""
        t = await abre(); await bancada(t); await t.js("tap('#btnDescAgua')"); await t.js("()=>{ em(7,58); escreve('#quebra1','flor de laran'); }")
        y = await t.js("Math.round(document.querySelector('#quebra1').getBoundingClientRect().top)"); await t.js("()=>em(8,0)"); d = await t.js("()=>({ foco:document.activeElement.id, texto:document.querySelector('#quebra1').value, y:Math.round(document.querySelector('#quebra1').getBoundingClientRect().top), v:ve() })")
        t.ok('aos 8:00 o campo em uso fica com o foco, o texto e o lugar', d['foco'] == 'quebra1' and d['texto'] == 'flor de laran' and abs(d['y'] - y) <= 1, [y, d]); t.ok('e os da primeira prova aparecem junto', 'livre0' in d['v']['campos'] and 'livre1' in d['v']['campos'] and d['v']['fechado'] is False, d['v'])
        await t.js("()=>escreve('#quebra1','jeira')"); await t.js("()=>{ em(8,20); escreve('#livre1','mel'); tique(); }"); await t.js('w(600)'); f = ultima(await t.store())['desc']['fichas'][0]
        t.ok('termina a palavra e passa ao gole sem perder nada', f['aromas']['1']['quebra'] == 'flor de laranjeira' and f['livre']['1'] == 'mel', [f.get('aromas'), f['livre']]); v = await t.js("ve()"); t.ok('largado o campo, o que passou se recolhe', v['campos'] == 'livre0 nariz0 livre1 nariz1', v['campos'])
        await t.js("tap('#btnAromas')"); v = await t.js("ve()"); t.ok('e volta com um toque, para completar', v['campos'] == 'seco0 crosta0 quebra0 livre0 nariz0 seco1 crosta1 quebra1 livre1 nariz1', v['campos']); await cabe(t, 'todos os campos abertos'); await fecha(t)
        u = await abre(); await bancada(u); await u.js("tap('#btnDescAgua')"); await u.js("()=>{ em(5,30); escreve('#quebra1','flor'); }"); m = []
        for l, a in ((791, 393), (393, 791)): await tamanho(u, l, a); m.append(await u.js("()=>{ const e=document.querySelector('#quebra1'), r=e.getBoundingClientRect(), b=document.querySelector('.acts-fixas').getBoundingClientRect(); return [document.activeElement.id, e.value, r.top>=0&&r.bottom<=innerHeight&&!(b.top<r.bottom&&b.bottom>r.top&&b.left<r.right&&b.right>r.left), ve().k]; }"))
        u.ok('virar o aparelho no meio da palavra: o campo continua à vista, com o texto e na mesma etapa', m == [['quebra1', 'flor', True, 'aroma']] * 2, m); return t.saida + await fecha(u)

    async def recarga(abre):
        t = await abre(); await bancada(t); await t.js("tap('#btnDescAgua')"); await t.js("()=>escreve('#crosta0','cacau')"); await t.js("()=>em(5,30)"); await t.js('w(600)'); await volta(t); v = await t.js("ve()")
        await t.js("async()=>{ const b=document.querySelector('[data-act=\"continuar\"], [data-act=\"abrir\"]'); if(!document.querySelector('#bancada')&&b) await tap(b); const p=document.querySelector('#btnDescPronto'); if(p) await tap(p); }"); v = await t.js("()=>{ tique(); return ve(); }")
        t.ok('recarregar aos 5:30 volta à mesma etapa, com o relógio certo', v['k'] == 'aroma' and re.match(r'5:3\d', v['hora']) and all(re.search(r'2:[12]\d|2:30', x) for x in v['prazos']), v)
        await t.js("tap('#btnAromas')"); t.ok('e com o que se escreveu', await t.js("document.querySelector('#crosta0').value") == 'cacau')
        await t.js("()=>em(9,10)"); v = await t.js("ve()"); t.ok('aparelho bloqueado dos 5:30 aos 9:10: acorda na primeira prova', v['k'] == 'prova' and v['fechado'] is False, v)
        await t.js("()=>escreve('#livre0','mel')"); await t.js('w(600)'); await volta(t); await t.js("async()=>{ const b=document.querySelector('[data-act=\"continuar\"], [data-act=\"abrir\"]'); if(!document.querySelector('#bancada')&&b) await tap(b); const p=document.querySelector('#btnDescPronto'); if(p) await tap(p); }"); v = await t.js("ve()")
        t.ok('fechado no meio da prova, volta com a impressão', v['k'] == 'prova' and await t.js("document.querySelector('#livre0').value") == 'mel', v); f = ultima(await t.store())['desc']['fichas'][0]; t.ok('sem mudar a hora do primeiro gole', f['minInicio'] == 9.2, f['minInicio']); return await fecha(t)

    async def desvios(abre):
        t = await abre(); await bancada(t); await t.js("tap('#btnDescAgua')"); await t.js("()=>em(5,12)"); await t.js("tap('#btnProvarJa')"); m = await t.js("modal()"); t.ok('provar antes pede confirmação e diz o risco', '5:12' in m and re.search('queima', m) and re.search('desvio', m), m[:200]); await cabe(t, 'janela de provar antes')
        await t.js("tap('#btnProvarJaOk')"); v = await t.js("ve()"); f = ultima(await t.store())['desc']['fichas'][0]; t.ok('libera e registra o desvio', v['k'] == 'prova' and f.get('liberada') == 5.2, [v['k'], f.get('liberada')]); await fecha(t)
        u = await abre(); await bancada(u); await u.js("tap('#btnAguaFoi')"); await cabe(u, 'janela de acertar o relógio'); await u.js("async()=>{ for(let i=0;i<9;i++){ document.querySelector('.modal [data-act=\"acerto\"][data-d=\"30\"]').click(); } await w(); }"); m = await u.js("lim(document.querySelector('#acertoT').textContent)"); u.ok('a água já foi: nove toques de 30 s', re.match('4:3', m), m)
        await u.js("tap('#btnAcertoOk')"); v = await u.js("ve()"); so = ultima(await u.store())['desc']['sorteios'][-1]; u.ok('o relógio começa no meio da quebra', v['k'] == 'quebra' and re.match('4:3', v['hora']) and so.get('acerto'), [v['k'], v['hora'], so])
        await u.js("tap('#btnRelogio')"); await u.js("async()=>{ document.querySelector('.modal [data-act=\"acerto\"][data-d=\"-30\"]').click(); await w(); await tap('#btnAcertoOk'); }"); v = await u.js("ve()"); u.ok('e se acerta para trás', re.match('4:0', v['hora']), v['hora'])
        await u.js("tap('#btnRelogio')"); await u.js("tap('.modal #btnZerar')"); v = await u.js("ve()"); s = ultima(await u.store()); u.ok('toque sem querer: volta para antes da água', v['k'] == 'po' and not s['desc'].get('aguaEm') and v['hora'] == '0:00', [v['k'], s['desc'].get('aguaEm')])
        await u.js("tap('#btnAguaFoi')"); await u.js("tap('#btnSemRelogio')"); v = await u.js("ve()"); u.ok('sem relógio: a primeira prova abre, sem contagem nenhuma', v['k'] == 'prova' and v['hora'] == '' and not v['prazos'] and 'livre0' in v['campos'], v); await cabe(u, 'sem relógio')
        await u.js("tap('#btnComRelogio')"); v = await u.js("ve()"); u.ok('e se volta atrás', v['k'] == 'po', v['k'])
        await u.js("tap('#btnAguaFoi')"); await u.js("tap('#btnSemRelogio')"); await u.js("()=>escreve('#livre0','mel')"); await u.js('w(600)'); f = ultima(await u.store())['desc']['fichas'][0]; u.ok('quem já provou sem o relógio não o liga depois: a hora do gole seria inventada', not await u.js("vis(document.querySelector('#btnComRelogio'))") and f.get('provaEm') and f.get('minInicio') is None, [f.get('provaEm'), f.get('minInicio')]); await fecha(u)
        x = await abre(); await bancada(x); await x.js("tap('#btnDescAgua')"); await x.js("()=>em(8,30)"); await x.js("()=>escreve('#livre0','mel')"); await x.js("()=>em(9,0)"); await x.js("tap('#btnRelogio')"); await x.js("async()=>{ for(let i=0;i<25;i++) document.querySelector('.modal [data-act=\"acerto\"][data-d=\"-30\"]').click(); await w(); }"); m = await x.js("lim(document.querySelector('#acertoT').textContent)"); await x.js("tap('#btnAcertoOk')")
        await x.js('w(600)'); f = ultima(await x.store())['desc']['fichas'][0]; x.ok('o relógio não se acerta para depois do primeiro gole', re.match(r'0:[23]\d', m) and f['minInicio'] == 0, [m, f['minInicio']]); return t.saida + u.saida + await fecha(x)

    async def metodo(abre):
        t = await abre(); await t.js(MONTA.replace("await tap('#btnTravar')", "setv('#p_metodo','V60'); await w(); await tap('#btnTravar')"), {'a': 'OCR 369', 'b': 'OCR 370'}); tx = await t.js("lim(document.querySelector('#app').innerText)"); t.ok('coado: a montagem não fala em água nem em crosta', not re.search('crosta|relógio', re.sub('Se o pó, a crosta.{0,80}', '', tx)), tx[:400])
        await t.js("tap('#btnDescMontado')"); v = await t.js("ve()"); t.ok('coado: cheirar e provar quando der, sem hora marcada', v['k'] == 'aroma' and not v['prazos'] and v['hora'] == '' and v['fechado'] is False and not re.search('crosta|8:00', v['lead'] + v['botao'] + v['relogio']), v); t.ok('a linha de etapas só tem o que existe', v['linha'] == 'o...', v['linha']); await cabe(t, 'coado, aroma')
        await t.js("()=>escreve('#cafe0','flor')"); await t.js("tap('#btnProvar')"); v = await t.js("ve()"); f = ultima(await t.store())['desc']['fichas'][0]; t.ok('e a prova abre pelo toque, sem desvio', v['k'] == 'prova' and f.get('liberada') is None and f.get('provaEm'), [v['k'], f.get('liberada')]); await cabe(t, 'coado, primeira prova'); return await fecha(t)

    async def avisos(abre):
        out = []
        for nome, prefs, quer in (('som', None, lambda a: a == ['bipe', 'vibra 250', 'bipe', 'bipe', 'vibra 200-120-200']), ('vibra', {'aviso': 'vibra'}, lambda a: a == ['vibra 250', 'vibra 200-120-200']), ('tela', {'aviso': 'tela'}, lambda a: a == [])):
            t = await abre(prefs=prefs); await bancada(t); await t.pg.wait_for_timeout(800); await t.pg.click('#btnDescAgua'); await t.js("()=>{ avisou.length=0; em(3,58); em(4,0); em(4,30); em(5,0); em(6,0); em(7,59); em(8,0); em(8,30); }"); await t.js("w(500)"); a = await t.js("()=>avisou.slice()"); t.ok('aviso "%s": um para a crosta, dois para a prova, nada mais' % nome, quer(a), a)
            t.ok('aviso "%s": o leitor de tela ouve a etapa' % nome, 'Primeira prova' in await t.js("document.querySelector('#srStatus').textContent")); out += await fecha(t)
        return out

    async def nada(abre):
        t = await abre(); await bancada(t); await t.js("tap('#btnDescAgua')"); await t.js("()=>em(8,5)"); await t.js("()=>escreve('#livre0','mel')"); await t.js("tap('#btnLivreOk')"); s = ultima(await t.store()); tx = await t.js("lim(document.querySelector('#semLivreBox').innerText)")
        t.ok('com uma em branco, a ficha não abre: diz qual falta e como seguir', s['desc']['etapa']['fase'] == 'livre' and 'direita' in tx and await t.js("vis(document.querySelector('#btnNada'))"), [s['desc']['etapa'], tx]); await cabe(t, 'falta a impressão da direita')
        await t.js("tap('#btnNada')"); s = ultima(await t.store()); t.ok('nada veio: um toque, e fica registrado', s['desc']['etapa']['fase'] == 'ficha' and s['desc']['fichas'][0].get('semImpressao') == [1], [s['desc']['etapa'], s['desc']['fichas'][0].get('semImpressao')]); await fecha(t)
        u = await abre(); await bancada(u); await u.js("tap('#btnDescAgua')"); html = []
        for m in (1, 4, 6, 8): html.append(await u.js("m=>{ em(m,0); return document.querySelector('#app').innerHTML; }", m))
        u.ok('antes de escrever, nada de guia, biblioteca, nome de termo nem código', not [x for h in html for x in re.findall(r'data-act="guia"|data-act="termo-novo"|OCR.36[09]|OCR.370|Chocolate|Caramelo|Frutado', h)], [re.findall(r'data-act="guia"|OCR.36[09]|Chocolate|Caramelo|Frutado', h)[:2] for h in html]); return t.saida + await fecha(u)

    async def como(abre):
        """"Como fazer?" em cada momento: o que fazer, por quê e o que observar, sem nome de nota nenhuma antes do registro"""
        t = await abre(); await bancada(t); textos = []
        async def le(onde): await t.js("tap('#btnComo')"); m = await t.js("modal()"); textos.append([onde, m]); await cabe(t, 'Como fazer: ' + onde); await t.js("tap('.modal [data-act=\"fechar\"]')")
        await le('pó'); await t.js("tap('#btnDescAgua')"); await le('infusão')
        for m, onde in ((4, 'quebra'), (6, 'aroma'), (8, 'prova')): await t.js("m=>em(m,5)", m); await le(onde)
        await t.js("async()=>{ escreve('#livre0','mel'); escreve('#livre1','limão'); await tap('#btnLivreOk'); }")
        for i in range(4): await le('passo %d' % (i + 1)); await t.js("async()=>{ await tap(prox()||document.querySelector('#btnFichaOk')); }")
        await le('escolha'); t.ok('as três perguntas em toda tela da prova (%d)' % len(textos), len(textos) == 10 and all(re.search('Como fazer', m) and re.search('Por quê', m) and re.search('O que observar', m) for _, m in textos), [o for o, m in textos if not re.search('Por quê', m)])
        t.ok('cada tela com a sua', len({m for _, m in textos}) == len(textos)); ruins = [[o, x] for o, m in textos[:5] for x in re.findall('chocolate|caramelo|frut|flor|nozes|castanha|mel\\b|cítric|limão|cereal', m.lower())]; t.ok('antes do registro, nenhum exemplo de nota', not ruins, ruins); return await fecha(t)

    async def dupla(abre):
        t = await abre(); await t.js("""async()=>{ await tap('[data-act="nova"]'); setv('#fA','OCR 369'); setv('#fB','OCR 370'); setv('#fObjetivo','Mais doçura'); await dobras(); setv('#fMudancas','DROP mais tarde'); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]'); for(const n of ['Ana','Bia']){ setv('#fAval',n); await tap('#btnAddAval'); } await tap(btn(/^Revezamento/)); await tap(btn(/^Comparação cega/)); confere(); await w(); await tap('#btnTravar'); await tap('#btnDescVerMapa'); }""")
        v = await t.js("lim(document.querySelector('#app').innerText)"); t.ok('quem monta sabe que o pó vem antes da água', re.search('antes da água|sem água', v), v[:500]); await t.js("async()=>{ await tap('#btnDescMontado'); await tap('#btnDescPronto'); }"); v = await t.js("ve()")
        t.ok('quem prova começa pelo pó, e a água é de quem montou', v['k'] == 'po' and v['campos'] == 'seco0 seco1' and 'servir a água' in v['botao'] and 'Comecei' not in v['botao'], v); await cabe(t, 'pó, com outra pessoa'); await t.js("tap('#btnDescAgua')"); v = await t.js("()=>{ em(7,59); return ve(); }"); t.ok('e espera igual', v['fechado'] is True and v['k'] == 'aroma', v); return await fecha(t)

    async def outras(abre):
        """triângulo e pares: a pergunta só abre aos 8:00"""
        out = []
        for nome, cartao, mont in (('triângulo', '/^Só triângulo/', "async()=>{ await tap('#btnPreparar'); await tap('#btnMontado'); }"), ('pares', '/^Prova em pares/', "async()=>{ await tap('#btnPreparar'); await tap('#btnMontado'); }")):
            t = await abre(); await t.js("""async c=>{ await tap('[data-act="nova"]'); setv('#fA','OCR 369'); setv('#fB','OCR 370'); setv('#fObjetivo','Mais doçura no coado'); await dobras(); setv('#fMudancas','DROP mais tarde'); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]'); await tap(btn(/^Embaralhar/)); await tap(btn(eval(c))); await w(); const p=document.querySelector('[data-nset],[data-parset]'); if(p) await tap(p); confere(); await w(); await tap('#btnTravar'); }""", cartao)
            await t.js(mont); v = await t.js("ve()"); t.ok(nome + ', sozinho: embaralha a seco e só depois serve a água', 'servir a água' in v['botao'] and not await t.js("[...document.querySelectorAll('.cup')].some(vis)"), v); await cabe(t, nome + ', antes da água'); await t.js("tap('#btnAgua')")
            v = await t.js("()=>{ em(4,0); return ve(); }"); t.ok(nome + ': aos 4:00, quebrar a crosta', 'Quebre' in v['h1'], v); await cabe(t, nome + ', quebra'); v = await t.js("()=>{ em(7,59); return ve(); }"); t.ok(nome + ': aos 7:59 ainda não se escolhe', v['fechado'] is True and not await t.js("[...document.querySelectorAll('.cup')].some(vis)") and '0:01' in v['relogio'], v); await cabe(t, nome + ', esperando')
            v = await t.js("async()=>{ em(8,0); await w(700); return ve(); }"); t.ok(nome + ': aos 8:00 a pergunta aparece', re.search(r'Qual|mais', v['h1']) and await t.js("[...document.querySelectorAll('.cup')].filter(vis).length") in (2, 3), v); await cabe(t, nome + ', prova')
            await t.js("async()=>{ await tap('.cup'); }"); t.ok(nome + ': e se responde', await t.js("document.querySelector('#btnConfirmar').disabled") is False); out += await fecha(t)
        t = await abre(); await t.js("""async()=>{ await tap('[data-act="nova"]'); setv('#fA','OCR 369'); setv('#fB','OCR 370'); setv('#fObjetivo','Mais doçura no coado'); await dobras(); setv('#fMudancas','DROP mais tarde'); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]'); await tap(btn(/^Embaralhar/)); await tap(btn(/^Só triângulo/)); await w(); await tap('[data-nset]'); confere(); await w(); await tap('#btnTravar'); await tap('#btnPreparar'); await tap('#btnMontado'); await tap('#btnSemRelogio'); }""")
        for nome, cartao, mapa in (('triângulo', '/^Só triângulo/', 'ver-mapa'), ('pares', '/^Prova em pares/', 'dir-mapa')):
            for ligou in (False, True):
                u = await abre(); await u.js("""async([c,ligou])=>{ await tap('[data-act="nova"]'); setv('#fA','OCR 369'); setv('#fB','OCR 370'); setv('#fObjetivo','Mais doçura no coado'); await dobras(); setv('#fMudancas','DROP mais tarde'); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]'); for(const n of ['Ana','Bia']){ setv('#fAval',n); await tap('#btnAddAval'); } await tap(btn(/^Revezamento/)); await tap(btn(eval(c))); await w(); const p=document.querySelector('[data-nset],[data-parset]'); if(p) await tap(p); confere(); await w(); await tap('#btnTravar'); await tap('#btnPreparar'); if(ligou) await tap('#btnAgua'); await tap('#btnMontado'); await tap('#btnProntoProvar'); }""", [cartao, ligou])
                q = nome + ', com outra pessoa montando' + (', relógio ligado: ' if ligou else ', sem ligar o relógio: '); xic = "[...document.querySelectorAll('.cup')].filter(vis).length"; v = await u.js("ve()"); t.ok(q + 'quem prova ainda não vê a pergunta', await u.js(xic) == 0, v)
                t.ok(q + 'e a tela não leva ao mapa nem diz as torras', not await u.js("m=>[...document.querySelectorAll('#app [data-act]')].some(e=>vis(e)&&e.dataset.act===m)||/369|370/.test(document.querySelector('#app').innerText)", mapa), v)
                if not ligou:
                    r = await u.js("['#btnAgua','#btnAguaFoi','#btnRemontar'].map(s=>{ const e=document.querySelector(s); return vis(e)&&!e.disabled?lim(e.innerText):''; })"); t.ok(q + 'pergunta pela água', v['h1'] == 'A água já foi servida?' and r == ['Começaram a servir a água', 'A água já foi servida', ''], [v['h1'], r]); await cabe(u, nome + ', a água de quem montou')
                    if await u.js("vis(document.querySelector('#btnAguaFoi'))"):
                        await u.js("async()=>{ await tap('#btnAguaFoi'); for(let i=0;i<4;i++){ await tap('[data-act=\"acerto\"][data-d=\"30\"]'); } await tap('#btnAcertoOk'); }"); v = await u.js("ve()"); t.ok(q + 'servida há 2 minutos, o relógio segue daí', v['hora'].startswith('2:0') and v['fechado'] is True, v)
                if await u.js("!!document.querySelector('#clock')"):
                    v = await u.js("()=>{ em(7,59); return ve(); }"); t.ok(q + 'aos 7:59 espera', v['fechado'] is True and await u.js(xic) == 0, v); v = await u.js("async()=>{ em(8,0); await w(700); return ve(); }"); t.ok(q + 'aos 8:00 a pergunta aparece', await u.js(xic) in (2, 3), v)
                out += await fecha(u)
        t.ok('triângulo sem relógio: a pergunta abre na hora', await t.js("[...document.querySelectorAll('.cup')].filter(vis).length") == 3); await t.js("async()=>{ await tap('.cup'); await tap('#btnConfirmar'); await tap('#btnProxima'); await tap('#btnPreparar'); await tap('#btnMontado'); }"); t.ok('e não pergunta de novo a cada rodada', await t.js("[...document.querySelectorAll('.cup')].filter(vis).length") == 3, await t.js("ve()")); return out + await fecha(t)

    async def frio(abre):
        """ao esfriar: dois momentos, cada um com a hora; o que se cheirou volta como botão nos descritores"""
        t = await abre(); await bancada(t); await t.js("()=>escreve('#seco0','nozes')"); await t.js("tap('#btnDescAgua')"); await t.js("()=>{ em(4,10); escreve('#quebra0','cacau'); em(8,10); escreve('#livre0','mel'); escreve('#livre1','limão'); escreve('#nariz0','nozes'); }"); await t.js("async()=>{ await tap('#btnLivreOk'); await tap(prox()); await tap(prox()); }")
        b = await t.js("()=>[...document.querySelectorAll('[data-livresug][data-pos=\"0\"]')].map(e=>e.dataset.livresug)"); t.ok('as palavras de todos os momentos voltam como botões, sem repetir', sorted(b) == ['cacau', 'mel', 'nozes'], b); await t.js("async()=>{ await tap(document.querySelector('[data-livresug=\"nozes\"]')); await w(600); }"); d = ultima(await t.store())['desc']['fichas'][0]['descritores']
        t.ok('e guardam o momento em que vieram, como percepção da pessoa', len(d) == 1 and 'fragrância' in d[0]['fase'] and d[0]['origem'] == 'livre', d); tx = await t.js("lim(document.querySelector('#app').innerText)"); t.ok('morna e quase fria, pela sensação e nunca por grau', re.search('[Mm]orna', tx) and re.search('[Qq]uase fria', tx) and '°C' not in tx, tx[-600:]); await cabe(t, 'ao esfriar')
        await t.js("()=>{ em(20,0); escreve('#esfriar0','mais doce'); }"); await t.js("tap('[data-frio=\"fria\"]')"); await t.js("()=>{ em(35,0); escreve('#fria0','azedou'); }"); await t.js('w(600)'); f = ultima(await t.store())['desc']['fichas'][0]; t.ok('cada momento com a sua hora', f['esfriar']['0'] == 'mais doce' and f['fria']['0'] == 'azedou' and f['minMorna'] == 20 and f['minFria'] == 35, [f['esfriar'], f['fria'], f.get('minMorna'), f.get('minFria')]); await cabe(t, 'quase fria'); return await fecha(t)

    partes = {'minutos': lambda abre: minutos(abre, 393, 791), 'tablet': lambda abre: minutos(abre, 768, 1024), 'escrevendo': escrevendo, 'recarga': recarga, 'desvios': desvios, 'metodo': metodo, 'avisos': avisos, 'nada': nada, 'como': como, 'dupla': dupla, 'outras': outras, 'frio': frio}
    quais = [q for q in os.environ.get('GUIADA', '').split(',') if q] or list(partes)
    async def uma(p):
        minhas = []
        try: return [x[:7] + p + ': ' + x[7:] for x in await partes[p](functools.partial(abre_em, minhas))]
        except Exception as e:
            feito = [x[:7] + p + ': ' + x[7:] for t in minhas for x in t.saida]
            for t in minhas:
                try: await t.__aexit__(None, None, None)
                except Exception: pass
            return feito + ['FALHA  %s: %s: %s' % (p, type(e).__name__, str(e)[:700])]
    saida = []
    for i in range(0, len(quais), 4): saida += [x for r in await asyncio.gather(*[uma(p) for p in quais[i:i + 4]]) for x in r]   # de quatro em quatro: mais que isso atrasa os toques
    return saida
