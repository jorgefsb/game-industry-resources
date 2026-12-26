# Gauntlet de diseño gary-ia · 5-dic-2026

**Sitio vivo:** https://gamedev.jorgesuarez.com.mx/ia/  
**Puntaje del juez (1 a 10): 5 → 7** (tope 3 rondas; sin merge, sin deploy; Tron decide Gate y rollback).

## Cómo se juzgó
- Juez de diseño y de producto: Codex con capturas 1440x900 y 375x812 (arma Claude, juez Codex: familias distintas). No se usó cursor-agent (sin sesión en la caja).
- Barra: RULES.md (landing clara y gráfica, anti AI-slop, juice, brandkit de la marca dueña).

## Rondas
- Ronda 0: 5/10. Hueco: El directorio es el producto, pero a 1440×900 y a 375×812 la primera pantalla dedica espacio a Moki y a vender Destacado sin mostrar una sola herramienta real.
- Ronda 1: 6/10. Hueco: El buscador pide tareas en español, pero la consulta de ejemplo «doblar diálogos» devuelve solo Resemble AI aunque la tarjeta muestra ElevenLabs, y «traducir mi juego» devuelve cero resultados.
- Ronda 2: 7/10. Hueco: La primera pantalla demuestra que puedes buscar por tarea, pero en móvil el catálogo te hace pasar por siete controles y tres instrucciones antes de mostrarte la primera ficha.
- Ronda 3: 7/10. Hueco: En móvil, la primera pantalla termina antes de la primera ficha del catálogo y deja Traducción y Tráilers escondidos detrás de «Más categorías».

## Veredicto final
- Diseño: El papel, la cinta y Moki le dan carácter de cuaderno de campo, pero la sucesión de cajas oscuras y los filtros de tres filas vuelven pesado el recorrido móvil.
- Producto: Todavía no del todo: el ejemplo real y los planes visibles hacen creíble el directorio, pero un posible anunciante tiene que seguir un enlace discreto para enterarse del precio y solo puede imaginar dónde quedaría su ficha.

## Pendiente que aún marca el juez
- En `.ia-chips`, muestra a 375 px dos controles de 44 px en una fila: un selector «Todas las categorías» que incluya Traducción y Tráilers, y una casilla «Con opción gratis». Conserva los botones de categoría en escritorio.
- En `.ia-example`, conserva el papel, la cinta, Moki, el resultado real y su plan. En móvil elimina la línea redundante «Búsqueda» y acorta la descripción a «Convierte texto en diálogos con voz». Apunta a que el nombre y el plan de la primera ficha del catálogo entren a 375 × 812.
- En `.ia-card` a 375 px, usa 16 px de relleno vertical y 8 px entre encabezado, descripción y enlace. Conserva los 44 px del enlace. Las fichas de dos líneas ya ocupan unos 190 px y comparar tres exige varios desplazamientos.
- En `.ia-catalog__sponsor`, cambia el texto a «Destaca tu ficha · USD 49 al mes». En móvil dale un renglón propio y conserva el salto a `#destaca`, para que el precio se vea antes de abrir la oferta.
- En `#destaca .ia-featured__example`, añade al ejemplo ilustrativo un esquema de ubicación con «Ficha destacada» encima de «Código», «Arte 2D» y «Modelos 3D». Quita el falso enlace «Sitio oficial» de la maqueta y conserva la liga de contratación.
- En `.ia-search__count` y `[data-ia-count]`, muestra un solo conteo visible junto al encabezado del catálogo y conserva el anuncio para lectores de pantalla. En escritorio, quita los 176 px de relleno derecho del campo que hoy se reservan para el conteo.

## Cambios hechos (notas del constructor)

# gary-ia · cambios ronda 2

Archivos tocados: `ia/index.html`, `ia/ia.js`, `ia/ia.css`. Nada más (ni `tools.json`, ni `juice/`, ni `vendor/`, ni estilos compartidos). Sin commit, sin deploy.
No cambié el monto (USD 49 al mes), la liga de pago, `patrocina/`, formularios ni rutas `/ia/go/`.

## Qué cambió (en el orden del juez)

