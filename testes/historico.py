"""O Histórico com muitas sessões, no celular.

historico: as sessões mais recentes à vista e as outras por mês, numa linha cada, com quantas são, venham elas de vários meses ou de um só; só são escritas quando ele abre; o aviso de backup, quando há
o que perder, vem no alto, com o botão, e baixar não tira a pessoa do lugar; voltar do relatório volta à mesma sessão, também num mês antigo; e a busca acha o que a lista mostra,
como ela mostra, em qualquer mês. Até a v2.27 as sessões vinham todas escritas: com 48, o backup ficava 8 telas abaixo.
"""
import asyncio, json
from toques import PREPARA

ENTRA = "tap('[data-act=\"historico\"]')"
# as sessões à vista, os meses e quantas sessões cada um diz ter
VE = """()=>{ const v=e=>e.checkVisibility(), L=[...document.querySelectorAll('.hist-item')], M=[...document.querySelectorAll('[data-mes]')].filter(v), diz=m=>+((m.querySelector('.n')||{}).textContent||'0').match(/\\d+/)[0];
  return { linhas:L.length, vistas:L.filter(v).length, meses:M.map(m=>[m.querySelector('h2').textContent, m.matches('details')?m.open:true, m.matches('details')?diz(m):m.querySelectorAll('.hist-item').length, [...m.querySelectorAll('.hist-item')].filter(v).length]), telas:+(document.documentElement.scrollHeight/innerHeight).toFixed(1), y:Math.round(scrollY) }; }"""
VOLTA = "i=>{ const e=document.querySelector('[data-act=\"abrir\"][data-id=\"'+i+'\"]'), r=e&&e.getBoundingClientRect(); return { y:Math.round(scrollY), visivel:!!r&&r.top>=0&&r.bottom<=innerHeight, foco:document.activeElement===e }; }"
# o último mês fechado, trazido para o meio da tela
FECHADO = "()=>{ const m=[...document.querySelectorAll('details[data-mes]:not([open])')].pop(); if(!m) return null; const s=m.querySelector('summary'); s.scrollIntoView({block:'center'}); const r=s.getBoundingClientRect(); return { i:m.dataset.mes, x:r.left+40, y:r.top+r.height/2, alto:Math.round(r.height), n:+s.querySelector('.n').textContent.match(/\\d+/)[0] }; }"


