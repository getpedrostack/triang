"""O app sem internet (sw.js): reabre sem rede, troca de versão quando ela volta, aguenta rede ruim e não mexe no que é dos outros apps.

uso: python testes/semrede.py [pasta do app [roteiro,roteiro]]     (rodar.py chama tudo: semrede)

O servidor imita o GitHub Pages em outro processo, e ficar sem internet é encerrar esse processo: desligado aqui dentro, ele ainda
responderia por uma conexão que o navegador deixou aberta. O perfil do navegador fica em disco, para fechar e abrir de verdade.
"""
import asyncio, functools, hashlib, http.server, pathlib, re, socket, subprocess, sys, tempfile, time

RAIZ = pathlib.Path(__file__).resolve().parent.parent
VERSAO = re.compile(r'name="ocr-build" content="([^"]+)"')
PROMESSA = 'sem internet'
# o armazenamento do aparelho com defeito: não deixa guardar, ou guarda na instalação e depois trava sem responder
FALHA = "for (const f of ['open', 'match']) { const antes = caches[f].bind(caches); Object.defineProperty(caches, f, { value: (...a) => %s }); }\n"
DISCO = {'semdisco': FALHA % "Promise.reject(new Error('disco'))",
         'discopreso': "let preso = false; self.addEventListener('activate', () => { preso = true; });\n" + FALHA % "preso ? new Promise(() => {}) : antes(...a)"}


