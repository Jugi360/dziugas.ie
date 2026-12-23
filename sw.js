/* Public portfolio only: no CRM, patient/client records, forms, APIs or third-party resources. */
const CACHE_PREFIX = 'dziugas-ie-public:' + self.registration.scope + ':';
const CACHE = CACHE_PREFIX + 'v7';
const PUBLIC_FILES = [
  './', 'index.html', 'services.html', 'google-ads-for-dentists.html', 'portal.html', 'work.html', 'about.html',
  'contact.html', 'privacy.html', 'manifest.webmanifest', 'css/site.css', 'css/sky.css', 'js/site.js', 'assets/img/dublin-map.svg', 'assets/img/dublin-map-bg.svg', 'assets/img/clinic-ad-thumb.jpg',
  'assets/img/favicon.svg', 'assets/img/favicon-32.png', 'assets/img/apple-touch-icon.png',
  'assets/img/icon-192.png', 'assets/img/icon-512.png', 'assets/img/og.png',
  'assets/img/portal-chat.webp', 'assets/img/portal-dashboard.webp', 'assets/img/portal-urgent.webp',
  'assets/fonts/inter-latin-ext-wght-normal.woff2', 'assets/fonts/inter-latin-wght-normal.woff2',
  'assets/fonts/inter-tight-latin-ext-wght-normal.woff2', 'assets/fonts/inter-tight-latin-wght-normal.woff2'
].map(path => new URL(path, self.registration.scope).href);
const ALLOWED = new Set(PUBLIC_FILES);
function cacheable(request, response) {
  // Avoid storing responses from redirects or sites that explicitly prohibit caching.
  return response.ok && response.type === 'basic' && !response.redirected &&
    response.url === request.url &&
    !/(?:^|[,\s])(?:private|no-store)(?:[,\s]|$)/i.test(response.headers.get('Cache-Control') || '') &&
    !(response.headers.get('Vary') || '').includes('*');
}
self.addEventListener('install', event => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE);
    await Promise.all(PUBLIC_FILES.map(async url => {
      const request = new Request(url, { cache: 'reload', credentials: 'omit' });
      const response = await fetch(request);
      if (cacheable(request, response)) await cache.put(request, response);
    }));
  })());
});
self.addEventListener('activate', event => {
  // Cache namespaces include the scope to avoid touching other projects on the same origin.
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(name => name.startsWith(CACHE_PREFIX) && name !== CACHE).map(name => caches.delete(name)));
    await self.clients.claim();
  })());
});
self.addEventListener('fetch', event => {
  const request = event.request;
  if (request.method !== 'GET' || !ALLOWED.has(request.url) || request.headers.has('Authorization')) return;
  event.respondWith((async () => {
    // Network first. Fallback only for a known public static file and only on a network failure.
    // Always omit credentials for these public resources; no per-user content is stored.
    let response;
    try {
      response = await fetch(new Request(request, { credentials: 'omit' }));
    } catch (error) {
      const cached = await (await caches.open(CACHE)).match(request);
      if (cached) return cached;
      throw error;
    }
    if (cacheable(request, response)) {
      // Storage failure must never turn a valid network response into an error.
      await caches.open(CACHE).then(cache => cache.put(request, response.clone())).catch(() => {});
    }
    return response;
  })());
});
