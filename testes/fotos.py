"""Fotografa e mede as telas do roteiro walk.js numa versão do app, em várias resoluções ao mesmo tempo.

uso: python testes/fotos.py <pasta dos .alog> <página, ex. index.html ou versoes/index_vX.html> <pasta de saída> 390x844 768x1024 ... [--fonte 24]
Cada tela vira <tamanho>/<nº>_<nome>.png (o que se vê) e _inteira.png (a página toda); as medidas vão para <tamanho>/medidas.json.
"""
import asyncio, functools, json, pathlib, re, sys, threading, time, unicodedata
import rodar
from playwright.async_api import async_playwright

nome_arq = lambda n: re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', n.lower()).encode('ascii', 'ignore').decode()).strip('-')

async def tamanho(nav, url, pagina, saida, l, a):
    pasta = pathlib.Path(saida) / ('%dx%d' % (l, a)); pasta.mkdir(parents=True, exist_ok=True); med = {}
    async with rodar.Tela(nav, url, l, a) as t:
        async def foto(fonte, nome):
            i = len(med) + 1; med[nome] = await t.js('medidas()'); base = '%02d_%s' % (i, nome_arq(nome))
            await t.pg.screenshot(path=str(pasta / (base + '.png')))
            # janela aberta não rola com a página; a página inteira só interessa quando passa da tela
            if med[nome]['altura'] > a + 40 and not await t.js("!!document.querySelector('.modal')"): await t.pg.screenshot(path=str(pasta / (base + '_inteira.png')), full_page=True)
        await t.ctx.expose_binding('foto', foto)
        await t.abre(pagina); await t.pg.add_style_tag(content='#toastRoot{visibility:hidden}')   # aviso passageiro não é parte da tela
        await t.js(rodar.ler('medidas.js').strip().rstrip(';') + ';0')
        await t.js("()=>{ const a=window.audit; window.audit=async n=>{ const r=a(n); if(!/aberto|aberta$/.test(n)) scrollTo(0,0); await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))); await Promise.all(document.getAnimations().map(x=>x.finished.catch(()=>0))); await window.foto(n); return r; }; }")
        r = await t.roda('walk.js'); (pasta / 'medidas.json').write_text(json.dumps(med, ensure_ascii=False), encoding='utf-8')
        return '%dx%d: %d fotos · %s%s' % (l, a, len(med), ' · '.join(r), ' · erros: ' + str(t.erros[:2]) if t.erros else '')

async def principal(logs, pagina, saida, tams):
    rodar.Servidor.logs = logs; srv = rodar.Fila(('127.0.0.1', 0), functools.partial(rodar.Servidor, directory=str(rodar.RAIZ))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel='msedge'); url = 'http://127.0.0.1:%d' % srv.server_address[1]
        for x in await asyncio.gather(*[tamanho(nav, url, '/' + pagina, saida, *map(int, t.split('x'))) for t in tams]): print(x)

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); t0 = time.time(); a = sys.argv[1:]
    if '--fonte' in a: i = a.index('--fonte'); rodar.Tela.fonte = int(a[i + 1]); del a[i:i + 2]
    asyncio.run(principal(a[0], a[1], a[2], a[3:])); print('%.0f s' % (time.time() - t0))
