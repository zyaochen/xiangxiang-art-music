/* Dual-cache Service Worker for 想想的名画古典乐手作馆
   SHELL_CACHE refreshes on deploy; MEDIA_CACHE persists downloaded paintings/audio/SVGs across updates. */
const SHELL_CACHE = "xiangxiang-art-music-shell-v14";
const MEDIA_CACHE = "xiangxiang-art-music-media-v2";

const CORE_ASSETS = [
  "./",
  "./index.html",
  "./style.css",
  "./xx_core.css",
  "./xx_core.js",
  "./data.js",
  "./app.js",
  "./manifest.json",
  "./icons/icon-192.png",
  "./icons/apple-touch-icon.png",
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(SHELL_CACHE).then((cache) => cache.addAll(CORE_ASSETS)).then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches
      .keys()
      .then((keys) =>
        Promise.all(
          keys
            .filter(
              (k) =>
                k.startsWith("xiangxiang-art-music-") &&
                k !== SHELL_CACHE &&
                k !== MEDIA_CACHE
            )
            .map((k) => caches.delete(k))
        )
      )
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  const isMedia =
    url.pathname.includes("/assets/photos/") ||
    url.pathname.includes("/assets/cards/") ||
    url.pathname.includes("/assets/audio/") ||
    url.pathname.includes("/playground/audio/") ||
    url.pathname.includes("/audio/") ||
    url.pathname.includes("/chunks/") ||
    url.pathname.includes("/assets/svg/") ||
    url.pathname.includes("/assets/icons/");

  if (isMedia) {
    event.respondWith(
      caches.open(MEDIA_CACHE).then((cache) =>
        cache.match(req).then((cached) => {
          if (cached) return cached;
          return fetch(req).then((res) => {
            if (res.ok) cache.put(req, res.clone());
            return res;
          });
        })
      )
    );
    return;
  }

  event.respondWith(
    fetch(req)
      .then((res) => {
        if (res.ok) {
          const clone = res.clone();
          caches.open(SHELL_CACHE).then((cache) => cache.put(req, clone));
        }
        return res;
      })
      .catch(() => caches.match(req).then((hit) => hit || caches.match("./index.html")))
  );
});
