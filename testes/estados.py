"""Telas que o roteiro walk.js não alcança: vazias, com erro, com aviso, relógio em cada fase, janelas raras e cada tipo de conclusão.

uso: python testes/estados.py <pasta dos .alog> <pasta de saída> 390x844 768x1024 ... [--pagina index.html] [--so nome|nome] [--fonte 24] [--tema claro] [--letra maior]
Cada estado parte de um armazenamento pronto e de alguns toques, passa pela auditoria de aud.js e é fotografado. Em rodar.py (estados768,
estados320) roda sem fotos. Estado novo no app: acrescentar uma linha em ESTADOS.
"""
import asyncio, datetime, functools, json, pathlib, re, sys, threading, time
import rodar
from bancada import com_as_horas, historico
from playwright.async_api import async_playwright

UI = rodar.CHAVE + '_ui'

async def cenas(nav, url, pagina='/index.html'):
    """O armazenamento do app em cada tela do roteiro walk.js, para reabrir qualquer uma sem refazer o caminho."""
    out = {}
    async with rodar.Tela(nav, url, 768, 1024) as t:
        async def guarda(_, nome, ls): out[nome] = json.loads(ls)
        await t.ctx.expose_binding('guarda', guarda); await t.abre(pagina)
        await t.js("()=>{ const a=window.audit; window.audit=async n=>{ const r=a(n); window.dispatchEvent(new Event('pagehide')); await window.guarda(n, JSON.stringify(Object.assign({}, localStorage))); return r; }; }")
        await t.roda('walk.js')
    return out

# ---------- mexer no armazenamento antes de abrir ----------
agora = lambda: int(time.time() * 1000)
def com(cena, f=None, inicio=False):
    """cópia de uma cena, com as sessões alteradas por f(sessoes); inicio=True abre na tela inicial"""
    def faz(b):
        ls = dict(b['cenas'][cena]); st = json.loads(ls[rodar.CHAVE])
        if f: f(st['sessoes'])
        ls[rodar.CHAVE] = json.dumps(st)
        if inicio: ls.pop(UI, None)
        return ls
    return faz
def geradas(n, mais=None):
    def faz(b):
        st = json.loads(b['geradas']); st['sessoes'] = st['sessoes'][:n] + (json.loads(b['cenas'][mais][rodar.CHAVE])['sessoes'][-1:] if mais else [])
        return {rodar.CHAVE: json.dumps(st)}
    return faz
vazio = lambda b: {}
def agua_ficha(minutos):
    def f(ss): ss[-1]['desc']['aguaEm'] = agora() - int(minutos * 60000)
    return f
def agua_tri(minutos):
    def f(ss): ss[-1]['tri']['etapa']['aguaEm'] = agora() - int(minutos * 60000)
    return f
def agua_par(minutos):
    def f(ss): d = ss[-1]['dir']; d['mesas'][d['etapa']['mesa']]['aguaEm'] = agora() - int(minutos * 60000)
    return f
def atributo(ss): ss[-1]['par'].update(alvo={'eixo': 'outro', 'dir': 'menos', 'termo': 'gosto de papel molhado no fim, já morna'})   # 39 letras: o campo aceita 40
def cansada(ss):
    """cada pessoa já fez vários triângulos nos últimos minutos: depois da resposta, a tela sugere pausa"""
    tri = ss[-1]['tri']; tri['rodadas'] = [{'taster': p['taster'], 't': agora() - 60000, 'status': 'invalidada', 'planoIdx': -1} for p in tri['plano'] for _ in range(2)] + tri['rodadas']
def outra_regra(ss):
    c = ss[0]['conclusao']; c['chave'] = 'obs-A|' + c['chave'].split('|', 1)[-1]; c['versao'] = 'v2.22'; c['partes'] = {'acao': 'OCR 349 serviu melhor ao objetivo: manter o controle. Repetir com outra pessoa antes de fixar.', 'mais': '', 'atencao': ''}
def comprida(ss):
    """tudo o que se digita, no maior tamanho que alguém digitaria: nome inteiro, código com nota, termo sem espaço, frase no lugar de palavra"""
    t = json.dumps(ss, ensure_ascii=False)
    for de, para in (('Ana', 'Maria Fernanda Albuquerque de Vasconcelos'), ('Bruno', 'Bartolomeu Cavalcanti-Montenegro')): t = t.replace('"%s"' % de, '"%s"' % para)
    ss[:] = json.loads(t); s = ss[-1]; par = s['par']; frase = 'frutas vermelhas maduras com fim de chocolate amargo e um toque de caramelo'
    for L, nota in (('A', ' carga alta, gás cedo'), ('B', ' carga baixa, gás tardio')): par[L]['ocr'] += nota
    par['objetivo'] = 'mais doçura e corpo sem perder a acidez cítrica do lote de altitude'; par['mudancas'] = ['carga 10 °C abaixo, gás reduzido antes do primeiro crack', 'DROP mais tarde', 'caramelo/rapadura/melado']
    if s.get('dir'): atributo(ss)
    else: par['previsto'] = {k: 'mais' for k in ('acidez', 'docura', 'corpo', 'finalizacao', 'complexidade', 'limpeza')}
    for f in s.get('desc', {}).get('fichas', []):
        f['descritores'] = [{'pos': p, 'familia': None, 'termo': x, 'fase': 'fragrância (pó seco)', 'intensidade': 'média', 'livre': True} for p in (0, 1) for x in (frase, 'caramelo/rapadura/melado', 'pó')]   # e o termo mais curto que alguém digitaria
        f['sinais'] = {str(p): {'estado': 'registrado', 'itens': [{'sinal': 'fim levemente medicinal que some quando a xícara esfria', 'fase': 'sensação na boca', 'intensidade': 'em parte das provas', 'livre': True}]} for p in (0, 1)}
        f['livre'] = {'0': frase, '1': 'caramelo/rapadura/melado'}; f['esfriar'] = f['fria'] = {'0': frase, '1': frase}; f['aromas'] = {str(p): {k: frase if (i + p) % 2 else 'caramelo/rapadura/melado' for i, k in enumerate(('seco', 'crosta', 'quebra', 'nariz'))} for p in (0, 1)}
    for so in s.get('desc', {}).get('sorteios') or []:
        if so.get('marcas'): so['marcas'] = {'A': 'fita crepe azul, letra redonda, do Pedro', 'B': 'fita-crepe-verde/letra-de-forma-da-Maria'}   # 40 letras: o campo aceita 40
        if f['preferencia'].get('escolha') is not None: f['preferencia']['justificativa'] = frase
    c = s.pop('conclusao', None)   # refeita ao abrir, com estes textos
