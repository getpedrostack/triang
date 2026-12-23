// Captura cada sessão do Histórico: o relatório com tudo aberto, a decisão, o resumo, o CSV, a nota .md e o JSON; e o Histórico com o CSV dele.
(async()=>{
  let cap = []; const oc = URL.createObjectURL.bind(URL); URL.createObjectURL = b => { cap.push(b); return oc(b); };
  HTMLAnchorElement.prototype.click = function () {};
  Object.defineProperty(navigator, 'clipboard', { value: { writeText: t => { cap.push(t); return Promise.resolve(); } }, configurable: true });
  const txt = async x => x == null ? null : typeof x === 'string' ? x : await x.text(), app = () => document.querySelector('#app'), abre = () => app().querySelectorAll('details').forEach(d => d.open = true);
  const exporta = async a => { cap = []; const b = document.querySelector('[data-act="' + a + '"]'); if (b) b.click(); return txt(cap[0]); };
  /* desde a v2.28 as sessões antigas ficam recolhidas por mês, e só são escritas quando ele abre */
  const hist = async () => { await tap('[data-act="home"]'); await tap('[data-act="historico"]'); const m = [...app().querySelectorAll('details[data-mes]')]; m.forEach(d => d.open = true); if (m.length) await w(60); };
  await hist(); const ids = [...document.querySelectorAll('[data-act="abrir"]')].map(b => b.dataset.id), out = { sess: {} };
  for (const id of ids) {
    await hist(); await tap('[data-act="abrir"][data-id="' + id + '"]');
    const o = { resumo: await exporta('exp-resumo'), csv: await exporta('exp-csv'), md: await exporta('exp-md'), json: await exporta('exp-json') };
    /* a decisão vem do JSON: na tela, a redação e a divisão em manchete, ação e complemento mudam de versão para versão */
    o.decisao = JSON.parse(o.json).analise.decisao.decisao; ['rDecisao', 'rDecMais', 'rAtencao'].forEach(i => { const e = document.getElementById(i); if (e) e.remove(); });
    abre(); o.tela = app().innerText; o.campos = [...app().querySelectorAll('input[data-bind],textarea[data-bind],select[data-bind]')].map(e => e.dataset.bind + '=' + e.value).join('\n'); out.sess[id] = o;
  }
  await hist(); out.csvHistorico = await exporta('exp-caderno'); abre(); out.historico = app().innerText; out.linhasHist = [...app().querySelectorAll('[data-act="abrir"]')].map(b => b.dataset.id + ' ' + b.innerText);
  out.conclusoes = (JSON.parse(localStorage.getItem('triangulo_ocr_v3')) || { sessoes: [] }).sessoes.filter(s => s.conclusao).length;
  return out;
})()