async def historico(nav, url, Tela, muitas):
    todas = json.loads(muitas)['sessoes']; o = json.loads(muitas); DIA = 864e5
    for i, s in enumerate(o['sessoes']): s['criadaEm'] = todas[0]['criadaEm'] - i * 6 * DIA   # uma a cada 6 dias: 5 por mês, em dez meses. O gerador põe todas no mesmo mês
    espalhadas = json.dumps(o)

    async def lista(nome, dados, meses):
        async with Tela(nav, url, 390, 844) as t:
            await t.guarda(dados); await t.abre(); await t.js(ENTRA); m = await t.js(VE); fechados = [x for x in m['meses'] if not x[1]]
            t.ok('entrar no histórico começa no topo', m['y'] == 0); t.ok('%d sessões %s em até 5 telas: as recentes à vista, as outras por mês, numa linha' % (len(todas), nome), m['telas'] <= 5 and m['meses'] and m['meses'][0][1] and len(fechados) >= meses and 8 <= m['vistas'] <= 12, m)
            t.ok('cada mês diz quantas sessões tem, e nenhuma some', sum(x[2] for x in m['meses']) == len(todas), m['meses']); t.ok('só as sessões à vista são escritas', m['linhas'] == m['vistas'], [m['linhas'], m['vistas']])
            a = await t.js(FECHADO)
            if not a: t.ok('abrir um mês antigo', False, 'nenhum fechado'); return t.saida
            await t.js('w(760)'); await t.pg.touchscreen.tap(a['x'], a['y']); await t.js('w(300)'); b = await t.js("i=>{ const m=document.querySelector('[data-mes=\"'+i+'\"]'), r=m.querySelector('summary').getBoundingClientRect(); return [m.open, m.querySelectorAll('.hist-item').length, Math.round(r.top+r.height/2)]; }", a['i'])
            t.ok('um toque abre o mês, com as sessões que ele disse ter, sem sair do lugar', b[0] and b[1] == a['n'] and abs(b[2] - a['y']) <= 1 and a['alto'] >= 52, [a, b])
            # do relatório de uma sessão antiga, de volta à mesma linha
            id_ = await t.js("i=>{ const l=[...document.querySelectorAll('[data-mes=\"'+i+'\"] [data-act=\"abrir\"]')].pop(); l.scrollIntoView({block:'center'}); return l.dataset.id; }", a['i']); y = await t.js('scrollY')
            await t.js("i=>tap(document.querySelector('[data-act=\"abrir\"][data-id=\"'+i+'\"]'))", id_); t.ok('o relatório abre no topo', await t.js("scrollY===0&&!!document.querySelector('.relatorio')")); await t.js("tap('.relatorio [data-act=\"historico\"]')"); m = await t.js(VOLTA, id_)
            t.ok('voltar do relatório volta à mesma sessão, no mês antigo que estava aberto (rolagem %d → %d)' % (y, m['y']), y > 500 and m['visivel'] and m['foco'], m)
            await t.js("tap('[data-act=\"home\"]')"); await t.js(ENTRA); t.ok('e entrar de novo pelo início começa no topo', await t.js('scrollY') == 0)
            # teclado: Enter fecha o mês que ficou aberto, e abre outra vez
            await t.js("i=>document.querySelector('[data-mes=\"'+i+'\"] summary').focus()", a['i']); L = []
            for _ in range(2): await t.pg.keyboard.press('Enter'); await t.js('w(80)'); L.append(await t.js("i=>{ const m=document.querySelector('[data-mes=\"'+i+'\"]'); return [m.open, [...m.querySelectorAll('.hist-item')].filter(e=>e.checkVisibility()).length, document.activeElement===m.querySelector('summary')]; }", a['i']))
            t.ok('com o teclado, Enter fecha e abre o mês, e o foco fica nele', L == [[False, 0, True], [True, a['n'], True]], [a, L])
            # no papel não há o que tocar: vai a lista inteira, e a tela volta a ser o que era, inclusive na próxima vez. Contado na mesma hora: o navegador monta a folha assim que o
            # beforeprint volta, sem esperar mais nada
            CONTA = "()=>[...document.querySelectorAll('.hist-item')].filter(e=>e.checkVisibility()).length"; await t.pg.keyboard.press('Enter'); await t.js('w(80)'); era = await t.js(CONTA); papel, hip = await t.js("()=>{ dispatchEvent(new Event('beforeprint')); const v=e=>e.checkVisibility(); return [[...document.querySelectorAll('.mes .hist-item')].filter(v).length, [...document.querySelectorAll('[data-key=\"hist-hip\"] .hist-item')].filter(v).length]; }"); await t.js("async()=>{ await w(120); dispatchEvent(new Event('afterprint')); await w(120); }"); volta = await t.js(CONTA)
            await t.js("tap('[data-act=\"home\"]')"); await t.js(ENTRA); t.ok('impresso, o histórico sai inteiro, e a tela volta aos meses como estavam', papel == len(todas) and hip > 0 and era == volta == await t.js(CONTA) < papel, [era, papel, hip, volta, await t.js(CONTA)])
            t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def busca():
        async with Tela(nav, url, 390, 844) as t:
            await t.guarda(espalhadas); await t.abre(); await t.js(ENTRA); antes = await t.js(VE)
            r = await t.js("""async()=>{ const L=()=>[...document.querySelectorAll('.hist-item')].filter(e=>e.checkVisibility()), T=e=>e.querySelector('.dia .sr-only').textContent; document.querySelectorAll('details[data-mes]').forEach(d=>{ if(!d.open) d.querySelector('summary').click(); }); await w(120);
              const l=L(), um=l[20], dia=T(um), id=um.querySelector('[data-id]').dataset.id, mes=(um.closest('[data-mes]')||document).querySelector('h2').textContent, cods=um.querySelector('.i-n').firstChild.textContent.split('×').map(x=>x.trim().split(/\\s+/).pop()); document.querySelectorAll('details[data-mes]').forEach(d=>d.querySelector('summary').click()); await w(120); await tap('[data-act="home"]'); await tap('[data-act="historico"]'); const naoEscritos=[...document.querySelectorAll('details[data-mes]')].filter(d=>!d.open&&!d.querySelector('.hist-item')).length;
              const busca=async q=>{ setv('#histBusca',q); await w(60); return { q, semLinha:[...document.querySelectorAll('[data-mes]')].filter(m=>m.checkVisibility()).filter(m=>{ const p=[...m.querySelectorAll('.hist-item')].find(e=>e.checkVisibility()), h=m.querySelector('summary')||m.querySelector('h2'), n=(e,k)=>parseFloat(getComputedStyle(e)[k]); return p&&!n(h,'borderBottomWidth')&&!n(p,'borderTopWidth'); }).length, n:L().length, tem:L().some(e=>e.querySelector('[data-id]').dataset.id===id), dias:[...new Set(L().map(T))].length, vazios:[...document.querySelectorAll('[data-mes]')].filter(m=>m.checkVisibility()&&!L().some(e=>m.contains(e))).length, diz:document.querySelector('#histBuscaN').textContent }; }, r=[];
              for(const q of [dia, mes, 'ocr '+cods.join(' '), cods[1]+' '+cods[0], 'xyz nada']) r.push(await busca(q)); r.push({ total:l.length, certo:l.filter(e=>T(e)===dia).length, doMes:l.filter(e=>T(e).split(/\\s/).slice(1).join(' ')===dia.split(/\\s/).slice(1).join(' ')).length });
              r.push(await busca('')); await busca(cods[0]); const n=L().length; r.push({ naoEscritos }); await tap(L()[0].querySelector('[data-act="abrir"]')); await tap('.relatorio [data-act="historico"]'); const i=document.querySelector('#histBusca'); r.push({ volta:i.value===cods[0]&&L().length===n, valor:i.value, n:L().length, antes:n }); return r; }""")
            t.ok('a busca acha a data como a lista a escreve, só naquele dia, e o mês inteiro', r[5]['total'] == len(todas) and r[0]['tem'] and r[0]['dias'] == 1 and r[0]['n'] == r[5]['certo'] and r[1]['tem'] and r[1]['n'] == r[5]['doMes'], [r[0], r[1], r[5]])
            t.ok('e os dois códigos em qualquer ordem, em mês fechado e ainda não escrito', r[7]['naoEscritos'] >= 6 and r[2]['tem'] and r[3]['tem'] and r[4]['n'] == 0 and 'Nenhuma sessão' in r[4]['diz'], r[2:5] + [r[7]]); t.ok('entre o nome do mês e a primeira sessão achada há sempre a linha', not any(x['semLinha'] for x in r[:5]), [x['semLinha'] for x in r[:5]]); t.ok('e não deixa mês vazio na lista', not any(x['vazios'] for x in r[:5]), [x['vazios'] for x in r[:5]])
            t.ok('apagar a busca devolve os meses como a pessoa os deixou', r[6]['n'] == antes['vistas'], [r[6], antes['vistas']]); t.ok('voltar do relatório mantém a busca', r[8]['volta'], r[8])
            # o que ficou na boca também se procura (desde a v2.33): as sessões reveladas em que alguém marcou a sensação, contadas no que está gravado
            val = lambda s: s['desc']['fichas'] if (s.get('desc') or {}).get('revelada') else []; tem = {}
            for s in o['sessoes']:
                for x in {x for f in val(s) if f.get('travada') and not f.get('ladoPendente') for r in (f.get('retrogosto') or {}).values() for x in r.get('fica', [])}: tem.setdefault(x, set()).add(s['id'])
            x, quer = min(((k, v) for k, v in tem.items() if ' ' not in k and len(v) > 1), key=lambda y: len(y[1])); achou = await t.js("async q=>{ setv('#histBusca',q); await w(60); return [...document.querySelectorAll('.hist-item')].filter(e=>e.checkVisibility()).map(e=>e.querySelector('[data-id]').dataset.id); }", 'retrogosto ' + x)
            t.ok('a busca acha o que ficou na boca: "retrogosto %s", %d sessões' % (x, len(quer)), quer <= set(achou) and len(achou) < len(todas) and all(s['id'] in quer or any(x in d['termo'].lower() for f in val(s) for d in f['descritores']) for s in o['sessoes'] if s['id'] in achou), [len(achou), len(quer), sorted(quer ^ set(achou))[:4]])
            await t.js("tap('[data-act=\"home\"]')"); await t.js(ENTRA); t.ok('e pelo início ela começa vazia', await t.js("!document.querySelector('#histBusca').value") and (await t.js(VE))['vistas'] >= 1); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def aviso():
        """o aviso de backup, quando há o que perder, no alto e com o botão; e o botão de baixo não leva a pessoa ao topo"""
        saida = []
        for l, a in ((390, 844), (768, 1024)):
            async with Tela(nav, url, l, a) as t:
                await t.guarda(muitas); await t.abre(); await t.js(ENTRA); onde = '%d×%d: ' % (l, a)
                m = await t.js("()=>{ const e=document.querySelector('#histBackup'), b=e.querySelector('button'), r=e.getBoundingClientRect(); return [e.matches('.note.warn'), !!b&&b.textContent.trim(), b?Math.round(b.getBoundingClientRect().height):0, r.top>=0&&r.bottom<=innerHeight, e.textContent.replace(/\\s+/g,' ').trim()]; }")
                t.ok(onde + 'sem nenhum backup, o aviso está na primeira tela, com o botão e quantas sessões se perderiam', m[0] and m[1] == 'Baixar backup' and m[2] >= 52 and m[3] and str(len(todas)) in m[4], m)
                b = await t.js("()=>{ const e=document.querySelector('#btnBackup'); e.scrollIntoView({block:'center'}); window.y0=e.getBoundingClientRect().top; return scrollY; }"); await t.js('w(760)')
                async with t.pg.expect_download(): await t.pg.click('#btnBackup')
                await t.js('w(200)'); m = await t.js("()=>[Math.round(document.querySelector('#btnBackup').getBoundingClientRect().top-window.y0), document.activeElement.id, document.querySelector('#histBackup').matches('.note.warn'), document.querySelector('#histBackup').textContent.replace(/\\s+/g,' ')]")
                t.ok(onde + 'baixar pelo botão de baixo não tira a pessoa do lugar, e o aviso sai', b > 100 and abs(m[0]) <= 1 and m[1] == 'btnBackup' and not m[2] and 'Nada mudou' in m[3], [b, m]); t.ok('console sem erros', not t.erros, t.erros); saida += t.saida
            async with Tela(nav, url, l, a) as u:
                await u.guarda(muitas); await u.abre(); await u.js(ENTRA)
                async with u.pg.expect_download(): await u.js("tap('#histBackup button')")
                await u.js('w(200)'); m = await u.js("()=>[document.querySelector('#histBackup').matches('.note.warn'), document.activeElement!==document.body, scrollY]"); u.ok(onde + 'baixar pelo aviso: ele sai, e o foco não se perde', m == [False, True, 0], m); u.ok('console sem erros', not u.erros, u.erros); saida += u.saida
        return saida

    async def poucas():
        """as 8 mais recentes à vista; não se recolhe o que caberia em 4 linhas, seja o resto do mês ou o resto da lista"""
        saida = []
        for n, dados, vistas, dobras in ((6, espalhadas, 6, 0), (12, muitas, 12, 0), (12, espalhadas, 12, 0), (13, muitas, 8, 1), (14, espalhadas, 14, 0), (20, espalhadas, 11, 2)):
            async with Tela(nav, url, 390, 844) as t:
                o = json.loads(dados); o['sessoes'] = sorted(o['sessoes'], key=lambda s: -s['criadaEm'])[:n]; await t.guarda(json.dumps(o)); await t.abre(); await t.js(ENTRA); m = await t.js(VE); k = await t.js("document.querySelectorAll('details[data-mes]').length")
                t.ok('%d sessões%s: %s' % (n, '' if dados is espalhadas else ' num mês só', 'todas à vista' if not dobras else 'recolhe as antigas'), k == dobras and m['vistas'] == vistas and sum(x[2] for x in m['meses']) == n, m); t.ok('console sem erros', not t.erros, t.erros); saida += t.saida
        return saida

    return sum(await asyncio.gather(lista('em dez meses', espalhadas, 6), lista('num mês só', muitas, 1), busca(), aviso(), poucas()), [])