def preferencia(ss):
    """a pergunta mais comprida das que o app oferece, com nota nas seis xícaras de cada mesa"""
    s = ss[-1]; s['par']['alvo'] = {'eixo': 'outro', 'dir': 'mais', 'termo': 'preferência para espresso', 'prefere': 'espresso'}; s.pop('conclusao', None)
    for m in s['dir']['mesas']:
        for i, r in enumerate(m['resp']): r['notas'] = [10, 2 + i]
def gole_dado(ss):
    """três goles, oito sensações com o segundo de cada uma, e o começo que agrada com o fim que incomoda"""
    q = dict(zip(('doçura', 'acidez', 'amargor', 'secura', 'metálico', 'cereal cru', 'fumaça', 'cinza'), range(1, 40, 5))); f = ss[-1]['desc']['fichas'][-1]
    f['retrogosto'] = {'0': {'tempos': [48, 52.4, 61], 'quando': [q, {}, {}], 'fica': list(q), 'limpeza': 1, 'comeco': 'agrada', 'fim': 'incomoda'}}
def colada(ss):
    """nome de quem prova e código da torra numa palavra só: não há espaço onde quebrar a linha"""
    t = json.dumps(ss, ensure_ascii=False)
    for de, para in (('Ana', 'torrefacao.bartolomeu'), ('Bruno', 'caramelo/rapadura/melado')): t = t.replace('"%s"' % de, '"%s"' % para)
    ss[:] = json.loads(t); ss[-1].pop('conclusao', None)
    for L in 'AB': ss[-1]['par'][L]['ocr'] += '-lote/terreiro'
def corrida(ss):
    """código da torra comprido e sem nenhum lugar onde quebrar: nem espaço, nem hífen, nem barra"""
    ss[-1].pop('conclusao', None)
    for L in 'AB': ss[-1]['par'][L]['ocr'] = 'OCR34%sloteterreirosuspensonaturalpassa' % ('9' if L == 'A' else '50')
def notas_juntas(ss):
    """médias iguais, a um terço de ponto e a meio ponto: os pontos de A e B caem quase no mesmo lugar da régua"""
    fs = ss[-1]['desc']['fichas']; fs.append(dict(json.loads(json.dumps(fs[0])), avaliador='Carla', criadaEm=fs[0]['criadaEm'] + 1))
    for i, f in enumerate(fs):
        for k, v in {'acidez': 5, 'docura': 6, 'corpo': 4, 'limpeza': 10, 'complexidade': 1}.items():
            for p in ('0', '1'): f['eixos'][p][k] = {'estado': 'valor', 'v': v + (1 if i == 0 and (k, p) in (('docura', '0'), ('corpo', '1')) else 0)}
def nota_dez(ss):
    """a nota mais larga nas duas xícaras de todos os eixos"""
    for f in ss[-1]['desc']['fichas']:
        for p in ('0', '1'):
            for k in f['eixos'][p]: f['eixos'][p][k] = {'estado': 'valor', 'v': 10}
def so_numa(ss):
    """três eixos não percebidos em B, dois em A e um em nenhuma das duas, com tudo comprido: pontos no 0 da régua e as maiores diferenças que a escala dá"""
    comprida(ss)
    for f in ss[-1]['desc']['fichas']:
        ia = f['alocacao'].index('A')
        for i, k in enumerate(('acidez', 'docura', 'corpo', 'finalizacao', 'complexidade')): f['eixos'][str(1 - ia if i < 3 else ia)][k] = {'estado': 'nao_percebido', 'v': None}
        for p in '01': f['eixos'][p]['limpeza'] = {'estado': 'nao_percebido', 'v': None}
def dezoito(ss):
    """a série mais comprida que ainda mostra um ponto por rodada"""
    tri = ss[-1]['tri']; tri['plano'] = (tri['plano'] * 3)[:18]; tri['nPlanejado'] = 18
def primeira_espera(ss): ss[-1]['desc']['aguaEm'] = agora() - 15 * 60000; ss[-1]['desc']['fichas'][0]['minInicio'] = 9
def cheirou(minutos, *fs):
    """a bancada a tantos minutos da água, com os cheiros de antes já anotados"""
    def f(ss):
        d = ss[-1]['desc']; f0 = d['fichas'][-1]; d['aguaEm'] = agora() - int(minutos * 60000) if minutos else None; f0['desde'] = 'po'; [f0.pop(k, None) for k in ('provaEm', 'liberada', 'minInicio')]; f0['livre'] = {'0': '', '1': ''}
        f0['aromas'] = {'0': {'seco': 'castanha, mel', 'crosta': 'pão doce', 'quebra': 'caramelo'}, '1': {'seco': 'grama seca', 'quebra': 'milho cozido'}}; [g(ss) for g in fs]
        if not minutos: f0['aromas'] = {p: {'seco': x['seco']} for p, x in f0['aromas'].items()}
    return f
def sem_impressao(ss): ss[-1]['desc']['fichas'][-1]['livre'] = {'0': '', '1': ''}
def sem_relogio(ss): ss[-1]['semRelogio'] = True; ss[-1]['desc']['aguaEm'] = None
def sem_crosta(ss): ss[-1]['preparo']['metodo'] = 'V60'
def antiga(ss):
    """prova começada antes da v2.37: o app numerava os fundos e sorteava a torra de cada um"""
    d = ss[-1]['desc']; so = d['sorteios'][-1]; [so.pop(k, None) for k in ('marcas', 'lido')]; so['alocacao'] = d['alocacao'] = ['B', 'A']
    for f in d['fichas']: f['alocacao'] = ['B', 'A']
def a_conferir(ss): antiga(ss); [ss[-1].pop(k, None) for k in ('conclusao',)]
def indeterminada(ss):
    d = ss[-1]['desc']; d['sorteios'][-1]['lido'] = {'esq': None, 'em': agora(), 'como': 'indeterminada'}; ss[-1].pop('conclusao', None)
    for f in d['fichas']: f.update(alocacao=None, ladoPendente=True, semLado=True)

def treinado(*rodadas, sessoes=0):
    """rodadas de treino feitas há tantos dias: (dias, código, combinado, encontrado)"""
    def faz(b):
        st = {'schema': 3, 'sessoes': json.loads(b['geradas'])['sessoes'][:sessoes], 'treino': [dict({'t': agora() - int(d * 864e5), 'id': i}, **({'r': q} if i == 'palavras' else {'quis': q, 'era': e or q})) for d, i, q, e in rodadas]}
        return {rodar.CHAVE: json.dumps(st)}
    return faz
FIM, TRES, LONGO = ['Secura', 'Amargor', 'Acidez'], ['Papel', 'Madeira', 'Cereal cru'], ['Papel / papelão', 'Medicinal / fenólico']
VIVIDO = treinado((40, 'fim', FIM, None), (33, 'fim', FIM, None), (20, 'fim', FIM, None), (9, 'secos', TRES, ['Madeira', 'Cereal cru', 'Papel']), (3, 'par:' + '|'.join(LONGO), LONGO, LONGO[::-1]), (2, 'palavras', [['Mel', 'Caramelo', 1], ['Jasmim', 'Rosa', 0]], None), (1, 'cacau', ['Cacau', 'Chocolate amargo', 'Chocolate ao leite'], None), sessoes=12)