1. **Buscador por tarea (`ia.js`)**. `matches()` por subcadena se reemplazó por: separar la consulta en palabras, quitar palabras de relleno ("mi", "un", "hacer", "juego", "my", "make"), reducir cada palabra a su raíz (doblar / dobla / doblaje; traducir / traduce / traducción; voz / voces) y un mapa de tareas por categoría en ES y EN. Los resultados salen en una sola lista ordenada por pertinencia: primero las fichas que cubren todas las palabras, luego el resto de la categoría de esa tarea. Si ninguna cubre todo, muestra coincidencias parciales.
   Pruebas de regresión corridas en la página servida:
   - «doblar diálogos» → Resemble AI, ElevenLabs
   - «dar voz a diálogos» → ElevenLabs, Resemble AI
   - «traducir mi juego» → DeepL, Crowdin, Lokalise
   - «hacer un tráiler» → Opus Clip, Descript, CapCut, HeyGen
   - En inglés: «dub dialogue», «give dialogue a voice», «translate my game», «make a trailer» dan los mismos resultados. «xyzzy» sigue mostrando el aviso vacío.
2. **Tarjeta de ejemplo**. Ahora dice «Ejemplo de búsqueda · Tu tarea: dar voz a diálogos» encima de ElevenLabs. El enlace es «Probar esta búsqueda»: rellena el campo, corre esa consulta y lleva al encabezado de resultados (ElevenLabs sale primero, igual que en la tarjeta). Sin JavaScript cae al ancla de Voces.
3. **Hero**. Se fue «Directorio · IA para gamedev». Titular de ocho palabras intacto. Bajada nueva, tal cual la pidió el juez (con el conteo dinámico de herramientas). Versión en inglés agregada.
4. **Móvil 375**. Orden nuevo: ejemplo, encabezado del catálogo, filtros, pasos, fichas. La tarjeta de papel mide 185 px (Moki de 32 px junto al rótulo, 16 px de relleno lateral, ficha completa sin recortar). Antes de los 812 px se ven dos filas de filtros y el botón «Todas las categorías».
5. **Filtros**. «Más categorías» ahora es «Todas las categorías»; el menú abre con «Traducción» y «Tráilers» (la categoría de marketing; su sección se llama «Tráilers y marketing»). Al elegir una categoría la página baja al encabezado de sus resultados, que trae al lado el botón «Limpiar filtros». El mismo botón aparece en los resultados de búsqueda y en el aviso vacío. Una categoría filtrada se muestra completa, sin «Ver más».
6. **Tarjetas de oferta**. Salieron de la cuadrícula. Aparecen una sola vez al final de la vista «Todas»: primero «Consultar gratis», luego «Destaca tu herramienta». El ejemplo del Destacado es una miniatura del inicio del catálogo (título, filtros, la ficha destacada y dos fichas normales en gris), rotulada «Ejemplo ilustrativo». Mismo precio y misma liga.
7. **Pasos**. Van debajo de los filtros con los títulos «Escribe tu tarea», «Compara las fichas» y «Abre el sitio oficial»; el segundo dice «Revisa para qué sirve cada opción y qué plan ofrece». Ícono nuevo de dos fichas para el paso 2.
8. **Fichas en móvil**. El relleno de 24 px venía de una regla posterior que pisaba la de móvil; ahora son 16 px reales. El enlace queda alineado a la izquierda con la descripción y «Ver más» ocupa todo el ancho. El botón flotante «Laboratorio» ya no tapa nada en pantallas de hasta 980 px: se oculta y aparece como entrada «Laboratorio» en el menú, que abre el mismo panel.
9. **Palabras claras**. En `DESC` (ES y EN) y en las fichas estáticas: «assets» → «recursos del juego», «sprites» → «imágenes 2D» (y «hojas de cuadros»), «demos» → «videos de muestra». Nombres oficiales intactos. Buscar «sprites» o «pixel art» sigue encontrando las fichas de Arte 2D.
10. **Etiquetas de plan**. Cuatro tratamientos: «Gratis» naranja, «Plan gratis con límites» kraft, «De pago» contorno claro, «Consulta el precio» (antes «Precio en su sitio») contorno punteado. Texto tinta sobre naranja 5.7:1 y sobre kraft 5.5:1; neutros 16.6:1 y 8.6:1.

## Decisiones que tomé

- **Pasos ocultos mientras hay búsqueda o filtro activo**, para que los resultados queden pegados a los filtros. Vuelven al limpiar.
- **En resultados de búsqueda cada ficha muestra su categoría** junto al plan, porque la lista ya no va agrupada.
- **Moki decorativo del encabezado del catálogo**: al subir el catálogo se encimaba con la tarjeta de ejemplo en escritorio. Lo moví a la línea «Catálogo actualizado», con 48 px libres arriba. No toqué `juice/`.
- **«Limpiar filtros» en el aviso vacío va como botón secundario** para no sumar otra acción primaria naranja.
- **Laboratorio**: el botón viene de un script externo compartido. No lo edité; `ia.js` solo lo oculta en esta ruta en pantallas chicas y lo abre desde el menú. En escritorio sigue flotando como antes.

