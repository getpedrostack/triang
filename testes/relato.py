"""O que se anotou na prova chega ao relatório e às exportações, na xícara certa.

relato: em sessões geradas com tudo o que o guia grava (testes/app.js), cada descritor e cada retrogosto é contado de novo aqui, a partir do que está no aparelho, e comparado com a tabela
do relatório, a primeira tela, o resumo, o CSV, a nota .md, o JSON e o Histórico (com a busca); uma sessão feita do começo ao fim; o que o retrogosto e os descritores levam às hipóteses;
a ordem das torras; a descrição para o cliente, refeita à parte em cada sessão, editada, copiada e guardada; e um backup com esses campos estragados.
"""
import asyncio, csv, io, json, os, re, statistics, unicodedata
from toques import PREPARA
from guia import PASSO3, TOCA

def chave(x): return re.sub(r'[^a-z0-9]+', ' ', ''.join(c for c in unicodedata.normalize('NFD', x.lower()) if not unicodedata.combining(c))).strip()
EVO = {'aumentou': 'mais forte', 'permaneceu': 'igual', 'diminuiu': 'mais fraca', 'sumiu': 'sumiu', 'piorou': 'piorou'}; AGR = {'agrada': 'agrada', 'neutro': 'tanto faz', 'incomoda': 'incomoda'}
LIMPA = ['sujo', 'meio sujo', 'quase limpo', 'limpo']; AJUDA = ('lista', 'guia', 'conferida')
def valem(s): return [f for f in s['desc']['fichas'] if f.get('travada') and not f.get('ladoPendente')]
def conta(s):
    """os descritores de cada xícara, contados de novo: {palavra: {A: [...], B: [...], naoA: n, naoB: n}}"""
    d = {}
    for f in valem(s):
        meus = set()
        for x in f['descritores']:
            k = chave(x['termo']); meus.add(k); d.setdefault(k, {'nome': x['termo'], 'A': [], 'B': [], 'naoA': 0, 'naoB': 0})[f['alocacao'][x['pos']]].append(x)
        for p, o in (f.get('conferidas') or {}).items():
            for k in o:
                if k in meus: d[k]['nao' + f['alocacao'][int(p)]] += 1
    return d
def retros(s):
    out = []
    for f in valem(s):
        if f.get('retrogosto'): out.append((f['avaliador'], {f['alocacao'][int(p)]: r for p, r in f['retrogosto'].items()}))
    return out
seg = lambda r: statistics.median(r['tempos']) if r.get('tempos') else None
arred = lambda v: int(v + .5)
# desde a v2.33: em que segundo cada sensação apareceu (o do meio entre os goles em que foi tocada), na ordem em que apareceram, e se agrada no começo e no fim do mesmo gole
GOSTO = {'agrada': 'agradando', 'neutro': 'neutro', 'incomoda': 'incomodando'}; GRAU = ['incomoda', 'neutro', 'agrada']
def ondas(r):
    l = [(x, [q[x] for q in r.get('quando', []) if x in q]) for x in r.get('fica', [])]; return sorted([(x, statistics.median(v) if v else None) for x, v in l], key=lambda y: (y[1] is None, y[1] or 0))
fica = lambda r: ', '.join(x + ('' if v is None else ' (%d s)' % arred(v)) for x, v in ondas(r))
def caminho(r):
    c, f = r.get('comeco'), r.get('fim')
    if c and f: return AGR[f] + ' do começo ao fim' if c == f else 'começa %s e termina %s' % (GOSTO[c], GOSTO[f])
    return AGR[c] + ' no começo' if c else AGR[f] + ' no fim' if f else AGR.get(r.get('agrado'), '')

# desde a v2.33: a descrição para o cliente, refeita aqui. Só a palavra dita sem ajuda e sem dúvida, que não incomoda, de família que se procura num café ou que agrada; a provável, se repetida
VENDE = ('Frutado', 'Floral', 'Castanhas', 'Chocolate e cacau', 'Doce e caramelo', 'Especiarias'); junta = lambda l: ', '.join(l[:-1]) + ' e ' + l[-1] if len(l) > 1 else ''.join(l)
livre = lambda m: m.get('origem') not in AJUDA and m.get('certeza') != 'dúvida' and m.get('agrado') != 'incomoda'
def vezes(s, L, k, todas):
    """em quantas outras sessões reais e reveladas da mesma torra alguém disse a mesma palavra sozinho e sem dúvida"""
    return sum(any(livre(m) for m in conta(o).get(k, {X: []})[X]) for o in todas if o['id'] != s['id'] and not o.get('demo') and o['desc'].get('revelada') for X in 'AB' if o['par'][X]['ocr'] == s['par'][L]['ocr'])
