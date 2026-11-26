// Service worker : garde l'application en cache pour qu'elle fonctionne sans connexion.
// Pense à changer VERSION à chaque mise à jour du site pour forcer le rafraîchissement du cache.
const VERSION = "kanji-fr-v4";
const FILES = ["./", "./index.html", "./manifest.webmanifest", "./icon-180.png", "./icon-192.png", "./icon-512.png"];

// Installation : met en cache les fichiers de l'application
self.addEventListener("install", event =>
{
	event.waitUntil(caches.open(VERSION).then(cache => cache.addAll(FILES)).then(() => self.skipWaiting()));
});

// Activation : supprime les anciens caches
self.addEventListener("activate", event =>
{
	event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});

// Requêtes : répond depuis le cache tout de suite, puis met le cache à jour si le réseau répond
self.addEventListener("fetch", event =>
{
	if (event.request.method !== "GET")
		return;
	event.respondWith(caches.open(VERSION).then(cache => cache.match(event.request, {ignoreSearch: true}).then(cached =>
	{
		const network = fetch(event.request).then(response =>
		{
			if (response.ok || response.type === "opaque")
				cache.put(event.request, response.clone());
			return response;
		}).catch(() => cached);
		return cached || network;
	})));
});
