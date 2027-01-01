"""Roteiros de tela do Triângulo OCR no Edge sem janela (Playwright), ao mesmo tempo, cada um com o seu armazenamento.

uso: python testes/rodar.py <pasta dos .alog> [--base versoes/index_vX.html] [roteiro ...]
roteiros
  as 68 telas          telas768 telas320 · letra390 letra768 (letra a 200 %) · letra125 letra150 (no celular, em várias larguras) · zoom640 (1280×800 com zoom de 200 %)
                       espaco390 espaco768 (espaçamento de texto da norma) · forcadas (cores do sistema, tema escuro e claro)
                       larguras larguras600 larguras390letra larguras768letra (as larguras entre um aparelho e outro) · larga520 (janela de computador larga e baixa)
                       deitadoletra150 deitadoletra200 (celular deitado com letra ampliada) · claro390 claro1366 (tema claro, no celular e no computador)
  a primeira tela      primeira390 primeira393 (o celular de quem usa, 393×791) deitado844 deitado800 deitado740 deitado667 deitado1024 · primeira390letra primeira768letra (letra a 200 %) deitado844letra (a 150 %)
                       o que se usa em cada passo, sem rolar; a ação sempre no mesmo lugar
  193 estados raros    estados768 estados320 raros390letra · estadosclaro (no computador, no tema claro)
  uso                  configurar390 configurar768 (preencher sem saltos; importar, trocar e tirar o .alog pelos botões) · toques390 rajadas (toques repetidos, em vários ritmos) · anotar (rolar e toque que sobra não dão nota; o que se escreve chega à ficha travada)
                       saidas (zerar o relógio, voltar à montagem, tela acesa, som, quem está sem ficha, quem montou não prova o próprio par) · retomar (sair e voltar em cada passo, em cada modo)
                       recusa girar avisos (barras, lugar na página, teclado aberto com o aparelho deitado, aviso que não cobre nada) · relogio (nada anda quando ele muda de fase) · historico (meses antigos recolhidos, busca, volta ao mesmo lugar, aviso de backup)
                       termos (achar no léxico, por família ou escrever o próprio, com o teclado do celular aberto)
                       guia (quem percebe algo e não sabe o nome: do momento à família, ao grupo e à nota, parando onde quiser; a roda; a janela da nota)
                       relato (o que se anotou na prova, contado de novo a partir do que está gravado, contra a tela do relatório, cada exportação e o Histórico)
                       pares (a prova em pares do atributo à revelação, sozinho e em dupla, em dias diferentes: nada conta o placar nem a direção esperada antes da hora) ·
                       paresdados (cada série contada de novo contra a tela, as exportações e o Histórico; backup com defeito ou com código dentro)
                       painel (o registro do painel de torra junto do .alog, o 1º crack na mesma régua e o desenho do RoR, dos arquivos às exportações)
                       treino (às cegas, com o que há na cozinha: o que se guarda, quando volta, a recarga no meio, o toque dobrado, o backup e as perguntas de palavra)
                       digita digitatablet digitadeitado (escrever com o teclado aberto: o campo, a ação e o aviso à vista, sem a página trocar de desenho) · recorte (nada sob o recorte da câmera nem a barra do sistema)
                       planos (a chance de cada plano do triângulo, na régua e escrita) · distinguidores (a régua de pd do relatório); as duas refazem a conta por fora
                       aparelho (iPhone: sessões sem backup, instalar, foco e lugar na página; o "voltar" do Android fecha a janela)
                       instalado (iPhone e iPad com o app na tela de início: backup e exportações pela folha de compartilhar)
                       ajuda390 ajuda768 (em cada tela, a ajuda dela) · primeirouso (opções explicadas, relatório de exemplo, Enter, histórico vazio) · apagar (a sessão apagada por engano volta)
                       agenda (a prova marcada para outro dia, do plano lido em frases ao backup) · preferencias (tema, letra e aviso do relógio: valem na hora, ficam no aparelho e não vão para o backup)
                       identidade (que torra estava em cada xícara: do que se escreveu no fundo ao relatório, às exportações e ao backup, nos dois cenários; marcas que se confundem, correção, quem não sabe, sessões antigas)
                       bancada (onde foi o tempo, da montagem à revelação, com as horas impostas: etapas, pausa, sessões antigas, exportações, Histórico, a montagem com chaleira e purga)
                       guiada (a prova conduzida pelo relógio, minuto a minuto: 3:59, 4:00, 5:30, 7:59, 8:00, 8:01, 12:00; a etapa que muda com alguém escrevendo, recarga, desvios, coado, avisos, triângulo e pares)
                       hipotese (a de quem torra: escrita antes da torra, escondida na prova, conferida no relatório e somada de uma prova para a outra)
                       lista (os detalhes do relatório ao lado da lista, no computador e no tablet deitado) · soltar (arquivo arrastado sobre a página)
                       macaco (toques ao acaso, com sorteio fixo, conferindo a cada passo a prova cega, os dados e se a ficha perdeu algo)
  teclado e leitor     acesso teclado390 teclado768 foco · ordem390 ordem1440 (o Tab anda na ordem da tela)
  dados e papel        gravacao semgravar conclusao series relatorio papel · semrede (sem internet; roda por último e sozinho)
  com --base           comparar (os mesmos dados, textos e exportações) · atualizar (sessões de lá abertas aqui)
Sem nomes, roda todos. Rodar em grupos de três ou quatro; o macaco e as larguras levam perto de um minuto cada.
"""
import asyncio, functools, http.server, json, os, pathlib, re, subprocess, sys, threading, time, traceback, urllib.parse
from playwright.async_api import async_playwright

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent
CHAVE = 'triangulo_ocr_v3'
ler = lambda nome: (AQUI / nome).read_text(encoding='utf-8')
TELAS = re.findall(r"audit\('([^']+)'\)", ler('walk.js'))   # os nomes das telas do roteiro: 33 até a v2.31 e, depois delas, as da prova em pares e as do treino
# o app guarda a cópia que abre sem internet logo depois de abrir, e aí o rodapé muda; esperar por ela deixa cada tela sempre igual
COPIA = "async()=>{ for(let i=0;i<200 && !location.pathname.includes('/versoes/') && !document.documentElement.classList.contains('tem-copia');i++) await new Promise(r=>setTimeout(r,20)); }"


class Servidor(http.server.SimpleHTTPRequestHandler):
    """Só leitura e só neste computador: a pasta do app em /, os .alog em /logs/ e os registros do painel em /logs/registros_painel/."""
    logs = ''
    def translate_path(self, p):
        if p.startswith('/logs/'): q = urllib.parse.unquote(p[6:].split('?')[0]); return os.path.join(self.logs, *(['registros_painel'] if q.startswith('registros_painel/') else []), os.path.basename(q))
        return super().translate_path(p)
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def log_message(self, *a): pass


class Fila(http.server.ThreadingHTTPServer):
    # vários roteiros abrem páginas juntos, e com o computador ocupado o servidor chega a ficar 3 s sem atender: 80 pedidos esperando. Com 64 lugares na fila, o Edge tinha conexão recusada
    # e escrevia no console "An unknown error occurred when fetching the script". O Windows não dá mais de 200
    request_queue_size, daemon_threads = 200, True
    def handle_error(self, *a):
        if not isinstance(sys.exc_info()[1], ConnectionError): super().handle_error(*a)   # o navegador fechou no meio de um pedido