def cliente(s, L, todas, bib):
    """bib: palavra escrita → [nome, família] da biblioteca, ou None"""
    peso = lambda l: 10 * len(l) + max({'forte': 3, 'média': 2, 'leve': 1}.get(m.get('intensidade'), 0) for m in l) - 5 * all(m.get('certeza') == 'dúvida' for m in l)
    boas = []
    for k, v in conta(s).items():
        l = v[L]; meus = [m for m in l if livre(m)]; nome, fam = bib.get(v['nome']) or [v['nome'], (v['A'] + v['B'])[0].get('familia')]
        if not meus or v['nao' + L] or any(m.get('agrado') == 'incomoda' for m in l) or fam in ('Gostos básicos', 'Sensação na boca'): continue
        if all(m.get('certeza') == 'provável' for m in meus) and len(meus) + vezes(s, L, k, todas) < 2: continue
        if fam in VENDE or any(m.get('agrado') == 'agrada' for m in l): boas.append((-peso(l), nome[0].lower() + nome[1:]))
    boas.sort(key=lambda x: x[0]); fr = ['Notas de ' + junta([n for _, n in boas[:3]])] if boas else []; e = []
    for k, nome, g in (('docura', 'doçura', ('', 'média', 'alta')), ('acidez', 'acidez', ('baixa', 'média', 'alta')), ('corpo', 'corpo', ('leve', 'médio', 'intenso'))):
        v = [c.get('v') if c['estado'] == 'valor' else 0 for f in valem(s) for p in (0, 1) if f['alocacao'][p] == L for c in [f['eixos'][str(p)][k]] if c['estado'] != 'nao_avaliado']; m = sum(v) / len(v) if v else 0; x = g[0 if m < 3.5 else 1 if m < 6.5 else 2]
        if m and x: e.append(nome + ' ' + x)
    r = [o[L] for _, o in retros(s) if L in o]; ruim = any(set(x.get('fica', [])) - {'doçura', 'acidez'} or (x.get('fim') or x.get('agrado')) == 'incomoda' or x.get('limpeza') in (0, 1) for x in r); li = {x['limpeza'] for x in r if x.get('limpeza') is not None}
    q = [] if ruim else ['limpo'] * (li == {3}) + ['doce'] * any('doçura' in x.get('fica', []) for x in r); fr += [junta(e)] * bool(e) + ['retrogosto ' + junta(q)] * bool(q)
    return ' '.join(x[0].upper() + x[1:] + '.' for x in fr)
BIB = "l=>Object.fromEntries(l.map(x=>{ const t=OCRLEX.termo(x); return [x,t?[t.nome,t.familia]:null]; }))"; DESCR = "()=>['A','B'].map(L=>{ const e=document.querySelector('#descr'+L); return e?e.value:null; })"

LE = r"""()=>{ const t=e=>e?e.textContent.replace(/\s+/g,' ').trim():''; document.querySelectorAll('#app details').forEach(d=>d.open=true);
  return { bib:OCRLEX.TERMS.map(t=>OCRLEX.chave(t.nome)), linhas:[...document.querySelectorAll('#rDescr tbody tr')].map(r=>[t(r.cells[0].querySelector('b')),t(r.cells[1]),t(r.cells[2])]), topo:[...document.querySelectorAll('#rXicaras .am-txt')].map(e=>t(e).replace(t(e.querySelector('.rg')),'').trim()), retro:[...document.querySelectorAll('#rXicaras .am-txt')].map(e=>t(e.querySelector('.rg'))), det:t(document.querySelector('#rRetroDet')),
    tela:t(document.querySelector('#app')), alt:t(document.querySelector('#rAlternativas')), rel:t(document.querySelector('#rRelacoes')) }; }"""
ABRE = """async id=>{ await tap('[data-act="home"]'); await tap('[data-act="historico"]'); const m=[...document.querySelectorAll('details[data-mes]')]; m.forEach(d=>d.open=true); if(m.length) await w(60); await tap('[data-act="abrir"][data-id="'+id+'"]'); }"""