# ---------- provas marcadas (v2.35): a configuração com os .alog, guardada para outro dia ----------
def torradas(a, b):
    """as duas torras feitas há tantos dias"""
    def f(d):
        for L, n in (('A', a), ('B', b)): d['torra'][L]['importado']['data'] = (datetime.date.today() - datetime.timedelta(days=n)).isoformat() + ' 15:00'
    return f
def semlog(d):
    for L in 'AB': d['torra'][L].pop('importado', None)
def prolixa(d):
    d.update(A='OCR 372 Bourbon amarelo, lote de validação do cliente de sexta', B='OCR 373 Bourbon amarelo com gás depois do 1C', modo='dedicado', preparador='Maria Fernanda Albuquerque de Vasconcelos', avaliadores=['Bartolomeu Cavalcanti-Montenegro', 'Maria Eduarda de Albuquerque', 'João'],
             objetivo='frutas vermelhas maduras com fim de chocolate amargo e um toque de caramelo, para coado de V60 e de Kalita', mudancas='gás 2 mbar menor no 1º crack\nar em 80 % desde os 180 °C\ncarga 5 °C menor'); torradas(12, 1)(d)
def pares(d): d.update(mod='dir', modo='solo', avaliadores=[], pares=9, alvo={'eixo': 'docura', 'dir': 'mais'}, alvoMao=True)
def triade(d): d.update(mod='tri+desc', modo='revezamento', avaliadores=['Ana', 'Bruno'], n=12, planoEscolhido=True)
def rascunho(*fs):
    """a configuração em andamento, como se o app tivesse sido fechado no meio dela"""
    def faz(b):
        ls = dict(b['cenas']['setup com .alog']); u = json.loads(ls[UI]); [f(u['draft']) for f in fs]; ls[UI] = json.dumps(u); return ls
    return faz
def marcadas(*provas):
    """(daqui a tantos dias, o que muda na configuração…)"""
    def faz(b):
        planos = []
        for i, (dias, *fs) in enumerate(provas):
            d = json.loads(b['cenas']['setup com .alog'][UI])['draft']; [f(d) for f in fs]; [d.pop(k, None) for k in ('bench', 'err', 'plano')]
            planos.append({'id': 'pl%d' % i, 'em': agora(), 'atualizadaEm': agora(), 'dia': (datetime.date.today() + datetime.timedelta(days=dias)).isoformat(), 'd': d})
        return {rodar.CHAVE: json.dumps({'schema': 3, 'sessoes': [], 'planos': planos})}
    return faz
DIA = "await tap('[data-act=\"marcar\"]'); await w(100);"

# ---------- a hipótese (v2.36): escrita na configuração, guardada até a torra e conferida em uma ou mais provas ----------
IDEIA = 'Menos calor depois do 1C deixa o fim mais limpo. Se vier, torro de novo do mesmo jeito; se não vier, volto 2 mbar.'
def por_torrar(d): d['B'] = ''; d['torra']['B'].pop('importado', None)
def ideia(d): d.update(previsto={'docura': 'mais', 'amargor': 'menos', 'corpo': 'igual'}, hipTxt=IDEIA, hipEm=agora() - 864e5)
def continua(d): ideia(d); d.update(hipDe={'id': 'h1', 'em': agora() - 40 * 864e5, 'txt': IDEIA, 'espera': dict(d['previsto'])}, hipViu={'espera': {'acidez': 'menos'}, 'de': 'Preenchido com o que a ficha mostrou.'})
def outra_ideia(d): continua(d); d['previsto']['acidez'] = 'menos'
def ideia_enorme(d): d.update(previsto={k: ('mais', 'menos', 'igual')[i % 3] for i, k in enumerate(('acidez', 'docura', 'corpo', 'finalizacao', 'complexidade', 'limpeza', 'amargor', 'secura'))}, hipTxt=('caramelo/rapadura_queimada ' * 30)[:600])
def esperando(*provas):
    """configurações guardadas sem dia"""
    def faz(b):
        st = json.loads(marcadas(*[(0, *fs) for fs in provas])(b)[rodar.CHAVE]); st['semDia'] = [dict(p, dia='') for p in st.pop('planos')]; return {rodar.CHAVE: json.dumps(st)}
    return faz
def provas(*l, espera=None, txt=IDEIA, muda=None):
    """as provas de uma hipótese: (quanto a doçura mudou em B, se o amargor ficou só em A, o código de B)"""
    def faz(b):
        m = next(s for s in json.loads(b['geradas'])['sessoes'] if s['modulos']['desc'] and not s['modulos']['tri'] and s['status'] == 'revelada' and len(s['desc']['fichas']) == 1 and not s.get('adocao')); ss = []
        for i, (dif, so_a, cod) in enumerate(l):
            s = json.loads(json.dumps(m)); t = agora() - (len(l) - i) * 3 * 864e5; f = s['desc']['fichas'][0]; ia = f['alocacao'].index('A'); [s.pop(k, None) for k in ('conclusao', 'proximo')]; s['preparo']['destoou'] = False; s.update(id='hp%d' % i, criadaEm=t, atualizadaEm=t); s['desc']['reveladaEm'] = t + 25 * 60000
            s['par'].update(A={'ocr': 'OCR 801'}, B={'ocr': cod}, mudancas=['gás 2 mbar menor depois do 1º crack'], hipotese={'id': 'h1', 'em': agora() - 40 * 864e5, 'txt': txt, 'espera': espera or {'docura': 'mais', 'amargor': 'menos', 'corpo': 'igual'}}); s['par']['previsto'] = {k: v for k, v in s['par']['hipotese']['espera'].items() if k not in ('amargor', 'secura')}; s['torra'] = {L: {k: v for k, v in s['torra'][L].items() if k != 'importado'} for L in 'AB'}
            for p, v in ((ia, 5), (1 - ia, 5 + dif)): f['eixos'][str(p)].update(docura={'estado': 'valor', 'v': v}, corpo={'estado': 'valor', 'v': 6})
            f['descritores'] = []; f.pop('retrogosto', None); f['sinais'] = {str(ia): {'estado': 'registrado', 'itens': [{'sinal': 'amargor áspero', 'fase': '', 'intensidade': 'média'}]} if so_a else {'estado': 'nenhum', 'itens': []}, str(1 - ia): {'estado': 'nenhum', 'itens': []}}; ss.append(s)
        if muda: muda(ss)
        return {rodar.CHAVE: json.dumps({'schema': 3, 'sessoes': ss})}
    return faz
