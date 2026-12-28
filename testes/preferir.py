"""Preferências deste aparelho (v2.35): cor da tela, tamanho da letra e como o relógio chama.

Valem na hora, sem sair da tela, e na abertura seguinte antes de a página aparecer. Ficam fora das sessões e do backup, não mudam o papel nem as cores do sistema,
e nunca impedem o app de abrir. A letra "Maior" (125 %) tem de dar a mesma página que o navegador com a letra a 125 %: é o que garante as regras que olham a altura em rem.
"""
import asyncio, json
from barras import QUADRO
from toques import APARELHO, PREPARA

ESCURO, CLARO = 'rgb(10, 28, 32)', 'rgb(250, 247, 242)'
LE = """()=>{ const r=document.documentElement, c=getComputedStyle(r), s=c.getPropertyValue('--i-seletor'), f=document.activeElement; return { tema:r.dataset.tema, fundo:c.backgroundColor, esquema:c.colorScheme, px:parseFloat(c.fontSize), barra:document.querySelector('meta[name=theme-color]').content,
  marcados:[...document.querySelectorAll('[data-ajuste][aria-pressed=true]')].map(e=>e.dataset.ajuste), opcoes:[...document.querySelectorAll('[data-ajuste]')].map(e=>e.dataset.ajuste), foco:f.dataset.ajuste||f.id||f.tagName, janela:!!document.querySelector('.modal'), h1:(document.querySelector('#app h1')||{textContent:''}).textContent,
  seletor:decodeURIComponent(s).includes(c.getPropertyValue('--ink-3').trim()), guardado:JSON.parse(localStorage.getItem('triangulo_ocr_prefs_v1')||'null') }; }"""
TOKENS = "()=>['bg','s1','ink','ink-3','acao','a','b','linha'].map(k=>getComputedStyle(document.documentElement).getPropertyValue('--'+k).trim()).join(' ')"
ABRE = "tap('[data-act=\"preferencias\"]')"
# onde está cada elemento da tela, em px: duas páginas iguais dão a mesma lista
MAPA = """()=>[...document.querySelectorAll('#topbar *, #app *, #modalRoot *')].filter(e=>e.checkVisibility()&&!e.closest('svg *')).map(e=>{ const r=e.getBoundingClientRect(); return [e.tagName+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.split(' ')[0]:''), Math.round(r.left), Math.round(r.top+scrollY), Math.round(r.width), Math.round(r.height)]; })"""
# o bloco que se lê: o mais perto da barra, na primeira coluna; se ela já acabou ali, na outra. Ao lado da lista dos detalhes, na parte
LENDO = r"""()=>{ const q=s=>document.querySelector(s), topo=q('#topbar').getBoundingClientRect().bottom, c=(q('#app .corpo')||q('#app')).getBoundingClientRect(), l=q('#relLista'), lado=l&&l.checkVisibility()&&l.getBoundingClientRect().top<topo+108, corte=lado?l.getBoundingClientRect().right:c.left+c.width/2, y=e=>e.getBoundingClientRect().top-topo;
  const bs=[...document.querySelectorAll('#app :is(h2,h3,h4,p,li,summary,td,button)')].filter(e=>{ const r=e.getBoundingClientRect(); return e.checkVisibility()&&r.height>0&&r.height<160&&r.bottom>topo+12&&r.top<topo+108; }), um=bs.filter(e=>e.getBoundingClientRect().left>=corte===!!lado);
  window.LIDO=(um.length?um:bs).sort((a,b)=>Math.abs(y(a))-Math.abs(y(b)))[0]; return LIDO?[Math.round(y(LIDO)), LIDO.textContent.replace(/\s+/g,' ').slice(0,40), um.length?1:2]:null; }"""
VIBRA = "{ window.VIB=0; Object.defineProperty(Navigator.prototype,'vibrate',{ configurable:true, value:()=>{ window.VIB++; return true; } }); }"
VOLTAS = [('home', ''), ('setup', "await tap('[data-act=\"nova\"]'); await dobras();"), ('ficha', "await passo1();"), ('termos', "await passo1(); for(let i=0;i<2;i++) await tap(prox()); await tap('#btnTermo0');")]
POE = "p=>localStorage.setItem('triangulo_ocr_prefs_v1',JSON.stringify(p))"

