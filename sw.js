
const CACHE = "clinova-shell-1796253066187";
const FILES = ["./","./index.html","./clinova-logo.png","./clinova-logo-transparent.png","./assets/index-CDgAQNMc.css","./assets/index-P0McdSCc.js","./assets/core-BUhCcD2K.js","./assets/web-1FEKhtOt.js","./assets/jspdf.es.min-B6m_SamS.js","./assets/html2canvas.esm-DXEQVQnt.js","./assets/purify.es-DxdA0B9h.js","./assets/index.es-u1XAvOSA.js"];
self.addEventListener('install', event => event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(FILES)).then(() => self.skipWaiting())));
self.addEventListener('activate', event => event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key.startsWith('clinova-shell-') && key !== CACHE).map(key => caches.delete(key)))).then(() => self.clients.claim())));
self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET' || new URL(event.request.url).origin !== self.location.origin) return;
  if (event.request.mode === 'navigate') event.respondWith(fetch(event.request).catch(() => caches.match(new URL('./index.html', self.location.href).href, {ignoreVary: true})));
  else event.respondWith(caches.match(event.request, {ignoreVary: true}).then(cached => cached || fetch(event.request)));
});