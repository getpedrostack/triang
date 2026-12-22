// Captura cada sessão do Histórico: o relatório com tudo aberto, a decisão, o resumo, o CSV, a nota .md e o JSON; e o Histórico com o CSV dele.
(async()=>{
  let cap = []; const oc = URL.createObjectURL.bind(URL); URL.createObjectURL = b => { cap.push(b); return oc(b); };
  HTMLAnchorElement.prototype.click = function () {};
  Object.defineProperty(navigator, 'clipboard', { value: { writeText: t => { cap.push(t); return Promise.resolve(); } }, configurable: true });
  const txt = async x => x == null ? null : typeof x === 'string' ? x : await x.text(), app = () => document.querySelector('#app'), abre = () => app().querySelectorAll('details').forEach(d => d.open = true);
  const exporta = async a => { cap = []; const b = document.querySelector('[data-act="' + a + '"]'); if (b) b.click(); return txt(cap[0]); };
  const hist = async () => { await tap('[data-act="home"]'); await tap('[data-act="historico"]'); };
  await hist(); const ids = [...document.querySelectorAll('[data-act="abrir"]')].map(b => b.dataset.id), out = { sess: {} };
  for (const id of ids) {
    await hist(); await tap('[data-act="abrir"][data-id="' + id + '"]');
    const o = { resumo: await exporta('exp-resumo'), csv: await exporta('exp-csv'), md: await exporta('exp-md'), json: await exporta('exp-json') };
    /* a divisão da decisão em ação e complemento pode mudar de versão; o texto das duas juntas, não */
    const partes = ['rDecisao', 'rDecMais', 'rAtencao'].map(i => document.getElementById(i)).filter(Boolean); o.decisao = partes.map(e => e.textContent).join(' '); partes.forEach(e => e.remove());
    abre(); o.tela = app().innerText; o.campos = [...app().querySelectorAll('input[data-bind],textarea[data-bind],select[data-bind]')].map(e => e.dataset.bind + '=' + e.value).join('\n'); out.sess[id] = o;
  }
  await hist(); out.csvHistorico = await exporta('exp-caderno'); abre(); out.historico = app().innerText;
  out.conclusoes = (JSON.parse(localStorage.getItem('triangulo_ocr_v3')) || { sessoes: [] }).sessoes.filter(s => s.conclusao).length;
  return out;
})()
