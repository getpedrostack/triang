/* Triângulo OCR: o app abre sem internet (desde a v2.25).
   Com rede, vale sempre a página publicada. Sem rede, com o site fora do ar ou com a rede parada, abre a última que este aparelho recebeu.
   Guarda só a página, que é o app inteiro. Os dados das provas ficam no localStorage e não passam por aqui.
   O endereço é dividido com os outros apps (brew, agenda, pwr): este arquivo só mexe no cache dele e só responde pela página do app;
   versoes/ e os ícones seguem direto para a rede.
   Publicar uma versão nova do app não pede mudança aqui. Para desligar, publicar um sw.js que apague CACHE e chame
   registration.unregister(): tirar o arquivo do ar não desliga quem já o tem. */
'use strict';
const CACHE = 'triangulo-ocr-pagina';
const APP = self.registration.scope;   // uma cópia só, com ou sem index.html e ?v=
const ESPERA_REDE = 3000;              // ms até abrir a cópia quando a rede não responde

/* "no-cache" pergunta ao site se a página mudou, em vez de confiar nos 10 min de cache do GitHub Pages.
   Só serve a página inteira e só se for o app: erro, outra página ou download cortado não tomam o lugar da cópia boa. */
async function daRede(url) {
  const r = await fetch(url, { cache: 'no-cache' }), html = r.ok ? await r.text() : '';
  if (!html.includes('name="ocr-build"') || !html.includes('</html>')) throw new Error('não veio o app');
  return new Response(html, { headers: { 'Content-Type': 'text/html; charset=utf-8' } });
}
const guardar = pagina => caches.open(CACHE).then(c => c.put(APP, pagina));
const copia = () => caches.open(CACHE).then(c => c.match(APP));

self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(daRede(APP).then(guardar)); });

self.addEventListener('fetch', e => {
  const u = new URL(e.request.url), endereco = u.origin + u.pathname;
  if (e.request.mode !== 'navigate' || (endereco !== APP && endereco !== APP + 'index.html')) return;
  const rede = daRede(e.request.url), demora = new Promise(ok => setTimeout(ok, ESPERA_REDE));
  /* a página que chega é guardada mesmo depois de a cópia já ter aberto: fica para a próxima vez */
  e.waitUntil(rede.then(p => guardar(p.clone())).catch(() => {}));
  /* a rede não espera pela cópia: com o armazenamento falhando, o app abre como se este arquivo não existisse */
  e.respondWith((async () =>
    await Promise.race([rede, demora]).catch(() => {}) || await copia().catch(() => {}) || rede.catch(() => fetch(e.request)))());
});