class Pages(http.server.SimpleHTTPRequestHandler):
    """O que o site faz está no arquivo de modo, lido a cada pedido: "<modo> <validade do cache em segundos>"."""
    modo = None
    def do_GET(self):
        while len(m := Pages.modo.read_text().split()) < 2: time.sleep(.01)               # o arquivo está sendo reescrito
        modo, self.validade = m; caminho = self.path.split('?')[0]
        if modo == 'parada': return time.sleep(10)                                        # aceita o pedido e não responde
        if modo == 'erro': return self.responde(503, '<h1>fora do ar</h1>')
        if modo == 'semsw' and caminho == '/sw.js': return self.responde(404, '')
        if modo in DISCO and caminho == '/sw.js':
            return self.responde(200, DISCO[modo] + (pathlib.Path(self.directory) / 'sw.js').read_text(encoding='utf-8'), tipo='text/javascript')
        if caminho in ('/', '/index.html', '/versoes/atual.html'):                        # atual.html: a versão de hoje, como ficará arquivada
            html = (pathlib.Path(self.directory) / 'index.html').read_text(encoding='utf-8')
            nova = html.replace(VERSAO.search(html)[1], 'v9.9')
            return self.responde(200, {'nova': nova + '<!-- comentário depois do fim -->', 'lenta': nova, 'cortada': html[:len(html) // 2],
                                       'estranha': '<!DOCTYPE html><html><body><h1>Entre na rede do café</h1></body></html>'}.get(modo, html), .35 if modo == 'lenta' else 0)
        super().do_GET()
    def responde(self, codigo, html, pausa=0, tipo='text/html'):
        """Com pausa, a página chega em 16 pedaços. A etiqueta (ETag) muda com o conteúdo, e quem já tem a mesma recebe 304."""
        dados = html.encode(); marca = '"%s"' % hashlib.md5(dados).hexdigest(); mesma = codigo == 200 and self.headers.get('If-None-Match') == marca
        self.send_response(304 if mesma else codigo); self.send_header('Content-Type', tipo + '; charset=utf-8'); self.send_header('ETag', marca); self.end_headers()
        if mesma: return
        n = len(dados) // 16 + 1
        for i in range(0, len(dados), n): self.wfile.write(dados[i:i + n]); time.sleep(pausa)
    def end_headers(self): self.send_header('Cache-Control', 'max-age=' + self.validade); super().end_headers()
    def log_message(self, *a): pass


class Site(http.server.ThreadingHTTPServer):
    daemon_threads = True
    def handle_error(self, *a):
        if not isinstance(sys.exc_info()[1], ConnectionError): super().handle_error(*a)   # o navegador desistiu do pedido


class Aparelho:
    """Um celular e o site que ele visita."""
    def __init__(self, nav, pasta): self.nav, self.pasta, self.ctx, self.site, self.saida, self.erros, self.s = nav, pasta, None, None, [], [], 0
    async def __aenter__(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True); self.modo = pathlib.Path(self.tmp.name) / 'modo'
        with socket.socket() as s: s.bind(('127.0.0.1', 0)); self.porta = s.getsockname()[1]
        return self
    async def __aexit__(self, *_): await self.fecha(); await self.corta(); self.tmp.cleanup()
    async def rede(self, modo='normal', validade=600):
        """Liga o site (600 s é a validade do GitHub Pages) ou muda o que ele faz."""
        self.modo.write_text('%s %d' % (modo, validade))
        if self.site: return
        self.site = subprocess.Popen([sys.executable, __file__, '--site', str(self.pasta), str(self.porta), str(self.modo)])
        for _ in range(100):
            try: return socket.create_connection(('127.0.0.1', self.porta), .2).close()
            except OSError: await asyncio.sleep(.1)
    async def corta(self):
        if self.site: self.site.kill(); self.site.wait(); self.site = None
    async def fecha(self):
        if self.ctx: await self.ctx.close(); self.ctx = None
    async def abre(self, caminho='/'):
        """Abre numa aba nova (e o navegador, se fechado). Devolve a versão do app que apareceu, ou None se não foi o app."""
        if not self.ctx:
            self.ctx = await self.nav.browser_type.launch_persistent_context(self.tmp.name + '/perfil', channel='msedge', headless=True, viewport={'width': 390, 'height': 844})
        self.pg = await self.ctx.new_page(); t0 = time.time()
        self.pg.on('pageerror', lambda e: self.erros.append(str(e))); self.pg.on('console', lambda m: self.erros.append(m.text) if m.type == 'error' and not re.match('Failed to load resource|Manifest fetch', m.text) else None)
        try: await self.pg.goto('http://127.0.0.1:%d%s' % (self.porta, caminho), wait_until='domcontentloaded', timeout=20000)
        except Exception as e: self.motivo = str(e).split('\n')[0]; return None
        finally: self.s = time.time() - t0
        self.motivo = await self.pg.evaluate("(document.body?.textContent || '').replace(/\\s+/g,' ').trim().slice(0,60)")
        return await self.pg.evaluate("document.querySelector('#app h1') ? document.querySelector('meta[name=\"ocr-build\"]').content : null")
    async def rodape(self, espera=6):
        """O rodapé da tela inicial, esperando até ele dizer que o app abre sem internet."""
        for _ in range(espera * 10 or 1):
            t = await self.pg.evaluate("document.querySelector('.rodape')?.innerText || ''")
            if PROMESSA in t: break
            await asyncio.sleep(.1)
        return t
    def ok(self, nome, cond, extra=''): self.saida.append(('ok     ' if cond else 'FALHA  ') + nome + ('' if cond else ' · %s · %s' % (extra, self.motivo)))


async def reabrir(a, v):
    """Configuração pela metade, app fechado, cache do navegador vencido, sem internet."""
    await a.rede(validade=1); await a.abre(); a.ok('com a cópia guardada, o rodapé diz que abre sem internet', PROMESSA in await a.rodape())
    await a.pg.click('[data-act="nova"]'); await a.pg.wait_for_timeout(700); await a.pg.fill('#fA', 'OCR 901'); await a.pg.wait_for_timeout(700)
    await a.fecha(); await a.corta(); await asyncio.sleep(1.5)
    r = await a.abre(); a.ok('fechado e sem internet, o app reabre', r == v, r)
    a.ok('com a configuração que estava pela metade', r and await a.pg.input_value('#fA') == 'OCR 901')
    r = [await a.abre(c) for c in ('/index.html', '/?v=1')]; a.ok('também por index.html e com ?v=', r == [v, v], r)

async def publicar(a, v):
    """Versão nova no ar minutos depois da última abertura."""
    await a.rede(); await a.abre(); await a.rodape(); await a.fecha()
    await a.rede('nova'); r = await a.abre(); a.ok('versão nova no ar aparece já na primeira abertura', r == 'v9.9', r)
    await a.fecha(); await a.corta(); r = await a.abre(); a.ok('e é ela que abre depois, sem internet', r == 'v9.9', r)

async def rede_ruim(a, v):
    await a.rede(validade=1); await a.abre(); await a.rodape()
    for modo, nome in (('erro', 'site fora do ar'), ('estranha', 'outra página no lugar do app'), ('cortada', 'página pela metade')):
        await a.rede(modo, 1); await asyncio.sleep(1.2); r = await a.abre(); a.ok(nome + ': abre a cópia', r == v, r)
    await a.rede('parada', 1); await asyncio.sleep(1.2); r = await a.abre(); a.ok('rede parada: abre a cópia sem esperar por ela', r == v and a.s < 6, '%s em %.1f s' % (r, a.s))
    await a.fecha(); await a.corta(); r = await a.abre(); a.ok('e nada disso ficou no lugar da cópia', r == v, r)

async def rede_lenta(a, v):
    """A página nova leva 6 s para chegar: a cópia abre antes, e a nova fica para a próxima vez."""
    await a.rede(validade=1); await a.abre(); await a.rodape()
    await a.rede('lenta', 1); await asyncio.sleep(1.2); r = await a.abre(); a.ok('rede lenta: abre a cópia antes de a página nova chegar', r == v, '%s em %.1f s' % (r, a.s))
    await asyncio.sleep(5); await a.fecha(); await a.corta(); r = await a.abre(); a.ok('e a versão que chegou depois fica para a próxima', r == 'v9.9', r)

async def vizinhos(a, v):
    """No mesmo endereço moram outros apps, e versoes/ tem páginas que não são a atual."""
    await a.rede(validade=1); await a.abre('/icon.svg'); await a.pg.evaluate("caches.open('brew-shell-v1').then(c => c.put('/brew/', new Response('brew')))")
    await a.abre(); await a.rodape(); a.ok('o que outro app guardou continua lá', await a.pg.evaluate("caches.match('/brew/').then(r => r && r.text())") == 'brew')
    await a.abre('/versoes/atual.html'); await a.pg.wait_for_timeout(800)
    r = await a.pg.evaluate("navigator.serviceWorker.getRegistrations().then(l => l.map(x => new URL(x.scope).pathname))"); a.ok('só o app se instala, não a versão arquivada', r == ['/'], r)
    v1 = '/versoes/triangulo_ocr_v1_b3214c3c.html'; await a.abre(v1); t = await a.pg.evaluate("[!!document.querySelector('meta[name=\"ocr-build\"]'), document.title]"); a.ok('o endereço da v1 mostra a v1', not t[0] and t[1], t)
    await a.fecha(); await a.corta(); await asyncio.sleep(1.5); r = await a.abre(v1); a.ok('e sem internet não mostra o app atual no lugar dela', r is None, r)

async def apagado(a, v):
    """Outro app do endereço apagou tudo o que estava guardado (o pwr fazia isso até a v25)."""
    await a.rede(validade=1); await a.abre(); await a.rodape(); await a.pg.evaluate("caches.keys().then(l => Promise.all(l.map(k => caches.delete(k))))")
    await a.rede('erro', 1); await asyncio.sleep(1.2); r = await a.abre(); a.ok('sem cópia e com o site fora do ar, aparece o erro do site', r is None and a.motivo == 'fora do ar', r)
    await a.rede('normal', 1); r = await a.abre(); t = await a.rodape(2); a.ok('com o site no ar, o app abre e volta a prometer', r == v and PROMESSA in t, [r, t])
    await a.fecha(); await a.corta(); await asyncio.sleep(1.5); r = await a.abre(); a.ok('porque guardou de novo', r == v, r)

async def sem_copia(a, v):
    """sw.js que não chegou ao aparelho: o app abre igual e não promete o que não tem."""
    await a.rede('semsw'); r = await a.abre(); await a.pg.wait_for_timeout(1500); t = await a.rodape(0)
    a.erros = [e for e in a.erros if 'bad HTTP response code (404)' not in e]   # o aviso do navegador sobre o arquivo que falta
    a.ok('sem cópia no aparelho, o app abre igual', r == v, r); a.ok('e o rodapé não promete abrir sem internet', t and PROMESSA not in t, t)

async def sem_disco(a, v):
    """O armazenamento do aparelho falha: a cópia é um ganho, nunca uma condição para abrir."""
    await a.rede('semdisco'); await a.abre(); await a.pg.wait_for_timeout(1500); r = await a.abre(); a.ok('sem poder guardar, o app continua abrindo com internet', r == v, r)
    t = await a.rodape(1); a.ok('e o rodapé não promete', t and PROMESSA not in t, t)

async def disco_preso(a, v):
    await a.rede('discopreso'); await a.abre(); await a.rodape(); r = await a.abre(); a.ok('com o armazenamento travado, o app continua abrindo com internet', r == v and a.s < 6, '%s em %.1f s' % (r, a.s))


async def roteiro(nav, pasta=RAIZ, quais=''):
    v = VERSAO.search((pathlib.Path(pasta) / 'index.html').read_text(encoding='utf-8'))[1]; vez = asyncio.Semaphore(3)   # cada aparelho é um navegador inteiro
    async def um(f):
        async with vez, Aparelho(nav, pasta) as a:
            try: await f(a, v); a.ok('console sem erros (%s)' % f.__name__, not a.erros, a.erros[:3])
            except Exception as e: a.saida.append('FALHA  %s: %s: %s' % (f.__name__, type(e).__name__, str(e)[:300]))
            return a.saida
    todos = (reabrir, publicar, rede_ruim, rede_lenta, vizinhos, apagado, sem_copia, sem_disco, disco_preso)
    return sum(await asyncio.gather(*[um(f) for f in todos if not quais or f.__name__ in quais.split(',')]), [])

async def principal(pasta, quais=''):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel='msedge'); s = await roteiro(nav, pasta, quais); await nav.close()
    print('\n'.join(s)); return 1 if any(x.startswith('FALHA') for x in s) else 0

if __name__ == '__main__':
    if sys.argv[1:2] == ['--site']:
        Pages.modo = pathlib.Path(sys.argv[4])
        Site(('127.0.0.1', int(sys.argv[3])), functools.partial(Pages, directory=sys.argv[2])).serve_forever()
    sys.stdout.reconfigure(encoding='utf-8'); sys.exit(asyncio.run(principal(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ, ''.join(sys.argv[2:3]))))
