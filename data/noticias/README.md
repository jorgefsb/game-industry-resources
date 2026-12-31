# data/noticias

Fuente de datos del digest semanal LATAM de `/noticias/`.

## Cadencia (LOCK 24-oct-2026)

- Noticias: **semanal**.
- Pulso de cifras: **trimestral** (enero, abril, julio, octubre). No mensual.

## Formato

Un archivo JSON por semana: `YYYY-Www.json` (ejemplo `2026-W53.json`).

```json
{
  "week": "2026-W53",
  "published_at": "2026-12-28",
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

## Cómo llega a la página (25-dic-2026)

`python3 tools/revamp/build.py` arma el bloque «Semana N» de `noticias/index.html` con el JSON más reciente. Ya no se escriben las notas a mano en `noticias/index.html` ni en `i18n.js`.

- El primer item es la nota de portada: pon ahí la más importante de la semana.
- Las dos primeras frases quedan a la vista en la portada y una en las demás; el resto se abre con «Leer más».
- La bitácora de la edición (ventana, descartados, huecos) se queda en este README, no en la página.

## Reglas

- Cada item necesita `url` y `source` verificables. Sin fuente no se publica.
- Si falta un dato, se marca `[SIN DATO]` al final del `summary`, en su propia frase («Plataformas del juego: [SIN DATO].»). No se inventa. En la página sale como «Falta confirmar: plataformas del juego.»; la marca nunca se publica.
- Copy bilingüe ES + EN siempre, igual que el resto del sitio.
- Sin em dash en el copy de UI. Guion normal o punto.

Estado actual: **publicado**. Último digest: `2026-W53.json` (semana 2026-W53, publicada el 28 dic 2026, 3 items: 1 MX, 2 LATAM y 0 GLOBAL).

Historial: `2026-W52.json` (publicada el 21 dic 2026, 6 items), `2026-W51.json` (publicada el 14 dic 2026, 7 items), `2026-W50.json` (publicada el 7 dic 2026, 7 items), `2026-W49.json` (publicada el 30 nov 2026, 6 items), `2026-W48.json` (publicada el 23 nov 2026, 4 items), `2026-W47.json` (publicada el 16 nov 2026, 6 items), `2026-W46.json` (publicada el 9 nov 2026, 4 items), `2026-W45.json` (publicada el 2 nov 2026, 6 items), `2026-W44.json` (publicada el 26 oct 2026, 6 items) y `2026-W43.json` (publicada el 24 oct 2026, 4 items LATAM). La lista visible de `/noticias/` muestra solo el digest más reciente; las ediciones anteriores viven en este directorio y en el bloque Semanas anteriores.

Los items `GLOBAL` solo entran cuando mueven a la región, y el `summary` lo dice de forma explícita.

Insumos de 2026-W53: nueve entradas de Littlebird como pistas, prensa regional y feeds de Press Over, The Gaming Era, Cine Cassette y Alerta Geek. También se revisaron Neutral Game, BeGamers, Abragames, ADVA, VGChile y ProChile.

Ventana del 21 al 28 dic de 2026. Se verificaron las tres páginas con curl (HTTP 200). Se usa la fecha de publicación, incluida la de los reportajes sobre eventos anteriores. Neutral Game muestra la fecha exacta en article:published_time.

Descartes y huecos: No se verificaron nuevas inversiones ni cierres de estudios mexicanos, ni novedades de desarrollo en Colombia o Uruguay. Sin GLOBAL con impacto regional documentado. UnoTV fechó su cobertura del Retro Game Fest el 20 dic en México. Press Over identifica a un compañero entre los autores de Kiosco Simulator. Spcine Gamer ya apareció en W50. El informe Game On es de 2025.