def alheias(ss):
    """mais duas hipóteses, de uma prova cada, e uma sem hipótese"""
    for i, e in enumerate(({'finalizacao': 'mais'}, {'acidez': 'menos', 'secura': 'menos', 'limpeza': 'igual'}, None)):
        s = json.loads(json.dumps(ss[0])); s.update(id='alh%d' % i, criadaEm=ss[0]['criadaEm'] - (i + 1) * 864e5); s['par']['B'] = {'ocr': 'OCR 79%d' % i}; s['par']['mudancas'] = [['carga 5 °C menor'], ['ar em 80 % desde os 180 °C', 'DROP mais tarde'], []][i]; s['par'].pop('hipotese')
        if e: s['par']['hipotese'] = {'id': 'x%d' % i, 'em': s['criadaEm'], 'txt': '', 'espera': e}
        ss.append(s)
# sessões com as horas da bancada: uma acima da meta pela montagem, uma com dois pares e uma pausa descontada, e outras dentro dela
def medidas(*l):
    def faz(b): molde = {'s': json.loads(b['cenas']['relatório A/B fechado'][rodar.CHAVE])['sessoes'][-1]}; molde['s'].pop('semRelogio', None); return {rodar.CHAVE: json.dumps(historico(*[com_as_horas(molde, *a, **x) for a, x in reversed(l)]))}
    return faz
LENTA = ('lenta', 1, [(24.2, 34)], 35, (16,)), {}; CURTAS = [(('curta%d' % i, 3 + i, [(15.2 + i, 25 + i)], 26 + i), {}) for i in range(6)]
DOIS_PARES = ('dois', 2, [(15.2, 25), (39, 48)], 49, (7, 30)), {'avaliadores': ['Ana', 'Bia'], 'modo': 'revezamento', 'pausa': {'min': 3, 'onde': 'esperar'}}
HIST = "await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]');"
def com_a_proxima(b):
    """a prova revelada e a próxima da mesma hipótese, que já espera a torra: o botão do relatório leva a ela"""
    st = json.loads(provas((3, True, 'OCR 802'))(b)[rodar.CHAVE]); p = json.loads(esperando((prolixa, ideia, por_torrar))(b)[rodar.CHAVE])['semDia'][0]; h = st['sessoes'][-1]['par']['hipotese']; p['d'].update(hipDe=h, previsto=dict(h['espera'])); return {rodar.CHAVE: json.dumps({**st, 'semDia': [p]})}
ULTIMA = HIST + "await tap([...document.querySelectorAll('[data-act=\"abrir\"]')].find(b=>!b.closest('.aprend')));"
TODAS_DE_NOVO = [(3, True, 'OCR 802'), (2, True, 'OCR 803'), (3, True, 'OCR 803')]

ABRE = "document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(260);"
PRONTO = "const p=document.querySelector('#btnDescPronto')||btn(/, vou provar$/); if(p) await tap(p);"
NOVA = "await tap('[data-act=\"nova\"]');"
MAPA = "const v=document.querySelector('#btnPreparar'); if(v) await tap(v);"
PROVAR = "const v=document.querySelector('#btnProntoProvar'); if(v) await tap(v);"
ARQUIVO = "const i=document.querySelector('[data-alogfile=\"A\"]'), d=new DataTransfer(); d.items.add(new File([%s],'OCR 999.alog')); i.files=d.files; i.dispatchEvent(new Event('change',{bubbles:true})); await w(300);"

