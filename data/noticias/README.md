# data/noticias

Fuente de datos del digest semanal LATAM de `/noticias/`.

## Cadencia (LOCK 24-oct-2026)

- Noticias: **semanal**.
- Pulso de cifras: **trimestral** (enero, abril, julio, octubre). No mensual.

## Formato

Un archivo JSON por semana: `YYYY-Www.json` (ejemplo `2026-W49.json`).

```json
{
  "week": "2026-W49",
  "published_at": "2026-11-30",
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

Estado actual: **publicado**. Último digest: `2026-W49.json` (semana 2026-W49, publicada el 30 nov 2026, 6 items: 1 MX y 5 LATAM).

Historial: `2026-W48.json` (publicada el 23 nov 2026, 4 items), `2026-W47.json` (publicada el 16 nov 2026, 6 items), `2026-W46.json` (publicada el 9 nov 2026, 4 items), `2026-W45.json` (publicada el 2 nov 2026, 6 items), `2026-W44.json` (publicada el 26 oct 2026, 6 items) y `2026-W43.json` (publicada el 24 oct 2026, 4 items LATAM). La lista visible de `/noticias/` muestra solo el digest más reciente; las ediciones anteriores viven en este directorio y en el bloque Semanas anteriores.

Los items `GLOBAL` solo entran cuando mueven a la región, y el `summary` lo dice de forma explícita.

Gap conocido de 2026-W49: en la ventana 23 a 30 nov no se verificaron inversiones, cierres ni lanzamientos de estudios MX. La nota mexicana es la lista de nominados a los LAGS Awards con cuatro juegos de presencia mexicana (KeenGamer, 26 nov); W47 solo había publicado el anuncio de la premiación, sin nominados. La delegación de Conecta Challenge a Manchester (22 a 29 nov) no tuvo cobertura verificable y su cierre está anunciado para el 9 dic. En la UI se marca el alcance de la búsqueda en `news.how.note`.

Criterio de fechas W49: `date` es la fecha de publicación visible de cada nota, salvo el mundial de Free Fire, donde publicación y gran final coinciden el 28 nov. Tenebris Somnia ganó sus premios en la ceremonia del 20 nov, fuera de ventana; entra por el balance que Press Over publicó el 25 nov y el summary lo dice. Los ganadores de LEVEL UY salen de una nota del 24 nov con Antel como fuente; la nota no nombra el concurso ni los estudios, así que no se etiquetan como CONAVI y los estudios quedan como `[SIN DATO]`. Las cifras de Abragames son la estimación intermedia del estudio (rango 1,250 a 2,092 estudios), no un censo; no se mezclan con el comparativo de 61% frente a 2024 que citan otros medios, porque el alcance del estudio cambió. Que LYON es un equipo mexicano y llegaba como campeón de la Esports World Cup se corrobora en Cine Cassette (26 nov); el resultado es de Sportskeeda. La ceremonia de los LAGS Awards es el 8 dic: los ganadores quedan para una edición posterior.

Descartados de W49: la nota de The CIU y Dolby sobre 76 millones de jugadores en México (24 y 25 nov) es un comunicado comercial con cifras de mercado ya conocidas, sin hecho nuevo de industria. Goblins' Healer y Blink and Die Replay (Press Over, 27 nov) son anuncios de demo y de ventana de lanzamiento, sin estreno en la ventana. Las columnas de The Gaming Era sobre el presupuesto 2027 y el Marco Legal (23 y 24 nov) son opinión. Ancine, BIG Festival, ADVA/EVA, Chile, Colombia y Perú no aportaron un hecho nuevo verificable. Buen Fin y Black Friday: solo ofertas, sin cifras regionales de cierre. De Littlebird no entraron GTA VI, Netflix, Rockstar UK, Circana, Marvelous ni Ubisoft, por ser noticias globales sin efecto regional confirmado; el análisis de marcas de Latinspots es opinión de agencia.
