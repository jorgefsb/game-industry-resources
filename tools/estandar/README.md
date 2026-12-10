# Estándar de la marca personal · tools/estandar

**En claro:** un solo estándar para todas las páginas de JorgeSuarez.com.mx. Si cambia, se cascadea a todas el mismo día. Spec: `specs/035-estandar-marca-cascada` en jorgefsb/papacitoos-v2.

| Archivo | Para qué |
|---|---|
| `estandar.json` | Qué trae el estándar (versión, juice, tokens, footer, regreso) y la lista de páginas con su repo. |
| `sellar.mjs --check` | FALLA si alguien editó una versión publicada de juice (sha256 contra su manifest). |
| `revisar.mjs` | Revisión diaria en vivo: abre cada página y dice cuál se quedó atrás. Corre en el server (necesita red a *.jorgesuarez.com.mx). |
| `cascada.mjs --repo-dir <repo>` | Pone un repo ya clonado en la versión del estándar: copia `juice/<nueva>/` y cambia las rutas. No borra versiones viejas (son el rollback) ni toca textos. |

**Cómo se saca una versión nueva:** carpeta nueva `juice/<x.y.z>/` con su `manifest.json`, se sube `piezas.juice` en `estandar.json`, `node tools/estandar/sellar.mjs --check`, y la cascada abre un PR en cada repo de la lista.

---

# Personal-brand standard · tools/estandar

One standard for every JorgeSuarez.com.mx page; a change cascades to all of them the same day. `estandar.json` defines it, `sellar.mjs` blocks edits to published versions, `revisar.mjs` audits live pages daily, and `cascada.mjs` upgrades a cloned repo.
