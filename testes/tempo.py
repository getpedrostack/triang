"""Quanto trabalho a página dá ao processador, antes e depois, em ms. Conta só o da própria página (threadTicks do navegador): o que mais estiver rodando no
computador não entra na conta, e por isso as voltas dão quase o mesmo número mesmo com outra sessão rodando testes.

uso: python testes/tempo.py <pasta dos .alog> <página de antes> <página de agora> [voltas, normalmente 3]
Mede abrir o app, o Histórico e um relatório, com 48 sessões (SESSOES=200 para ver o que cresce com os anos); cada escolha na configuração; a janela de termos e cada letra; e o que o app faz a cada quadro de rolagem.
Diferença menor que a faixa entre voltas, que sai entre parênteses, não é diferença. Serve para comparar versões, não para dizer quanto a pessoa espera num celular.
"""
import asyncio, functools, os, statistics, sys, threading
import rodar, termos
from toques import PREPARA
from playwright.async_api import async_playwright

ROLA = "([n,avisa])=>{ for(let k=0;k<n;k++){ scrollTo(0,scrollY+(k%2?-1:1)); document.body.offsetHeight; if(avisa) dispatchEvent(new Event('scroll')); } }"
QUANTAS = int(os.environ.get('SESSOES') or 48)
CLICA = "s=>{ document.querySelector(s).click(); document.body.offsetHeight; }"
LETRA = "q=>{ const c=document.querySelector('#lexBusca'); c.value=q; c.dispatchEvent(new Event('input',{bubbles:true})); document.body.offsetHeight; }"

async def main(logs, paginas, voltas):
    rodar.Servidor.logs = logs; srv = rodar.Fila(('127.0.0.1', 0), functools.partial(rodar.Servidor, directory=str(rodar.RAIZ))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = 'http://127.0.0.1:%d' % srv.server_address[1]; muitas = rodar.gerar_sessoes(logs, QUANTAS); r = [{}, {}]
    async with async_playwright() as p:
        nav = await p.chromium.launch(channel='msedge')
        async def volta(i, v, parte):
            async with rodar.Tela(nav, url, 390, 844) as t:
                c = await t.ctx.new_cdp_session(t.pg); await c.send('Performance.enable', {'timeDomain': 'threadTicks'}); pag = '/' + paginas[v]
                async def total(): return 1000 * next(x['value'] for x in (await c.send('Performance.getMetrics'))['metrics'] if x['name'] == 'TaskDuration')
                def soma(nome, ms):
                    if i: r[v].setdefault(nome, {}).setdefault(i, []).append(ms)   # a primeira volta aquece o navegador e não conta
                async def mede(nome, js, arg, espera):
                    a = await total(); await t.js(js, arg) if js else await t.abre(pag); await t.pg.wait_for_timeout(espera); soma(nome, await total() - a)
                if parte == 'telas':
                    await t.guarda(muitas); await mede('abrir o app', None, None, 700); await mede('Histórico, %d sessões' % QUANTAS, CLICA, '[data-act="historico"]', 700); await mede('um relatório', CLICA, '[data-act="abrir"]', 700)
                    for k in range(1, 9):
                        await t.js("k=>scrollTo(0,(document.documentElement.scrollHeight-innerHeight)*k/9)", k); await t.pg.wait_for_timeout(60)
                        a = await total(); await t.js(ROLA, [40, False]); b = await total(); await t.js(ROLA, [40, True]); soma('cada quadro de rolagem', (await total() - b - (b - a)) / 40)
                else:
                    await t.abre(pag); await t.js(PREPARA)
                    if parte == 'escolhas':
                        await t.js("tap('[data-act=\"nova\"]')"); await t.pg.wait_for_timeout(700)
                        for m in ('tri', 'desc', 'tri+desc', 'desc'): await mede('cada escolha na configuração', CLICA, '[data-mod="%s"]' % m, 150)
                    else:
                        await t.js(termos.PASSO3); await t.pg.wait_for_timeout(900); await mede('abrir a janela de termos', CLICA, '#btnTermo0,#btnLexAbrir', 700)
                        for q in ('c', 'ca', 'car', 'cara', 'm', 'me', 'mel'): await mede('cada letra do termo', LETRA, q, 80)
        for i in range(voltas + 1):
            for v in ((0, 1) if i % 2 else (1, 0)): await asyncio.gather(*[volta(i, v, x) for x in ('telas', 'escolhas', 'termos')])
        await nav.close()
    def med(x): x = [statistics.mean(l) for l in x.values()]; return '%.3g ms (%.3g a %.3g)' % (statistics.median(x), min(x), max(x))   # a média de cada volta, e a faixa entre elas
    for nome in r[1]: print('%-30s %-28s → %s' % (nome, med(r[0][nome]), med(r[1][nome])))
    rodar.encerra()

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 4: sys.exit(__doc__)
    asyncio.run(main(sys.argv[1], [x.replace('\\', '/') for x in sys.argv[2:4]], int(sys.argv[4]) if len(sys.argv) > 4 else 3))
