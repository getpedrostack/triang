"""Fotografa e mede as telas do roteiro walk.js numa versão do app, em várias resoluções ao mesmo tempo.

uso: python testes/fotos.py <pasta dos .alog> <página, ex. index.html ou versoes/index_vX.html> <pasta de saída> 390x844 768x1024 ... [--fonte 24] [--nitidez 2] [--tema claro] [--letra maior] [--contra <outra pasta de saída>]
Cada tela vira <tamanho>/<nº>_<nome>.png (o que se vê) e _inteira.png (a página toda); as medidas vão para <tamanho>/medidas.json.
Sorteio e relógio são fixos: duas rodadas só diferem no que o código mudou (e no serrilhado de um ou outro círculo), e duas versões mostram a mesma sessão.
--contra lista as telas que mudaram desde aquela rodada: é o jeito de achar mudança que não se queria.
--nitidez 2 é foto de apresentação: mais pontos por px e só o que se vê.
"""
import asyncio, datetime, functools, json, pathlib, re, sys, threading, time, unicodedata
import rodar
from playwright.async_api import async_playwright

FIXO = "{ let s = 7; crypto.getRandomValues = a => { for (let i = 0; i < a.length; i++) a[i] = s = (s * 1664525 + 1013904223) >>> 0; return a; }; }"
nome_arq = lambda n: re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', n.lower()).encode('ascii', 'ignore').decode()).strip('-')

async def tamanho(nav, url, pagina, saida, l, a):
    pasta = pathlib.Path(saida) / ('%dx%d' % (l, a)); pasta.mkdir(parents=True, exist_ok=True); med = {}
    async with rodar.Tela(nav, url, l, a) as t:
        async def foto(fonte, nome):
            i = len(med) + 1; med[nome] = await t.js('medidas()'); base = '%02d_%s' % (i, nome_arq(nome))
            await t.pg.screenshot(path=str(pasta / (base + '.png')))
            # janela aberta não rola com a página; a página inteira só interessa quando passa da tela
            if t.nitidez == 1 and med[nome]['altura'] > a + 40 and not await t.js("!!document.querySelector('.modal')"): await t.pg.screenshot(path=str(pasta / (base + '_inteira.png')), full_page=True)
        await t.ctx.expose_binding('foto', foto)
        await t.ctx.add_init_script(FIXO); await t.pg.clock.set_fixed_time(datetime.datetime(2026, 12, 22, 9, 30))
        await t.abre(pagina); await t.js("()=>document.documentElement.classList.add('dedo')")   # como depois de um toque: o roteiro clica por script, e sem isto o anel de foco, que é de quem usa teclado, sairia na foto
        await t.pg.add_style_tag(content='#toastRoot{visibility:hidden}')   # aviso passageiro não é parte da tela
        await t.js(rodar.ler('medidas.js').strip().rstrip(';') + ';0')
        await t.js("()=>{ const a=window.audit; window.audit=async n=>{ const r=a(n); if(!/aberto|aberta$/.test(n)) scrollTo(0,0); await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))); await Promise.all(document.getAnimations().map(x=>x.finished.catch(()=>0))); await window.foto(n); return r; }; }")
        r = await t.roda('walk.js'); (pasta / 'medidas.json').write_text(json.dumps(med, ensure_ascii=False), encoding='utf-8')
        return '%dx%d: %d fotos · %s%s' % (l, a, len(med), ' · '.join(r), ' · erros: ' + str(t.erros[:2]) if t.erros else '')

def mudaram(antes, depois):
    """As telas que diferem entre duas rodadas, com a faixa da página em que mudaram. Diferença só de serrilhado não conta."""
    from PIL import Image, ImageChops
    r = []
    for f in sorted(depois.glob('*.png')):
        g = antes / f.name
        if not g.exists(): r.append(f.stem + ' (nova)'); continue
        x, y = Image.open(g).convert('RGB'), Image.open(f).convert('RGB')
        if x.size != y.size: r.append('%s (altura %d → %d)' % (f.stem, x.height, y.height)); continue
        d = ImageChops.difference(x, y).convert('L').point(lambda v: 255 if v > 24 else 0); n = d.histogram()[255]
        if n > 80: b = d.getbbox(); r.append('%s (y %d a %d)' % (f.stem, b[1], b[3]))
    return r

async def principal(logs, pagina, saida, tams, contra=None):
    rodar.Servidor.logs = logs; srv = rodar.Fila(('127.0.0.1', 0), functools.partial(rodar.Servidor, directory=str(rodar.RAIZ))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel='msedge'); url = 'http://127.0.0.1:%d' % srv.server_address[1]
        for x in await asyncio.gather(*[tamanho(nav, url, '/' + pagina, saida, *map(int, t.split('x'))) for t in tams]): print(x)
        for t in tams if contra else []: m = mudaram(pathlib.Path(contra) / t, pathlib.Path(saida) / t); print('%s: %s' % (t, ' · '.join(m) if m else 'nada mudou'))
        print('%.0f s' % (time.time() - t0)); rodar.encerra()

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); t0 = time.time(); a = sys.argv[1:]; contra = None
    if '--contra' in a: i = a.index('--contra'); contra = a[i + 1]; del a[i:i + 2]
    for op in ('tema', 'letra'):   # preferências do aparelho: --tema claro, --letra maior
        if '--' + op in a: i = a.index('--' + op); rodar.Tela.prefs = {**(rodar.Tela.prefs or {}), op: a[i + 1]}; del a[i:i + 2]
    for op in ('fonte', 'nitidez'):
        if '--' + op in a: i = a.index('--' + op); setattr(rodar.Tela, op, int(a[i + 1])); del a[i:i + 2]
    asyncio.run(principal(a[0], a[1], a[2], a[3:], contra))