class Tela:
    """Uma aba com armazenamento próprio, os ajudantes de aud.js e a coleta de erros do console."""
    fonte = None   # letra do navegador em px, para conferir com a letra do aparelho ampliada (20 = 125 %, 24 = 150 %, 32 = 200 %)
    nitidez = 1    # pontos por px da foto (2 = tela de celular); a disposição da página não muda
    dedo = None    # aparelho de toque: se não disser, só abaixo de 768 px de largura
    prefs = None   # preferências do aparelho (v2.35), como {'tema': 'claro', 'letra': 'maior'}
    def __init__(self, nav, url, largura, altura):
        self.nav, self.url, self.tam, self.erros, self.saida = nav, url, (largura, altura), [], []
    async def __aenter__(self):
        l, a = self.tam; cel = l < 768 if self.dedo is None else self.dedo
        self.ctx = await self.nav.new_context(viewport={'width': l, 'height': a}, is_mobile=cel, has_touch=cel, device_scale_factor=self.nitidez)
        if self.prefs: await self.ctx.add_init_script("try{ localStorage.setItem('triangulo_ocr_prefs_v1', %s); }catch(e){}" % json.dumps(json.dumps(self.prefs)))
        self.pg = await self.aba(); return self
    async def __aexit__(self, tipo, erro, tb):
        if erro: erro.saida = self.saida   # o que já passou aparece junto com a falha
        await self.ctx.close()
    async def aba(self):
        pg = await self.ctx.new_page()
        pg.on('console', lambda m: self.erros.append(m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None); pg.on('pageerror', lambda e: self.erros.append(str(e)))
        # arquivo que falta: com o endereço. O navegador pede /favicon.ico sozinho, e a cópia em versoes/ não acha os ícones da raiz
        pg.on('response', lambda r: self.erros.append('%d %s' % (r.status, r.url)) if r.status >= 400 and not re.search(r'/favicon\.ico|/versoes/', r.url) else None)
        return pg
    async def abre(self, caminho='/index.html', pg=None):
        pg = pg or self.pg
        if self.fonte: pg.letra = await self.ctx.new_cdp_session(pg); await pg.letra.send('Page.setFontSizes', {'fontSizes': {'standard': self.fonte}})   # a configuração do navegador, antes de abrir: é assim que chega no aparelho
        await pg.goto(self.url + caminho); await pg.evaluate('window.PASSO=40;' + ler('aud.js')); await pg.evaluate(COPIA)
        return pg
    async def guarda(self, store):
        """Põe um histórico pronto no aparelho, antes de abrir o app."""
        await self.pg.goto(self.url + '/icon.svg'); await self.pg.evaluate('([k,v])=>localStorage.setItem(k,v)', [CHAVE, store])
    async def store(self): return json.loads(await self.pg.evaluate("localStorage.getItem('%s')" % CHAVE))
    async def js(self, codigo, arg=None, pg=None): return await (pg or self.pg).evaluate(codigo, arg)
    async def roda(self, nome): return await self.pg.evaluate(ler(nome))
    def ok(self, nome, cond, extra=''):
        self.saida.append(('ok     ' if cond else 'FALHA  ') + nome + ('' if cond else ' · ' + str(extra)[:400])); return bool(cond)


def gerar_sessoes(logs, n, *extra):
    """Um histórico com n sessões reveladas (testes/app.js)."""
    return subprocess.run(['node', str(AQUI / 'app.js'), str(RAIZ / 'index.html'), logs, str(n), *extra], capture_output=True, encoding='utf-8', check=True).stdout

# espaço entre letras, palavras e linhas que quem tem baixa visão ou dislexia impõe à página (WCAG 1.4.12): nada pode sair da tela nem ser cortado
ESPACO = "addEventListener('DOMContentLoaded',()=>{ const s=document.createElement('style'); s.textContent='*{line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important} p{margin-bottom:2em!important}'; document.head.append(s); })"
def com_prefs(prefs):
    """Uma Tela que já abre com estas preferências do aparelho."""
    return type('Tela', (Tela,), {'prefs': prefs})

async def telas(nav, url, l, a, fonte=None, estilo=None, prefs=None):
    async with com_prefs(prefs)(nav, url, l, a) as t:
        if estilo: await t.ctx.add_init_script(estilo)
        t.fonte = fonte or t.fonte; await t.abre(); r = await t.roda('walk.js')
        t.ok(' · '.join(r), len(r) == 2); t.ok('console sem erros', not t.erros, t.erros); return t.saida

# o que cada tela precisa mostrar sem rolar, fora da tela nem debaixo da barra de ações: o instrumento e, nas perguntas, também a ação
PRIMEIRA = """nome=>{ const h=innerHeight, w=innerWidth, baixa=h<=480, bar=document.querySelector('.acts-fixas'), rb=bar&&getComputedStyle(bar).position==='sticky'&&bar.getBoundingClientRect(), campos=k=>{ const [a,b]=[0,1].map(p=>document.querySelector('#'+k+p)); return baixa&&a&&b&&b.getBoundingClientRect().top>=a.getBoundingClientRect().bottom?['#'+k+'0']:['#'+k+'0','#'+k+'1']; }, mapa=[h<340?'.mapa .disc':'.mapa .lugar'].concat(baixa?[]:['.passos']), sempre=baixa&&w>=600&&!((document.querySelector('.setup')||nome==='mapa com marcas')&&scrollY)&&parseFloat(getComputedStyle(document.documentElement).fontSize)<24&&!document.querySelector('.modal')?['.cab h1','.cab .lead','.clock'].filter(s=>document.querySelector('#app '+s)&&!(s==='.cab .lead'&&document.querySelector('#app .ficha'))):[], P={ 'treino':['#btnTreinar'], 'mapa':mapa, 'tri mapa':mapa, 'livre':campos('livre'), 'bancada pó':campos('seco').concat('#btnDescAgua'), 'bancada infusão':campos('crosta').concat('#btnLivreOk'), 'bancada quebra':campos('quebra').concat('#btnLivreOk'), 'tri espera':['#btnEspera'], 'par espera':['#btnEspera'], 'par água':['#btnAgua'], 'par sem relógio':['#btnAgua','#btnAguaFoi'], 'lado conferido':['#ladoLido [data-xic]','#btnLadoOk'], 'passo1':[baixa?'.axis:nth-of-type(1) .regua':'.regua'], 'passo2':[baixa?'.axis:nth-of-type(1) .regua':'.regua'], 'escolha':['.xicara .disc','[data-pref=nenhuma]'],
    'lado':['#ladoLido [data-xic]','[data-lado]','#btnLadoOk'], 'tri prova':['.xicara .disc','#btnConfirmar'], 'entrega':['#btnDescPronto'], 'tri entrega':['#btnProntoProvar'], 'aguarda':['#btnMesmoPar'], 'tri registrada':['#btnProxima'],
    'par mapa':w<600&&h<800?['.mapa .lugar']:mapa /* celular mais baixo, com quem prepara e a água já servida: os passos, que já foram feitos, pedem uma rolagem */, 'par mapa sozinho':mapa, 'par entrega':['#btnProntoProvar'], 'par prova':['.xicara .disc','#btnConfirmar'], 'par escolhida':['.xicara[aria-checked=true] .disc','#parNotas','#btnConfirmar'], 'par guardadas':['#btnProxima'], 'par fundos':['[data-fundo]','#btnFundosOk'], 'par descanso':['#btnParar'], 'par fim':['#btnRevelar'], 'treino exercício':['#btnTreinoVirar'], 'treino copos virados':['[data-trlugar]','#btnTreinoOk'], 'treino com troca':['#btnTreinoDeNovo'], 'treino no lugar':['#btnTreinoFim'], 'treino palavra':['[data-trdisse]','#btnTreinoProx'], 'treino palavra respondida':['[data-trdisse]','#btnTreinoProx'], 'treino palavras no fim':['#btnTreinoFim'] };
  if(parseFloat(getComputedStyle(document.documentElement).fontSize)>=24) Object.assign(P, baixa?{ 'treino':[], 'mapa':[], 'tri mapa':[], 'livre':[], 'passo1':[], 'passo2':[], 'escolha':[], 'lado':['#btnLadoOk'], 'lado conferido':['#btnLadoOk'], 'bancada pó':['#btnDescAgua'], 'bancada infusão':['#btnLivreOk'], 'bancada quebra':['#btnLivreOk'], 'tri prova':[], 'entrega':[], 'tri entrega':[], 'aguarda':[], 'tri registrada':[], 'par mapa':[], 'par mapa sozinho':[], 'par entrega':[], 'par prova':[], 'par escolhida':[], 'par guardadas':[], 'par fundos':[], 'par descanso':[], 'par fim':[], 'treino exercício':[], 'treino copos virados':[], 'treino com troca':[], 'treino no lugar':[], 'treino palavra':[], 'treino palavra respondida':[], 'treino palavras no fim':[] }:w<600?{ 'treino copos virados':['#btnTreinoOk'], 'treino palavra':['#btnTreinoProx'], 'treino palavra respondida':['#btnTreinoProx'], 'mapa':[], 'tri mapa':[], 'par mapa':[], 'par mapa sozinho':[], 'par prova':['#btnConfirmar'], 'par escolhida':['#btnConfirmar'], 'par fundos':['#btnFundosOk'], 'livre':[], 'bancada pó':['#btnDescAgua'], 'bancada infusão':['#btnLivreOk'], 'bancada quebra':['#btnLivreOk'], 'passo1':['.axis:nth-of-type(1) .regua:has([data-pos="0"])'], 'passo2':[], 'escolha':[], 'tri prova':['#btnConfirmar'] }:{ 'mapa':['.mapa .lugar'], 'tri mapa':['.mapa .lugar'], 'par mapa':['.mapa .par-m:first-of-type .lugar'], 'par mapa sozinho':['.mapa .par-m:first-of-type .lugar'], 'passo1':['.axis:nth-of-type(1) .regua'], 'passo2':['.axis:nth-of-type(1) .regua'] });   /* letra ampliada: no celular, montar, escrever e escolher pedem uma rolagem; deitado, da pergunta curta aparece ao menos a palavra de cada xícara */
  /* escolhida a xícara, a página baixa traz as notas para cima da barra: a pergunta já foi respondida, e o que não pode sair é a xícara escolhida */
  return (P[nome]||[]).concat(nome==='par escolhida'?[]:sempre).map(s=>{ const l=[...document.querySelectorAll('#app '+s)].filter(e=>e.checkVisibility()); const f=l.filter(e=>{ const r=e.getBoundingClientRect(); if(h<340&&e.matches('[data-pref=nenhuma]')) return r.top>h-16; /* com a barra do navegador à vista, basta ver que ele está ali */ return r.top<0||r.bottom>h+1||(rb&&!bar.contains(e)&&r.bottom>rb.top+1&&r.left<rb.right&&r.right>rb.left); }); return l.length&&!f.length?'':nome+': '+s+(l.length?' fora da primeira tela (até '+Math.round(Math.max(...f.map(e=>e.getBoundingClientRect().bottom)))+' de '+Math.round(rb?rb.top:h)+')':' não existe'); }).filter(Boolean).concat(nome==='relatório A/B fechado'&&parseFloat(getComputedStyle(document.documentElement).fontSize)<24&&new Set([...document.querySelectorAll('.xic .placar > span')].map(e=>Math.round(e.getBoundingClientRect().top))).size!==1?[nome+': a linha da preferência quebrou e empurra a decisão para baixo']:[]); }"""
# na configuração, a página fica onde o toque a deixou (vSetupKeep): com ela rolada, o título não conta
# onde está a ação principal: a borda de fora do botão, que não muda quando ele divide a linha com o "voltar"
ACAO = """()=>{ if(document.querySelector('.modal')) return ''; const b=document.querySelector('#app .acts-fixas'); if(!b) return ''; const r=[...b.querySelectorAll('.btn.big')].filter(e=>e.checkVisibility()).pop().getBoundingClientRect(); return Math.round(r.right)+' × '+Math.round(r.bottom); }"""
async def primeira(nav, url, l, a, fonte=None):
    """As mesmas telas, com o instrumento de cada passo da prova à vista sem rolar: celular em pé e deitado, tablet deitado, letra a 200 %."""
    async with Tela(nav, url, l, a) as t:
        fora, vistas = [], []; t.fonte = fonte or t.fonte
        async def ver(_, nome): vistas.append(nome); fora.extend(await t.js(PRIMEIRA, nome))
        async def lugar(_, nome): acoes.setdefault(await t.js(ACAO), []).append(nome)
        acoes = {}; await t.ctx.expose_binding('ver', ver); await t.ctx.expose_binding('lugar', lugar); await t.abre(); await t.js("()=>{ const a=window.audit; window.audit=async n=>{ const r=a(n); await window.ver(n); await window.lugar(n); return r; }; }"); r = await t.roda('walk.js')
        t.ok(' · '.join(r), len(r) == 2); t.ok('%d×%d: xícaras, réguas e campos na primeira tela' % (l, a), vistas == TELAS and not fora, ' | '.join(fora)); acoes.pop('', None)
        t.ok('%d×%d: a ação principal no mesmo lugar em %d telas' % (l, a, sum(map(len, acoes.values()))), len(acoes) == 1 and len(sum(acoes.values(), [])) > 15, acoes); t.ok('console sem erros', not t.erros, t.erros); return t.saida

async def raros(nav, url, l, a, pronto, fonte=None, prefs=None):
    """Os estados que o roteiro das telas não alcança (testes/estados.py), sem fotos. O preparo serve às duas larguras."""
    import estados
    rs = await estados.estados(nav, url, l, a, await pronto(), fonte=fonte, prefs=prefs); ruins = [r for r in rs if not r.endswith(': ok')]
    return [('ok     ' if rs and not ruins else 'FALHA  ') + '%d estados raros a %d×%d: %d ok' % (len(rs), l, a, len(rs) - len(ruins))] + ['       ' + r for r in ruins]

async def relatorio(nav, url):
    """Primeira tela do relatório a 375×740: "Criar próximo A/B" visível, com previsão e com o aviso de outra versão."""
    async with Tela(nav, url, 375, 740) as t:
        await t.abre(); await t.roda('cenario_ab_prev.js'); m = await t.roda('medir_rel.js')
        t.ok('Criar próximo A/B em ' + m['criar'], 'visível' in m['criar'], m)
        await t.abre('/outra.html') if await regra_nova(t) else None
        m = await t.roda('medir_rel.js'); av = await t.js("!!document.querySelector('#rOutra')")
        t.ok('com o aviso de outra versão: ' + m['criar'], 'visível' in m['criar'] and av, m)
        r = await t.js("""async()=>{ await dobras(); const solto=()=>{ const t=[], w=document.createTreeWalker(document.querySelector('#torraAB'),NodeFilter.SHOW_TEXT); for(let n;n=w.nextNode();) if(/\\d (?=(?:°C|%|mbar|kg|g|min|s)(?![\\wÀ-ú]))/.test(n.data)) t.push(n.data); return t; }, antes=solto().length, i=document.querySelector('[data-bind="torra.A.drop.v"]'), v=i.value, muda=async x=>{ i.value=x; i.dispatchEvent(new Event('change',{bubbles:true})); await w(300); }; await muda('10:05 · 201 °C'); const marcou=/editado/.test(document.querySelector('#torraAB').textContent), depois=solto(); await muda(v); return {antes, marcou, depois}; }""")
        t.ok('corrigir um dado de torra mantém número e unidade juntos na tabela', r['antes'] == 0 and r['marcou'] and not r['depois'], r)
        t.ok('nada passa da borda com o aviso aberto', (await t.js("(()=>{document.querySelectorAll('#app details').forEach(d=>d.open=true);return audit('relatório')})()")).endswith(': ok')); t.ok('console sem erros', not t.erros, t.erros); saida = t.saida
    # o 0 da régua é "não percebido" e, desde a v2.30, conta como nota: 6 em A e 0 em B é Δ −6. Até a v2.29 ficava fora da média: 6 contra 1 ia para "Reobservar" e conferia a previsão, e 6 contra 0, diferença maior, não
    async with Tela(nav, url, 390, 844) as t:
        linha = lambda nome: t.js("n=>{ const x=[...document.querySelectorAll('table.perfil tr')].find(r=>r.innerText.includes(n)); return x?x.innerText.replace(/\\s+/g,' ').trim():''; }", nome)
        async def le(sel): return (await t.js(TXT, sel)).replace('\xa0', ' ')
        reobs = lambda: t.js("()=>{ const d=[...document.querySelectorAll('.prox dt')].find(x=>x.textContent==='Reobservar'); return d?d.nextElementSibling.textContent.replace(/\\s+/g,' '):''; }")
        await t.abre(); await t.js(DUPLA); await t.js(FICHA, ['Ana', [[5, 6, 0, 5, 5, 5], [5, 0, 5, 5, 5, 5]], 'A']); await t.js(REVELA); r = await t.js(RESUMO); await t.js('dobras()'); x = await le('#rSintese')
        t.ok('6 em A e 0 em B é a maior diferença da ficha, e abre o relatório', 'OCR 902: menos doçura (−6); mais corpo (+5)' in x and 'parecidas' not in x, x)
        d, c = await linha('Doçura'), await linha('Corpo'); t.ok('na tabela, o 0, o Δ e em qual xícara não foi percebido', d == 'Doçura 1 não percebido em B 6 0 −6' and c == 'Corpo 1 não percebido em A 0 5 +5', [d, c])
        x = await reobs(); t.ok('entra em "Reobservar"', x.startswith('doçura (OCR 902 −6), corpo (OCR 902 +5) — '), x)
        x = (await t.js("[...document.querySelectorAll('#app p')].map(p=>p.textContent).find(x=>/Escala OCR própria/.test(x))")).replace('\xa0', ' '); t.ok('a legenda diz o que é o 0, e o que fica fora da média', 'de 0 (não percebido) a 10' in x and 'O 0 entra na média; o não avaliado, não.' in x, x)
        t.ok('o resumo copiado também', 'escala OCR 0–10 de intensidade, 0 = não percebido): Δ B−A acidez 0 · doçura −6 · corpo +5 · ' in r and 'Reobservar: doçura (OCR 902 −6), corpo (OCR 902 +5)' in r, r[:900])
        await t.js("tap('[data-act=\"proximo-ab\"][data-repetir=\"1\"]')"); await t.js('w(600)'); x = await t.js("(JSON.parse(localStorage.getItem('triangulo_ocr_v3_ui')).draft||{}).previsto"); t.ok('repetir este A/B já prevê o que a ficha mostrou', x == {'docura': 'menos', 'corpo': 'mais'}, x)
        await t.js("""async()=>{ await tap('[data-act="home"]'); const d=btn(/^Descartar/); if(d) await tap(d); await tap('[data-act="historico"]'); await tap('[data-act="abrir"]'); }""")
        # a previsão, com um eixo que ninguém percebeu em nenhuma das duas: 0 e 0 é diferença 0
        st = await t.store(); s = st['sessoes'][0]; f1 = s['desc']['fichas'][0]; s['par']['previsto'] = {'docura': 'menos', 'corpo': 'menos', 'finalizacao': 'igual'}; ia = f1['alocacao'].index('A')
        for p in '01': f1['eixos'][p]['finalizacao'] = {'estado': 'nao_percebido', 'v': None}
        async def reabre(): st['sessoes'][0].pop('conclusao', None); await t.guarda(json.dumps(st)); await t.abre(); await t.js('dobras()')   # o app volta ao relatório em que estava
        await reabre(); x = await le('#rPrevisao'); t.ok('a previsão é conferida', x == 'Como previsto: doçura e finalização. Fora do previsto: corpo (subiu).', x)
        x = [await linha('Doçura'), await linha('Corpo'), await linha('Finalização'), await le('#rPrevDet')]; t.ok('na tabela também', 'caiu, como previsto' in x[0] and 'previa cair, subiu' in x[1] and 'não mudou, como previsto' in x[2] and x[2].endswith(' 0 0 0') and '2 de 3 na direção prevista' in x[3], x)
        x = await t.js("audit('relatório')"); t.ok('com 0 nas duas, os pontos não cobrem o texto da linha', x.endswith(': ok'), x)
        x = await t.js(RESUMO); t.ok('no resumo', 'doçura ↓ → −6, na direção prevista · corpo ↓ → +5, contra a previsão · finalização = → ±0, na direção prevista' in x, [l for l in x.split('\n') if 'Previsão' in l])
        x = {a: await t.js(ARQUIVO, a) for a in ('exp-csv', 'exp-md', 'exp-json')}; j = json.loads(x['exp-json'])['analise']['perfil']
        t.ok('no CSV, na nota .md e no JSON', 'previsao,Doçura,menos,-6,confirma' in x['exp-csv'] and 'previsao: "2 de 3 na direção prevista"' in x['exp-md'] and j['delta']['docura'] == -6 and j['B']['docura']['mean'] == 0 and j['B']['docura']['naoPercebido'] == 1, [x['exp-csv'][-900:], x['exp-md'][:300], j['delta']])
        f2 = json.loads(json.dumps(f1)); f2['avaliador'] = 'Bruno'; f2['eixos'][str(ia)]['docura'] = {'estado': 'valor', 'v': 3}; f2['eixos'][str(1 - ia)]['docura'] = {'estado': 'valor', 'v': 6}; s['desc']['fichas'].append(f2)
        await reabre(); x = await linha('Doçura'); t.ok('duas fichas na mesma xícara, "não percebido" e 6: média 3', '1 não percebido em B' in x and x.endswith(' 4,5 3 −1,5'), x)
        x = await t.js("[...document.querySelectorAll('#app h3')].find(h=>/Divergências entre fichas/.test(h.textContent)).nextElementSibling.textContent"); t.ok('divergência: uma pessoa sentiu só em A, a outra mais em B', 'discordaram no sentido de: doçura' in x, x)
        # "não avaliado" continua fora: aí faltam mesmo as duas notas
        for f in (f1, f2): f['eixos'][str(1 - ia)]['docura'] = {'estado': 'nao_avaliado', 'v': None}
        await reabre(); x = [await le('#rPrevisao'), await linha('Doçura'), await t.js(RESUMO), await le('#rSintese'), await reobs()]
        al = await le('#rAlvo'); t.ok('e o objetivo diz que faltou a nota, sem inventar direção', al == 'O objetivo pede mais doçura: faltou a nota de uma das xícaras.', al); x[3] = x[3].replace(al, '')
        t.ok('não avaliado não é 0: sem média, sem Δ e sem conferência', x[0].endswith('Previsto, sem as duas notas para conferir: doçura.') and 'previa cair, sem as duas notas' in x[1] and x[1].endswith(' 4,5 — —') and 'doçura ↓ → sem as duas notas' in x[2] and 'doçura —' in x[2] and 'doçura' not in x[3].split('Como previsto')[0] and 'doçura' not in x[4], [x[0], x[1], x[3], x[4]])
        t.ok('console sem erros', not t.erros, t.erros); return saida + t.saida

REGRAS = [("const VERSAO = 'v", "const VERSAO = 'v9.9'; const VERSAO_REAL = 'v"), ("else if (pt.B > pt.A && pt.B > pt.nenhuma) { ramo = 'obs-B'", "else if (pt.B > pt.A + 1 && pt.B > pt.nenhuma) { ramo = 'obs-B'")]
async def regra_nova(t):
    """/outra.html: o mesmo app com a versão v9.9 e outra regra de preferência."""
    html = (RAIZ / 'index.html').read_text(encoding='utf-8')
    for de, para in REGRAS: assert html.count(de) == 1, de; html = html.replace(de, para)
    async def responde(rota): await rota.fulfill(body=html, content_type='text/html; charset=utf-8')
    await t.ctx.route('**/outra.html', responde); return True

FICHA = """async([quem,vals,pref])=>{ /* preenche e trava a ficha aberta, da bancada à escolha: vals = [A, B] por eixo */
  const s=()=>JSON.parse(localStorage.getItem('%s')).sessoes.slice(-1)[0]; await aFicha(); const al=s().desc.alocacao, ax=['acidez','docura','corpo','finalizacao','complexidade','limpeza'];
  for(let p=0;p<2;p++){ [...document.querySelectorAll('#app input[type=range]')].filter(e=>e.checkVisibility()).forEach(e=>{ e.value=vals[al[+e.dataset.pos]==='A'?0:1][ax.indexOf(e.dataset.axis)]; e.dispatchEvent(new Event('input',{bubbles:true})); }); await tap(prox()); }
  await tap(prox()); for(const b of [...document.querySelectorAll('#app button')].filter(b=>b.checkVisibility()&&/Nenhum percebido/.test(b.textContent))) await tap(b);
  await tap('[data-act="ficha-ok"]'); await tap(document.querySelector('[data-pref="'+al.indexOf(pref)+'"]')); await tap('#btnTravarFicha'); return al.join(''); }""" % CHAVE
DUPLA = """async()=>{ await tap('[data-act="nova"]'); setv('#fA','OCR 901'); setv('#fB','OCR 902'); setv('#fObjetivo','Mais doçura'); setv('#fMudancas','DROP mais tarde'); await dobras();
          while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]'); for(const n of ['Ana','Bruno']){ setv('#fAval',n); await tap('#btnAddAval'); }
          await tap(btn(/^Revezamento/)); await tap(btn(/^Comparação cega A\\/B/)); [...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await tap('#btnTravar');
          await tap('[data-act="desc-ver-mapa"]'); await tap('[data-act="desc-montado"]'); const p=document.querySelector('[data-act="desc-pronto"]'); if(p) await tap(p); }"""   # A/B em revezamento, Ana e Bruno, até a impressão livre da Ana
REVELA = """async()=>{ await tap('[data-act="revelar"]'); await tap([...document.querySelectorAll('[role=dialog] button')].find(b=>b.textContent.trim()==='Revelar')); }"""
RESUMO = """async()=>{ let c=null; Object.defineProperty(navigator,'clipboard',{value:{writeText:x=>{c=x;return Promise.resolve();}},configurable:true}); await tap('[data-act="exp-resumo"]'); return c; }"""
ARQUIVO = """async a=>{ let b=null; const o=URL.createObjectURL; URL.createObjectURL=x=>{ b=x; return o.call(URL,x); }; const c=HTMLAnchorElement.prototype.click; HTMLAnchorElement.prototype.click=function(){}; await tap('[data-act="'+a+'"]'); URL.createObjectURL=o; HTMLAnchorElement.prototype.click=c; return b?b.text():''; }"""
TXT = "s=>{const e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim():''}"

async def conclusao(nav, url):
    """Conclusão gravada na tela: revelar, reabrir, ficha acrescentada, preparo, regras de outra versão, restauração."""
    async with Tela(nav, url, 768, 1024) as t:
        await t.abre()
        await t.js(DUPLA)
        t.ok('antes de revelar não há conclusão gravada', 'conclusao' not in (await t.store())['sessoes'][0])
        await t.js(FICHA, ['Ana', [[6, 5, 6, 5, 6, 5], [6, 7, 6, 5, 6, 5]], 'B'])
        await t.js(REVELA)
        s = (await t.store())['sessoes'][0]; c = s.get('conclusao') or {}
        t.ok('revelar grava a conclusão', c.get('motivo') == 'revelacao' and c.get('chave', '').startswith('obs-B'), c)
        dec = await t.js(TXT, '#rDecisao'); t.ok('a tela mostra a gravada', dec == (c['partes']['forte'] + ' ' + c['partes']['resto']).strip() and (await t.js(TXT, '#rDecMais')).translate({0x201c: '"', 0x201d: '"'}) == c['partes']['complemento'], [dec, c['partes']])   # aspas curvas, só na tela
        t.ok('sem avisos', not await t.js("!!document.querySelector('#rOutra,#rRevista')")); t.ok('"Como cheguei" diz quando foi gravada', (await t.js(TXT, '#rGravada')).startswith('Conclusão gravada em '))
        await t.abre(); s2 = (await t.store())['sessoes'][0]; t.ok('reabrir não muda a sessão', s2 == s, [k for k in s if s.get(k) != s2.get(k)])

        # outra versão, com outra regra: avisa, mantém a gravada e só troca por escolha
        await regra_nova(t); await t.abre('/outra.html')
        t.ok('outra versão: vale a decisão gravada', await t.js(TXT, '#rDecisao') == dec); av = await t.js(TXT, '#rOutra'); t.ok('outra versão: avisa e mostra a dela', 'v9.9' in av and 'Sem preferência clara' in av, av)
        t.ok('outra versão: nada foi trocado', (await t.store())['sessoes'][0]['conclusao'] == c)
        await t.js("tap('#btnProximoAB')"); t.ok('Criar próximo A/B segue a gravada (variante OCR 902)', await t.js("document.querySelector('#fB').value") == 'OCR 902'); await t.abre('/outra.html')
        await t.js("""async()=>{ const h=document.querySelector('[data-act="home"]'); await tap(h); const d=btn(/^Descartar/); if(d) await tap(d); await tap('[data-act="historico"]'); await tap('[data-act="abrir"]'); await tap('#btnConclusaoAtual'); }""")
        s3 = (await t.store())['sessoes'][0]; t.ok('trocar por escolha', s3['conclusao']['motivo'] == 'regras' and s3['conclusao']['original'] == c and (await t.js(TXT, '#rDecisao')).startswith('Sem preferência clara') and s3['atualizadaEm'] > s['atualizadaEm'])
        t.ok('o aviso sai e a história aparece', not await t.js("!!document.querySelector('#rOutra')") and 'Você escolheu as regras da v9.9' in await t.js(TXT, '#rRevista'))
        await t.abre(); t.ok('de volta à versão atual: avisa de novo, sem trocar', 'v9.9' in await t.js(TXT, '#rOutra') and (await t.store())['sessoes'][0]['conclusao'] == s3['conclusao'])
        await t.js("tap('#btnConclusaoAtual')"); t.ok('volta à leitura da versão atual', await t.js(TXT, '#rDecisao') == dec and (await t.store())['sessoes'][0]['conclusao']['original'] == c)

        # preparo destoou: revista; desmarcado: volta
        await t.guarda(json.dumps({'schema': 3, 'sessoes': [s]})); await t.abre(); await t.js("""async()=>{ if(!document.querySelector('#rDecisao')){ await tap('[data-act="historico"]'); await tap('[data-act="abrir"]'); } }""")
        await t.js("async()=>{ document.querySelectorAll('#app details').forEach(d=>d.open=true); await tap('#pDestoou'); }")
        h = await t.js(TXT, '#rRevista'); t.ok('preparo destoou: conclusão revista, com o motivo', 'Preparo marcado como destoante' in h and 'a favor de OCR 902' in h, h)
        await t.js("tap('#pDestoou')"); await t.js('w(600)'); t.ok('desmarcar: volta à da revelação, sem história', not await t.js(TXT, '#rRevista') and (await t.store())['sessoes'][0]['conclusao'] == c)

        # ficha acrescentada depois de revelar
        await t.js("""async()=>{ await tap('[data-act="add-ficha-rel"]'); }""")
        passos = await t.js("""async()=>{ const R=[]; for(let i=0;i<8;i++){ R.push(document.querySelector('#app h1').textContent); if(document.querySelector('[data-act="livre-ok"]')) return R;
            const b=document.querySelector('[data-act="outra-ficha"],[data-act="desc-ver-mapa"],[data-act="desc-montado"],[data-act="desc-pronto"]'); if(!b) return R.concat('sem botão: '+[...document.querySelectorAll('#app button')].filter(b=>b.checkVisibility()).map(b=>b.dataset.act).join(',')); if(b.dataset.act==='outra-ficha') document.querySelector('#fOutroAval').value='Bruno'; await tap(b); } return R; }""")
        t.ok('acrescentar ficha chega à impressão livre: ' + ' → '.join(passos), await t.js('''!!document.querySelector('[data-act="livre-ok"]')'''), passos)
        await t.js(FICHA, ['Bruno', [[6, 7, 6, 5, 6, 5], [6, 5, 6, 5, 6, 5]], 'A']); await t.js("""async()=>{ const b=btn(/relatório/i)||document.querySelector('[data-act="ver-relatorio"]'); if(b) await tap(b); }""")
        s4 = (await t.store())['sessoes'][0]; h = await t.js(TXT, '#rRevista'); t.ok('ficha acrescentada: conclusão revista, com o motivo e a da revelação', 'Ficha acrescentada depois da revelação' in h and 'a favor de OCR 902' in h and s4['conclusao']['fatos']['fichas'] == 2, [passos, h, [f['avaliador'] for f in s4['desc']['fichas']]])
        r = await t.js(RESUMO)
        t.ok('o resumo conta a revisão', 'Conclusão revista em ' in r and 'Na revelação, em ' in r, r[-700:])

        # restauração: conclusão malformada ou com HTML não entra na tela como código
        ruim = json.loads(json.dumps(s)); ruim['id'] = 'ruim1'; ruim['conclusao']['confianca']['nivel'] = 'x" onclick="window.__xss=1'; ruim['conclusao']['confianca']['titulo'] = '<img src=x onerror="window.__xss=1">'; ruim['conclusao']['versao'] = '<b>v</b>'
        r2 = json.loads(json.dumps(s)); r2['id'] = 'ruim2'; r2['conclusao'] = {'partes': 5}
        await t.js("""async txt=>{ await tap('[data-act="home"]'); await tap('[data-act="historico"]'); const i=document.querySelector('#fileRestaurar'), d=new DataTransfer(); d.items.add(new File([txt],'b.json',{type:'application/json'})); i.files=d.files; i.dispatchEvent(new Event('change',{bubbles:true})); await w(400); await tap('[data-act="restaurar-ok"]'); await w(100);
            for(const id of ['ruim1','ruim2']){ await tap('[data-act="home"]'); await tap('[data-act="historico"]'); await tap('[data-act="abrir"][data-id="'+id+'"]'); await w(200); } }""", json.dumps({'schema': 3, 'sessoes': [ruim, r2]}))
        st = {x['id']: x for x in (await t.store())['sessoes']}; t.ok('restauração: nada vira código', not await t.js('window.__xss')); t.ok('restauração: a malformada é gravada de novo', st['ruim2']['conclusao']['motivo'] == 'abertura' and st['ruim2']['conclusao']['chave'] == c['chave'])
        t.ok('console sem erros', not [e for e in t.erros if '/x' not in e], t.erros); return t.saida

async def series(nav, url):
    """Interromper uma série de triângulo, não saber o lado e encerrar uma série aberta na v1 também gravam a conclusão."""
    async with Tela(nav, url, 768, 1024) as t:
        await t.abre()
        await t.js("""async()=>{ await tap('[data-act="nova"]'); setv('#fA','OCR 711'); setv('#fB','OCR 712'); setv('#fObjetivo','x'); await dobras(); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]');
          for(const n of ['Ana','Bruno']){ setv('#fAval',n); await tap('#btnAddAval'); } await tap(btn(/^Revezamento/)); await tap(btn(/^Só triângulo/)); await tap(document.querySelector('[data-nset]')); [...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await tap('#btnTravar');
          const pri=()=>[...document.querySelectorAll('#app .btn.primary')].filter(x=>x.checkVisibility())[0]; for(let i=0;i<3;i++) await tap(pri()); await aProva(); await tap('.cup'); await tap('#btnConfirmar'); document.querySelectorAll('#app details').forEach(d=>d.open=true); if(!document.querySelector('[data-act="interromper"]')) { await tap('[data-act="proxima"]'); document.querySelectorAll('#app details').forEach(d=>d.open=true); }
          await tap('[data-act="interromper"]'); await tap('#intOk'); }""")
        s = (await t.store())['sessoes'][-1]; c = s.get('conclusao') or {}; t.ok('interromper a série grava "sem conclusão"', s['status'] == 'interrompida' and c.get('motivo') == 'revelacao' and c.get('chave', '').startswith('incompleta') and c['confianca']['nivel'] == 'sem-conclusao', c)
        t.ok('e a tela mostra', (await t.js(TXT, '#rDecisao')).startswith('Sem conclusão: repetir a prova cega'))
        # sozinho, com .alog reais, sem saber qual fundo estava à esquerda: a ficha fica guardada e fora da conclusão
        await t.js("()=>{ window.PAR={A:346,B:347,n1:[6,5,5,5,5,5],n2:[6,6,6,6,6,6],pref:'A',naosei:true}; }"); await t.roda('cenario_par.js'); s = (await t.store())['sessoes'][-1]
        t.ok('"Não sei qual estava à esquerda": a ficha fica guardada e fora da conclusão', len(s['desc']['fichas']) == 1 and s['conclusao']['fatos']['fichas'] == 0 and s['conclusao']['chave'].startswith('obs-sem-ficha'), s.get('conclusao'))
        await t.pg.goto(url + '/icon.svg'); v1 = json.loads(ler('legado_v1.json')); await t.js("o=>{ localStorage.clear(); Object.entries(o).forEach(([k,v])=>localStorage.setItem(k,v)); }", v1); await t.abre()
        n = (await t.store())['sessoes']; t.ok('série da v1 aberta: sem conclusão gravada', len(n) == 1 and n[0]['status'] == 'legado-aberta' and 'conclusao' not in n[0], n[:1])
        await t.js("""async()=>{ await tap(document.querySelector('[data-act="retomar"],[data-act="retomar-lista"]')); const r=document.querySelector('[role=dialog] [data-act="retomar"]'); if(r) await tap(r); await tap('[data-act="legado-encerrar"]'); await tap('#btnLegadoOk'); }""")
        s = (await t.store())['sessoes'][0]; t.ok('encerrar a série da v1 grava a conclusão', s['status'] == 'interrompida' and s['conclusao']['chave'].startswith('incompleta'), s.get('conclusao')); t.ok('os dados da v1 ficam intactos', await t.js("localStorage.getItem('triangulo_ocr_v2')") == v1['triangulo_ocr_v2'])
        t.ok('console sem erros', not t.erros, t.erros); return t.saida

async def gravacao(nav, url, antigas):
    """Sessões de antes da v2.23 (gravadas na abertura, sem virar edição), duas abas e recarga no meio do relatório."""
    async with Tela(nav, url, 768, 1024) as t:
        await t.guarda(antigas); antes = json.loads(antigas)['sessoes']; await t.abre(); dt = await t.js("performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd") / 1000; depois = (await t.store())['sessoes']
        t.ok('%d sessões antigas: todas gravadas ao abrir o app (%.1f s)' % (len(antes), dt), all(s['conclusao']['motivo'] == 'abertura' for s in depois))
        t.ok('nada mais mudou nelas (nem atualizadaEm)', all({k: v for k, v in b.items() if k != 'conclusao'} == a for a, b in zip(antes, depois)))
        await t.js("()=>{ window.__g=0; const o=Storage.prototype.setItem; Storage.prototype.setItem=function(k,v){ if(k==='%s') window.__g++; return o.call(this,k,v); }; }" % CHAVE)
        await t.js("""async()=>{ for(let i=0;i<4;i++){ await tap('[data-act="historico"]'); await tap('[data-act="home"]'); } await w(600); }"""); t.ok('navegar não grava', await t.js('window.__g') == 0)
        p2 = await t.aba(); await t.abre(pg=p2); await t.js('w(600)'); t.ok('abrir uma segunda aba não para a primeira', not await t.js("!!document.querySelector('#syncBanner')"))
        await t.js("""async()=>{ await tap('[data-act="historico"]'); await tap('[data-act="abrir"]'); const f=document.querySelector('[data-bind="proximo.criterio"]'); f.value+=' (aba 1)'; f.dispatchEvent(new Event('change',{bubbles:true})); await w(500); }""")
        # o aviso depende do evento storage, que leva até 0,3 s com o computador ocupado
        try: await p2.wait_for_selector('#syncBanner', timeout=5000); av = True
        except Exception: av = False
        t.ok('a segunda aba é avisada', av); atual = await t.js("localStorage.getItem('%s')" % CHAVE)
        await t.js("""async()=>{ await tap('[data-act="historico"]'); await tap('[data-act="abrir"]'); const f=document.querySelector('[data-bind="proximo.criterio"]'); f.value='(aba 2)'; f.dispatchEvent(new Event('change',{bubbles:true})); await w(600); }""", pg=p2)
        t.ok('e não grava por cima da primeira', await t.js("localStorage.getItem('%s')" % CHAVE) == atual and '(aba 1)' in atual); await p2.close()
        await t.js("""()=>{ const f=document.querySelector('[data-bind="proximo.mudanca"]'); f.value='texto ainda em edição'; f.dispatchEvent(new Event('input',{bubbles:true})); }"""); await t.pg.reload(); await t.js('window.PASSO=40;' + ler('aud.js'))
        t.ok('recarregar com o campo do relatório em edição não perde o texto', await t.js("""document.querySelector('[data-bind="proximo.mudanca"]').value""") == 'texto ainda em edição'); t.ok('console sem erros', not t.erros, t.erros); return t.saida

# o aviso de que parou de gravar: inteiro na tela, por cima do resto, falado, sem mexer na página nem tomar a tela; e a ação continua livre
AVISO = """s=>{ const e=document.querySelector(s); if(!e) return null; const r=e.getBoundingClientRect(), dono=(x,y)=>{ const q=document.elementFromPoint(x,y); return !!q&&e.contains(q); }, b=e.querySelector('button').getBoundingClientRect(), p=[...document.querySelectorAll('#app .btn.big')].filter(x=>x.checkVisibility()).pop(), a=p.getBoundingClientRect(), q=document.elementFromPoint(a.left+a.width/2,a.top+a.height/2);
  return { inteiro:r.top>=-1&&r.bottom<=innerHeight+1, porCima:dono(r.left+r.width/2,r.top+10)&&dono(b.left+b.width/2,b.top+b.height/2), papel:e.getAttribute('role'), porcento:Math.round(r.height/innerHeight*100), acao:!!q&&p.contains(q), y:Math.round(scrollY), fim:scrollY+innerHeight>=document.documentElement.scrollHeight-1 }; }"""
async def semgravar(nav, url, tams=((390, 844, None), (740, 360, None), (768, 1024, None), (390, 844, 32))):
    """No meio da ficha, com a página rolada, o aparelho deixa de gravar (cheio ou bloqueado), ou outra aba grava: a pessoa fica sabendo onde está."""
    import toques
    async def um(l, a, fonte):
        async with Tela(nav, url, l, a) as t:
            t.fonte = fonte; onde = '%d×%d%s: ' % (l, a, ' com letra a 200 %' if fonte else ''); certo = lambda m, y, anda: m and m['inteiro'] and m['porCima'] and m['papel'] == 'alert' and m['acao'] and m['porcento'] <= (45 if fonte else 25) and (anda <= 1 or m['fim'])   # no fim da página não há mais o que rolar para segurar o conteúdo
            # escreve em "Ao esfriar" e devolve quanto o campo andou na tela quando o aviso entrou (0,4 s depois). Até a v2.26 era o campo do termo, que hoje fica na janela
            anota = lambda x: t.js("async x=>{ setv('#esfriar1',x); const c=()=>document.querySelector('#esfriar1').getBoundingClientRect().top, a=c(); await w(750); return Math.round(Math.abs(c()-a)); }", x)
            await t.abre(); await t.js(toques.PREPARA); await t.js("(async()=>{ await passo1(); await tap(prox()); await tap(prox()); for(const x of ['uva','kiwi','giz']) await anotaTermo(x,1); await w(500); scrollTo(0,1e6); await w(); })()")
            await t.js("()=>{ window.grava=Storage.prototype.setItem; Storage.prototype.setItem=function(k,v){ if(k==='triangulo_ocr_v3') throw new DOMException('cheio','QuotaExceededError'); return window.grava.call(this,k,v); }; }")
            n = await anota('mel'); y = await t.js('Math.round(scrollY)'); m = await t.js(AVISO, '#saveErr'); t.ok(onde + 'não consegue gravar: o aviso aparece onde a pessoa está', (y > 100 or a > 1000) and certo(m, y, n), [y, n, m])
            await t.js("()=>{ Storage.prototype.setItem=window.grava; }"); await anota('melado'); t.ok(onde + 'voltou a gravar: o aviso sai, com tudo gravado', not await t.js("!!document.querySelector('#saveErr')") and (await t.store())['sessoes'][0]['desc']['fichas'][0]['esfriar']['1'] == 'melado')
            await t.js("()=>{ const k='triangulo_ocr_v3', s=JSON.parse(localStorage.getItem(k)); s.deOutraAba=1; localStorage.setItem(k,JSON.stringify(s)); scrollTo(0,1e6); }"); n = await anota('uva'); y = await t.js('Math.round(scrollY)'); m = await t.js(AVISO, '#syncBanner')
            t.ok(onde + 'outra aba gravou: o aviso também aparece onde a pessoa está', certo(m, y, n), [y, n, m]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return sum(await asyncio.gather(*[um(*x) for x in tams]), [])

async def captura(nav, url, pagina, store):
    async with Tela(nav, url, 768, 1024) as t:
        await t.guarda(store); await t.abre(pagina); r = await t.roda('captura.js'); r['erros'] = t.erros; return r

def sem_colunas(texto, *novas):
    """O CSV sem as colunas de nome dado: as que uma versão mais nova acrescentou."""
    import csv, io
    l = list(csv.reader(io.StringIO(texto))); fora = {i for c in l if 'data' in c for i, x in enumerate(c) if x in novas}; s = io.StringIO()
    csv.writer(s, lineterminator='\n').writerows([x for i, x in enumerate(c) if i not in fora] for c in l); return s.getvalue()

def aromas(sessao, momentos):
    """A frase "Aroma e fragrância" refeita dos dados, contando como aroma os momentos dados. None quando não há nenhum termo."""
    import unicodedata
    chave = lambda x: re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in unicodedata.normalize('NFD', x.lower()) if not unicodedata.combining(c))).strip() or x
    l = {'A': [], 'B': []}
    for f in sessao['desc']['fichas']:
        if not f.get('travada') or f.get('ladoPendente'): continue
        for d in f.get('descritores') or []:
            L = f['alocacao'][d['pos']]
            if L in l and re.search(momentos, d.get('fase') or '', re.I) and d.get('termo') and chave(d['termo']) not in map(chave, l[L]): l[L].append(d['termo'])
    return 'Aroma e fragrância: ' + ' · '.join('%s (%s)' % (sessao['par'][L]['ocr'], ', '.join(l[L]) or 'nenhum descritor') for L in 'AB') if l['A'] or l['B'] else None

