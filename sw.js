/* مِداد — service worker */
const CACHE = 'midad-v1';
const FILES = [
 "index.html",
 "map.html",
 "dashboard.html",
 "challenges.html",
 "projects.html",
 "certificate.html",
 "playground.html",
 "terminal.html",
 "glossary.html",
 "interview.html",
 "search.json",
 "assets/css/style.css",
 "assets/js/app.js",
 "assets/js/platform.js",
 "assets/js/editor.js",
 "assets/js/features.js",
 "assets/js/extras.js",
 "assets/js/steps.js",
 "bugs.html",
 "assets/favicon.svg",
 "assets/fonts/fonts.css",
 "courses/html-css.html",
 "lessons/html-css/01.html",
 "lessons/html-css/02.html",
 "lessons/html-css/03.html",
 "lessons/html-css/04.html",
 "lessons/html-css/05.html",
 "lessons/html-css/06.html",
 "lessons/html-css/07.html",
 "lessons/html-css/08.html",
 "courses/javascript.html",
 "lessons/javascript/01.html",
 "lessons/javascript/02.html",
 "lessons/javascript/03.html",
 "lessons/javascript/04.html",
 "lessons/javascript/05.html",
 "lessons/javascript/06.html",
 "lessons/javascript/07.html",
 "lessons/javascript/08.html",
 "courses/python.html",
 "lessons/python/01.html",
 "lessons/python/02.html",
 "lessons/python/03.html",
 "lessons/python/04.html",
 "lessons/python/05.html",
 "lessons/python/06.html",
 "lessons/python/07.html",
 "lessons/python/08.html",
 "assets/fonts/plexar-latin-500.woff2",
 "assets/fonts/plexar-arabic-700.woff2",
 "assets/fonts/plexar-arabic-500.woff2",
 "assets/fonts/jetbrains-latin-600.woff2",
 "assets/fonts/plexar-arabic-400.woff2",
 "assets/fonts/plexar-arabic-600.woff2",
 "assets/fonts/plexar-latin-400.woff2",
 "assets/fonts/plexar-latin-700.woff2",
 "assets/fonts/plexar-latin-600.woff2",
 "assets/fonts/jetbrains-latin-400.woff2"
];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request).then(res => {
    const copy = res.clone();
    caches.open(CACHE).then(c => c.put(e.request, copy)).catch(() => {});
    return res;
  }).catch(() => caches.match('index.html'))));
});
