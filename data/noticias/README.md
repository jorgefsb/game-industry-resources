# data/noticias

Fuente de datos del digest semanal LATAM de `/noticias/`.

## Cadencia (LOCK 24-oct-2026)

- Noticias: **semanal**.
- Pulso de cifras: **trimestral** (enero, abril, julio, octubre). No mensual.

## Formato

Un archivo JSON por semana: `YYYY-Www.json` (ejemplo `2026-W50.json`).

```json
{
  "week": "2026-W50",
  "published_at": "2026-12-07",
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

Estado actual: **publicado**. Último digest: `2026-W50.json` (semana 2026-W50, publicada el 7 dic 2026, 7 items: 2 MX, 4 LATAM y 1 GLOBAL).

Historial: `2026-W49.json` (publicada el 30 nov 2026, 6 items), `2026-W48.json` (publicada el 23 nov 2026, 4 items), `2026-W47.json` (publicada el 16 nov 2026, 6 items), `2026-W46.json` (publicada el 9 nov 2026, 4 items), `2026-W45.json` (publicada el 2 nov 2026, 6 items), `2026-W44.json` (publicada el 26 oct 2026, 6 items) y `2026-W43.json` (publicada el 24 oct 2026, 4 items LATAM). La lista visible de `/noticias/` muestra solo el digest más reciente; las ediciones anteriores viven en este directorio y en el bloque Semanas anteriores.

Los items `GLOBAL` solo entran cuando mueven a la región, y el `summary` lo dice de forma explícita.

Gap conocido de 2026-W50: en la ventana 30 nov a 7 dic no se verificaron inversiones, cierres ni despidos de estudios MX. Las notas mexicanas son el anuncio del cierre de Conecta Challenge en Guadalajara (La Crónica de Hoy Jalisco, 2 dic), cuyo ganador se conocerá el 9 dic, y el lanzamiento de Tinguiriringui, el juego móvil de Werevertumorro (3DJuegos México, 5 dic), sin estudio desarrollador identificado en la nota. Los ganadores de los LAGS Awards salen el 8 dic y The Game Awards es el 10 dic: ambos quedan para la próxima edición. En la UI se marca el alcance de la búsqueda en `news.how.note`.

Criterio de fechas W50: `date` es la fecha de publicación visible de cada nota. Tinguiriringui salió el 25 nov, fuera de ventana; entra por la nota del 5 dic y el summary lo dice. El acuerdo de Double Dash con Team17 se anunció la noche del 3 dic y la nota es del 4 dic. Brasil Tá Pra Game se lanzó el 2 dic y la nota es del 3 dic. El concurso del INCAA se cita según Elonce (4 dic); las bases oficiales no se localizaron en el sitio del INCAA, así que el summary atribuye los datos al medio. La donación de W4 Games a la Godot Foundation es el único item `GLOBAL`: se publica con la nota de Press Over, que da el ángulo argentino, y se corroboró con el comunicado oficial de la Godot Foundation del 4 dic. Conecta Challenge ya apareció en W44 por la selección de estudios; aquí entra el cierre del programa con fecha, sede y premio, que es un hecho nuevo.

Descartados de W50: FURIA clasificó a los playoffs del PGL Major de Singapur (GosuGamers, 4 dic), pero es un resultado parcial; los playoffs son del 10 al 13 dic. El fichaje de erde y lukxo por Leviatán (esportnow.gg, 1 dic) se anunció el 30 nov y es un movimiento de plantilla, sin dato de industria. La encuesta de mujeres gamers en México (3DJuegos México) es del 22 nov y la convocatoria BA Desarrolla Videojuegos (Press Over) del 17 nov: fuera de ventana. Los Premios 3DJuegos México 2026 (4 dic) no premian juegos mexicanos. De The Gaming Era no entraron el marco municipal de Serra Negra, el cambio de marca de Theogames ni las notas de la CCXP, por alcance local o por ser cobertura de evento. El torneo regional de Shadowverse (Cine Cassette, 3 dic) es promoción de un editor. De Littlebird no entraron Halo y Activision, Playtika, Twitch, Arkane Lyon, Quantic Dream, Yager, los datos de GTA VI ni las loot boxes en Reino Unido, por ser noticias globales sin efecto regional confirmado; la cancelación del Steam Next Fest de febrero afecta a los indies de la región, pero no se halló un dato regional que la sostuviera. Chile, Colombia, Perú, Uruguay, ADVA/EVA, Ancine, BIG Festival y Game Conference MX no aportaron un hecho nuevo verificable.