# (nome, armazenamento, toques)
ESTADOS = [
    ('início com sessão aberta', geradas(6, 'passo1'), ''),
    ('início com última comparação', geradas(6), ''),
    ('histórico vazio', vazio, "await tap('[data-act=\"historico\"]');"),
    ('histórico cheio', geradas(24), HIST + ABRE),
    ('histórico, busca sem resultado', geradas(24), HIST + "setv('#histBusca','zzzz'); await w(100);"),
    ('histórico só leitura', lambda b: {rodar.CHAVE: json.dumps({'schema': 9, 'sessoes': []})}, HIST),
    ('biblioteca sem resultado', vazio, "await tap('[data-act=\"biblioteca\"]'); setv('#lexBusca','zzzz'); await w(300);"),
    ('configuração recusada', vazio, NOVA + "await tap('#btnTravar');"),
    ('configuração repetida', geradas(3), NOVA),
    ('configuração, semelhança aberta', vazio, NOVA + "for(const n of ['Ana','Bruno','Carla']){ setv('#fAval',n); await tap('#btnAddAval'); } await tap(btn(/^Revezamento/)); await tap(btn(/^A\\/B \\+ triângulo/)); await tap(btn(/^Semelhança/)); await tap(document.querySelector('[data-nset]')); document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(260); document.querySelector('#fN').scrollIntoView({block:'center'});"),
    ('janela descartar configuração', com('setup com .alog'), "await tap('[data-act=\"home\"]');"),
    ('janela .alog ilegível', com('setup com .alog'), ARQUIVO % "'isto não é um .alog'"),
    ('janela .alog que substitui', com('setup com .alog'), "const f=document.querySelector('[id^=\"d_\"][id*=\"dtr\"]'); await put('OCR 351.alog','A');"),
    ('janela remover .alog', com('setup com .alog'), "await tap('[data-act=\"alog-remover\"]');"),
    ('relógio: esfriar', com('passo1', agua_ficha(5.2)), PRONTO),
    ('relógio: janela de prova', com('passo1', agua_ficha(10)), PRONTO),
    ('relógio: depois da janela', com('passo1', agua_ficha(16.5)), PRONTO),
    ('triângulo: janela de prova', com('tri prova', agua_tri(9)), PRONTO + "await tap('.cup');"),
    ('triângulo: fora da janela', com('tri prova', agua_tri(15)), PRONTO),
    ('montagem com relógio', com('mapa', agua_ficha(5)), "const v=document.querySelector('[data-act=\"desc-ver-mapa\"]'); if(v) await tap(v); const a=document.querySelector('[data-act=\"desc-agua\"]')||btn(/Água servida/); if(a) await tap(a);"),
    ('dupla: a xícara esfria', com('aguarda', primeira_espera), ''),
    ('pausa sugerida', com('tri prova', cansada), PRONTO + "await tap('.cup'); await tap('#btnConfirmar');"),
    ('rodadas concluídas, protocolo', com('tri rodada'), ABRE),
    ('dezoito rodadas: quem faz o quê', com('tri rodada', dezoito), ''),
    ('dezoito rodadas: registrada', com('tri registrada', dezoito), ''),
    ('janela registrar desvio', com('tri registrada'), ABRE + "await tap('[data-act=\"desvio\"]');"),
    ('janela invalidar rodada', com('tri registrada'), ABRE + "await tap('[data-act=\"invalidar\"]');"),
    ('janela invalidar, outro desvio', com('tri registrada'), ABRE + "await tap('[data-act=\"invalidar\"]'); window.rolei=true; await tap(btn(/^Outro/));"),
    ('janela interromper', com('tri registrada'), ABRE + "await tap('[data-act=\"interromper\"]');"),
    ('janela apagar', com('prep'), "await tap('[data-act=\"apagar\"]');"),
    ('aviso com desfazer', com('passo3'), PRONTO + "await tap('[data-act=\"rm-desc\"]');"),
    ('janela não sei o lado', com('lado'), "await tap('[data-act=\"lado-naosei\"]');"),
    ('escolha marcada', com('escolha'), PRONTO + "await tap(btn(/^Direita$/));"),
    ('lado marcado', com('lado'), "await tap('[data-lado=\"B\"]');"),
    ('lado, prova começada na v2.36', com('lado', antiga), "await tap('[data-lado=\"B\"]');"),
    ('textos compridos: lado', com('lado', comprida), "await tap('[data-lado=\"B\"]');"),
    ('código sem espaço: lado', com('lado', colada), "await tap('[data-lado=\"A\"]');"),
    ('bancada: o pó, com o que já se cheirou', com('bancada pó', cheirou(0)), PRONTO),
    ('bancada: antes da quebra', com('bancada infusão', cheirou(3.9)), PRONTO + "await tap('#btnAromas');"),
    ('bancada: a quebra, com os cheiros de antes', com('bancada quebra', cheirou(4.1)), PRONTO + "await tap('#btnAromas');"),
    ('bancada: esfriando, com os cheiros de antes', com('bancada aroma', cheirou(7.9)), PRONTO),
    ('bancada: primeira prova', com('bancada aroma', cheirou(8.1)), PRONTO),
    ('bancada: primeira prova, com os cheiros à vista', com('bancada aroma', cheirou(8.1)), PRONTO + "await tap('#btnAromas');"),
    ('bancada: seguir sem a impressão', com('bancada aroma', cheirou(8.1)), PRONTO + "await tap('#btnLivreOk');"),
    ('bancada: seguir sem a impressão de uma xícara', com('bancada aroma', cheirou(8.1)), PRONTO + "setv('#livre0','caramelo'); await tap('#btnLivreOk');"),
    ('bancada: sem relógio', com('bancada pó', sem_relogio), PRONTO),
    ('bancada: outro método', com('bancada pó', sem_crosta), PRONTO + "await tap('#btnDescAgua');"),
    ('textos compridos: bancada', com('livre', cheirou(8.1, comprida)), PRONTO + "await tap('#btnAromas');"),
    ('ficha, quase fria', com('passo3', comprida), PRONTO + "const b=aVista('[data-frio=\"fria\"]'); if(b) await tap(b);"),
    ('relatório, janela trocar os lados', com('relatório A/B fechado'), ABRE + "await tap('#rIdent [data-act=\"ident-corrigir\"]');"),
    ('relatório, prova da v2.36 a conferir', com('relatório A/B fechado', a_conferir), ABRE + 'scrollTo(0,0);'),
    ('relatório sem identificar as xícaras', com('relatório A/B fechado', indeterminada), ABRE + 'scrollTo(0,0);'),
    ('textos compridos: relatório sem identificar as xícaras', com('relatório A/B fechado', lambda ss: (comprida(ss), indeterminada(ss))), ABRE + "const b=document.querySelector('#rIdent [data-act=\"ident-saber\"]')||btn(/^Já sei/); if(b){ await tap(b); }"),
    ('histórico com prova a conferir', com('relatório A/B fechado', a_conferir), HIST + ABRE),
    ('início com prova a conferir', com('relatório A/B fechado', a_conferir, inicio=True), ''),
    ('relatório, outra versão', com('relatório A/B fechado', outra_regra), ''),
    ('relatório, notas quase iguais', com('relatório A/B fechado', notas_juntas), ABRE + 'scrollTo(0,0);'),
    ('relatório, preparo destoou', com('relatório A/B fechado'), "document.querySelectorAll('#app details').forEach(d=>d.open=true); await tap('#pDestoou'); await w(500); scrollTo(0,0);"),
    ('relatório, ficha em andamento', com('relatório A/B fechado'), "await tap('[data-act=\"add-ficha-rel\"]'); document.querySelector('#fOutroAval').value='Carla'; await tap('[data-act=\"outra-ficha\"]'); await tap('[data-act=\"desc-ver-mapa\"]'); await tap('[data-act=\"desc-montado\"]'); await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); await tap('[data-act=\"abrir\"]');"),
    ('outra aba gravou', com('relatório A/B fechado'), "localStorage.setItem('%s', localStorage.getItem('%s').replace('OCR 349','OCR 348')); const f=document.querySelector('[data-bind=\"proximo.criterio\"]'); f.value+=' x'; f.dispatchEvent(new Event('change',{bubbles:true})); await w(600); scrollTo(0,0);" % (rodar.CHAVE, rodar.CHAVE)),
    ('janela restaurar recusado', vazio, "await tap('[data-act=\"historico\"]'); const i=document.querySelector('#fileRestaurar'), d=new DataTransfer(); d.items.add(new File(['{\"x\":1}'],'b.json')); i.files=d.files; i.dispatchEvent(new Event('change',{bubbles:true})); await w(300);"),
    ('textos compridos: início', com('passo1', comprida, inicio=True), ''),
    ('textos compridos: histórico', com('relatório A/B fechado', comprida), HIST + ABRE),
    ('textos compridos: configuração repetida', com('relatório A/B fechado', comprida, inicio=True), NOVA + ABRE),
    ('textos compridos: quem preenche', com('prep', comprida), ''),
    ('textos compridos: montagem', com('mapa', comprida), "const v=document.querySelector('[data-act=\"desc-ver-mapa\"]'); if(v) await tap(v);"),
    ('textos compridos: entrega', com('passo1', comprida), ''),
    ('nome sem espaço: entrega', com('passo1', colada), ''),
    ('nome sem espaço: rodada registrada', com('tri registrada', colada), ABRE),
    ('ficha com nota 10 em tudo', com('passo1', nota_dez), PRONTO),
    ('código sem espaço: início', com('passo1', colada, inicio=True), ''),
    ('código sem espaço: histórico', com('relatório A/B fechado', colada), HIST + ABRE),
    ('código sem espaço: configuração repetida', com('relatório A/B fechado', colada, inicio=True), NOVA + ABRE),
    ('código sem espaço: montagem', com('mapa', colada), "const v=document.querySelector('[data-act=\"desc-ver-mapa\"]'); if(v) await tap(v);"),
    ('código sem espaço: triângulo, montagem', com('tri mapa', colada), "const v=document.querySelector('[data-act=\"ver-mapa\"]'); if(v) await tap(v);"),
    ('nome sem espaço: relatório', com('relatório A/B fechado', colada), ABRE + 'scrollTo(0,0);'),
    ('código numa palavra só: relatório', com('relatório A/B fechado', corrida), ABRE + 'scrollTo(0,0);'),
    ('código numa palavra só: triângulo, relatório', com('demonstração aberta', corrida), ABRE + 'scrollTo(0,0);'),
    ('código numa palavra só: triângulo, montagem', com('tri mapa', corrida), "const v=document.querySelector('[data-act=\"ver-mapa\"]'); if(v) await tap(v);"),
    ('código numa palavra só: histórico', com('relatório A/B fechado', corrida), HIST + ABRE),
    ('textos compridos: descritores', com('passo3', comprida), PRONTO),
    ('textos compridos: sinais', com('passo4', comprida), PRONTO),
    ('textos compridos: rodada registrada', com('tri registrada', comprida), ABRE),
    ('textos compridos: triângulo, montagem', com('tri mapa', comprida), ''),
    ('relatório, textos compridos', com('relatório A/B fechado', comprida), ''),
    ('relatório aberto, textos compridos', com('relatório A/B fechado', comprida), ABRE + 'scrollTo(0,0);'),
    ('relatório aberto, eixos só numa das xícaras', com('relatório A/B fechado', so_numa), ABRE + 'scrollTo(0,0);'),
    ('triângulo, relatório com textos compridos', com('demonstração aberta', comprida), ABRE + 'scrollTo(0,0);'),
    ('pares: janela de prova', com('par prova', agua_par(9)), PROVAR + "await tap('.cup');"),
    ('pares: fora da janela', com('par prova', agua_par(15)), PROVAR),
    ('pares: atributo escrito, configuração', vazio, NOVA + "await tap('[data-mod=\"dir\"]'); await tap('[data-atributo=\"outro\"]'); setv('#fAlvoTermo','gosto de papel molhado no fim, já morna'); document.querySelector('#fAlvoTermo').dispatchEvent(new Event('change',{bubbles:true})); await tap('[data-alvodir=\"menos\"]'); await tap('[data-parset]'); document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(260);"),
    ('pares: atributo escrito, prova', com('par prova', atributo), PROVAR),
    ('pares: notas dadas', com('par prova', atributo), PROVAR + "await tap('.cup'); document.querySelectorAll('#parNotas [data-axis]').forEach((e,i)=>{ e.value=[10,0][i]; e.dispatchEvent(new Event('input',{bubbles:true})); }); await w(100);"),
    ('pares: preferência, configuração', vazio, NOVA + "await tap('[data-mod=\"dir\"]'); await tap('[data-pergunta=\"gosto\"]'); await tap('[data-uso=\"espresso\"]'); await tap('[data-parset]'); document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(260);"),
    ('pares: preferência, prova', com('par prova', preferencia), PROVAR + "await tap('.cup'); await w(100);"),
    ('pares: preferência, relatório', com('relatório em pares fechado', preferencia), ABRE + 'scrollTo(0,0);'),
    ('retrogosto com goles e sensações', com('passo2', gole_dado), PRONTO + "await tap('#btnRetro'); await w(260);"),
    ('pares: já provou uma mesa hoje', com('par descanso'), ''),
    ('pares: janela refazer a mesa', com('par fundos'), "await tap('#btnRefazer');"),
    ('pares: janela invalidar', com('par guardadas'), ABRE + "await tap('#btnInvalidar');"),
    ('pares: janela interromper', com('par guardadas'), ABRE + "await tap('#btnInterromper');"),
    ('pares: janela revelar', com('par fim'), "await tap('#btnRevelar');"),
    ('textos compridos: pares, quem faz o quê', com('par mesa', comprida), ABRE),
    ('textos compridos: pares, montagem', com('par mapa', comprida), MAPA),
    ('textos compridos: pares, montagem sozinho', com('par mapa sozinho', comprida), MAPA),
    ('textos compridos: pares, entrega', com('par entrega', comprida), ''),
    ('textos compridos: pares, prova', com('par prova', comprida), PROVAR),
    ('textos compridos: pares, relatório', com('relatório em pares fechado', comprida), ABRE + 'scrollTo(0,0);'),
    ('nome sem espaço: pares, quem faz o quê', com('par mesa', colada), ''),
    ('código sem espaço: pares, montagem', com('par mapa', colada), MAPA),
    ('código numa palavra só: pares, montagem', com('par mapa', corrida), MAPA),
    ('código numa palavra só: pares, relatório', com('relatório em pares fechado', corrida), ABRE + 'scrollTo(0,0);'),
    ('treino com história', VIVIDO, "await tap('[data-act=\"home\"]'); await tap('#btnTreino');" + ABRE + 'scrollTo(0,0);'),
    ('treino, nada para hoje', treinado((0, 'fim', FIM, None)), "await tap('#btnTreino');"),
    ('treino, os nomes mais compridos', VIVIDO, "await tap('[data-act=\"home\"]'); await tap('#btnTreino'); await tap('[data-id^=\"par:\"]'); await tap('#btnTreinoVirar');"),
    ('treino, os nomes mais compridos trocados', VIVIDO, "await tap('[data-act=\"home\"]'); await tap('#btnTreino'); await tap('[data-id^=\"par:\"]'); await tap('#btnTreinoVirar'); await tap('[data-trlugar=\"0:1\"]'); await tap('#btnTreinoOk');"),
    ('treino, chocolates na mesa', vazio, "await tap('#btnTreino'); await tap('[data-id=\"cacau\"]'); await tap('#btnTreinoVirar');"),
    ('treino só para cheirar', vazio, "await tap('#btnTreino'); await tap('[data-id=\"queima\"]');"),
    ('treino só leitura', lambda b: {rodar.CHAVE: json.dumps({'schema': 9, 'sessoes': []})}, "await tap('#btnTreino'); await tap('#btnTreinar'); await tap('#btnTreinoVirar'); await tap('[data-trlugar=\"0:2\"]'); await tap('#btnTreinoOk');"),
    ('início, prova para hoje', marcadas((0, torradas(7, 7)), (6, torradas(1, 1)), (10, semlog, pares)), ''),
    ('início, prova que passou do dia', marcadas((-3, torradas(10, 9)), (1, torradas(0, 0), triade)), ''),
    ('início, provas com nomes compridos', marcadas((0, prolixa), (5, prolixa), (200, prolixa)), ''),
    ('configuração de uma prova marcada', marcadas((4, torradas(3, 3))), "await tap('[data-act=\"plano\"]');" + ABRE),
    ('configuração da prova de hoje', marcadas((0, torradas(9, 6))), "await tap('#btnPlano');"),
    ('configuração da prova de hoje, nomes compridos', marcadas((0, prolixa)), "await tap('#btnPlano');"),
    ('início, à espera da torra', esperando((ideia, por_torrar), (semlog,)), ''),
    ('início, à espera, com uma prova hoje e nomes compridos', lambda b: {rodar.CHAVE: json.dumps({**json.loads(esperando((prolixa,), (prolixa, por_torrar))(b)[rodar.CHAVE]), 'planos': json.loads(marcadas((0, torradas(7, 7)))(b)[rodar.CHAVE])['planos']})}, ''),
    ('configuração à espera da torra', esperando((ideia, por_torrar)), "await tap('[data-act=\"plano\"]');" + ABRE),
    ('configuração à espera de um dia', esperando((ideia, torradas(3, 1))), "await tap('[data-act=\"plano\"]');"),
    ('configuração com hipótese', rascunho(torradas(7, 7), ideia), "document.querySelector('[data-key=\"setup-prev\"]').scrollIntoView();" ),
    ('configuração que continua a hipótese', rascunho(torradas(7, 7), continua), "document.querySelector('[data-key=\"setup-prev\"]').scrollIntoView();"),
    ('configuração que continua a hipótese em pares', rascunho(torradas(7, 7), continua, pares), "document.querySelector('#alvoPergunta').scrollIntoView({block:'center'});"),
    ('configuração com a hipótese mudada', rascunho(torradas(7, 7), outra_ideia), "document.querySelector('[data-key=\"setup-prev\"]').scrollIntoView();"),
    ('configuração com a hipótese inteira e texto comprido', rascunho(torradas(7, 7), ideia_enorme), "document.querySelector('[data-key=\"setup-prev\"]').scrollIntoView();"),
    ('configuração, ainda vai torrar', vazio, NOVA + "setv('#fA','OCR 371'); setv('#fMudancas','segurar menos o fim'); document.querySelector('#planoLido').scrollIntoView({block:'center'}); await w(60);"),
    ('janela do dia de quem está à espera', esperando((ideia, torradas(3, 1))), "await tap('[data-act=\"plano\"]');" + DIA),
    ('janela guardar até a torra', vazio, NOVA + "setv('#fA','OCR 371'); await tap('.cab [data-act=\"home\"]'); await w(100);"),
    ('aviso de configuração descartada', esperando((ideia, por_torrar), (semlog,)), "await tap('[data-act=\"plano\"]'); await tap('[data-act=\"desmarcar\"]'); await w(100);"),
    ('relatório hipótese, uma prova', provas((3, True, 'OCR 802')), ULTIMA),
    ('relatório hipótese, com a próxima à espera e nomes compridos', com_a_proxima, ULTIMA),
    ('relatório hipótese sustentada', provas(*TODAS_DE_NOVO), ULTIMA),
    ('relatório hipótese contradita', provas((-3, False, 'OCR 802')), ULTIMA),
    ('relatório hipótese inconclusiva', provas((0, False, 'OCR 802')), ULTIMA),
    ('relatório hipótese inteira e texto comprido', provas((3, True, 'OCR 802 Bourbon amarelo com gás depois do 1C'), (-2, True, 'OCR 803'), espera={k: ('mais', 'menos', 'igual')[i % 3] for i, k in enumerate(('acidez', 'docura', 'corpo', 'finalizacao', 'complexidade', 'limpeza', 'amargor', 'secura'))}, txt=('caramelo/rapadura_queimada ' * 30)[:600]), ULTIMA),
    ('histórico com hipóteses', provas(*TODAS_DE_NOVO, muda=alheias), HIST + ABRE),
    ('relatório tempo acima da meta', medidas(LENTA), ULTIMA + "document.querySelector('#rTempo').scrollIntoView({block:'center'});"),
    ('relatório tempo em dois pares, com pausa', medidas(DOIS_PARES), ULTIMA + "document.querySelector('#rTempo').scrollIntoView({block:'center'});"),
    ('janela da pausa', medidas(LENTA), ULTIMA + "await tap('#btnPausa'); await w(100);"),
    ('janela da pausa com erro, para mudar', medidas(DOIS_PARES), ULTIMA + "await tap('#btnPausa'); setv('#fPausa','999'); await tap('#btnPausaOk'); window.rolei=1;"),
    ('histórico com o tempo da bancada', medidas(LENTA, DOIS_PARES, *CURTAS), HIST + ABRE + "document.querySelector('#histTempo').scrollIntoView();"),
    ('configuração com o costume da bancada', medidas(LENTA, DOIS_PARES, *CURTAS), NOVA + ABRE),
    ('janela como montar', com('mapa'), "const v=document.querySelector('[data-act=\"desc-ver-mapa\"]'); if(v) await tap(v); await tap('#btnComo'); await w(100);"),
    ('configuração, plano em pares', rascunho(torradas(7, 7), pares), ''),
    ('configuração, plano com triângulo', rascunho(torradas(7, 7), triade), ''),
    ('janela do dia da prova', rascunho(torradas(1, 1)), DIA + "await tap(document.querySelectorAll('[data-dia]')[6]);"),
    ('janela do dia, descansos diferentes', rascunho(torradas(12, 1)), DIA + "await tap(document.querySelectorAll('[data-dia]')[12]);"),
    ('janela do dia sem data de torra', rascunho(semlog), DIA),
    ('janela do dia, data que já passou', rascunho(torradas(1, 1)), DIA + "setv('#fDia','2020-01-01'); await w(60);"),
    ('janela descartar ou marcar', rascunho(torradas(1, 1)), "await tap('.cab [data-act=\"home\"]'); await w(100);"),
    ('aviso de prova desmarcada', marcadas((4, torradas(3, 3)), (9, semlog)), "await tap('[data-act=\"plano\"]'); await tap('[data-act=\"desmarcar\"]'); await w(100);"),
    ('histórico só com provas marcadas', marcadas((2, torradas(3, 3))), HIST),
    ('janela restaurar com prova marcada', marcadas((2, torradas(3, 3))), "const s=JSON.parse(localStorage.getItem('triangulo_ocr_v3')); s.planos[0].id='outra'; await tap('[data-act=\"historico\"]'); const i=document.querySelector('#fileRestaurar'), d=new DataTransfer(); d.items.add(new File([JSON.stringify(s)],'b.json')); i.files=d.files; i.dispatchEvent(new Event('change',{bubbles:true})); await w(300);"),
    ('janela de preferências', vazio, "await tap('[data-act=\"preferencias\"]'); await w(100);"),
    ('início com treino para hoje', VIVIDO, "await tap('[data-act=\"home\"]');"),
    ('janela restaurar só o treino', vazio, "await tap('[data-act=\"historico\"]'); const i=document.querySelector('#fileRestaurar'), d=new DataTransfer(); d.items.add(new File([JSON.stringify({schema:3,sessoes:[],treino:[{t:Date.now(),id:'fim',quis:['Secura','Amargor','Acidez'],era:['Secura','Amargor','Acidez']}]})],'b.json')); i.files=d.files; i.dispatchEvent(new Event('change',{bubbles:true})); await w(300);"),
    ('configuração com os registros do painel', vazio, NOVA + "await put(['OCR 372.alog','registros_painel/OCR_371_25-12-2026-1.md','OCR 371.alog','registros_painel/OCR_372_25-12-2026-1.md'],'A'); await tap('#alogAplicar'); await w(200); await tap('#alogAplicar'); await w(200);" + ABRE),
    ('prévia com o registro do painel', vazio, NOVA + "await put(['registros_painel/OCR_371_25-12-2026-1.md','OCR 371.alog'],'A');"),
    ('prévia sem o registro', vazio, NOVA + "await put('OCR 371.alog','A');"),
    ('registro de outra torra', vazio, NOVA + "await put('OCR 371.alog','A'); await put('registros_painel/OCR_372_25-12-2026-1.md','A');"),
    ('série aberta na v1', lambda b: json.loads(rodar.ler('legado_v1.json')), "await tap(document.querySelector('[data-act=\"retomar\"]'));"),
    ('janela encerrar a v1', lambda b: json.loads(rodar.ler('legado_v1.json')), "await tap(document.querySelector('[data-act=\"retomar\"]')); await tap('[data-act=\"legado-encerrar\"]');"),
]