def confere(s, d, x=None):
    """o que falta ou sobra no relatório d (LE) e nas exportações x (captura.js) da sessão s"""
    e, f = conta(s), []; n = len(valem(s)); tab = {chave(a): (b, c) for a, b, c in d['linhas']}
    if set(tab) != set(e): f.append('tabela: ' + str(set(tab) ^ set(e)))
    for k, v in e.items():
        for i, L in enumerate('AB'):
            c = tab.get(k, ('', ''))[i]; l = v[L]
            if not l:
                if c != ('procurado e não achado' if v['nao' + L] else 'não anotado'): f.append('%s em %s: «%s»' % (k, L, c))
                continue
            quer = [q for m in l for q in (m.get('intensidade'), m.get('fase'), {'certa': 'certa', 'provável': 'provável', 'dúvida': 'em dúvida'}.get(m.get('certeza')), AGR.get(m.get('agrado')), EVO[m['evolucao']['v']] + ' ao esfriar' if m.get('evolucao') else '') if q]
            if n > 1: quer.append('%d de %d fichas' % (len(l), n))
            if k not in d['bib']: quer += [q for m in l for q in m.get('tracos', [])]   # o que ficou sem nome diz o que se percebeu
            if v['nao' + L]: quer.append('procurado e não achado em %d ficha' % v['nao' + L])
            if all(m.get('origem') in AJUDA for m in l): quer.append('com ajuda')
            elif 'com ajuda' in c and not any(m.get('origem') in AJUDA for m in l): f.append(k + ': ajuda que não houve')
            falta = [q for q in quer if q not in c]
            if falta: f.append('%s em %s: falta %s em «%s»' % (k, L, falta, c))
    for i, L in enumerate('AB'):
        if not e: break
        aqui = {chave(v['nome']) for v in e.values() if v[L]}; t = re.sub(r'^[AB]', '', d['topo'][i]) if d['topo'] else ''; ditos = [chave(y) for y in re.sub(r' \([^)]*\)|\se\smais\s\d+$', '', t).split(', ')] if t and t != 'nenhum descritor' else []
        peso = {chave(v['nome']): (len(v[L]) * 10 + max({'forte': 3, 'média': 2, 'leve': 1}.get(m.get('intensidade'), 0) for m in v[L]) - (5 if all(m.get('certeza') == 'dúvida' for m in v[L]) else 0)) for v in e.values() if v[L]}
        if [peso.get(y, -1) for y in ditos] != sorted(peso.values(), reverse=True)[:3]: f.append('ordem na primeira tela, %s: «%s» × %s' % (L, t, peso))
        if len(ditos) != min(3, len(aqui)) or not set(ditos) <= aqui: f.append('primeira tela, %s: «%s» × %s' % (L, t, sorted(aqui)))
    r = retros(s)
    if bool(r) != any(d['retro']) or bool(r) != bool(d['det']): f.append('retrogosto: %s × %s' % (r, d['retro']))
    for i, L in enumerate('AB' if r else ''):
        q = [o[L] for _, o in r if L in o]; g = [seg(x) for x in q if x.get('tempos')]; t = d['retro'][i].replace('\xa0', ' ')
        if bool(q) != bool(t) or g and '%d s' % arred(statistics.median(g)) not in t: f.append('retrogosto na primeira tela, %s: %s × «%s»' % (L, g, t))
        todos = {(x.get('comeco'), x.get('fim')) for x in q}; muda = next(iter(todos)) if len(todos) == 1 else (None, None); muda = caminho(dict(zip(('comeco', 'fim'), muda))) if None not in muda and muda[0] != muda[1] else ''
        if ('começa ' in t) != bool(muda) or muda not in t: f.append('do começo ao fim na primeira tela, %s: %s × «%s»' % (L, todos, t))
    for av, o in r:
        for L, q in o.items():
            quer = ([str(arred(seg(q))) + ' s'] if q.get('tempos') else []) + ([LIMPA[q['limpeza']]] if q.get('limpeza') is not None else []) + ([fica(q)] if q.get('fica') else []) + ([caminho(q)] if caminho(q) else [])
            f += ['retrogosto de %s em %s: falta %s' % (av, L, y) for y in quer if y not in d['det'].replace('\xa0', ' ')]
    if x is None: return f
    for L in 'AB':
        m = re.search(r'^Descritores em %s \([^)]*\): (.*)$' % L, x['resumo'], re.M); tem = [chave(re.sub(r' \(.*', '', y)) for y in re.split(r' · (?![^(]*\))', m[1])] if m else []
        if sorted(tem) != sorted(k for k, v in e.items() if v[L]): f.append('resumo, %s: %s' % (L, tem))
        dito = {chave(re.sub(r' \(.*', '', y)): y for y in re.split(r' · (?![^(]*\))', m[1])} if m else {}; f += ['resumo, %s em %s: falta o percebido' % (k, L) for k, v in e.items() if k not in d['bib'] for z in v[L] if any(q not in dito.get(k, '') for q in z.get('tracos', []))]
        m = re.search(r'^descritores_%s: (.*)$' % L, x['md'], re.M); tem = [chave(y) for y in json.loads(m[1])] if m else []
        if sorted(tem) != sorted(k for k, v in e.items() if v[L]): f.append('nota .md, %s: %s' % (L, tem))
        # os segundos do retrogosto, na nota .md; e o que se procurou e não se achou, no resumo
        g = [seg(o[L]) for _, o in r if L in o and o[L].get('tempos')]; m = re.search(r'^retrogosto_%s_s: (.*)$' % L, x['md'], re.M)
        if (m and float(m[1])) != (arred(statistics.median(g) * 10) / 10 if g else None): f.append('nota .md, segundos em %s: %s × %s' % (L, m and m[1], g))
        for k in ('comeco', 'fim'):
            q = [o[L].get(k) for _, o in r if L in o]; m = re.search(r'^retrogosto_%s_%s: (.*)$' % (L, k), x['md'], re.M)
            if (m and m[1].strip('"')) != (q[0] if q and len(set(q)) == 1 else None): f.append('nota .md, retrogosto de %s no %s: %s × %s' % (L, k, m and m[1], q))
        m = re.search(r'^Procurados e não achados: (.*)$', x['resumo'], re.M); m = m and re.search(r'(?:^| · )em %s: (.*?)(?= · em B: |$)' % L, m[1]); falta = {chave(v['nome']) for v in e.values() if v['nao' + L] and not v[L]}
        if (set(map(chave, m[1].split(', '))) if m else set()) != falta: f.append('resumo, procurados em %s: %s × %s' % (L, m and m[1], falta))
    # por que escolheu, ou por que não: quem não teve preferência não "escolheu nenhuma"
    pq = [(f2['avaliador'], f2['preferencia']['escolha'] if f2['preferencia']['escolha'] == 'nenhuma' else f2['alocacao'][int(f2['preferencia']['escolha'])], re.sub(r'\s+', ' ', f2['preferencia']['justificativa']).strip()) for f2 in valem(s) if f2['preferencia']['escolha'] is not None and f2['preferencia']['justificativa']]
    for av, k, y in pq:
        if '\nPor que %s (%s): "%s"' % ('não escolheu nenhuma' if k == 'nenhuma' else 'escolheu ' + k, av, y) not in x['resumo']: f.append('resumo, por que %s: %s' % (k, av))
    linhas = list(csv.reader(io.StringIO(x['csv'].lstrip('\ufeff')))); cab = {l[0]: None for l in linhas if l}; reg = {'descritor': [], 'retrogosto': [], 'texto': []}
    for l in linhas:
        if l and l[0] in reg:
            if cab[l[0]] is None: cab[l[0]] = l
            else: reg[l[0]].append(dict(zip(cab[l[0]], l)))
    quer = sorted((L, k, m.get('fase') or '', m.get('intensidade') or '', m.get('certeza') or '', (m.get('evolucao') or {}).get('v', ''), m.get('agrado') or '', m.get('origem') or '', ', '.join(m.get('tracos', []))) for k, v in e.items() for L in 'AB' for m in v[L]) + sorted((L, k) + ('procurado e não achado',) for k, v in e.items() for L in 'AB' for _ in range(v['nao' + L]))
    tem = sorted((l['amostra'], chave(l['termo']), l['momento'], l['intensidade'], l['certeza'], l['ao_esfriar'], l['agrado'], l['origem'], l['caracteristicas']) for l in reg['descritor'] if l['achado'] == 'sim') + sorted((l['amostra'], chave(l['termo']), 'procurado e não achado') for l in reg['descritor'] if l['achado'] == 'nao')
    if quer != tem: f.append('CSV, descritores: %s' % [y for y in quer if y not in tem][:3])
    quer = sorted((av, L, '%g' % seg(q) if q.get('tempos') else '', str(q.get('limpeza', '')), ', '.join(q.get('fica', [])), q.get('agrado', ''), q.get('comeco', ''), q.get('fim', ''), '; '.join('%s %g' % (x, v) for x, v in ondas(q) if v is not None)) for av, o in r for L, q in o.items()); tem = sorted((l['avaliador'], l['amostra'], l['segundos'] and '%g' % float(l['segundos']), l['limpeza_0_3'], l['fica'], l['agrado'], l['no_comeco'], l['no_fim'], l['quando_s']) for l in reg['retrogosto'])
    if quer != tem: f.append('CSV, retrogosto: %s × %s' % (quer[:2], tem[:2]))
    quer = sorted((f2['avaliador'], f2['alocacao'][p], t, f2[c][str(p)].strip()) for f2 in valem(s) for c, t in (('livre', 'impressão livre'), ('esfriar', 'ao esfriar')) for p in (0, 1) if f2[c][str(p)].strip()); tem = sorted((l['avaliador'], l['amostra'], l['quando'], l['texto'].strip()) for l in reg['texto'] if not l['quando'].startswith('por que'))
    if quer != tem: f.append('CSV, textos: %s × %s' % (quer[:2], tem[:2]))
    p1 = sorted((av, '' if k == 'nenhuma' else k, 'por que não escolheu nenhuma' if k == 'nenhuma' else 'por que escolheu', y) for av, k, y in pq); tem = sorted((l['avaliador'], l['amostra'], l['quando'], re.sub(r'\s+', ' ', l['texto']).strip()) for l in reg['texto'] if l['quando'].startswith('por que'))
    if p1 != tem: f.append('CSV, por quê: %s × %s' % (p1[:2], tem[:2]))
    if [y for y in quer if re.sub(r'\s+', ' ', y[3]) not in x['resumo']]: f.append('resumo sem a impressão escrita')
    j = json.loads(x['json']); an = j['analise']
    if sorted(chave(y['nome']) for y in an['notas']) != sorted(e) or bool(an['retrogosto']) != bool(r) or sorted(str(z.get('tracos')) for y in an['notas'] for L in 'AB' for z in y[L]) != sorted(str(z.get('tracos')) for v in e.values() for L in 'AB' for z in v[L]): f.append('JSON')
    return f