async def toca(t, v):
    await t.pg.wait_for_timeout(780); await t.pg.click('[data-ajuste="%s"]' % v); await t.pg.wait_for_timeout(60)   # a janela acabou de abrir, ou o último toque foi agora: o app ignora o toque repetido

async def preferencias(nav, url, Tela, gerado):
    com = lambda **k: type('T', (Tela,), k)
    async def cor():
        async with Tela(nav, url, 1366, 768) as t:
            await t.guarda(gerado); await t.abre(); antes = await t.js("localStorage.getItem('triangulo_ocr_v3')"); x = await t.js(LE)
            t.ok('sem escolher nada, o app abre como sempre: escuro e com a letra do aparelho', x['tema'] == 'escuro' and x['fundo'] == ESCURO and x['px'] == 16 and x['guardado'] is None, x)
            if not t.ok('o início leva às preferências', await t.js("!!document.querySelector('.rodape [data-act=\"preferencias\"]')")): return t.saida
            await t.js(ABRE); x = await t.js(LE); t.ok('a janela mostra o que está valendo', x['marcados'] == ['tema:escuro', 'letra:normal', 'aviso:som'], x['marcados']); a = await t.js("audit('preferencias')"); t.ok('e passa na auditoria', a.endswith(': ok'), a)
            await toca(t, 'tema:claro'); y = await t.js(LE); t.ok('"Clara" vale na hora, com a janela aberta e o foco no lugar', y['tema'] == 'claro' and y['fundo'] == CLARO and y['esquema'] == 'light' and y['barra'] == '#faf7f2' and y['janela'] and y['foco'] == 'tema:claro' and 'tema:claro' in y['marcados'] and 'tema:escuro' not in y['marcados'], y)
            t.ok('a seta das listas acompanha a cor', y['seletor'], y); t.ok('nada muda nas sessões, que são o que vai no backup', await t.js("localStorage.getItem('triangulo_ocr_v3')") == antes); a = await t.js("audit('claro')"); t.ok('a janela clara passa na auditoria', a.endswith(': ok'), a)
            await t.abre(); x = await t.js(LE); t.ok('fica para a próxima vez', x['tema'] == 'claro' and x['fundo'] == CLARO and x['barra'] == '#faf7f2', x)
            # outra janela do app acompanha
            p2 = await t.abre(pg=await t.aba()); await t.js(ABRE, pg=p2); await p2.wait_for_timeout(780); await p2.click('[data-ajuste="tema:escuro"]'); await t.js("async()=>{ for(let i=0;i<100 && document.documentElement.dataset.tema!=='escuro';i++) await new Promise(r=>setTimeout(r,50)); }"); x = await t.js(LE); await p2.close(); t.ok('outra janela do app acompanha, sem recarregar', x['tema'] == 'escuro', x)
            t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def abertura():
        """a cor e a letra entram antes de o app rodar: com o programa principal desligado, a página já é clara"""
        async with Tela(nav, url, 1366, 768) as t:
            async def mudo(rota): r = await rota.fetch(); await rota.fulfill(response=r, body=(await r.text()).replace('<script>', '<script type="text/plain">'))
            await t.pg.goto(url + '/icon.svg'); await t.js(POE, {'tema': 'claro', 'letra': 'maior'}); await t.pg.route('**/index.html', mudo); await t.pg.goto(url + '/index.html')
            r = await t.js("()=>[document.documentElement.dataset.tema, getComputedStyle(document.body).backgroundColor, getComputedStyle(document.documentElement).fontSize, document.querySelector('#app').children.length]"); t.ok('na abertura, a cor e a letra entram antes de a página aparecer: não pisca', r == ['claro', CLARO, '20px', 0], r); return t.saida

    async def aparelho():
        """igual ao aparelho, papel, cores do sistema, valor estragado e aparelho que não guarda"""
        async with Tela(nav, url, 1366, 768) as t:
            await t.abre(); await t.js(ABRE); await toca(t, 'tema:aparelho'); vai = []
            for modo in ('dark', 'light', 'dark'): await t.pg.emulate_media(color_scheme=modo); await t.js(QUADRO); vai.append((await t.js(LE))['tema'])
            t.ok('"Igual ao aparelho" acompanha a troca do aparelho, sem recarregar', vai == ['escuro', 'claro', 'escuro'], vai); await t.abre(); x = await t.js(LE); await t.pg.emulate_media(color_scheme='light'); await t.abre(); y = await t.js(LE); t.ok('e na abertura', [x['tema'], y['tema']] == ['escuro', 'claro'], [x['tema'], y['tema']])
            r = {}
            for tema in ('escuro', 'claro'):
                await t.js(POE, {'tema': tema}); await t.abre(); await t.pg.emulate_media(media='print'); r[tema] = [await t.js(TOKENS)]; await t.pg.emulate_media(media='screen', forced_colors='active'); r[tema].append(await t.js(TOKENS)); await t.pg.emulate_media(media='screen', forced_colors='none')
            t.ok('no papel, as cores são as mesmas nos dois temas', r['escuro'][0] == r['claro'][0] and r['claro'][0].startswith('#fff'), r); t.ok('com as cores do sistema, também', r['escuro'][1] == r['claro'][1] and 'Canvas' in r['claro'][1], r)
            ruim = []
            for v in ('{{{', 'null', '7', '"claro"', '[]', '{"tema":"rosa","letra":9,"aviso":null}'):
                await t.js("v=>localStorage.setItem('triangulo_ocr_prefs_v1',v)", v); await t.abre(); x = await t.js(LE.replace("JSON.parse(localStorage.getItem('triangulo_ocr_prefs_v1')||'null')", '0')); ruim += [] if x['tema'] == 'escuro' and x['px'] == 16 and x['h1'] else [v]
            t.ok('preferência que não se lê: o app abre como sempre', not ruim and not t.erros, [ruim, t.erros])
            await t.js("()=>{ const s=Storage.prototype.setItem; Storage.prototype.setItem=function(k,v){ if(/prefs/.test(k)) throw new DOMException('x','QuotaExceededError'); return s.call(this,k,v); }; }"); await t.js(ABRE); await toca(t, 'tema:claro'); x = await t.js(LE); a = await t.js("()=>document.querySelector('#toastRoot').innerText"); t.ok('se o aparelho não guardar, a escolha vale até fechar, e o app diz', x['tema'] == 'claro' and 'não guardou' in a, [x['tema'], a]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def letra(base, l=390, a=844):
        """em px, com o limite de duas vezes a normal"""
        async with com(fonte=base)(nav, url, l, a) as t:
            await t.abre(); await t.js(ABRE); m = []; y = await t.js("document.querySelector('.modal .box').scrollTop"); t.ok('letra %d, a %d×%d: a janela abre no topo' % (base or 16, l, a), y == 0, y)
            for v in ('grande', 'maior'): await toca(t, 'letra:' + v); m.append((await t.js(LE))['px'])
            b = base or 16; t.ok('letra %d do aparelho: "Grande" e "Maior" somam a ela, até o dobro da normal' % b, m == {16: [18, 20], 20: [22.5, 25], 24: [27, 30], 32: [32, 32]}[b], m); x = await t.js("()=>{ document.querySelector('.modal .box').scrollTop=0; return audit('letra'); }"); t.ok('letra %d com "Maior", a %d×%d: a janela passa na auditoria' % (b, l, a), x.endswith(': ok'), x); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def igual(l, a):
        """a letra do app contra a do navegador: a mesma página, elemento por elemento"""
        async def mapa(**k):
            m = {}
            async with com(**k)(nav, url, l, a) as t:
                for nome, passos in VOLTAS:
                    await t.pg.goto(url + '/icon.svg'); await t.js("localStorage.clear()"); await t.abre(); await t.js(PREPARA); await t.js('async()=>{ %s document.documentElement.classList.add("tem-copia"); await w(300); }' % passos); m[nome] = await t.js(MAPA)   # "Funciona sem internet" chega quando a cópia termina: igual dos dois lados
            return m
        app, naveg = await asyncio.gather(mapa(prefs={'letra': 'maior'}), mapa(fonte=20)); r = []
        for nome, _ in VOLTAS:
            x, y = app[nome], naveg[nome]; ds = [(p, q) for p, q in zip(x, y) if p[0] != q[0] or max(abs(m - n) for m, n in zip(p[1:], q[1:])) > 1]
            if len(x) != len(y) or ds or len(x) < 20: r.append('%s: %d e %d elementos, %s' % (nome, len(x), len(y), ds[:2]))
        return [('FALHA  ' if r else 'ok     ') + 'letra "Maior" a %d×%d: a mesma página que o navegador a 125 %%, em %d telas%s' % (l, a, len(VOLTAS), ' · ' + ' | '.join(r)[:500] if r else '')]

    async def prova():
        """no meio da prova, pela ajuda: a tela, o texto e o lugar na página ficam como estavam"""
        async with Tela(nav, url, 390, 700) as t:
            await t.abre(); await t.js(PREPARA); await t.js("passo1()"); await t.js("scrollTo(0,260)"); await t.pg.wait_for_timeout(500); onde = "()=>{ const e=document.elementFromPoint(40,innerHeight/3); return (e.closest('.ap,.campo,section,div')||e).textContent.replace(/\\s+/g,' ').slice(0,30); }"; ses = await t.store(); h1 = (await t.js(LE))['h1']; lugar = await t.js(onde)
            await t.js("tap('#helpBtn')"); t.ok('a ajuda de qualquer tela leva às preferências', await t.js("!!document.querySelector('.modal [data-act=\"preferencias\"]')")); await t.js(ABRE); await toca(t, 'tema:claro'); await toca(t, 'letra:maior'); await toca(t, 'letra:normal'); await t.js("tap('.modal .actions .btn')"); x = await t.js(LE); t.ok('trocar a cor e a letra no meio da ficha não mexe na ficha nem no lugar da página', not x['janela'] and x['h1'] == h1 and await t.store() == ses and await t.js(onde) == lugar, [x['h1'], h1, await t.js(onde), lugar])
            t.ok('ao fechar, o foco volta para a ajuda', x['foco'] == 'helpBtn', x['foco']); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def relogio(v, espera):
        """cada escolha chama do seu jeito no fim da infusão; o aviso escrito e falado aparece sempre"""
        async with com(prefs={'aviso': v})(nav, url, 390, 844) as t:
            await t.ctx.add_init_script(APARELHO); await t.ctx.add_init_script(VIBRA); await t.abre(); await t.js(PREPARA); await t.js("(async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnDescMontado'); await tap('#btnDescAgua'); })()")
            r = await t.js("async()=>{ const c=document.querySelector('#clock'), era=c.className; c.dataset.t0=Date.now()-4*60000+1500; await w(3600); return [(window.bipes||0)>0, VIB>0, /crosta/i.test(document.querySelector('#srStatus').textContent), c.className!==era]; }")
            t.ok('relógio "%s": som %s, vibração %s, e o aviso escrito sempre' % (v, *('sim' if x else 'não' for x in espera[:2])), r == espera, r); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def amostra():
        async with Tela(nav, url, 390, 844) as t:
            await t.ctx.add_init_script(APARELHO); await t.ctx.add_init_script(VIBRA); await t.abre(); await t.js(ABRE); r = []
            for v in ('tela', 'vibra', 'som', 'vibra', 'tela'): await toca(t, 'aviso:' + v); r.append(await t.js("[window.bipes||0,VIB]"))   # de volta ao silêncio com o som já ligado
            t.ok('escolher já mostra como é: nada, vibra, ou toca e vibra; e o som, depois de ligado, se cala', r == [[0, 0], [0, 1], [1, 2], [1, 3], [1, 3]], r); saida = t.saida
        async with Tela(nav, url, 390, 844) as t:
            await t.ctx.add_init_script("delete Navigator.prototype.vibrate"); await t.abre(); await t.js(POE, {'aviso': 'vibra'}); await t.abre(); await t.js(ABRE); x = await t.js(LE); y = [o for o in x['opcoes'] if o.startswith('aviso')]
            t.ok('aparelho que não vibra (iPhone, computador): só som ou só na tela', y == ['aviso:som', 'aviso:tela'] and 'aviso:tela' in x['marcados'] and 'vibra' not in (await t.js("document.querySelector('.modal .box').innerText")).lower(), [y, x['marcados']]); return saida + t.saida

    async def leitura(l, a):
        """lendo o relatório: a letra cresce e volta, e o que se lia continua à vista, a menos de duas linhas de onde estava"""
        async with Tela(nav, url, l, a) as t:
            onde = "()=>Math.round(LIDO.getBoundingClientRect().top-document.querySelector('#topbar').getBoundingClientRect().bottom)"; f = []; lidos = 0
            await t.guarda(gerado); await t.abre(); await t.js(PREPARA); await t.js("async()=>{ await tap('[data-act=\"historico\"]'); document.querySelectorAll('details[data-mes]').forEach(m=>m.open=true); await w(200); document.querySelector('[data-act=\"abrir\"]').click(); await w(400); if(!document.querySelector('#relLista')?.checkVisibility()) document.querySelectorAll('.rel-detalhes details.x').forEach(d=>d.open=true); await w(200); }"); alto = await t.js('document.documentElement.scrollHeight-innerHeight')
            fim = [] if l < 1000 else await t.js("async([le,alto])=>{ const o=[], f=eval(le); for(let y=120;y<alto;y+=20){ scrollTo(0,y); const x=f(); if(x&&x[2]===2) o.push(y); } scrollTo(0,0); await w(100); return o; }", [LENDO, alto])   # onde a primeira coluna já acabou
            for y0 in [round(alto * q) for q in (.2, .5, .8, .35, .65)] + fim[len(fim) // 2:][:1] + fim[-1:]:
                await t.js('y=>scrollTo(0,y)', y0); await t.pg.wait_for_timeout(400); x = await t.js(LENDO)
                if not x or (l < 1000 and lidos == 3): continue   # caiu num gráfico, ou já bastam os lugares lidos
                lidos += 1
                for v in ('maior', 'normal'):
                    await t.pg.wait_for_timeout(760); await t.js("document.querySelector('#helpBtn').click()"); await t.js(ABRE); await toca(t, 'letra:' + v); await t.js("tap('.modal .actions .btn')"); await t.pg.wait_for_timeout(250); y = await t.js(onde)
                    if abs(y - x[0]) > 40 + max(0, x[0]) * .6: f.append([y0, v, x, y])   # entre a marca e este bloco o texto também cresce
            t.ok('lendo o relatório a %d×%d, trocar a letra não tira a pessoa do lugar%s' % (l, a, '' if l < 1000 else ', também onde a primeira coluna já acabou'), alto > 700 and lidos > 1 and not f and (l < 1000 or fim), f or [alto, lidos, fim]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def iphone():
        """app instalado no iPhone: as horas e a bateria são sempre brancas; no tema claro, a faixa atrás delas é escura"""
        async with Tela(nav, url, 390, 844) as t:
            await t.ctx.add_init_script("Object.defineProperty(navigator,'standalone',{get:()=>true})"); c = await t.ctx.new_cdp_session(t.pg); r = {}
            for tema in ('escuro', 'claro'):
                await t.abre(); await t.js(POE, {'tema': tema}); await c.send('Emulation.setSafeAreaInsetsOverride', {'insets': {'top': 47}}); await t.abre(); r[tema] = await t.js("()=>{ const c=getComputedStyle(document.querySelector('#topbar')); return [c.borderTopWidth,c.borderTopColor]; }")
            t.ok('no iPhone, com o tema claro, a hora branca fica sobre o petróleo', r == {'escuro': ['47px', ESCURO], 'claro': ['47px', 'rgb(16, 74, 83)']}, r); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    juntos = asyncio.Semaphore(4)
    async def um(c):
        async with juntos: return await c
    return sum(await asyncio.gather(*map(um, [cor(), abertura(), aparelho(), prova(), leitura(390, 844), leitura(1366, 768), amostra(), iphone(), *[letra(b) for b in (None, 20, 24, 32)], letra(None, 320, 640), letra(32, 320, 640), *[igual(*x) for x in ((390, 844), (390, 700), (390, 640), (768, 1024), (844, 320), (1366, 768))],
        relogio('som', [True, True, True, True]), relogio('vibra', [False, True, True, True]), relogio('tela', [False, False, True, True])])), [])
