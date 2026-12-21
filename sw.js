/* ============================================
   Abdullah AL-Ghoul · Portfolio Service Worker
   Offline support + same-origin asset caching.
   Strategy: cache-first for assets, network-first
   for navigations (fresh HTML wins when online).
   ============================================ */

const CACHE = 'abdullah-portfolio-v41';
const MAX_CACHE_ITEMS = 60;

// Core shell — cached at install time for offline first paint.
const CORE = [
  './',
  './index.html',
  './404.html',
  './theme-init.js',
  './404-init.js',
  './styles.css',
  './assets/portfolio-light-background.webp',
  './script.js',
  './analytics.js',
  './cms.js',
  './manifest.webmanifest',
  './assets/profile-600.jpg',
  './assets/hero-forest-1920.webp',
  './assets/hero-forest-960.webp',
  './assets/fonts/sora-latin-400-normal.woff2',
  './assets/fonts/sora-latin-500-normal.woff2',
  './assets/fonts/sora-latin-600-normal.woff2',
  './assets/fonts/sora-latin-700-normal.woff2',
  './assets/fonts/sora-latin-800-normal.woff2',
  './assets/fonts/inter-latin-400-normal.woff2',
  './assets/fonts/inter-latin-500-normal.woff2',
  './assets/fonts/inter-latin-600-normal.woff2',
  './assets/fonts/inter-latin-700-normal.woff2',
  './assets/fonts/inter-latin-800-normal.woff2',
  './assets/fonts/cairo-arabic-400-normal.woff2',
  './assets/fonts/cairo-arabic-500-normal.woff2',
  './assets/fonts/cairo-arabic-600-normal.woff2',
  './assets/fonts/cairo-arabic-700-normal.woff2',
  './assets/fonts/cairo-arabic-800-normal.woff2',
  './assets/fonts/jetbrains-mono-latin-400-normal.woff2',
  './assets/fonts/jetbrains-mono-latin-600-normal.woff2',
  './assets/certs/previews/credential-00.webp',
  './assets/certs/previews/credential-01.webp',
  './assets/certs/previews/credential-02.webp',
  './assets/certs/previews/credential-03.webp',
  './assets/certs/previews/credential-04.webp',
  './assets/certs/previews/credential-05.webp',
  './assets/certs/previews/credential-06.webp',
  './assets/certs/previews/credential-07.webp',
  './assets/certs/previews/credential-08.webp',
  './assets/certs/previews/credential-09.webp',
  './assets/certs/previews/credential-10.webp',
  './assets/certs/previews/credential-11.webp',
  './assets/certs/previews/credential-12.webp',
  './assets/certs/previews/credential-13.webp',
  './assets/certs/previews/credential-14.webp',
  './assets/certs/previews/credential-15.webp'
];

const CORE_URLS = new Set(CORE.map((path) => new URL(path, self.location.href).href));

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE)
      .then((cache) => cache.addAll(CORE))
      .then(() => self.skipWaiting())
      .catch(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(
        keys.filter((key) => key.startsWith('abdullah-portfolio-') && key !== CACHE).map((key) => caches.delete(key))
      ))
      .then(() => self.clients.claim())
  );
});

// Trim cache to max items (keep newest)
async function trimCache(name, maxItems) {
  const cache = await caches.open(name);
  const keys = await cache.keys();
  const removable = keys.filter((request) => !CORE_URLS.has(request.url));
  if (removable.length > maxItems) {
    await Promise.all(removable.slice(0, removable.length - maxItems).map((request) => cache.delete(request)));
  }
}

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);

  // API responses are dynamic/private and must always go directly to the network.
  if (url.origin === self.location.origin && (url.pathname === '/api' || url.pathname.startsWith('/api/'))) return;

  // Navigations: network-first, fall back to cache, then to cached index.html.
  if (request.mode === 'navigate') {
    event.respondWith(
      fetch(request)
        .then((response) => {
          if (response && response.ok) {
            const copy = response.clone();
            caches.open(CACHE).then((cache) => cache.put(request, copy));
          }
          return response;
        })
        .catch(() =>
          caches.match(request).then((hit) => hit || caches.match('./index.html'))
        )
    );
    return;
  }

  // Same-origin static assets: cache-first, then network + fill cache.
  if (url.origin === self.location.origin) {
    event.respondWith(
      caches.match(request).then((hit) => {
        if (hit) return hit;
        return fetch(request).then((response) => {
          if (response && response.ok) {
            const copy = response.clone();
            caches.open(CACHE).then((cache) => {
              cache.put(request, copy);
              trimCache(CACHE, MAX_CACHE_ITEMS);
            });
          }
          return response;
        }).catch(() => new Response('', { status: 408, statusText: 'Offline' }));
      })
    );
    return;
  }

});