async def tipos_de_conclusao(nav, url, geradas_json, pagina):
    """uma sessão de cada ramo de decisão, para abrir o relatório de cada um"""
    async with rodar.Tela(nav, url, 768, 1024) as t:
        await t.guarda(geradas_json); await t.abre(pagina); vistos = {}
        for s in (await t.store())['sessoes']:
            c = s.get('conclusao') or {}; vistos.setdefault(c.get('chave', '?').split('|')[0], s)
        return vistos

async def preparar(nav, url, logs, pagina='/index.html', gerar=None):
    gerar = gerar or (lambda n, *x: rodar.gerar_sessoes(logs, n, *x)); g = gerar(60)
    c, tipos, pares = await asyncio.gather(cenas(nav, url, pagina), tipos_de_conclusao(nav, url, g, pagina), tipos_de_conclusao(nav, url, gerar(30, 'pares'), pagina))
    return {'cenas': c, 'geradas': g, 'tipos': {**tipos, **pares}}

async def estados(nav, url, l, a, base, pagina='/index.html', foto=None, sem=None, so=None, abas=4, fonte=None, prefs=None):
    """Audita (e, com foto, fotografa) cada estado numa largura. Devolve as linhas de resultado, na ordem da lista.
    As abas são reaproveitadas: cada estado limpa o armazenamento e reabre o app, o que custa bem menos do que abrir um contexto por estado."""
    sem = sem or asyncio.Semaphore(abas); lista = list(ESTADOS)
    for ramo, s in base['tipos'].items():
        lista.append(('relatório ' + ramo, lambda b, s=s: {rodar.CHAVE: json.dumps({'schema': 3, 'sessoes': [s]}), UI: json.dumps({'cur': s['id'], 'view': 'relatorio'})}, HIST + "await tap('[data-act=\"abrir\"]');"))
    if so: lista = [x for x in lista if any(p in x[0] for p in so)]
    fila = list(enumerate(lista)); fora = {}
    async def um(t, i, nome, arm, js):
        t.erros.clear()
        try:
            await t.pg.goto(url + '/icon.svg'); await t.js("o=>{localStorage.clear(); for(const k in o) localStorage.setItem(k,o[k]);}", arm(base)); await t.abre(pagina)
            if js: await t.js('async()=>{' + js + '}')
            r = await t.js("async n=>{ await Promise.all(document.getAnimations().map(x=>x.finished.catch(()=>0))); return audit(n); }", nome)
            if re.match(r'(pares: )?janela ', nome) and not re.search('janela de prova|fora da janela', nome) and not await t.js("!!document.querySelector('.modal')"): r = nome + ': a janela não abriu'
            if foto: await foto(t, i, nome)
            if nome.startswith('relatório '): r2 = await t.js("async n=>{ document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(260); return audit(n+' aberto'); }", nome); r = r if r2.endswith(': ok') else r2
        except Exception as e: r = nome + ': ' + str(e).split('\n')[0][:200]
        return r + (' · console: ' + str(t.erros[:2]) if t.erros else '')
    async def aba():
        async with sem:
            async with (rodar.com_prefs(prefs) if prefs else rodar.Tela)(nav, url, l, a) as t:
                t.fonte = fonte or t.fonte
                while fila: i, x = fila.pop(0); fora[i] = await um(t, i, *x)
    await asyncio.gather(*[aba() for _ in range(abas)]); return [fora[i] for i in sorted(fora)]

