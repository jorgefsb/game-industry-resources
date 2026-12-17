# data/noticias

Fuente de datos del digest semanal LATAM de `/noticias/`.

## Cadencia (LOCK 24-oct-2026)

- Noticias: **semanal**.
- Pulso de cifras: **trimestral** (enero, abril, julio, octubre). No mensual.

## Formato

Un archivo JSON por semana: `YYYY-Www.json` (ejemplo `2026-W51.json`).

```json
{
  "week": "2026-W51",
  "published_at": "2026-12-14",
  "items": [
    {
      "title_es": "",
      "title_en": "",
      "summary_es": "",
      "summary_en": "",
      "url": "",
      "source": "",
      "date": "YYYY-MM-DD",
      "region": "MX | LATAM | GLOBAL"
    }
  ]
}
```

## Reglas

- Cada item necesita `url` y `source` verificables. Sin fuente no se publica.
- Si falta un dato, se marca `[SIN DATO]`. No se inventa.
- Copy bilingüe ES + EN siempre, igual que el resto del sitio.
- Sin em dash en el copy de UI. Guion normal o punto.

Estado actual: **publicado**. Último digest: `2026-W51.json` (semana 2026-W51, publicada el 14 dic 2026, 7 items: 1 MX, 5 LATAM y 1 GLOBAL).

Historial: `2026-W50.json` (publicada el 7 dic 2026, 7 items), `2026-W49.json` (publicada el 30 nov 2026, 6 items), `2026-W48.json` (publicada el 23 nov 2026, 4 items), `2026-W47.json` (publicada el 16 nov 2026, 6 items), `2026-W46.json` (publicada el 9 nov 2026, 4 items), `2026-W45.json` (publicada el 2 nov 2026, 6 items), `2026-W44.json` (publicada el 26 oct 2026, 6 items) y `2026-W43.json` (publicada el 24 oct 2026, 4 items LATAM). La lista visible de `/noticias/` muestra solo el digest más reciente; las ediciones anteriores viven en este directorio y en el bloque Semanas anteriores.

Los items `GLOBAL` solo entran cuando mueven a la región, y el `summary` lo dice de forma explícita.

Insumos de 2026-W51: no hubo briefs de Littlebird (pausó su rutina el 6 dic). Todo salió de búsqueda web y de los feeds de Press Over, The Gaming Era, Neutral Game, BeGamers y Cine Cassette.

Gap conocido de 2026-W51: en la ventana 7 a 14 dic no se verificaron inversiones, cierres ni despidos de estudios MX. La única nota mexicana es el resultado de los LAGS Awards (Press Over, 9 dic): Desktop Explorer ganó dos premios y hubo estrenos de Revenant Interactive, Ogre Pixel y Bandprice. El ganador de Conecta Challenge, que se premió el 9 dic en Guadalajara, no apareció en ninguna fuente abierta: las notas localizadas son todas previas al evento y la ficha de Dealroom que lo resume respondió HTTP 403. Queda como [SIN DATO] para la próxima edición. En la UI se marca el alcance de la búsqueda en `news.how.note`.

Criterio de fechas W51: `date` es la fecha de publicación visible de cada nota. La gala de los LAGS Awards fue el 8 dic y las dos notas son del 9 dic. Se publican dos items de la misma gala con fuentes distintas: Press Over da el ángulo mexicano y Alerta Geek, de Chile, el balance regional. Press Over cuenta tres premios para Tenebris Somnia porque no suma el premio especial de 2 Wedges; Alerta Geek cuenta cuatro. El concurso del INCAA ya apareció en W50 con Elonce como fuente; aquí entra la publicación oficial del 10 dic en incaa.gob.ar, que era el pendiente señalado, con requisitos que la nota anterior no traía. La Resolución 558/2026 del Boletín Oficial (11 dic) es de otro concurso, de cortometrajes de animación, y no cambia las fechas del de videojuegos. La final del PGL Major fue el 13 dic. The Game Awards fue el 10 dic y la nota de Press Over es del 11 dic: es el único item `GLOBAL` y entra por el ángulo argentino. La nota de ProChile es del 10 dic; sus cifras son de 2025 y de enero a julio de 2026, y se pasaron de coma decimal a punto.

Descartados de W51: la fecha de Xplorite (Press Over, 8 dic) la firma el Publishing Manager de su editora, así que no entra como item propio. Fabula Rasa, de ARVORE (The Gaming Era, 10 dic), salió la semana anterior y la nota es una prueba del juego. De The Gaming Era tampoco entraron la columna sobre el decreto del Marco Legal (opinión sobre un decreto del 14 oct), el reto de Roblox y Mastertech (promoción), el fichaje de Evo Brazil ni las notas globales de BCG y Ubisoft. La consulta pública de Ancine cierra el 18 dic, pero ya se publicó en W46 y no tuvo hecho nuevo. La columna de Debate sobre el mercado mexicano según The CIU (7 dic) respondió HTTP 403 y no se pudo confirmar. The War in Chiapas tiene nota propia en BCTneus, pero es del 2 dic, fuera de ventana; su demo y su Kickstarter van dentro del item mexicano. El informe del BID sobre Uruguay (Búsqueda) es de dic 2025. Colombia, Perú, Uruguay, ADVA/EVA, Abragames, BIG Festival, Pixelatl y Game Conference MX no aportaron un hecho nuevo verificable en la ventana.
