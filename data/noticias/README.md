# data/noticias

Fuente de datos del digest semanal LATAM de `/noticias/`.

## Cadencia (LOCK 24-oct-2026)

- Noticias: **semanal**.
- Pulso de cifras: **trimestral** (enero, abril, julio, octubre). No mensual.

## Formato

Un archivo JSON por semana: `YYYY-Www.json` (ejemplo `2026-W52.json`).

```json
{
  "week": "2026-W52",
  "published_at": "2026-12-21",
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

Estado actual: **publicado**. Último digest: `2026-W52.json` (semana 2026-W52, publicada el 21 dic 2026, 6 items: 2 MX, 2 LATAM y 2 GLOBAL).

Historial: `2026-W51.json` (publicada el 14 dic 2026, 7 items), `2026-W50.json` (publicada el 7 dic 2026, 7 items), `2026-W49.json` (publicada el 30 nov 2026, 6 items), `2026-W48.json` (publicada el 23 nov 2026, 4 items), `2026-W47.json` (publicada el 16 nov 2026, 6 items), `2026-W46.json` (publicada el 9 nov 2026, 4 items), `2026-W45.json` (publicada el 2 nov 2026, 6 items), `2026-W44.json` (publicada el 26 oct 2026, 6 items) y `2026-W43.json` (publicada el 24 oct 2026, 4 items LATAM). La lista visible de `/noticias/` muestra solo el digest más reciente; las ediciones anteriores viven en este directorio y en el bloque Semanas anteriores.

Los items `GLOBAL` solo entran cuando mueven a la región, y el `summary` lo dice de forma explícita.

Insumos de 2026-W52: volvieron los briefs de Littlebird (17, 18, 19 y 20 dic), usados solo como pista. Cada nota se verificó en su página con HTTP 200 y fecha visible. También se revisaron los feeds de Press Over, The Gaming Era, Alerta Geek y Cine Cassette, más búsqueda web en prensa de MX, AR, BR, CL, CO, PE y UY.

Gap conocido de 2026-W52: en la ventana 14 a 21 dic no se verificaron inversiones, cierres ni despidos de estudios MX. Las dos notas mexicanas salen del cierre de Conecta Challenge: el ganador (Big Monster Games, con Patchwork Heart), que quedó como [SIN DATO] en W51, y la entrevista de Excélsior al British Council. Solo hay dos items LATAM verificables; Chile, Colombia, Perú y Uruguay no aportaron un hecho nuevo en la ventana.

Criterio de fechas W52: `date` es la fecha de publicación visible de cada nota. El Reto Conecta Challenge se premió el 9 dic; Emprefinanzas publicó el boletín el 15 dic, pero se usa La Crónica de Hoy Jalisco (19 dic), la misma fuente de W50. El caso de El Eternauta tiene dos notas de Press Over (17 y 18 dic); entra la del 18 porque trae el desenlace. El resultado de la Seleção Petrobras Cultural se publicó el 15 dic según Diário do Comércio (17 dic); la línea de juegos solo aparece en la nota de Paulo Melo (18 dic), por eso es la fuente del item. La columna de Amir Satvat en GamesIndustry.biz es del 15 dic y la nota de GameMaker del 17 dic.

Descartados de W52: el informe Game On de Endeavor y Santander, que Littlebird presentó como novedad del 16 dic, es de abril de 2025 (El Universal, Diario de México y DPL News lo publicaron el 2 y 8 abr 2025); la columna de El Heraldo de México que lo cita respondió HTTP 403. El estudio de BCG sobre ingresos globales no tiene ángulo regional y The Gaming Era lo publicó el 11 dic, fuera de ventana. La prévia de la encuesta de Abragames y Go Gamers salió a fines de noviembre (Canaltech, 2 dic). La convocatoria del BIG Festival 2027 abrió el 16 oct. Spcine Gamer ya salió en W50 y la nota del 21 dic en The Gaming Era es columna. Keepers of Vyrellia y Nacidos del Caos: Genesis (Press Over, 15 y 16 dic) no entran porque integrantes del medio participan en su producción, según la propia nota. FURIA y el PGL Major ya salieron en W51. Halo, Zelda, Paradox, Circana y GTA 6 no tienen ángulo regional. Good Game Labs (Yogonet, 18 dic) es iGaming.
