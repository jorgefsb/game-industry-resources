# papacito-shell 1.1.0

**ES** · La barra y el pie comunes de todas las páginas de JorgeSuarez.com.mx: Moki, migas, Apps (todos los sitios), buscador Ctrl/⌘ K, ES/EN que se recuerda en todos los sitios, un solo botón de sonido y el menú de juice.

Qué cambió contra 1.0.0 (estándar de marca 1.1.0, spec 035):
- El sonido **arranca prendido** (como juice 1.2.x y la skill papacito-juice); se apaga con un toque y se recuerda.
- Si la página no trae juice, la barra carga **juice 1.2.1 completo** (con Moki escondido y Hardcore) desde `/juice/1.2.1/` del mismo sitio. Se puede cambiar con `juice-src` o apagar con `juice="no"`.
- 1.0.0 no se editó: esta es una versión nueva. El directorio de sitios es el mismo.

Uso:
```html
<link rel="stylesheet" href="/papacito-shell/1.1.0/papacito-shell.css">
<script defer src="/papacito-shell/1.1.0/papacito-shell.js"></script>
<papacito-barra sitio="Mi sitio" sitio-en="My site"></papacito-barra>
...
<papacito-pie></papacito-pie>
```
Carga `papacito-shell.js` **antes** que los scripts de juice: así juice usa el botón de sonido de la barra y no pinta otro.

Copia ligera: no trae fuentes ni Moki; salen del propio sitio (Outfit 700 + Inter 400). `manifest.json` guarda el sha256 de cada archivo; `node tools/estandar/sellar.mjs --check` lo revisa y `tools/estandar/cascada.mjs` sube cada sitio a la versión nueva.

---

**EN** · The shared top bar and footer for every JorgeSuarez.com.mx page: Moki, breadcrumbs, Apps (every site), Ctrl/⌘ K search, ES/EN remembered across sites, a single sound button and the juice menu.

Changes from 1.0.0 (brand standard 1.1.0, spec 035):
- Sound **starts on** (same as juice 1.2.x and the papacito-juice skill); one tap turns it off and it is remembered.
- If the page has no juice, the bar loads **full juice 1.2.1** (hidden Moki and Hardcore included) from the same site's `/juice/1.2.1/`. Override with `juice-src` or disable with `juice="no"`.
- 1.0.0 was not edited: this is a new version. The site directory is unchanged.

Load `papacito-shell.js` **before** the juice scripts so juice reuses the bar's sound button instead of adding a second one.

Light copy: no fonts or Moki images; the site provides them. `manifest.json` stores each file's sha256; `node tools/estandar/sellar.mjs --check` verifies it and `tools/estandar/cascada.mjs` moves each site to the new version.
