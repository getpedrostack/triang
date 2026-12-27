// Captura cada sessão do Histórico: o relatório com tudo aberto, a decisão, o resumo, o CSV, a nota .md e o JSON; e o Histórico com o CSV dele.
(async()=>{
  let cap = []; const oc = URL.createObjectURL.bind(URL); URL.createObjectURL = b => { cap.push(b); return oc(b); };
  HTMLAnchorElement.prototype.click = function () {};
  Object.defineProperty(navigator, 'clipboard', { value: { writeText: t => { cap.push(t); return Promise.resolve(); } }, configurable: true });
  const txt = async x => x == null ? null : typeof x === 'string' ? x : await x.text(), app = () => document.querySelector('#app'), abre = () => app().querySelectorAll('details').forEach(d => d.open = true);
  const exporta = async a => { cap = []; const b = document.querySelector('[data-act="' + a + '"]'); if (b) b.click(); return txt(cap[0]); };
  /* desde a v2.28 as sessões antigas ficam recolhidas por mês, e só são escritas quando ele abre */
  const hist = async () => { await tap('[data-act="home"]'); await tap('[data-act="historico"]'); const m = [...app().querySelectorAll('details[data-mes]')]; m.forEach(d => d.open = true); if (m.length) await w(60); };
  /* v2.31: os descritores abrem a primeira tela e têm tabela nos detalhes; até a v2.30 eram a linha "Descritores" e a lista "Descritores predominantes". Saem do texto comparado nos dois lados, e o que se lia ali
     volta à parte, em "palavras", para o rodar.py conferir que nenhuma se perdeu. O retrogosto, os descritores em "Torra × xícara" e a ordem das torras não existiam */
  const separa = () => {
    const tudo = q => [...app().querySelectorAll(q)], tira = (...l) => l.forEach(e => e && e.remove()), h = t => tudo('h3').find(x => x.textContent.trim() === t), limpo = e => e.textContent.replace(/\s+/g, ' ').trim(), velho = h('Descritores predominantes'), novo = document.querySelector('#rDescr'), p = [];
    if (velho) { velho.nextElementSibling.querySelectorAll('p.small').forEach(e => p.push(limpo(e))); tira(velho.nextElementSibling, velho); }
    if (novo) { [1, 2].forEach(i => p.push([...novo.tBodies[0].rows].filter(l => !l.cells[i].querySelector(':scope > .muted,:scope > .tiny')).map(l => limpo(l.cells[0].querySelector('b'))))); tira(novo.nextElementSibling, novo); }
    const cada = h('Descritores de cada xícara'), ret = h('Retrogosto'), lado = document.querySelector('.desc-lado'); if (cada && !novo) { p.push([], []); tira(cada.nextElementSibling); }
    tira(cada, document.querySelector('#rXicaras'), lado && lado.closest('.pref'), document.querySelector('#rRetroDet'), ret); tudo('#rRelacoes li').filter(e => /^(Descritores|Retrogosto):/.test(limpo(e))).forEach(e => e.remove()); tudo('#rAlternativas li').filter(e => /^Ordem das torras/.test(limpo(e))).forEach(e => e.remove());
    const mudou = tudo('p.rot').find(e => limpo(e) === 'O que mudou na xícara'), lista = mudou && mudou.nextElementSibling; if (lista && (lista.matches('p') || !lista.children.length)) tira(lista);   /* sem eixo mudado: a frase é a mesma da primeira tela */
    return p;
  };
  await hist(); const linhas = () => [...app().querySelectorAll('[data-act="abrir"]')].filter(b => !b.closest('.aprend')), ids = linhas().map(b => b.dataset.id), cortadas = [], out = { sess: {}, cortadas };
  for (const id of ids) {
    await hist(); await tap('[data-act="abrir"][data-id="' + id + '"]');
    const o = { resumo: await exporta('exp-resumo'), csv: await exporta('exp-csv'), md: await exporta('exp-md'), json: await exporta('exp-json') };
    /* a decisão vem do JSON: na tela, a redação e a divisão em manchete, ação e complemento mudam de versão para versão */
    o.decisao = JSON.parse(o.json).analise.decisao.decisao; ['rDecisao', 'rDecMais', 'rAtencao'].forEach(i => { const e = document.getElementById(i); if (e) e.remove(); });
    abre(); o.palavras = separa(); o.tela = app().innerText; cortadas.push(...semComeco(app()).map(x => id + ' ' + x)); o.campos = [...app().querySelectorAll('input[data-bind],textarea[data-bind],select[data-bind]')].map(e => e.dataset.bind + '=' + e.value).join('\n'); out.sess[id] = o;
  }
  await hist(); out.csvHistorico = await exporta('exp-caderno'); abre(); app().querySelectorAll('.i-d').forEach(e => e.remove()); out.historico = app().innerText; out.linhasHist = linhas().map(b => b.dataset.id + ' ' + b.innerText);
  out.conclusoes = (JSON.parse(localStorage.getItem('triangulo_ocr_v3')) || { sessoes: [] }).sessoes.filter(s => s.conclusao).length;
  return out;
})()