## Lo que no hice

- Los datos estructurados invisibles (`application/ld+json`) y `tools.json` conservan «assets», «sprites» y «demos»: no son texto visible y `tools.json` está fuera del alcance permitido.
- `ia/index.html?lang=en` (copia estática del clon) no se tocó; el inglés real sale de `ia.js` y quedó actualizado.
- La tarjeta de ejemplo quedó en 185 px, no 170: preferí conservar la descripción real de ElevenLabs en dos líneas antes que recortarla. La meta (una fila de filtros antes de 812 px) se cumple con margen.

## Verificación

- `shoot.py` en 1440 y 375: sin scroll horizontal en ambos.
- Probado en navegador: las búsquedas de arriba, «Probar esta búsqueda», filtro Traducción + «Limpiar filtros», menú móvil con Laboratorio, aviso vacío e inglés (`?lang=en`, sin llaves sin traducir). Sin errores de JavaScript.
- No probado: lector de pantalla real ni Safari iOS.


# gary-ia · cambios ronda 3

Archivos tocados: `ia/index.html`, `ia/ia.js`, `ia/ia.css`. Nada más (ni `tools.json`, ni `patrocina/`, ni `juice/`, ni `vendor/`, ni estilos compartidos). Sin commit, sin deploy, sin red fuera de localhost.
No cambié el monto (USD 49 al mes), la liga de pago, la liga `patrocina/`, formularios ni rutas `/ia/go/`.

## Qué cambió (en el orden del juez)

1. **Pasos**. Salieron de entre los filtros y la primera ficha. Ahora van al final del catálogo, justo antes de las tarjetas de oferta, solo con título e icono: «Escribe tu tarea», «Compara funciones y planes», «Abre el sitio oficial».
2. **Oferta**. En el encabezado del catálogo hay un enlace discreto «Destaca tu herramienta» (44 px de alto). Las tarjetas de oferta ya no las dibuja el buscador: son HTML fijo inmediatamente después de `#catalogo`, así que el enlace llega aunque haya filtros o búsqueda. Orden: «Consultar gratis» y luego «Destacado · USD 49 al mes», con tres renglones (ubicación de la ficha, logo y descripción, cancelación) y el mismo botón «Quiero el destacado» hacia `patrocina/`.
3. **«Destacado de pago»**. `card()` pone esa etiqueta visible en toda ficha del espacio de pago (sección `#destacados`). El ejemplo de la oferta usa la misma estructura de ficha y la misma etiqueta, conserva «Ejemplo ilustrativo» y ya no tiene las filas grises.
4. **Búsqueda**. `ranked()` separa dos listas: directas (la ficha dice todas las palabras de la tarea, en su nombre, texto o nombre de categoría) y relacionadas (solo comparten la categoría de la tarea o parte de las palabras). «Quitar fondo de una imagen» ya no da 17 resultados: muestra «No encontramos una coincidencia directa» y seis «Herramientas relacionadas», todas de Arte 2D, sin generadores 3D.
5. **Tarjeta de ejemplo**. Dice «Búsqueda: «dar voz a diálogos»», que es la consulta literal que corre el enlace, y junto a ElevenLabs «1 de 2 resultados» (el 2 se recalcula con el catálogo). El campo ya no sugiere «doblar diálogos»: ahora dice «Ej. traducir mi juego», una tarea claramente distinta.
6. **Contador del buscador**. Sigue anunciándose a lectores de pantalla, pero con el campo vacío se oculta a la vista y su fila desaparece en móvil. Queda un solo total visible, junto a «Catálogo».
7. **Filtros**. «Todas» es «Ver todo», «Todas las categorías» es «Más categorías». El desplegable abre con «Traducción» y «Difusión»; la sección `#marketing` se llama «Tráilers y difusión».
8. **«Con opción gratis»**. Filtro nuevo que se combina con la búsqueda y la categoría. Incluye «Gratis» y «Plan gratis con límites» y conserva las dos etiquetas. «Limpiar filtros» también lo apaga.
9. **Fichas**. En 375 px: 16 px de relleno, 8 px entre partes y 44 px en «Sitio oficial» (medido). En escritorio la vista general muestra cuatro fichas por categoría con «Ver todas las de Código» y equivalentes; en móvil, tres. Al elegir una categoría salen todas.
10. **Descripciones**. Acción primero y sin jerga en `DESC` (ES y EN) y en las fichas estáticas: Aider con el texto pedido, y también Claude Code, Continue, Strata, Genex y Bezi. «MCP» solo queda en los nombres oficiales.
11. **Color y tamaño**. El rótulo «Ejemplo de búsqueda» mide 12 px en móvil. La etiqueta de pago es tinta sobre papel a 12 px (13.3:1). El kraft salió de las etiquetas de plan, del botón «Más categorías» y de los iconos: queda en la cinta, las divisiones y los rótulos de categoría. Todo texto nuevo tiene su versión en inglés en `ia.js`.

