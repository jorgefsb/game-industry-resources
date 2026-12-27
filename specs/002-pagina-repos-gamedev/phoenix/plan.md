# Plan · página nueva de repos para hacer juegos

**Rama**: `spec/gamedev-repos-noga`
**Spec**: [spec.md](./spec.md) · **Inventario**: [inventario.md](./inventario.md)
**Estado**: plan. Nada construido, nada publicado.

## En claro

Se agrega una página nueva al repo `jorgefsb/game-industry-resources` sin tocar las demás. Los datos de los repos viven en un archivo aparte. El diseño usa los tokens y el paquete juice que ya tiene el sitio. Se publica solo después de QA, gate de Tron y el sí de Jorge, y siempre con vuelta atrás.

## Contexto técnico

- Sitio estático servido por un Worker de Cloudflare. Repo `jorgefsb/game-industry-resources`, main en `1377fb4` al 27-dic-2026.
- Estilos: `brand/0.3/tokens.css`, `styles/`, `juice/1.2.0/` (menú, sonido, Moki escondido).
- Idiomas: `data-es` / `data-en` y `?lang=en`, como el resto.
- Menú: HTML repetido en cada página; la entrada nueva se suma en todas las páginas que traen el menú y en el pie «Todo el mapa».
- Referencia de interacción: Noga (orden, gestos, teclado). No se copia su código, sus dibujos ni sus textos.

## Revisión contra la marca y las reglas

| Regla | Cómo se cumple |
|---|---|
| Brandkit primero | Tokens 0.3, Outfit e Inter, naranja para la acción, sin neón. Dudas de diseño a Ratchet |
| Moki en escena | Solo poses de escena o escondido; nunca pose T |
| Verdad con fuente | Cada repo con liga y licencia revisadas en GitHub antes de publicar |
| Sin candado | Todo abierto |
| Bilingüe | ES y EN |
| No tocar lo publicado | Trabajo en rama; deploy solo con QA, Tron y sí de Jorge |
| Rollback | Versión previa del Worker anotada antes del deploy y `git revert` del PR |

## Estructura propuesta

```text
repos/
  index.html        página nueva
  repos.css         estilos propios de la página
  repos.js          interacción: filtros, paquetes, pila, demos
  repos.json        datos: repos, juegos o kits, paquetes, temas, preguntas
specs/002-pagina-repos-gamedev/
  inventario.md
  spec.md
  plan.md
  tasks.md
```

Cambios mínimos fuera de `repos/`: la entrada en el menú «Hacer» y en el pie de cada página, el paso nuevo en la ruta 02 de la portada (si se aprueba), `sitemap.xml` y `llms.txt`.

## Datos (repos.json)

Cada repo:
- `nombre`, `liga`, `linea_es`, `linea_en`
- `licencia`, `tipo_licencia` (permisiva, copyleft, leerla primero, SIN DATO)
- `compu` (por ejemplo «pide tarjeta NVIDIA» o vacío)
- `categoria`, `temas`
- `fuente_biblioteca` (entrada de la biblioteca o ficha de GBrain)
- `revisado` (fecha de revisión en GitHub)
- `imagen` (solo propia o con permiso; si no, tarjeta de papel)

Además: lista de juegos o kits para leer, paquetes de arranque (base + repos), temas y preguntas.

## Fases

1. **Cerrar la lista**: revisar en GitHub cada candidato del inventario, completar licencias y ligas SIN DATO, decidir qué entra. Sale una lista final con conteos reales.
2. **Armar los datos**: `repos.json` con categorías, temas, paquetes y preguntas propias.
3. **Estructura y portada**: página con el menú del sitio, portada con conteos y «Empieza por aquí» en lugar del candado.
4. **Secciones**: juegos o kits, paquetes, buscador, estantes, preguntas.
5. **Ideas jugables**: demos propias en una caja de cartón o papel, con perillas y botones.
6. **Pila**: botón «+», barra flotante, copiar pedido y clones.
7. **Idiomas, celular y teclado**: ES y EN, 390 y 1440 px, foco visible, movimiento reducido.
8. **Enganche al sitio**: menú, pie, ruta 02 (si se aprueba), sitemap, llms.txt.
9. **Revisión**: QA bot en 390 y 1440, gate de Tron, revisión de marca con Ratchet si hay duda.
10. **Publicar**: solo con el sí de Jorge, directo a producción con rollback listo.

## Motores

Lo pesado (código y datos) va fuera de Grok según el orden vigente: Gemini/Antigravity, Codex, Claude, Ollama. En esta computadora no estaban instalados al escribir este plan.

## Riesgos

- Lista corta de juegos completos: la sección «juegos para leer» puede quedar vacía.
- Licencias sin dato: no publicar un repo sin licencia revisada.
- Menú repetido en muchas páginas: un cambio a medias deja páginas sin la entrada.
- Filtrar notas internas de la biblioteca hacia la página pública.
