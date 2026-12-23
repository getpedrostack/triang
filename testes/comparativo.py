"""Pranchas de antes e depois, com as mesmas telas nas duas versões.

uso: python testes/fotos.py <pasta dos .alog> versoes/index_vX.html <pasta>/antes  390x844 768x1024 1440x900 --nitidez 2
     python testes/fotos.py <pasta dos .alog> index.html            <pasta>/depois 390x844 768x1024 1440x900 --nitidez 2
     (celular deitado: também 844x390 · letra a 200 %: <pasta>/antes/letra200 e <pasta>/depois/letra200, 390x844, --fonte 32)
     python testes/comparativo.py <pasta> <saída> v2.23 v2.24
Prancha sem as fotos dela é pulada. As imagens mostram dados das torras de verdade: a saída fica em comparativos/, fora do repositório.
"""
import asyncio, base64, html, pathlib, sys
from playwright.async_api import async_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PRANCHAS = [   # arquivo, título, tamanho, largura de cada foto na prancha, telas (nº no roteiro walk.js, nome)
    ('1_celular_caminho-principal', 'Celular · 390 × 844', '390x844', 390, [('01', 'Início'), ('02', 'Nova comparação'), ('11', 'Ficha às cegas'), ('22', 'Relatório')]),
    ('2_celular_outras-telas', 'Celular · 390 × 844', '390x844', 390, [('09', 'Montagem'), ('16', 'Escolha'), ('29', 'Histórico'), ('32', 'Biblioteca')]),
    ('3_tablet', 'Tablet · 768 × 1024', '768x1024', 560, [('02', 'Nova comparação'), ('11', 'Ficha às cegas'), ('22', 'Relatório')]),
    ('4_computador', 'Computador · 1440 × 900', '1440x900', 860, [('01', 'Início'), ('22', 'Relatório')]),
    ('5_celular_deitado', 'Celular deitado · 844 × 390', '844x390', 844, [('09', 'Montagem'), ('11', 'Ficha às cegas')]),
    ('6_celular_letra-200', 'Celular · 390 × 844, letra do aparelho a 200 %', 'letra200/390x844', 390, [('02', 'Nova comparação'), ('11', 'Ficha às cegas'), ('16', 'Escolha'), ('22', 'Relatório')]),
]
CSS = """@font-face{font-family:Inter;src:url(%s);font-weight:400 600}
*{box-sizing:border-box} body{margin:0;background:#e9e6e0;color:#1b2a2d;font:400 20px/1.4 Inter,sans-serif} main{display:inline-grid;gap:40px;padding:48px}
h1{margin:0;font-size:22px;font-weight:600} section{display:grid;gap:16px} h2{display:flex;align-items:center;gap:12px;margin:0;font-size:28px;font-weight:600} h2 small{font-size:20px;font-weight:400;color:#55666a}
.f{display:flex;gap:28px} figure{margin:0;display:grid;gap:12px;justify-items:start} figcaption{color:#55666a} img{display:block;border-radius:16px;box-shadow:0 0 0 1px #0002} hr{width:100%%;border:0;border-top:1px solid #b9b5ad;margin:0}"""
uri = lambda f, tipo: 'data:%s;base64,%s' % (tipo, base64.b64encode(f.read_bytes()).decode())

async def principal(pasta, saida, antes, depois):
    pasta, saida = pathlib.Path(pasta), pathlib.Path(saida); saida.mkdir(parents=True, exist_ok=True)
    css = CSS % uri(RAIZ / 'marca/fontes/Inter-roman.var.woff2', 'font/woff2')
    foto = lambda lado, tam, n: uri(next(f for f in sorted((pasta / lado / tam).glob(n + '_*.png')) if 'inteira' not in f.name), 'image/png')
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel='msedge')
        for arq, titulo, tam, larg, telas in PRANCHAS:
            if not all((pasta / lado / tam).is_dir() for lado in ('antes', 'depois')): continue
            pg = await nav.new_page(viewport={'width': 400, 'height': 400}, device_scale_factor=1.25)
            linha = lambda lado, rot, v: '<section><h2>%s <small>%s</small></h2><div class="f">%s</div></section>' % (rot, html.escape(v), ''.join('<figure><figcaption>%s</figcaption><img width="%d" src="%s"></figure>' % (nome, larg, foto(lado, tam, n)) for n, nome in telas))
            await pg.set_content('<style>%s</style><main><h1>Triângulo OCR · %s</h1>%s<hr>%s</main>' % (css, titulo, linha('antes', 'Antes', antes), linha('depois', 'Depois', depois)))
            await pg.evaluate('document.fonts.ready'); await pg.locator('main').screenshot(path=str(saida / (arq + '.png'))); await pg.close(); print(saida / (arq + '.png'))
        await nav.close()

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); asyncio.run(principal(*sys.argv[1:5]))