async def relato(nav, url, Tela, gerado, captura):
    async def geradas():
        """sessões geradas: a tabela, a primeira tela, o resumo, o CSV, a nota .md, o JSON e o histórico dizem o que está gravado"""
        o = json.loads(gerado); ss = {s['id']: s for s in o['sessoes']}; x = await captura(nav, url, '/index.html', gerado)
        async with Tela(nav, url, 768, 1024) as t:
            await t.guarda(gerado); await t.abre(); ruins = []; venda = []; bib = await t.js(BIB, sorted({m['termo'] for s in ss.values() for f in valem(s) for m in f['descritores']})); textos = repete = 0
            for i, s in ss.items():
                await t.js(ABRE, i); d = await t.js(LE); ruins += [i + ': ' + y for y in confere(s, d, x['sess'][i])]
                for k, v in conta(s).items():   # o que se repete noutra sessão da mesma torra é dito na tabela
                    for j, L in enumerate('AB'):
                        c = next((l[j + 1] for l in d['linhas'] if chave(l[0]) == chave((bib.get(v['nome']) or [v['nome']])[0])), ''); q = vezes(s, L, k, list(ss.values())) if v[L] else 0; repete += q > 0
                        if re.findall(r'também em (\d+) outras? sess', c.replace('\xa0', ' ')) != ([str(q)] if q else []): ruins.append('%s: %s em %s repete em %d: «%s»' % (i, k, L, q, c))
                quer = [cliente(s, L, list(ss.values()), bib) if valem(s) else None for L in 'AB']; tem = await t.js(DESCR); textos += sum(map(bool, quer))
                a = json.loads(x['sess'][i]['json'])['analise'].get('descricao'); md = [y for y in x['sess'][i]['md'].split('\n') if re.match(r'- (?:%s): ' % '|'.join(re.escape(s['par'][L]['ocr']) for L in 'AB'), y)]
                if tem != quer or (a and [a[L]['texto'] for L in 'AB']) != (quer if quer[0] is not None else None) or md != ['- %s: %s' % (s['par'][L]['ocr'], q) for L, q in zip('AB', quer) if q]: venda.append([i, quer, tem, a, md])
            t.ok('a tabela diz o que se repete noutra sessão da mesma torra (%d casos)' % repete, repete > 3, repete)
            t.ok('a descrição para o cliente só diz o que a ficha sustenta, na tela, no JSON e na nota (%d textos)' % textos, textos > 9 and not venda, venda[:2] or textos)
            n = [sum(bool(conta(s)) for s in ss.values()), sum(bool(retros(s)) for s in ss.values()), sum(1 for s in ss.values() for v in conta(s).values() if v['naoA'] or v['naoB'])]
            t.ok('%d sessões, %d com descritores, %d com retrogosto, %d procurados e não achados: tudo na xícara certa' % (len(ss), *n), not ruins and min(n) > 3, ruins[:6] or n)
            linhas = list(csv.DictReader(io.StringIO(x['csvHistorico'].lstrip('\ufeff'))))
            quer = {str([sorted(chave(v['nome']) for v in conta(s).values() if v[L]) for L in 'AB']) for s in ss.values()}; tem = {str([sorted(chave(y) for y in l['descritores_' + L].split(', ') if y) for L in 'AB']) for l in linhas}
            t.ok('o CSV do histórico leva os descritores de A e de B', quer == tem, sorted(quer ^ tem)[:3])
            med = lambda s, L: (lambda g: '%g' % (arred(statistics.median(g) * 10) / 10) if g else '')([seg(o[L]) for _, o in retros(s) if L in o and o[L].get('tempos')])
            quer = sorted((med(s, 'A'), med(s, 'B')) for s in ss.values()); tem = sorted(tuple('%g' % float(l['retrogosto_%s_s' % L]) if l['retrogosto_%s_s' % L] else '' for L in 'AB') for l in linhas); t.ok('e os segundos do retrogosto', quer == tem and any(a for a, _ in quer), [quer[:4], tem[:4]])
            um = lambda s, L, k: (lambda q: q[0] or '' if q and len(set(q)) == 1 else '')([o[L].get(k) for _, o in retros(s) if L in o]); cab = ['retrogosto_%s_%s' % (L, k) for k in ('comeco', 'fim') for L in 'AB']; quer = sorted(tuple(um(s, L, k) for k in ('comeco', 'fim') for L in 'AB') for s in ss.values()); tem = sorted(tuple(l.get(c, '?') for c in cab) for l in linhas)
            t.ok('e se agrada no começo e no fim', quer == tem and any(any(x) for x in quer), [quer[-3:], tem[-3:]])
            # entre sessões: em quantas xícaras o fim agradou menos que o começo, café por café. Demonstração e o que não foi revelado ficam de fora
            v = [(s['par'][L]['ocr'], o[L]) for s in ss.values() for _, o in retros(s) for L in o if o[L].get('comeco') and o[L].get('fim')]; pior = [(c, q) for c, q in v if GRAU.index(q['fim']) < GRAU.index(q['comeco'])]
            d = await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); await tap('[data-act=\"demo\"]'); await w(200); await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); const e=document.querySelector('details[data-key=\"hist-fim\"]'); if(!e) return null; e.open=true; return { txt:e.textContent.replace(/\\s+/g,' '), cafes:[...e.querySelectorAll('.aprend')].map(x=>[x.querySelector('h3').textContent,[...x.querySelectorAll('.cafe-fim')].map(y=>y.textContent)]) }; }")
            cafes = sorted({c for c, _ in pior}, key=lambda c: (-sum(1 for y, _ in pior if y == c), c)); quer = [['%s: %d de %d' % (c, sum(1 for y, _ in pior if y == c), sum(1 for y, _ in v if y == c)), sorted(caminho(q) + ('; ' + fica(q) if q.get('fica') else '') for y, q in pior if y == c)] for c in cafes]
            tem = d and [[h.replace('\xa0', ' '), sorted(re.sub(r'^[^:]*: |\.$', '', y.replace('\xa0', ' ')) for y in l)] for h, l in d['cafes']]; t.ok('o Histórico diz em quantas xícaras o fim agradou menos que o começo, café por café (%d de %d)' % (len(pior), len(v)), d and pior and '%d de %d' % (len(pior), len(v)) in d['txt'].replace('\xa0', ' ') and tem == quer, [tem and tem[:1], quer[:1], d and d['txt'][:200]])
            # a busca acha pela palavra, e só nas sessões reveladas
            alvo = next(v['nome'] for s in ss.values() for v in conta(s).values() if len(v['nome']) > 5 and v['nome'].isalpha()); com = {i for i, s in ss.items() if chave(alvo) in ' '.join(conta(s))}; aberta = json.loads(json.dumps(next(iter(ss.values())))); aberta.update(id='aberta', status='desc', criadaEm=o['sessoes'][-1]['criadaEm'] + 1); aberta['desc']['revelada'] = False; [aberta['desc']['fichas'].append(f) for f in ([] if aberta['desc']['fichas'] else valem(next(s for s in ss.values() if valem(s))))]
            aberta['desc']['fichas'][0]['descritores'] = [{'pos': 0, 'termo': alvo, 'familia': None, 'fase': '', 'intensidade': ''}]; aberta.pop('conclusao', None); await t.guarda(json.dumps({'schema': 3, 'sessoes': o['sessoes'] + [aberta]})); await t.abre()
            r = await t.js("""async q=>{ if(document.querySelector('[data-act="home"]')) await tap('[data-act="home"]'); await tap('[data-act="historico"]'); setv('#histBusca',q); await w(120); return [...document.querySelectorAll('.hist-item')].filter(e=>!e.hidden&&e.checkVisibility()).map(e=>[e.querySelector('[data-id]').dataset.id,e.textContent]); }""", alvo)
            t.ok('a busca do Histórico acha a sessão pelo descritor, sem entregar a que não foi revelada', {i for i, _ in r} == com and all(alvo in y or ' e mais ' in y for _, y in r), [alvo, sorted(com), [i for i, _ in r]]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def do_comeco():
        """do vago ao relatório, no app: o que se escreveu, o que se descobriu no guia, a outra xícara, o retrogosto e a revelação"""
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(PREPARA); await t.js(PASSO3, ['algo doce, caramelo', 'rosa'])
            await t.js("async()=>{ await tap('[data-livresug=\"caramelo\"]'); await tap('[data-livresug=\"rosa\"]'); await tap('[data-act=\"guia\"][data-de]'); }"); await t.js(TOCA, ['fam', 'Frutado']) if await t.js("()=>!!document.querySelector('.modal [data-g=\"fam\"]')") else None
            await t.js("async()=>{ const f=document.querySelector('.modal [data-act=\"fechar\"]'); if(f) await tap(f); await tap('#btnGuia0'); }"); await t.js(TOCA, ['onde', 'sabor']); await t.js(TOCA, ['fam', 'Frutado']); await t.js(TOCA, ['investiga', None]); await t.js(TOCA, ['traco', '1']); await t.js(TOCA, ['traco', '2']); await t.js(TOCA, ['so', None])
            await t.js("async()=>{ await tap('.modal [data-nk=\"certeza\"][data-nv=\"dúvida\"]'); await tap('.modal [data-nk=\"intensidade\"][data-nv=\"forte\"]'); await tap('#notaPronto'); await tap('#btnRever'); }")
            await t.pg.select_option('.modal [data-rvk="caramelo"][data-rvpos="1"]', 'nao'); await t.pg.select_option('.modal [data-rvk="rosa"][data-rvpos="1"]', 'aumentou')
            await t.js("""async()=>{ await tap('.modal [data-act="fechar"]'); await tap('#btnFichaVoltar'); await tap('#btnRetro'); await tap('#btnGole'); await w(1300); await tap('#btnGole'); await tap('.modal [data-rk="limpeza"][data-rv="2"]'); await tap('.modal [data-rk="fica"][data-rv="secura"]'); await tap('.modal [data-act="fechar"]');
              await tap(prox()); await tap(prox()); await tap('#btnFichaOk'); await tap('[data-pref="1"]'); await tap('#btnTravarFicha'); await tap('[data-lado="1"]'); await tap('#btnLadoOk'); await tap('#btnRevelar'); await tap([...document.querySelectorAll('.modal button')].find(b=>b.textContent.trim()==='Revelar')); await w(600); }""")
            s = (await t.store())['sessoes'][-1]; d = await t.js(LE); f = confere(s, d); e = conta(s); L = s['desc']['fichas'][0]['alocacao'][0]
            t.ok('do começo ao fim, cada coisa na xícara certa', not f and {k: (len(v['A']), len(v['B'])) for k, v in e.items()} == {k: ((1, 0) if (L == 'A') == (k != 'rosa') else (0, 1)) for k in ('caramelo', 'frutado', 'rosa')}, [f, e])
            topo = d['topo']['AB'.index(L)]; t.ok('na primeira tela, o que está em dúvida vem por último e continua em dúvida', topo == L + 'Caramelo, Frutado (bem madura, escura; em dúvida)', d['topo'])
            t.ok('o retrogosto vira pista, com o próximo dado a medir', 'secura no final em ' + L in d['tela'] and 'retrogosto' in d['tela'], d['tela'][-900:]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def venda():
        """a descrição para o cliente: editar, sair, recarregar, copiar e voltar à sugestão"""
        o = json.loads(gerado); VE = "()=>document.querySelector('#descrA').value"; ESC = "async v=>{ const e=document.querySelector('#descrA'); e.focus(); e.value=v; e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); await w(60); }"
        async with Tela(nav, url, 390, 844) as t:
            await t.guarda(gerado); await t.abre(); bib = await t.js(BIB, sorted({m['termo'] for s in o['sessoes'] for f in valem(s) for m in f['descritores']})); s = next(s for s in o['sessoes'] if valem(s) and cliente(s, 'A', o['sessoes'], bib)); sug = cliente(s, 'A', o['sessoes'], bib)
            le = lambda: t.store(); da = lambda g: next(x for x in g['sessoes'] if x['id'] == s['id']); await t.js(ABRE, s['id']); await t.js("()=>document.querySelectorAll('#app details').forEach(d=>d.open=true)"); em = da(await le()).get('atualizadaEm')
            t.ok('abrir não grava texto nenhum', await t.js(VE) == sug and 'descricao' not in da(await le()), await t.js(VE)); await t.js(ESC, 'Caramelo e uva. Para o dia a dia.'); g = da(await le())
            t.ok('o texto editado fica na sessão', g.get('descricao') == {'A': 'Caramelo e uva. Para o dia a dia.'} and g['atualizadaEm'] > em, g.get('descricao')); await t.abre(); await t.js(ABRE, s['id'])
            t.ok('e volta depois de recarregar', await t.js(VE) == 'Caramelo e uva. Para o dia a dia.', await t.js(VE)); c = await t.js("async()=>{ let c=null; Object.defineProperty(navigator,'clipboard',{value:{writeText:x=>{c=x;return Promise.resolve();}},configurable:true}); document.querySelectorAll('#app details').forEach(d=>d.open=true); await tap('#btnDescrA'); return c; }")
            t.ok('copiar leva o texto que está no campo, sem espaço especial', c == 'Caramelo e uva. Para o dia a dia.', c); await t.js(ESC, '  '); t.ok('apagar tudo traz a sugestão de volta e não guarda nada', await t.js(VE) == sug and 'descricao' not in da(await le()), [await t.js(VE), da(await le()).get('descricao')]); await t.js(ESC, sug); t.ok('escrever igual à sugestão também não guarda', 'descricao' not in da(await le()))
            t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def exemplo():
        """a demonstração é a primeira sessão que se vê: mostra tudo o que uma sessão bem feita mostra"""
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js("tap('[data-act=\"demo\"]')"); await t.js('w(300)'); d = await t.js(LE); s = next((x for x in ((await t.store()) or {'sessoes': []})['sessoes'] if x.get('demo')), None)
            t.ok('a demonstração diz o que se achou, o que se procurou, o retrogosto e o porquê da escolha', s and not confere(s, d) and 'procurado e não achado' in str(d['linhas']) and d['det'] and all(f['preferencia']['justificativa'] and f['preferencia']['justificativa'] in d['tela'] for f in s['desc']['fichas']), [s and confere(s, d), d['linhas'], s and [f['preferencia'] for f in s['desc']['fichas']]]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def pistas():
        """o que o retrogosto e os descritores levam às hipóteses: uma vez por ficha, com a palavra da pessoa; em dúvida, não; sessão antiga continua lida como antes; e a ordem das torras"""
        async with Tela(nav, url, 768, 1024) as t:
            await t.abre(); r = await t.js(r"""()=>{ const AN=OCRAN, s0=OCR.newSession({A:'X1',B:'X2',objetivo:'o',mudancas:[],avaliadores:['Ana'],modo:'solo',n:12,tri:false,desc:true});
              const f=(o)=>Object.assign({avaliador:'Ana',alocacao:['B','A'],livre:{0:'',1:''},esfriar:{0:'',1:''},eixos:{0:{},1:{}},descritores:[],sinais:{0:{estado:'nenhum',itens:[]},1:{estado:'nenhum',itens:[]}},preferencia:{escolha:null,justificativa:''},travada:true},o);
              const hip=(...fs)=>{ const s=JSON.parse(JSON.stringify(s0)); s.desc.fichas=fs; s.desc.revelada=true; return AN.hypotheses(s).map(h=>h.amostra+' '+h.chave+' '+h.observado); }, d=(termo,x)=>Object.assign({pos:0,termo,familia:null,fase:'sabor',intensidade:'',origem:'guia'},x);
              return { retro:hip(f({retrogosto:{0:{fica:['secura','queimado','doçura']}}})), papel:hip(f({descritores:[d('Papel / papelão')]})), familia:hip(f({descritores:[d('Vegetal',{nivel:'familia',familia:'Vegetal'})]})), cinza:hip(f({descritores:[d('Cinza')]})),
                uma:hip(f({descritores:[d('Papel / papelão')],retrogosto:{0:{fica:['papel']}},sinais:{0:{estado:'registrado',itens:[{sinal:'papel',fase:'sabor',intensidade:'leve'}]},1:{estado:'nenhum',itens:[]}}})), duvida:hip(f({descritores:[d('Papel / papelão',{certeza:'dúvida'})]})), antiga:hip(f({descritores:[d('Papel / papelão',{origem:undefined})]})), nada:hip(f({descritores:[d('Mel')],retrogosto:{0:{fica:['doçura'],limpeza:3}}})) }; }""")
            t.ok('secura e queimado no retrogosto', [x.split()[:2] for x in r['retro']] == [['B', 'facing'], ['B', 'overdev']] and all('queimado em B' in x and 'retrogosto' in x for x in r['retro']) and 'secura no final em B' in r['retro'][0], r['retro'])
            t.ok('descritor que é um sinal conta como o sinal, na xícara dele', 'papel em B (1 de 1 ficha)' in ' '.join(r['papel']) and 'subdev' in ' '.join(r['familia']) and 'vegetal em B' in ' '.join(r['familia']) and 'cinza em B' in ' '.join(r['cinza']), [r['papel'], r['familia'], r['cinza']])
            t.ok('dito em três lugares, conta uma vez', len(r['uma']) == 1 and '1 de 1 ficha' in r['uma'][0], r['uma']); t.ok('em dúvida, de sessão antiga ou doçura não viram hipótese', not r['duvida'] and not r['antiga'] and not r['nada'], [r['duvida'], r['antiga'], r['nada']])
            o = json.loads(gerado); com = [s for s in o['sessoes'] if s['torra']['A'].get('importado') and s['torra']['B'].get('importado') and valem(s)]; mesmos = [s for s in com if s['torra']['A']['importado']['data'][:10] == s['torra']['B']['importado']['data'][:10] and len(s['torra']['A']['importado']['data']) > 10]; await t.guarda(gerado); await t.abre(); f = []
            for s in com[:8]:
                await t.js(ABRE, s['id']); a = (await t.js(LE))['alt'].replace('\xa0', ' '); da, db = (s['torra'][L]['importado']['data'] for L in 'AB'); m = lambda x: int(x[11:13]) * 60 + int(x[14:16])
                if s in mesmos and da != db: p, q, h, dif = ('A', 'B', da, m(db) - m(da)) if db > da else ('B', 'A', db, m(da) - m(db)); quer = 'Ordem das torras: %s às %d:%s, %s %s depois' % (p, int(h[11:13]), h[14:16], q, '%d min' % dif if dif < 60 else '%d h' % (dif // 60) + (' %d min' % (dif % 60) if dif % 60 else '')); f += [] if quer in a and 'ordem trocada' in a else [quer + ' × ' + a[:300]]
                elif 'Ordem das torras' in a: f.append('dias diferentes: ' + a[:200])
            t.ok('a ordem das torras do mesmo dia entra nas outras explicações (%d de %d pares)' % (len(mesmos), len(com)), com and mesmos and not f, f or [len(com), len(mesmos)]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def estragado():
        """um backup com os campos novos estragados: a sessão entra, o que não se lê sai, e nada é executado"""
        o = json.loads(gerado); s = next(s for s in o['sessoes'] if len(valem(s)) == 1 and len(s['desc']['fichas']) == 1 and s['desc']['fichas'][0]['descritores']); f = s['desc']['fichas'][0]; bom = json.loads(json.dumps(f['descritores'][0])); mau = '<img src=x onerror=window.mal=1>'
        f['descritores'] = [dict(bom, pos=0, termo='Caramelo', origem=5, certeza={'a': 1}, agrado='constructor', evolucao='x', nivel=[], entre='ab', tracos=[mau, 5]), dict(bom, pos=0, termo='Mel', tracos=['claro', 'calda'], origem='guia', certeza='certa', agrado='agrada', evolucao={'v': 'sumiu', 'min': mau}, intensidade='forte'), dict(bom, pos=1, termo=mau, origem='livre')]; f['descritores'][2].pop('nivel', None)
        f['retrogosto'] = {'0': {'tempos': ['a', 5, -3, 1e9, None], 'limpeza': 9, 'fica': [mau, 'amargor'], 'agrado': mau, 'comeco': 'constructor', 'fim': 'incomoda', 'quando': [{'amargor': 1}, {'amargor': 2, mau: 3, 'secura': 'x', 'acidez': 1e9}, mau]}, '1': mau, '7': {}}; f['conferidas'] = {'1': {'caramelo': 'nao', 'mel': mau}, '0': [1]}; s['id'] = 'estragada'; s['descricao'] = {'A': mau, 'B': 5, 'C': 'x'}
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js("tap('[data-act=\"historico\"]')"); await t.pg.set_input_files('#fileRestaurar', files=[{'name': 'b.json', 'mimeType': 'application/json', 'buffer': json.dumps({'schema': 3, 'sessoes': [s]}).encode('utf-8')}]); await t.pg.wait_for_selector('#restOk'); av = await t.js("()=>document.querySelector('.modal').textContent.replace(/\\s+/g,' ')"); await t.js("tap('#restOk')"); await t.js('w(700)')
            g = (await t.store())['sessoes'][0]['desc']['fichas'][0]; await t.js(ABRE, 'estragada'); d = await t.js(LE); c, m, x = g['descritores']
            t.ok('fica o que se lê, sai o resto', g.get('retrogosto') == {'0': {'tempos': [5], 'fica': ['amargor'], 'fim': 'incomoda', 'quando': [{'amargor': 2}]}} and g.get('conferidas') == {'1': {'caramelo': 'nao'}} and not {'origem', 'certeza', 'agrado', 'evolucao', 'nivel', 'entre', 'tracos'} & set(c) and m['tracos'] == ['claro', 'calda'] and m['evolucao'] == {'v': 'sumiu'} and (m['certeza'], m['agrado'], m['origem']) == ('certa', 'agrada', 'guia'), [g.get('retrogosto'), g.get('conferidas'), c, m])
            t.ok('da descrição para o cliente fica o que é texto, como texto', (await t.store())['sessoes'][0].get('descricao') == {'A': mau} and (await t.js(DESCR))[0] == mau, [(await t.store())['sessoes'][0].get('descricao'), await t.js(DESCR)])
            t.ok('a prévia avisa, o relatório abre e nada do arquivo é executado', 'ilegíve' in av and mau in ' '.join(sum(d['linhas'], [])) and not await t.js("()=>window.mal||document.querySelector('#app img')"), [av, d['linhas']]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    todos = [(geradas,), (do_comeco,), (venda,), (exemplo,), (pistas,), (estragado,)]; so = os.environ.get('RELATO', '').split(',') if os.environ.get('RELATO') else None
    async def um(c):
        try: return await c[0](*c[1:])
        except Exception as e: return ['FALHA  %s%s: %s' % (c[0].__name__, c[1:], str(e)[:600])]
    return sum(await asyncio.gather(*[um(c) for c in todos if not so or c[0].__name__ in so]), [])