def sumidas(a, b):
    """Descritores que uma versão mostrava e a outra não. Até a v2.30 a lista era um texto só ("Mel ×3, doce, com fim seco"); desde a v2.31, um nome por linha."""
    if isinstance((a or [''])[0], str) == isinstance((b or [''])[0], str): return [] if a == b else [a, b]
    texto, nomes = (a, b) if isinstance((a or [''])[0], str) else (b, a); r = []
    for t, n in zip(texto, nomes):
        t = RETAS(t); t = '' if t == 'nenhum' and not n else t
        for x in sorted(map(RETAS, n), key=len, reverse=True): t = re.sub(r'(^|, )' + re.escape(x) + r'(?: ×\d+)?(?=, |$)', '', t, count=1) if re.search(r'(^|, )' + re.escape(x) + r'(?: ×\d+)?(?=, |$)', t) else t + ' [só na nova: ' + x + ']'
        if t.strip(', '): r.append(t)
    return r

RETAS = lambda x: x.replace('“', '"').replace('”', '"')   # v2.29: aspas curvas, só na tela. Que abrem e fecham no lugar certo, quem confere é a auditoria (aud.js); as exportações continuam com as retas, letra por letra
def calor(sessao):
    """A linha "Calor antes do 1º crack" refeita dos dados: (estado, decide, atenção). None quando falta a medida num dos .alog."""
    a, b = [((sessao['torra'][L].get('importado') or {}).get('campos') or {}).get('etbt') for L in 'AB']
    if not a or not b or a['u'] != b['u']: return None
    n = lambda x: ('%.1f' % x).rstrip('0').rstrip('.').replace('.', ','); d = round(b['v'] - a['v'], 1); pesa = abs(d) >= 5
    return ('ET − BT dos 198 °C ao 1º crack: %s %s em %s · %s %s em %s (%s%s)' % (n(a['v']), a['u'], sessao['par']['A']['ocr'], n(b['v']), a['u'], sessao['par']['B']['ocr'], '+' if d > 0 else '−' if d < 0 else '±', n(abs(d))),
            'repetir com as duas na mesma posição do dia e com a mesma carga, para o calor chegar igual' if pesa else 'calor parecido nas duas: pesa pouco aqui', pesa)