async def principal(logs, saida, tams, pagina, so):
    t0 = time.time()
    rodar.Servidor.logs = logs; srv = rodar.Fila(('127.0.0.1', 0), functools.partial(rodar.Servidor, directory=str(rodar.RAIZ))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    import fotos
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel='msedge'); url = 'http://127.0.0.1:%d' % srv.server_address[1]; base = await preparar(nav, url, logs, pagina); sem = asyncio.Semaphore(12); t1 = time.time(); abas = max(2, 12 // len(tams))
        async def tam(t):
            l, a = map(int, t.split('x')); pasta = pathlib.Path(saida) / t; pasta.mkdir(parents=True, exist_ok=True)
            async def foto(tl, i, nome): await tl.pg.screenshot(path=str(pasta / ('%02d_%s.png' % (i + 1, fotos.nome_arq(nome)))))
            rs = await estados(nav, url, l, a, base, pagina, foto, sem, so, abas); ruins = [r for r in rs if not r.endswith(': ok')]
            print('%s: %d estados, %d ok' % (t, len(rs), len(rs) - len(ruins))); [print('   ' + r) for r in ruins]
        await asyncio.gather(*[tam(t) for t in tams]); print('preparo %.0f s, telas %.0f s' % (t1 - t0, time.time() - t1)); rodar.encerra()

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); a = sys.argv[1:]; pagina = '/index.html'; so = None
    if '--pagina' in a: i = a.index('--pagina'); pagina = '/' + a[i + 1]; del a[i:i + 2]
    for op in ('tema', 'letra'):
        if '--' + op in a: i = a.index('--' + op); rodar.Tela.prefs = {**(rodar.Tela.prefs or {}), op: a[i + 1]}; del a[i:i + 2]
    if '--fonte' in a: i = a.index('--fonte'); rodar.Tela.fonte = int(a[i + 1]); del a[i:i + 2]
    if '--so' in a: i = a.index('--so'); so = a[i + 1].split('|'); del a[i:i + 2]
    asyncio.run(principal(a[0], a[1], a[2:], pagina, so))
