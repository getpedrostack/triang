"""Refaz a Inter embutida no index.html: só os caracteres que o app usa, pesos 400 a 600, em WOFF2 dentro da própria página.

A origem é marca/fontes/Inter-roman.var.woff2 (v3.019, licença OFL em marca/fontes/OFL-Inter.txt). Sem rede e sem
instalar nada além do fontTools: a compressão WOFF2 usa o zlib do Node.
Uso (na pasta do app):
  python marca/gerar_fonte.py --conferir    diz se algum caractere do app ficou fora da fonte embutida
  python marca/gerar_fonte.py               refaz e regrava o bloco @font-face do index.html
"""
import base64, io, pathlib, re, subprocess, sys, types

def _node(js, dados):
    r = subprocess.run(['node', '-e', "const z=require('zlib'),c=[];process.stdin.on('data',d=>c.push(d)).on('end',()=>process.stdout.write(" + js + "))"], input=dados, capture_output=True); r.check_returncode(); return r.stdout
brotli = types.ModuleType('brotli'); brotli.MODE_FONT = 2; brotli.__version__ = '1.0'
brotli.compress = lambda d, mode=2, **k: _node("z.brotliCompressSync(Buffer.concat(c),{params:{[z.constants.BROTLI_PARAM_MODE]:2,[z.constants.BROTLI_PARAM_QUALITY]:11}})", bytes(d))
brotli.decompress = lambda d: _node('z.brotliDecompressSync(Buffer.concat(c))', bytes(d))
sys.modules['brotli'] = brotli
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

sys.stdout.reconfigure(encoding='utf-8')
RAIZ = pathlib.Path(__file__).resolve().parent.parent; APP = RAIZ / 'index.html'; ORIGEM = RAIZ / 'marca/fontes/Inter-roman.var.woff2'
BLOCO = re.compile(r'(@font-face\{font-family:"Inter";[^}]*?base64,)([A-Za-z0-9+/=]+)')
# além do que está escrito no app: letras que a pessoa digita em português, espanhol, francês e afins, e sinais de medida
FIXOS = set(map(chr, range(0x20, 0x7f))) | set(map(chr, range(0xa0, 0x100))) | set('–—‘’“”…•·×÷−≥≤≈≠±°ºª²³½¼→←↑↓αβΔ₀₁₂µ€™ŒœŠšŽž')

html = APP.read_bytes().decode('utf-8'); bloco = BLOCO.search(html)
usados = {c for c in re.sub(r'/\*.*?\*/|<!--.*?-->', '', BLOCO.sub('', html), flags=re.S) if ord(c) > 126 and c != '\ufeff'}
fonte = TTFont(str(ORIGEM), recalcTimestamp=False); tem = fonte.getBestCmap(); atual = TTFont(io.BytesIO(base64.b64decode(bloco.group(2)))).getBestCmap()
sem_inter = sorted(c for c in usados if ord(c) not in tem); fora = sorted(c for c in usados if ord(c) in tem and ord(c) not in atual)
print('caracteres que a Inter não tem (saem na letra do aparelho):', ' '.join(sem_inter) or 'nenhum')
print('caracteres do app fora da fonte embutida:', ' '.join(fora) or 'nenhum')
if '--conferir' in sys.argv: sys.exit(1 if fora else 0)

fonte = instancer.instantiateVariableFont(fonte, {'wght': (400, 600)})
o = subset.Options(); o.layout_features = ['kern', 'tnum', 'case', 'ccmp', 'locl', 'mark', 'mkmk']; o.flavor = 'woff2'; o.name_IDs = [0, 1, 2, 5, 13, 14]; o.notdef_outline = True; o.hinting = False
s = subset.Subsetter(o); s.populate(unicodes=[ord(c) for c in FIXOS | usados if ord(c) in tem]); s.subset(fonte)
fonte.flavor = 'woff2'; saida = io.BytesIO(); fonte.save(saida)
APP.write_bytes(BLOCO.sub(lambda m: m.group(1) + base64.b64encode(saida.getvalue()).decode(), html, count=1).encode('utf-8'))
print('fonte regravada no index.html:', len(saida.getvalue()), 'bytes,', len(fonte.getGlyphOrder()), 'glifos')