# v2.37: depois de revelar, a frase diz o código da torra, e não a letra. O código vira a letra dele (nas sessões geradas, OCR 801 é A e OCR 802 é B) e cada frase volta a ser a de antes, pela lista que o decide_cmp.js também usa: frase com as torras trocadas continua sendo diferença
FRASES = [(re.compile(x[0]), x[1].replace('$', '\\'), x[2] if len(x) > 2 else 1) for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frases_v37.json'), encoding='utf-8'))]
def com_letras(t):
    t = t.replace('OCR 801', 'A').replace('OCR 802', 'B')
    for de, para, n in FRASES:
        for _ in range(n): t = de.sub(para, t)
    return t

def normaliza(r, base=None):
    """Tira o que muda de propósito: o número da versão, a conclusão gravada e os códigos novos do JSON, e a linha de quando foi gravada."""
    f = lambda x: re.sub(r'\bv2\.\d+\b', 'vX', x) if isinstance(x, str) else x
    for o in r['sess'].values():
        j = json.loads(o['json']); j['sessao'].pop('conclusao', None); j['meta'].pop('exportadoEm', None)
        for k in ('partes', 'chave', 'complementos'): j['analise']['decisao'].pop(k, None)
        for p in (j['analise']['decisao']['proximo'], j['sessao'].get('proximo') or {}): p.pop('adotavel', None)   # v2.24: só no ramo sim-ok (conferido em decide_cmp.js)
        o['json'] = json.dumps(j, ensure_ascii=False)
        o['tela'] = o['tela'].replace('\xa0', ' ')   # desde a v2.26 a tela inteira cola o número à unidade; as exportações continuam letra por letra
        o['tela'] = re.sub(r'\n*Conclusão gravada em \d\d/\d\d/\d{4}, com a v[\d.]+: não muda sozinha se as regras do app mudarem\.', '', o['tela'])
        o['campos'] = '\n'.join(sorted(o['campos'].split('\n')))   # a ordem dos campos na tela pode mudar
        for k in o: o[k] = f(o[k])
    for k in ('csvHistorico', 'historico'): r[k] = f(r[k])
    for o in r['sess'].values(): o['tela'] = re.sub(r'(Repetições por pessoa\s)([^\n]*)', lambda m: m[1] + re.sub(r': (?=\d)', ' ', m[2]), o['tela'])   # v2.26: "Ana: 8", porque "Avaliador 2 6" se lia como um número só. Só na tela; as exportações não mudaram
    for o in r['sess'].values():   # v2.28: a legenda da régua de pd é nova (os números dela já estavam na tabela e na frase de baixo); "se se repetir" lia mal
        o['tela'] = re.sub(r'\n*Ponto: a estimativa\. Faixa: o que os dados sustentam, com 95 % de confiança\.', '', o['tela']).replace('ela vale se se repetir em outro dia', 'ela só vale se aparecer de novo em outro dia')
    # v2.29: a legenda diz o que é o 0 da régua, e "sem dado na ficha" era falso quando uma das xícaras tinha sido marcada. As contas são as mesmas (decide_cmp.js)
    for o in r['sess'].values(): o['tela'] = o['tela'].replace('intensidade, de 1 a 10, não é a escala da SCA; 0 é não percebido e fica fora da média.', 'intensidade (1–10), não é a escala da SCA.').replace('Previsto, sem as duas notas para conferir:', 'Previsto, sem dado na ficha:').replace(', sem as duas notas', ', sem dado na ficha').replace('A: sem as duas notas para conferir.', 'A: sem dado nas fichas para conferir.')
    # v2.30: o 0 da régua passou a contar como nota, e a legenda e a linha do resumo dizem isso. As sessões comparadas com versões até a v2.29 não têm nenhum 0, e nelas as contas são as mesmas
    for o in r['sess'].values(): o['tela'] = o['tela'].replace('intensidade, de 0 (não percebido) a 10; não é a escala da SCA. O 0 entra na média; o não avaliado, não.', 'intensidade (1–10), não é a escala da SCA.')
    for o in r['sess'].values():
        for k in ('resumo', 'md'): o[k] = o[k].replace('escala OCR 0–10 de intensidade, 0 = não percebido)', 'escala OCR 1–10 de intensidade)')   # a nota .md leva o resumo dentro
    for o in r['sess'].values():   # v2.29: a mesma frase nas exportações. Vale quando não há Δ, e com nota de um lado só "sem dado nas fichas" também era falso
        for k in ('resumo', 'md', 'json'): o[k] = o[k].replace(' → sem as duas notas', ' → sem dado, sem dado nas fichas')
    for o in r['sess'].values(): o['tela'] = RETAS(o['tela']).replace('Eixo\t\n0\n5\n10\n\tA', 'Eixo\t0 a 10\tA')   # v2.29: a régua do perfil ganhou escala: o título "0 a 10" virou o 0, o 5 e o 10, cada um em cima do seu traço
    for o in r['sess'].values(): o['tela'] = re.sub(r'\nDescritores\n(?=A\n)', '\n', o['tela'], count=1)   # v2.29: os termos da primeira tela ganharam título, como a preferência logo abaixo
    # v2.31: descritores, retrogosto, impressão livre, notas ao esfriar e justificativa entraram no resumo, na nota .md, no CSV e no JSON, que até a v2.30 não os levavam; e os descritores, no CSV do histórico. Quem confere o que dizem é o roteiro relato
    for o in r['sess'].values() if antes_de(base, 2, 31) else ():
        for k in ('resumo', 'md'):
            o[k] = re.sub(r'(?m)^(?:> )?(?:Descritores em [AB] \(|Procurados e não achados: |Retrogosto: |Impressão livre \(|Ao esfriar \(|Por que (?:não )?escolheu|Torra × xícara: (?:Descritores|Retrogosto)|(?:descritores_[AB]|retrogosto_[AB]_s): ).*\n?', '', o[k])
            o[k] = re.sub(r' · ordem das torras — A às .*?se a diferença continua\)', '', o[k]).rstrip('\n')
        o['csv'] = re.split(r'\r?\n\r?\n(?=(?:descritor|retrogosto|texto),)', o['csv'])[0]
        j = json.loads(o['json']); a = j['analise']; a.pop('notas', None); a.pop('retrogosto', None)
        # e o que se cheira na quebra da crosta passou a contar como aroma: a frase nova tem de ser a dos dados, com a crosta; comparada, volta a ser a de antes, sem ela
        nova, velha = aromas(j['sessao'], 'aroma|fragr|crosta'), aromas(j['sessao'], 'aroma|fragr')
        if nova != velha:
            a['relacoesTorraXicara'] = [dict(x, xicara=x['xicara'].replace(nova, velha or ''), txt=x['txt'].replace(nova, velha or '')) for x in a['relacoesTorraXicara'] if velha or x['xicara'] != nova]
            for k in ('resumo', 'md', 'tela'): o[k] = o[k].replace(nova, velha) if velha else re.sub(r'(?m)^(?:> )?(?:Torra × xícara: )?' + re.escape(nova) + r'(?: — .*)?\n+', '', o[k])
        for k in ('relacoesTorraXicara', 'alternativas'): a[k] = [x for x in a.get(k) or [] if x.get('atributo') not in ('Descritores', 'Retrogosto') and x.get('k') != 'ordem']
        o['json'] = json.dumps(j, ensure_ascii=False)
    # v2.33: o CSV ganhou a coluna das características e as três do começo e do fim do retrogosto, vazias nestas sessões; e o relatório, a descrição para o cliente, o que se repete em outras sessões da mesma torra e
    # "Confirmar em pares" com a própria escolha. Quem confere o que tudo isso diz são os roteiros relato, pares e paresdados
    for o in r['sess'].values() if antes_de(base, 2, 33) else ():
        if 'caracteristicas' in o['csv']: o['csv'] = re.sub(r'(?m)^(descritor,.*),(?:caracteristicas)?(?=\r?$)', r'\1', o['csv'])
        if 'no_comeco' in o['csv']: o['csv'] = re.sub(r'(?m)^(retrogosto,.*),(?:no_comeco,no_fim,quando_s|,,)(?=\r?$)', r'\1', o['csv'])
        j = json.loads(o['json']); j['analise'].pop('descricao', None); o['json'] = json.dumps(j, ensure_ascii=False)
        o['md'] = re.sub(r'\n\*\*Descrição para o cliente:\*\*\n+(?:- .*\n)+', '', o['md']); o['tela'] = re.sub(r' · também em \d+ outras? sess(?:ão|ões) desta torra', '', re.sub(r'(?m)^Descrição para o cliente\n(?:.*\n)*?A intensidade é a da escala de quem provou.*\n\n?', '', o['tela'])); o['campos'] = re.sub(r'(?m)^descricao\.[AB]=.*\n?', '', o['campos'])
        o['tela'] = re.sub(r'\nConfirmar em pares\n"Qual você prefere[^"\n]*"', '', o['tela'])
    # v2.32: "Calor antes do 1º crack" entrou em "Outras explicações" (já conferida contra os dados em comparar(), sai), e o relatório A/B ganhou o botão "Confirmar em pares", que o roteiro pares confere
    for o in r['sess'].values() if antes_de(base, 2, 32) else ():
        for k in ('resumo', 'md'): o[k] = re.sub(r' · calor antes do 1º crack — .*?\(decide: [^)]*\)', '', o[k])
        o['md'] = re.sub(r'(?m)^data: \d{4}-\d\d-\d\d$', 'data: (conferida)', o['md'], count=1)
        o['tela'] = re.sub(r'\nConfirmar em pares\n"[^"\n]+"', '', re.sub(r'\nCalor antes do 1º crack[^\n]*', '', o['tela'])); j = json.loads(o['json']); j['analise']['alternativas'] = [x for x in j['analise'].get('alternativas') or [] if x['k'] != 'calor']; o['json'] = json.dumps(j, ensure_ascii=False)
    # v2.34: a curva em volta do 1º crack. Entraram o desenho com a frase de cada torra, duas linhas na tabela e na lista de diferenças (repique e ET − BT no DROP), a linha do RoR no resumo e a origem "automático"; o que elas dizem, regua.js e painel conferem.
    # As duas torras destas sessões têm a marca do mesmo tipo, e nelas nenhum número antigo pode mudar: é o que sobra para comparar
    NOVO = r'(?:repique do RoR depois do 1º crack|ET − BT no DROP) [+−±][\d,]+ °[CF](?:/min)?'; sem = lambda x: re.sub(r' · ' + NOVO, '', re.sub(NOVO + r' · ', '', x))
    for o in r['sess'].values() if antes_de(base, 2, 34) else ():
        for k in ('resumo', 'md'): o[k] = sem(re.sub(r'(?m)^(?:> )?RoR em volta do 1º crack \(.*\n?', '', o[k]))
        j = json.loads(o['json']); j['analise'].pop('torra', None)
        for x in j['analise'].get('relacoesTorraXicara') or []: x['torra'] = [y for y in x['torra'] if not re.fullmatch(NOVO, y.replace('\xa0', ' '))]; x['txt'] = sem(x['txt'])
        o['json'] = json.dumps(j, ensure_ascii=False); t = re.sub(r'(?m)^RoR em volta do 1º crack\n(?:.*\n)*?Repique é o RoR que cai .*só a prova diz\.\n\n?', '', o['tela'])
        t = re.sub(r'(?m)^(?:Repique do RoR depois do 1º crack|ET − BT no DROP)(?:\t.*|\n[+−±].*)\n', '', t); t = sem(re.sub(r'(?m)^(1º crack\t.*\t)automático$', r'\1marcado', t))
        o['tela'] = t.replace('evento marcado no Artisan ou no painel de torra.', 'evento marcado no Artisan.').replace('Tudo é lido dos seus arquivos, neste aparelho.', 'Tudo é lido dos .alog, neste aparelho.').replace(' Automático: 1º crack que o Artisan marcou sozinho, por temperatura. Painel: registrado no painel de torra.', '')
    # v2.36: a hipótese. Entraram o veredito na primeira tela e a parte "Sua hipótese", duas linhas no resumo, três na nota .md, duas seções no fim do CSV, a análise no JSON, duas colunas no CSV do histórico e as hipóteses somadas, em "Entre sessões".
    # O que dizem, hipotese.js e o roteiro hipotese conferem. Nestas sessões ela só espera algo dos seis eixos: a linha "Como previsto" tem de ser a de antes. A pergunta de "Confirmar em pares" passou a ser pela coisa esperada que veio: sai só onde havia o que esperar
    for o in r['sess'].values() if antes_de(base, 2, 36) else ():
        for k in ('resumo', 'md'): o[k] = re.sub(r'(?m)^(?:Hipótese de quem torra \(|Veredito da hipótese \(|hipotese: "|hipotese_veredito: ").*\n?', '', o[k])
        o['md'] = re.sub(r'(?m)^\*\*Hipótese:\*\* .*\n\n', '', o['md']); o['csv'] = re.split(r'\r?\n\r?\n(?=hipotese,)', o['csv'])[0]; j = json.loads(o['json']); j['analise'].pop('hipotese', None); o['json'] = json.dumps(j, ensure_ascii=False)
        o['tela'] = re.sub(r'(?ms)^Sua hipótese\n.*?(?=^Experimento$)', '', re.sub(r'(?m)^Sua hipótese: [a-zà-ú ]+\.[ \n]?', '', o['tela'], count=1), count=1)
        if j['sessao']['par'].get('previsto'): o['tela'] = re.sub(r'\nConfirmar em pares\n"[^"\n]+"', '', o['tela'])
    # v2.37: a prova guiada e que torra estava em cada xícara. Entraram "Qual xícara era qual", os momentos da prova ("Do pó ao frio", no lugar de "Fichas individuais", que só aparecia com até três) e, para as sessões antigas, a hora da tela com o nome dela
    # ("tela aberta aos", porque o primeiro gole não se guardava). O que dizem, relato e identidade conferem contra a ficha: aqui saem dos dois lados. Nas exportações nada de antes mudou, a não ser essa frase; os momentos entraram no JSON e em colunas novas no CSV do histórico
    for o in r['sess'].values() if antes_de(base, 2, 37) else ():
        for k in ('resumo', 'md', 'json', 'csv', 'decisao', 'tela'): o[k] = com_letras(re.sub(r'(?m)^A\n?OCR 801\nB\n?OCR 802\n+', '', o[k]) if k == 'tela' else o[k])   # a legenda das letras, junto das tabelas, é nova
        j = json.loads(o['json']); j['analise'].pop('momentos', None); o['json'] = json.dumps(j, ensure_ascii=False); t = o['tela'].replace('não se identificou que torra estava em cada xícara.', 'o fundo à esquerda não foi informado.').replace('sem identificação das xícaras', 'sem lado (o fundo à esquerda não foi informado)')
        t = re.sub(r'(?m)^\n*(?:Par \d+, .*\n+)?Identificação indeterminada\..*\n+Esquerda\n+(?:.*\n+)*?Direita\n+(?:.*\n+)*?Já sei qual estava à esquerda\n+', '', t)
        t = re.sub(r'(?m)^(?:Qual xícara era qual\n)?(?:(?:Par \d+, .*\n+)?Esquerda\n.*\nDireita\n.*\n+(?:Pelo mapa de quem montou as xícaras|Como foi respondido na prova, quando o app numerava os fundos)\.\n+(?:Corrigir identificação\n+)?)+', '', t)
        t = re.sub(r'(?m)^Confira qual xícara era qual\..*\n+(?:(?:Está certo|Estava trocado|Não sei dizer)\n+)*', '', t); t = re.sub(r'(?m)^Tempo desde a água\n(?:.*\n)*?(?=Divergências entre fichas$)', '', t)
        o['tela'] = re.sub(r'(?m)^(?:Fichas individuais|Do pó ao frio)\n(?:.*\n)*?(?=Preferência para o objetivo$)', '', t)
    # v2.38: onde foi o tempo da bancada. No lugar de "até a água" e "da água à revelação" entraram as etapas, e, na ficha, quanto se ficou em cada tela; o total, a meta e a contagem são os de antes. As etapas, o relato refaz das horas gravadas
    if antes_de(base, 2, 38):
        for o in r['sess'].values():
            for k in ('resumo', 'md'): o[k] = re.sub(r'(?m)^((?:\*\*)?Tempo de bancada[^:\n]*:[^(\n]*?) \([^)\n]*\)', r'\1', o[k])
            o['md'] = re.sub(r'(?m)^min_bancada: \d+\n', '', o['md']); o['csv'] = re.sub(r'(?s)\r?\n\r?\n(?:bancada,etapa|tempo_na_ficha,avaliador),.*?(?=\r?\n\r?\n|\Z)', '', o['csv']); j = json.loads(o['json']); j['analise'].pop('bancada', None); o['json'] = json.dumps(j, ensure_ascii=False)
            t = re.sub(r'(?m)^Primeira impressão (?:\d+|menos de 1) min.*\.\n', '', o['tela']); m = re.search(r'(?m)^Tempo de bancada\n+(.*\.)\n((?:.*\n)*?)(?=Detalhes$)', t); quantos = re.findall(r'\d+ (?:mesas?|tríades?|pares?, \d+ fichas?)$', m[2], re.M) if m else []
            o['tela'] = t.replace(m[0], 'Tempo de bancada\n%s\n' % m[1]) if m else t; o['tempo'] = '\n'.join(q for q in quantos if not re.fullmatch('[01] pares?, 1 ficha', q))   # um par e uma ficha é o comum: a tela deixou de dizer (0, só nas geradas, que não guardam o sorteio)
        r['historico'] = re.sub(r'(?ms)^Onde vai o tempo da bancada$.*?(?=^Backup deste aparelho$)', '', r['historico'], count=1); r['csvHistorico'] = sem_colunas(r['csvHistorico'], 'min_montagem', 'min_espera', 'min_prova_e_notas', 'min_revelacao', 'min_pausa')
    if antes_de(base, 2, 37): r['historico'], r['csvHistorico'] = com_letras(r['historico']), com_letras(r['csvHistorico']); r['historico'] = re.sub(r'(?m)^\d+[ \xa0]sess(?:ão pede|ões pedem) conferência\..*\n+(?:Conferir .*\n+)?', '', r['historico'])
    if antes_de(base, 2, 36): r['historico'] = re.sub(r'(?ms)^Suas hipóteses\n.*?(?=^O que a torra fez na xícara$)', '', r['historico'], count=1)
    r['csvHistorico'] = sem_colunas(r['csvHistorico'], *(tuple(c + '_' + L for c in 'fragrancia_do_po aroma_da_crosta aroma_na_quebra_da_crosta aroma_do_cafe impressao_livre pelo_nariz ao_esfriar quase_fria'.split() for L in 'AB') + ('min_primeira_prova',) if antes_de(base, 2, 37) else ()), *(('hipotese', 'hipotese_veredito') if antes_de(base, 2, 36) else ()), *(('descritores_A', 'descritores_B', 'retrogosto_A_s', 'retrogosto_B_s') if antes_de(base, 2, 31) else ()), *(('prova', 'atributo') if antes_de(base, 2, 32) else ()), *(('dif_notas', 'retrogosto_A_comeco', 'retrogosto_B_comeco', 'retrogosto_A_fim', 'retrogosto_B_fim') if antes_de(base, 2, 33) else ())); r['historico'] = r['historico'].replace('Buscar por OCR, objetivo, descritor, lote ou data', 'Buscar').replace('Buscar por OCR, objetivo, sabor, lote ou data', 'Buscar')
    r['historico'] = RETAS(r['historico']).replace('\xa0', ' ')
    if antes_de(base, 2, 34): r['historico'] = re.sub(r'(?ms)^O que a torra fez na xícara$.*?(?=^(?:Quanto as notas variam|Retrogosto que piora no fim|Backup deste aparelho)$)', '', r['historico'])   # os blocos se juntam de outro jeito com o repique e o calor do DROP; as contas de antes, decide_cmp.js compara, e os rótulos, comparar()
    r['historico'] = r['historico'].replace('Buscar por OCR, objetivo, lote ou data', 'Buscar')   # v2.26: o que a busca olha saiu do exemplo do campo, que cortava com a letra grande, e foi para o rótulo
    return r

def antes_de(base, *versao):
    v = re.search(r'index_v(\d+)-(\d+)', base or ''); return bool(v) and (int(v[1]), int(v[2])) < versao
DADOS = re.compile(r'(?:OCR )?\d+(?:[.,:/]\d+)*')
def perdidos(a, b):
    """Dados (códigos e números) da tela antiga que não estão na nova. Serve para versões com desenhos diferentes: o texto e a ordem mudam, os dados não."""
    dia = lambda d, m, a: '%d %s %s' % (int(d), 'jan fev mar abr mai jun jul ago set out nov dez'.split()[int(m) - 1], a)
    datas = lambda x: re.sub(r'\b(\d\d)/(\d\d)/(\d{4})\b', lambda m: dia(*m.groups()), re.sub(r'\b(\d{4})-(\d\d)-(\d\d)(?:[ T](\d\d:\d\d)(?::\d\d)?)?', lambda m: dia(m[3], m[2], m[1]) + (', ' + m[4] if m[4] else ''), re.sub(r'\b(\d\d:\d\d):\d\d\b', r'\1', x)))
    a = a.replace('Escala OCR própria de intensidade (1–10)', '')   # legenda, não dado: sem ficha, a v2.24 não a mostra
    a = re.sub(r'e mais \d+', '', a)   # a contagem do que a tela antiga escondia; a nova mostra os itens
    novos = set(DADOS.findall(datas(b).replace('\xa0', ' '))); return sorted({x for x in DADOS.findall(datas(a).replace('\xa0', ' ')) if x not in novos})

async def comparar(nav, url, base, store):
    """As mesmas sessões na versão antiga e na atual: tela inteira do relatório, campos, resumo, CSV, .md, JSON e Histórico.
    Entre versões de antes e de depois do redesenho (v2.24), as exportações continuam iguais letra por letra e a tela é conferida pelos dados."""
    A, B = await asyncio.gather(captura(nav, url, '/' + base, store), captura(nav, url, '/index.html', store)); saida, dif = [], []
    for k, o in B['sess'].items():   # v2.31: a quebra da crosta conta como aroma. A frase refeita dos dados tem de estar em cada saída da versão nova, antes de normaliza() a trocar pela de antes
        s = json.loads(o['json'])['sessao']; quer = aromas(s, 'aroma|fragr|crosta') if all(s['torra'][L].get('importado') for L in 'AB') else None
        falta = [x for x in ('resumo', 'md', 'tela', 'json') if quer and quer not in RETAS(o[x] if x != 'json' else json.dumps(json.loads(o[x])['analise'], ensure_ascii=False).replace('\\"', '"')).replace('\xa0', ' ')]
        if falta: dif.append('%s: sem «%s» em %s' % (k, quer, ', '.join(falta)))
        c = calor(s) if antes_de(base, 2, 32) else None; alt = [x for x in json.loads(o['json'])['analise']['alternativas'] if x['k'] == 'calor']   # v2.32: a linha do calor tem de ser a dos dados em cada saída que mostra as outras explicações (só com triângulo, é só o JSON), e não existir sem eles
        quer = [('json', bool(c) == bool(alt) and (not c or (alt[0]['estado'], alt[0]['decide'], alt[0]['atencao']) == c)), *[(x, (' · calor antes do 1º crack — %s (decide: %s)' % c[:2] in o[x].replace('\xa0', ' ')) if c and ' · lote — ' in o[x] else 'calor antes do 1º crack' not in o[x]) for x in ('resumo', 'md')],
                ('tela', ('\nCalor antes do 1º crack%s: %s. Decide: %s.' % (' · atenção' if c[2] else '', *c[:2]) in o['tela'].replace('\xa0', ' ')) if c and '\nLote: ' in o['tela'] else 'Calor antes do 1º crack' not in o['tela'])] if antes_de(base, 2, 32) else []
        dia = time.strftime('%Y-%m-%d', time.localtime(s['criadaEm'] / 1000))   # v2.32: a data da nota é a do dia da prova; até a v2.31 era a de Greenwich, e a sessão das 22 h saía com o dia seguinte
        if antes_de(base, 2, 32) and '\ndata: %s\n' % dia not in o['md']: dif.append('%s: a nota não leva a data da prova, %s' % (k, dia))
        falta = [x for x, tem in quer if not tem]
        if falta: dif.append('%s: a linha do calor não é a dos dados (%s) em %s' % (k, c, ', '.join(falta)))
    if antes_de(base, 2, 34):
        rots = lambda r: {x for b in re.findall(r'(?m)^Em B: (.+)$', r['historico'].replace('\xa0', ' ')) for x in re.split(r', | e ', b)}; sumiu = rots(A) - rots(B)
        if sumiu or not rots(A): dif.append('Histórico, entre sessões: sem ' + (', '.join(sorted(sumiu)) or 'nenhum bloco'))
    A.pop('cortadas'); dif += B.pop('cortadas')   # v2.35: frase que perdeu o começo ao tirar dela o que o título já diz. A da versão base não conta
    na, nb = A.pop('conclusoes'), B.pop('conclusoes'); ea, eb = A.pop('erros'), B.pop('erros'); A, B = normaliza(A, base), normaliza(B, base)
    def cmp(nome, a, b):
        if a == b: return
        i = next((i for i, (x, y) in enumerate(zip(a or '', b or '')) if x != y), min(len(a or ''), len(b or ''))); dif.append(nome + ': «' + (a or '')[max(0, i - 80):i + 80].replace('\n', '⏎') + '» × «' + (b or '')[max(0, i - 80):i + 80].replace('\n', '⏎') + '»')
    outro = antes_de(base, 2, 24)
    def tela(nome, a, b):
        if not outro: return cmp(nome, a, b)
        p = perdidos(a, b)
        if p: dif.append(nome + ': sem ' + ', '.join(p[:12]))
    for k in A['sess']:
        pa, pb = A['sess'][k].pop('palavras'), B['sess'][k].pop('palavras'); f = sumidas(pa, pb)
        if f: dif.append(k + ' descritores: %s' % f)
        [(tela if c == 'tela' else cmp)(k + ' ' + c, A['sess'][k][c], B['sess'][k][c]) for c in A['sess'][k]]
    cmp('CSV do histórico', A['csvHistorico'], B['csvHistorico'])
    if not outro and not antes_de(base, 2, 28): cmp('Histórico', A['historico'], B['historico'])   # no redesenho a linha da sessão passou a ter a conclusão; o CSV acima garante os dados
    elif not outro:   # na v2.28 o aviso de backup subiu e os meses antigos se recolhem, com a contagem no título: cada linha continua igual e na mesma ordem, e nenhuma frase da tela se perde
        limpa = lambda l: re.sub(r'\bv2\.\d+\b', 'vX', l.replace('\xa0', ' ')); la, lb = [[limpa(x) for x in r['linhasHist']] for r in (A, B)]
        if len(la) != len(lb): dif.append('Histórico: %d linhas × %d' % (len(la), len(lb)))
        for x, y in zip(la, lb): cmp('Histórico, linha', x, y)
        tem = B['historico']; falta = [x for x in A['historico'].split('\n') if x.strip() and x.replace(' Vale baixar um agora.', '') not in tem]   # essa frase virou o botão, ao lado do aviso
        if falta: dif.append('Histórico: frases que sumiram: ' + ' | '.join(falta[:4]))
    n = len(A['sess']); saida.append(('ok     ' if not dif and n == len(B['sess']) and n else 'FALHA  ') + '%d sessões × (tela, campos, decisão, resumo, CSV, .md, JSON) + Histórico: %s' % (n, 'iguais' if not dif else '%d diferenças' % len(dif)))
    saida += ['       ' + d for d in dif[:8]]; saida.append(('ok     ' if not ea + eb else 'FALHA  ') + 'console sem erros' + ('' if not ea + eb else ' · ' + str((ea + eb)[:3]))); return saida

NOVA = """async([a,b,modo])=>{ await tap('[data-act="nova"]'); setv('#fA',a); setv('#fB',b); setv('#fObjetivo','Mais doçura'); setv('#fMudancas','DROP mais tarde'); await dobras(); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]');
  for(const n of ['Ana','Bruno']){ setv('#fAval',n); await tap('#btnAddAval'); } await tap(btn(/^Revezamento/)); await tap(btn(new RegExp('^'+modo))); const ns=document.querySelector('[data-nset]'); if(ns) await tap(ns); [...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await tap('#btnTravar'); }"""
PRIMARIO = "async n=>{ for(let i=0;i<n;i++) await tap([...document.querySelectorAll('#app .btn.primary')].filter(x=>x.checkVisibility())[0]); }"

async def atualizar(nav, url, base):
    """De uma versão antiga para a atual, no mesmo aparelho: sessão revelada com .alog, série de triângulo e configuração pela metade."""
    async with Tela(nav, url, 375, 740) as t:
        await t.abre('/' + base); await t.js(NOVA, ['OCR 349', 'OCR 350', 'Comparação cega A/B'])
        await t.js("""async()=>{ await tap('[data-act="desc-ver-mapa"]'); await tap('[data-act="desc-montado"]'); await tap('[data-act="desc-pronto"]'); }"""); await t.js(FICHA, ['Ana', [[6, 5, 6, 5, 6, 5], [6, 7, 6, 5, 6, 5]], 'B'])
        await t.js("""async()=>{ await tap('[data-act="revelar"]'); await tap([...document.querySelectorAll('[role=dialog] button')].find(b=>b.textContent.trim()==='Revelar')); document.querySelectorAll('#app details').forEach(d=>d.open=true);
          await put('OCR 349.alog','A','sessao'); await tap('#alogAplicar'); await put('OCR 350.alog','B','sessao'); await tap('#alogAplicar'); }""")
        ler = "()=>['rDecisao','rDecMais','rAtencao'].map(i=>document.getElementById(i)).map(e=>e?e.textContent.replace(/\\s+/g,' ').trim():'')"; dec = [RETAS(x) for x in await t.js(ler)]
        await t.js("tap('[data-act=\"home\"]')"); await t.js(NOVA, ['OCR 711', 'OCR 712', 'Só triângulo']); await t.js(PRIMARIO, 3); await t.js("async()=>{ await aProva(); await tap('.cup'); await tap('#btnConfirmar'); }")
        await t.js("""async()=>{ await tap('[data-act="home"]'); await tap('[data-act="nova"]'); setv('#fA','OCR 777'); setv('#fObjetivo','objetivo pela metade'); await w(600); }"""); antes = (await t.store())['sessoes']; versao = await t.js("document.querySelector('meta[name=\"ocr-build\"]').content")
        await t.abre(); depois = (await t.store())['sessoes']; sem = lambda s: {k: v for k, v in s.items() if k != 'conclusao'}; igual = lambda a, b: sem(a) == sem(b) and a.get('conclusao', b.get('conclusao')) == b.get('conclusao')
        t.ok('da %s: as %d sessões chegam iguais' % (versao, len(antes)), len(antes) == 2 and all(igual(a, b) for a, b in zip(antes, depois)), [[k for k in b if a.get(k) != b[k]] for a, b in zip(antes, depois)]); t.ok('só a revelada ganha a conclusão gravada', [('conclusao' in x) for x in depois] == [True, False])
        t.ok('a configuração pela metade volta', await t.js("document.querySelector('#fObjetivo').value") == 'objetivo pela metade' and await t.js("document.querySelector('#fA').value") == 'OCR 777')
        await t.js("""async()=>{ await tap('[data-act="home"]'); const d=btn(/^Descartar/); if(d) await tap(d); await tap('[data-act="historico"]'); await tap(document.querySelector('[data-act="abrir"][data-id="'+JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes[0].id+'"]')); }"""); d2 = [RETAS(x) for x in await t.js(ler)]
        t.ok('a decisão é a mesma, com o aviso do .alog', d2[1:] == dec[1:] and (not perdidos(dec[0], d2[0]) if antes_de(base, 2, 24) else d2[0] == dec[0]) and 'Atenção: os .alog' in dec[2], [dec, d2]); t.ok('sem aviso de regra nova nem de revisão', not await t.js("!!document.querySelector('#rOutra,#rRevista')"))
        await t.js("""async()=>{ await tap('[data-act="home"]'); await tap(document.querySelector('[data-act="retomar"],[data-act="retomar-lista"]')); const r=document.querySelector('[role=dialog] [data-act="retomar"]'); if(r) await tap(r); }"""); await t.js(PRIMARIO, 3); await t.js("async()=>{ await aProva(); await tap('.cup'); await tap('#btnConfirmar'); }")
        n = len((await t.store())['sessoes'][1]['tri']['rodadas']); t.ok('a série de triângulo continua de onde parou', n == 2, n); t.ok('console sem erros', not t.erros, t.erros); return t.saida

def encerra(codigo=0):
    """Sai com o resultado já impresso, sem esperar o navegador: fechar o Edge leva de 18 a 48 s (processos auxiliares dele), e o Playwright o encerra sozinho quando este programa sai."""
    sys.stdout.flush(); sys.stderr.flush(); os._exit(codigo)

async def principal(logs, base, quais):
    Servidor.logs = logs; srv = Fila(('127.0.0.1', 0), functools.partial(Servidor, directory=str(RAIZ))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = 'http://127.0.0.1:%d' % srv.server_address[1]; gerar = lambda n, *x: gerar_sessoes(logs, n, *x)
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel='msedge'); preparo = []
        async def pronto():
            import estados
            if not preparo: preparo.append(asyncio.ensure_future(estados.preparar(nav, url, logs)))
            return await preparo[0]
        import acesso, agenda, aparelho, bancada, barras, chances, computador, configurar, digita, direcional, guia, guiada, hipotese, historico, identidade, larguras, macaco, painel, papel, preferir, primeirouso, recorte, relato, retomar, semrede, termos, toques, treinar
        R = {'semrede': lambda: semrede.roteiro(nav), 'acesso': lambda: acesso.semantica(nav, url), 'teclado390': lambda: acesso.teclado(nav, url, 390, 844), 'teclado768': lambda: acesso.teclado(nav, url, 768, 1024), 'foco': lambda: acesso.foco(nav, url), 'ordem390': lambda: acesso.ordem(nav, url, 390, 844), 'ordem1440': lambda: acesso.ordem(nav, url, 1440, 900), 'forcadas': lambda: acesso.forcadas(nav, url), 'espaco390': lambda: telas(nav, url, 390, 844, None, ESPACO), 'espaco768': lambda: telas(nav, url, 768, 1024, None, ESPACO), 'toques390': lambda: toques.toques(nav, url, Tela), 'rajadas': lambda: toques.rajadas(nav, url, Tela), 'anotar': lambda: toques.anotar(nav, url, Tela), 'saidas': lambda: toques.saidas(nav, url, Tela), 'retomar': lambda: retomar.retomar(nav, url, Tela), 'recusa': lambda: barras.recusa(nav, url, Tela), 'girar': lambda: barras.girar(nav, url, Tela), 'avisos': lambda: barras.avisos(nav, url, Tela), 'relogio': lambda: toques.relogio(nav, url, Tela), 'termos': lambda: termos.termos(nav, url, Tela), 'guia': lambda: guia.guia(nav, url, Tela), 'relato': lambda: relato.relato(nav, url, Tela, gerar(18), captura), 'digita': lambda: digita.digita(nav, url, Tela), 'digitatablet': lambda: digita.digita(nav, url, Tela, 'tablet'), 'digitadeitado': lambda: digita.digita(nav, url, Tela, 'deitado'), 'planos': lambda: chances.planos(nav, url, Tela), 'recorte': lambda: recorte.recorte(nav, url, Tela), 'distinguidores': lambda: chances.distinguidores(nav, url, Tela, gerar(48)), 'papel': lambda: papel.papel(nav, url, Tela), 'macaco': lambda: macaco.macaco(nav, url, Tela), 'telas768': lambda: telas(nav, url, 768, 1024), 'telas320': lambda: telas(nav, url, 320, 640), 'letra390': lambda: telas(nav, url, 390, 844, 32), 'letra768': lambda: telas(nav, url, 768, 1024, 32), 'zoom640': lambda: telas(nav, url, 640, 400), 'larguras': lambda: larguras.varre(nav, url, Tela, (300, 320, 344, 360, 375, 412, 430, 480, 540, 584, 592), 844), 'larguras600': lambda: larguras.varre(nav, url, Tela, (599, 600, 616, 632, 648, 700, 800, 860, 912, 1024, 1180, 1247, 1248, 1440, 1920), 900), 'larga520': lambda: larguras.varre(nav, url, Tela, (1180, 1248, 1300, 1440, 1920), 520), 'larguras390letra': lambda: larguras.varre(nav, url, Tela, (320, 344, 360, 375, 412, 480, 540, 599), 844, 32), 'letra125': lambda: larguras.varre(nav, url, Tela, (320, 360, 390, 430, 599, 600, 640, 700, 768, 820, 1024, 1280), 1000, 20), 'letra150': lambda: larguras.varre(nav, url, Tela, (320, 360, 390, 430, 599, 600, 640, 700, 768, 820, 1024, 1280), 1000, 24), 'larguras768letra': lambda: larguras.varre(nav, url, Tela, (600, 616, 640, 680, 768, 820, 912, 1024, 1280), 1000, 32), 'primeira390': lambda: primeira(nav, url, 390, 844), 'primeira393': lambda: primeira(nav, url, 393, 791), 'deitado844': lambda: primeira(nav, url, 844, 390), 'deitado740': lambda: primeira(nav, url, 740, 360), 'deitado667': lambda: primeira(nav, url, 667, 375), 'deitado800': lambda: primeira(nav, url, 800, 304), 'deitado1024': lambda: primeira(nav, url, 1024, 768), 'primeira390letra': lambda: primeira(nav, url, 390, 844, 32), 'primeira768letra': lambda: primeira(nav, url, 768, 1024, 32), 'deitado844letra': lambda: primeira(nav, url, 844, 390, 24), 'deitadoletra150': lambda: larguras.varre(nav, url, Tela, (600, 640, 667, 740, 800, 844, 896, 932, 1024, 1180, 1247), 390, 24), 'deitadoletra200': lambda: larguras.varre(nav, url, Tela, (600, 640, 667, 740, 844, 932, 1024, 1180, 1247), 390, 32),
             'configurar390': lambda: configurar.configurar(nav, url, 390, 844, 2000), 'configurar768': lambda: configurar.configurar(nav, url, 768, 1024, 1800), 'estados768': lambda: raros(nav, url, 768, 1024, pronto), 'estados320': lambda: raros(nav, url, 320, 640, pronto), 'raros390letra': lambda: raros(nav, url, 390, 844, pronto, 32), 'relatorio': lambda: relatorio(nav, url), 'conclusao': lambda: conclusao(nav, url), 'gravacao': lambda: gravacao(nav, url, gerar(40)), 'semgravar': lambda: semgravar(nav, url), 'series': lambda: series(nav, url), 'historico': lambda: historico.historico(nav, url, Tela, gerar(48)), 'aparelho': lambda: aparelho.aparelho(nav, url, Tela, gerar(3)), 'instalado': lambda: aparelho.aparelho(nav, url, Tela, gerar(3), 'instalado'),
             'ajuda390': lambda: primeirouso.ajuda(nav, url, Tela, 390, 844), 'ajuda768': lambda: primeirouso.ajuda(nav, url, Tela, 768, 1024), 'primeirouso': lambda: primeirouso.primeirouso(nav, url, Tela, gerar(3)), 'apagar': lambda: primeirouso.apagar(nav, url, Tela, gerar(3)), 'treino': lambda: treinar.treino(nav, url, Tela, gerar(6)), 'painel': lambda: painel.painel(nav, url, Tela)}
        claro = {'tema': 'claro'}
        R.update({'claro390': lambda: telas(nav, url, 390, 844, prefs=claro), 'claro1366': lambda: telas(nav, url, 1366, 768, prefs=claro), 'estadosclaro': lambda: raros(nav, url, 1366, 768, pronto, prefs=claro)})
        R.update({'identidade': lambda: identidade.identidade(nav, url, Tela, captura, gerar(12, 'sem-zeros', 'sem-momentos')), 'guiada': lambda: guiada.guiada(nav, url, Tela, captura), 'bancada': lambda: bancada.bancada(nav, url, Tela, captura)})
        R['hipotese'] = lambda: hipotese.hipotese(nav, url, Tela, gerar(12), [('A/B', gerar(30)), ('em pares', gerar(30, 'pares'))], base or 'versoes/' + sorted(p.name for p in (RAIZ / 'versoes').glob('index_v2-35_*.html'))[0], logs, RESUMO, ARQUIVO)
        R.update({'agenda': lambda: agenda.agenda(nav, url, Tela, gerar(3), logs), 'soltar': lambda: computador.soltar(nav, url, Tela, gerar(3), logs), 'lista': lambda: computador.lista(nav, url, Tela, gerar(8), gerar(12, 'pares'), logs), 'preferencias': lambda: preferir.preferencias(nav, url, Tela, gerar(3)), 'pares': lambda: direcional.pares(nav, url, Tela), 'paresdados': lambda: direcional.paresdados(nav, url, Tela, gerar(36, 'pares'), captura, base)})
        if base: R['comparar'] = lambda: comparar(nav, url, base, gerar(48, *['sem-zeros'][:antes_de(base, 2, 30)], *['sem-guia'][:antes_de(base, 2, 31)], *['sem-tracos'][:antes_de(base, 2, 33)], *['sem-boca'][:antes_de(base, 2, 36)], *['sem-momentos'][:antes_de(base, 2, 37)], *['sem-pausa'][:antes_de(base, 2, 38)])); R['atualizar'] = lambda: atualizar(nav, url, base)
        async def um(nome):
            t0 = time.time()
            try: s = await R[nome]()
            except Exception as e:   # onde foi: a última linha do próprio roteiro por onde o erro passou
                onde = [f for f in traceback.extract_tb(e.__traceback__) if pathlib.Path(f.filename).parent == pathlib.Path(__file__).parent]; onde = ([f for f in onde if not f.filename.endswith('rodar.py')] or onde)[-1:]
                s = getattr(e, 'saida', []) + ['FALHA  ' + type(e).__name__ + ': ' + str(e)[:900] + ''.join('\n         em %s:%d, %s' % (pathlib.Path(f.filename).name, f.lineno, f.name) for f in onde)]
            return nome, s, time.time() - t0
        nomes = quais or list(R); res = await asyncio.gather(*[um(n) for n in nomes if n != 'semrede'])
        if 'semrede' in nomes: res.append(await um('semrede'))   # abre outros navegadores e mede tempo: sozinho, depois dos outros
        ruins = 0
        for nome, s, dt in res:
            print('== %s (%.0f s)' % (nome, dt)); [print('  ' + x) for x in s]; ruins += sum(x.startswith('FALHA') for x in s)
        print('TUDO OK' if not ruins else '%d FALHA(S)' % ruins); encerra(1 if ruins else 0)

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); a = sys.argv[1:]; base = None
    if '--base' in a: i = a.index('--base'); base = a[i + 1]; del a[i:i + 2]
    if not a: sys.exit(__doc__)
    asyncio.run(principal(a[0], base, a[1:]))
