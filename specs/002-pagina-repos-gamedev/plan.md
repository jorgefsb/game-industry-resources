# Implementation Plan: Página de repos para hacer juegos (`/repos`)

**Spec**: `specs/002-pagina-repos-gamedev/spec.md`
**Branch**: `spec/002-pagina-repos-gamedev`
**Created**: 2026-12-27
**Status**: Borrador. Solo planeación. No se construye nada hasta el sí de Jorge sobre el spec.

## En claro

Primero se cierra el spec con Phoenix y Gary. Luego se arma la página nueva en una rama, se revisa contra el inventario y se deja en un PR draft. Nada se publica sin el sí de Jorge.

## Contexto técnico

- **Repo**: `jorgefsb/game-industry-resources` (sirve `gamedev.jorgesuarez.com.mx`). Sitio estático en HTML, CSS y JS, con `data-es` / `data-en` e `i18n.js`.
- **Estilo**: `brand/0.3/tokens.css`, `juice/1.2.0/`, `styles/`. Marca personal, brandkit `brandkit.jorgesuarez.com.mx`.
- **Referencia de datos**: `ia/tools.json` + `ia/build.py` ya muestran el patrón de catálogo en JSON validado por script. `/repos` puede seguir ese patrón con su propio archivo, sin tocar `ia/`.
- **Pruebas existentes**: `npm test` (huellas de juice). Un cambio en el menú no debería romperlas; se corre igual.
- **Motores para construir** (regla de Jorge): 1 Gemini/Antigravity (agy, suscripción), 2 Codex con ChatGPT de Jorge, 3 Claude, 4 Ollama. Ultra solo si esos no pueden. No usar agentes cloud de Cursor si gastan Ultra.

## Constitution Check

- Principio 5 y 6: cada dato con fuente y cada criterio con prueba. El conteo visible sale de los datos.
- Principio 8: marca personal, sin mezclar marcas ni copiar la identidad de Noga.
- Principio 11: lo mínimo que se deshaga. Página nueva más dos añadidos.
- Ley L4: spec con PASA/FALLA.

## Fases

### Fase 0 · Cerrar el spec (sin código)
1. Phoenix revisa estructura: ruta, nombre, lugar en Hacer, paso en «Ya hago juegos», orden de secciones, mecánicas sí o no.
2. Gary revisa la biblioteca: lista final solo gamedev, criterio para público, piezas sin liga.
3. Jorge decide si la lista base usa la de Noga o se rehace desde GitHub.
4. Se actualiza el spec con esos aportes.

### Fase 1 · Inventario de respaldo
1. Guardar el commit de `main` en vivo.
2. Guardar la lista de las 27 URLs del sitemap y las 3 de `/productos/` con su código de respuesta, para comparar después.
3. Listar los archivos que repiten el menú (páginas internas y pie).

### Fase 2 · Datos
1. `repos/repos.json` propio: nombre, liga, descripción propia en español e inglés, categoría, temas, licencia, lenguaje, estrellas y fecha de revisión, origen (`base` o `biblioteca`).
2. Script que valida el JSON (liga https, descripción ES y EN, sin duplicados) y cuenta los repos. Mismo espíritu que `ia/build.py`.
3. Verificar cada repo en GitHub: existe, no archivado, licencia. Guardar la fecha.

### Fase 3 · Página
1. `repos.html` con el encabezado, menú y pie del sitio.
2. Secciones en el orden del spec.
3. Buscador y filtros en JS propio, sin dependencias nuevas.
4. Mecánicas jugables solo si la Fase 0 las aprueba, escritas por nosotros.

### Fase 4 · Enganches mínimos
1. Liga nueva en Hacer, en el menú y en el pie de cada archivo que lo repite.
2. Paso nuevo en «Ya hago juegos» de `index.html`.
3. Agregar `/repos` al sitemap.

### Fase 5 · Revisión
1. Comparar el inventario antes y después.
2. Revisar celular 375 px y escritorio, ES y EN.
3. Revisión de marca (Ratchet fue sugerido para esto; no se le ha pedido).
4. PR draft. Sin merge ni deploy.

## Estructura de archivos propuesta

```
repos.html
repos/repos.json
repos/repos.js
repos/repos.css
scripts/repos-check.py        (validación y conteo)
specs/002-pagina-repos-gamedev/{spec.md,plan.md,tasks.md}
```

**[PENDIENTE PHOENIX: confirmar nombres y carpetas según cómo está armado el repo.]**

## Riesgos

- **Menú repetido**: si se agrega la liga solo en la portada, las páginas internas quedan distintas. Hay que tocar todos los archivos que repiten el menú, y solo con esa liga.
- **Derechos de Noga**: copiar su selección o sus textos. Mitigación: descripciones propias y decisión de Jorge sobre la base.
- **Biblioteca mezclada**: publicar piezas que no son de gamedev o notas internas. Mitigación: lista aprobada por Gary.
- **Datos viejos**: estrellas y licencias cambian. Mitigación: fecha de revisión visible.
