// Cambia VERSION a ogni aggiornamento della lista o del codice.
// Non serve cambiarla quando il bot aggiorna availability.json: il file si scarica sempre prima dalla rete.
const VERSION = 'xmas-v2';
const SHELL = ['./', 'index.html', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png'];
// Facoltativi: se mancano (availability.json lo genera il bot), l'installazione va avanti lo stesso.
const OPTIONAL = ['availability.json', 'icons/tmdb.svg'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION)
    .then(c => c.addAll(SHELL).then(() => Promise.all(OPTIONAL.map(url => c.add(url).catch(() => {})))))
    .then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Rete prima, cache come riserva: online vedi sempre l'ultima versione, offline funziona comunque.
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(
    fetch(e.request).then(res => {
      const copy = res.clone();
      caches.open(VERSION).then(c => c.put(e.request, copy));
      return res;
    }).catch(() => caches.match(e.request, {ignoreSearch: true}).then(r => r || caches.match('index.html')))
  );
});