## Decisiones que tomé

- **«USD 49 al mes», no «49 USD al mes»**. El juez lo escribió al revés, pero así aparece en la página de pago y en el resto del sitio; preferí no tocar la forma del precio.
- **«Plan gratis con límites» pasó de fondo kraft a contorno naranja**, para cumplir lo del kraft y que se lea como un «Gratis» a medias (el «Gratis» es naranja sólido).
- **Coincidencia directa incluye el nombre de la categoría**. Así «hacer un tráiler» sigue dando las cuatro de difusión y «doblar diálogos» da Resemble AI directa y ElevenLabs como relacionada.
- **Relacionadas sin coincidencia directa: máximo seis**, las de mayor puntaje, para no volver a la lista amplia.
- **El total junto a «Catálogo» durante una búsqueda dice solo «2 coincidencias»**; la consulta ya está en el título de resultados.
- **Los pasos quedan visibles también con filtros**, porque ya no estorban.
- **Móvil**: los filtros son tres filas (seis categorías y luego «Más categorías» junto a «Con opción gratis»).

## Verificación

- `shoot.py` en 1440 y 375: sin scroll horizontal.
- Prueba en navegador, ES y EN, sin errores de JavaScript: «dar voz a diálogos» (ElevenLabs, Resemble AI), «doblar diálogos» (Resemble AI + ElevenLabs relacionada), «traducir mi juego» (3), «hacer un tráiler» (4), «quitar fondo de una imagen» (aviso + 6 relacionadas), «xyzzy» (aviso vacío), filtro gratis (33), gratis + Código (6), gratis + Código + «programar», «Limpiar filtros», «Probar esta búsqueda» y el enlace «Destaca tu herramienta» con filtro activo.

## Lo que no quedó

- En 375 px la primera ficha empieza en el píxel 856: en la primera pantalla (812) se ve el título «Código 14», pero la ficha todavía no asoma. Subirla pedía recortar la tarjeta de ejemplo o quitar una fila de filtros.
- `catalog.featured` está vacío en `tools.json`, así que hoy no hay ninguna ficha de pago real: la etiqueta «Destacado de pago» solo se ve en el ejemplo. El código de `#destacados` quedó listo pero no lo vi con datos reales.
- Los datos estructurados invisibles y `tools.json` conservan los textos viejos (fuera de alcance). La copia `ia/index.html?lang=en` no se tocó.
- No probado: lector de pantalla real ni Safari iOS.
- No hice el arranque ni el reporte en GBrain que pide `AGENTS.md`, porque la tarea prohíbe usar la red fuera de localhost.


## Cómo usar este PR
Los archivos de esta carpeta son la versión mejorada de los archivos del sitio vivo (misma ruta relativa). Son una propuesta sobre el sitio publicado, no sobre `main` del repo. No cambia precios, ligas de pago ni lógica. Revisar con Tron antes de pasarlo a la fuente real.

## Segundo juez (Claude, sesión nueva, capturas finales)
- Puntaje: 7/10
- Diseño: Hero defendible, con titular claro, buscador y ejemplo real rotulado en papel, pero de ahí hacia abajo es una rejilla oscura genérica y repetitiva donde la marca de cuaderno desaparece hasta el boletín final.
- Producto: Todavía no: un extraño entiende y usaría el buscador gratis con confianza (logos reales, fecha de actualización, afiliado declarado), pero el espacio Destacado se ve como un anexo al fondo y el recorrido móvil es demasiado largo para sentirse cuidado.
- Hueco principal: Después de un hero sólido, la página es un muro uniforme de unas 50 tarjetas oscuras idénticas, y el 'cómo funciona' y el bloque Gratis/Destacado quedan enterrados al fondo como una tira diminuta y dos cajas desbalanceadas.

## Dónde van estos archivos
Carpeta de propuesta `design-gauntlet-2026-12-05/gary-ia/`: no pisa nada del repo. Son copias de los archivos del sitio publicado (mismas rutas relativas dentro de esa carpeta). Sin merge, sin deploy; Tron decide Gate y rollback.
