/* هُدهود 3.4: عامل الخدمة لنسخة الموقع (build.js --site يضعه بجانب index.html).
   - ملفات المواد courses/<id>.<بصمة>.json: من الجهاز أولًا (اسمها يتغيّر إذا تغيّر محتواها).
   - الصفحة وفهرس المواد وغيرهما: من الشبكة أولًا، ومن الجهاز إن انقطع الاتصال.
   - كلما وصل فهرس جديد حُذفت ملفات المواد القديمة التي لم تعد فيه. */
var CACHE = 'hudhud-site-v1';
var BUILD = '__BUILD__';
var PACK_RE = /\/courses\/[^/]+\.[0-9a-f]{10}\.json$/;

self.addEventListener('install', function () { self.skipWaiting(); });
self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });

function prune(cache, index) {
  return index.json().then(function (d) {
    var keep = {};
    (d.courses || []).forEach(function (c) { keep[c.file] = 1; });
    return cache.keys().then(function (reqs) {
      return Promise.all(reqs.map(function (r) {
        var p = new URL(r.url).pathname;
        if (PACK_RE.test(p) && !keep[p.split('/').pop()]) return cache.delete(r);
        return null;
      }));
    });
  }).catch(function () { /* لا شيء */ });
}

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  if (url.origin !== self.location.origin) return;
  if (PACK_RE.test(url.pathname)) {
    e.respondWith(caches.open(CACHE).then(function (cache) {
      return cache.match(req, { ignoreSearch: true }).then(function (hit) {
        return hit || fetch(req).then(function (res) {
          if (res.ok) cache.put(url.pathname, res.clone());
          return res;
        });
      });
    }));
    return;
  }
  /* الفهرس يُطلب بـ ?t= لتجاوز ذاكرة المتصفح؛ يُحفظ باسمه بلا استعلام */
  var key = /\/courses\/index\.json$/.test(url.pathname) ? url.pathname : req;
  e.respondWith(caches.open(CACHE).then(function (cache) {
    return fetch(req).then(function (res) {
      if (res.ok) {
        cache.put(key, res.clone());
        if (key === url.pathname) e.waitUntil(prune(cache, res.clone()));
      }
      return res;
    }).catch(function () {
      return cache.match(key, { ignoreSearch: true }).then(function (hit) {
        return hit || (req.mode === 'navigate' ? cache.match(new URL('./', self.registration.scope).pathname) : null) || Response.error();
      });
    });
  }));
});
