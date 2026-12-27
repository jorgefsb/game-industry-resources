# Especificación · página nueva de repos para hacer juegos

**Rama**: `spec/gamedev-repos-noga`
**Creado**: 27-dic-2026
**Estado**: Borrador. No hay nada construido ni publicado.
**Pedido**: Jorge pidió, vía Moona, una página nueva en gamedev.jorgesuarez.com.mx inspirada en https://nogamestudio.xyz/#top. No tocar el sitio publicado.

## En claro

Una página nueva donde quien ya hace juegos encuentra código abierto para hacerlos: juegos que puede abrir y leer, paquetes de arranque por tipo de juego, ideas jugables, un buscador y estantes por categoría y por tema. Se usa igual que Noga en orden e interacción, pero con el look, los textos y la mascota de Jorge, y sin ningún candado. Solo entran cosas de gamedev de la Biblioteca de Cosas Chidas.

---

## Lectura de estructura y experiencia

### Dónde encaja

- **Menú «Hacer»**, como entrada nueva junto a «Plantillas para producir» y «Directorio IA». Nombre propuesto: «Repos para hacer juegos» (nombre final: SIN DATO, lo decide Jorge).
- **Ruta**: conviene `/repos`, corta y fácil de decir. La propuesta del 1-nov era `/ia/repos/`; las dos rutas dan 404 hoy, así que no hay choque. Si se usa `/repos`, se puede dejar `/ia/repos/` como redirección para no perder aquella idea.
- **Ruta «02 Ya hago juegos»**: un paso nuevo, por ejemplo «Busca código abierto para tu juego», colocado cerca de «Súmale IA donde sí sirve». Es el único cambio en la portada, y solo si Jorge lo aprueba.
- **Directorio IA**: se ligan entre sí. El directorio tiene servicios con precio verificado (52 herramientas al 1-nov, tope de 60); la página nueva tiene código abierto. No se mezclan en la misma lista, como ya decía la propuesta del 1-nov.

### Qué no se debe perder

- La portada, las tres rutas, Lo nuevo, el boletín, el kit y el radar quedan igual, salvo el paso nuevo de la ruta 02 si se aprueba.
- El menú por intención y el pie «Todo el mapa» siguen con el mismo orden; solo se suma una entrada en «Hacer».
- El look del sitio: fondo oscuro, naranja para la acción, papel y cartón, Outfit e Inter, sin neón.
- ES y EN en cada texto, como el resto del sitio.
- Moki escondido como en las demás páginas, sin tapar botones.
- La regla de verdad con fuente: cada repo con su liga, su licencia y la fecha en que se revisó.
- El kit «Paga con un post» no se toca ni se copia como modelo de candado.

### Cómo se siente igual sin copiar la marca ajena

| Interacción de Noga | Cómo se hace aquí, con lo nuestro |
|---|---|
| Portada con tres conteos animados | Misma idea, con conteos calculados de nuestra lista y etiquetas propias («repos», «categorías», «juegos para leer»). Tarjeta de papel o cartón, no la tarjeta clara de Noga |
| Candado que pide la liga del post | **No existe.** Todo está abierto desde el primer momento. El espacio del candado se usa para «Empieza por aquí»: tres caminos cortos (ver juegos, tomar un paquete, buscar) |
| Franja de héroes pixel que caminan | No se copian los personajes pixel. Opción con marca: una franja de papel donde Moki se asoma en un escondite, o simplemente se omite. Si hay franja jugable, usa piezas de papel y cartón propias |
| Mosaico de juegos con filtro por tamaño | Mismo mosaico y mismo filtro. Imágenes solo del propio proyecto o dibujos propios de papel; si no hay imagen con permiso, una tarjeta de papel con el nombre |
| Paquetes de arranque con lista lateral, imagen y repos | Misma disposición y mismas flechas del teclado. Botones «Copiar pedido para tu agente» y «Sumar todo a mi pila», nunca «Unlock» |
| Consola jugable con pestañas, perillas y botones | Misma mecánica: pestañas, perillas, flechas y A/B. La consola se dibuja como una caja de cartón o una hoja de papel con pantalla, no como la consola gris de Noga. El personaje que se mueve puede ser Moki en escena (nunca pose T) |
| Buscador con fichas, filtros, orden y «ver más» | Igual, con la tecla «/». «Ver más» siempre dice cuántos faltan |
| Estantes por categoría y por tema | Igual en orden. Colores de estante dentro de la paleta (naranja, ámbar, papel, kraft), sin los colores pastel de Noga |
| Preguntas plegables | Igual. Sin la pregunta del candado; se agregan preguntas propias (qué compu pide, por qué está en la lista) |
| Pila con barra flotante: copiar pedido, copiar clones, limpiar | Igual, guardada solo en ese navegador |
| Tema claro/oscuro | No se agrega: el sitio es oscuro. SIN DATO si Jorge quiere tema claro |

Regla general: se copia la **forma de usarse** (orden, gestos, teclado, filtros), no el **aspecto** (dibujos, personajes, colores, textos, nombre).

---

## Historias de usuario

### Historia 1 · Encuentro la página y veo qué hay (P1)

Como persona que ya hace juegos, entro desde el menú «Hacer» o desde la ruta «Ya hago juegos» y en la portada veo cuántos repos hay, en cuántas categorías, y tres caminos para empezar.

**Por qué P1**: sin entrada y sin portada clara, la página no existe para quien visita.

**Prueba independiente**: abrir la página, leer la portada y llegar a cada sección desde sus botones.

**Criterios**:
1. **PASA** si el menú «Hacer» tiene la entrada nueva y lleva a la página con respuesta 200. **FALLA** si falta o lleva a otra página.
2. **PASA** si la portada muestra los conteos calculados desde los datos publicados y la fecha de revisión. **FALLA** si un conteo está escrito a mano o no coincide con la lista.
3. **PASA** si no hay ningún candado, formulario de liga, «Unlock» ni contenido escondido. **FALLA** si algo pide compartir, seguir o pegar una liga para ver repos.
4. **PASA** si todas las ligas a repos abren su página en GitHub o en su sitio oficial. **FALLA** si alguna liga está bloqueada o rota.

### Historia 2 · Abro un juego y leo cómo se hizo (P1)

Como persona que hace juegos, veo juegos o kits con código abierto, los filtro por tamaño y abro el que se parece al mío.

**Prueba independiente**: usar el filtro de tamaño y abrir una tarjeta.

**Criterios**:
1. **PASA** si el filtro (todos, grandes, medianos, chicos y fáciles de leer) cambia el mosaico sin recargar. **FALLA** si no filtra o recarga.
2. **PASA** si cada tarjeta dice nombre, una línea en español llano, motor o lenguaje y su liga. **FALLA** si falta la liga o la línea.
3. Si no hay juegos de la biblioteca suficientes, **PASA** si la sección se oculta o dice con honestidad cuántos hay. **FALLA** si se rellena con juegos de Noga o inventados.

### Historia 3 · Tomo un paquete de arranque (P1)

Como persona que empieza un tipo de juego, elijo un paquete, veo el juego o kit base y los repos que lo acompañan, y copio el pedido para mi agente o sumo todo a mi pila.

**Prueba independiente**: cambiar de paquete con clic y con flechas, copiar el pedido y sumar a la pila.

**Criterios**:
1. **PASA** si la lista lateral cambia el paquete con clic y con flechas del teclado, y marca el elegido. **FALLA** si solo funciona con ratón.
2. **PASA** si «Copiar pedido para tu agente» copia un texto con las ligas y una línea por repo. **FALLA** si no copia o copia ligas equivocadas.
3. **PASA** si cada paquete se arma solo con repos de la lista publicada. **FALLA** si nombra un repo que no está en la lista.

### Historia 4 · Juego una idea (P2)

Como persona curiosa, pruebo ideas que casi todo juego usa (por ejemplo salto, caminos, física) en una pantalla jugable con perillas.

**Prueba independiente**: cambiar de pestaña, mover una perilla y jugar con teclado y con botones en pantalla.

**Criterios**:
1. **PASA** si hay pestañas que cambian la idea con clic y flechas. **FALLA** si no cambian.
2. **PASA** si las perillas cambian lo que se ve en vivo. **FALLA** si no hacen nada.
3. **PASA** si se puede jugar con teclado y con botones en pantalla en celular. **FALLA** si en celular no se puede jugar.
4. **PASA** si con «movimiento reducido» la demo no arranca sola. **FALLA** si se mueve sola.
5. **PASA** si la demo está dibujada con piezas propias. **FALLA** si usa la consola, los personajes o los colores de Noga.

### Historia 5 · Busco mi repo (P1)

Como persona que busca algo concreto, escribo en el buscador, filtro por categoría, licencia, lenguaje o tema, ordeno y veo más resultados.

**Prueba independiente**: buscar «física», filtrar por licencia y pulsar «ver más».

**Criterios**:
1. **PASA** si la búsqueda filtra mientras se escribe y la tecla «/» enfoca el buscador. **FALLA** si no.
2. **PASA** si los filtros y el orden funcionan juntos y el contador dice cuántos resultados hay. **FALLA** si el contador no coincide.
3. **PASA** si al inicio se ven todos los primeros resultados permitidos y «ver más» muestra el resto. **FALLA** si se esconden resultados detrás de un candado.
4. **PASA** si cada tarjeta muestra licencia y, cuando aplica, qué compu pide (por ejemplo tarjeta NVIDIA). **FALLA** si falta la licencia.
5. **PASA** si el botón «+» suma el repo a la pila y la barra flotante copia el pedido o los clones. **FALLA** si la pila no se guarda en ese navegador o copia mal.

### Historia 6 · Recorro estantes por categoría y por tema (P2)

**Criterios**:
1. **PASA** si hay estantes por categoría con su conteo real y estantes por tema que cruzan categorías. **FALLA** si los conteos no coinciden.
2. **PASA** si tocar un estante o tema lleva a la lista filtrada. **FALLA** si no filtra.

### Historia 7 · Resuelvo mis dudas (P3)

**Criterios**:
1. **PASA** si hay preguntas plegables: cómo se escogieron, qué quiere decir revisado, si se pueden usar en un juego que vendes, qué hace el botón «+», qué compu piden, y si estamos afiliados. **FALLA** si aparece la pregunta del candado de Noga.
2. **PASA** si las respuestas están en español llano y en inglés. **FALLA** si falta un idioma.

### Historia 8 · La uso en celular y en mi idioma (P1)

**Criterios**:
1. **PASA** si a 390 px y a 1440 px no hay texto cortado ni scroll horizontal. **FALLA** si lo hay.
2. **PASA** si ES y EN cambian todos los textos, incluidos filtros y botones. **FALLA** si queda texto en otro idioma.
3. **PASA** si se puede usar todo con teclado y el foco se ve. **FALLA** si algún control no recibe foco.

### Historia 9 · El resto del sitio sigue igual (P1)

**Criterios**:
1. **PASA** si la portada, las tres rutas, Lo nuevo, el boletín, el kit y el radar no cambian, salvo el paso nuevo en «Ya hago juegos» si Jorge lo aprueba. **FALLA** si cambia otra cosa.
2. **PASA** si el menú y el pie conservan su orden y solo suman la entrada nueva en «Hacer» (y en «Todo el mapa»). **FALLA** si se mueve o se pierde una entrada.
3. **PASA** si la página entra al sitemap y a llms.txt. **FALLA** si no.

---

## Requisitos

- **R1**: Página nueva, propuesta `/repos`, bajo el menú «Hacer».
- **R2**: Orden de secciones como Noga: portada con conteos, juegos para leer, paquetes de arranque, ideas jugables, buscador, estantes por categoría, estantes por tema, preguntas.
- **R3**: Sin candado de ningún tipo.
- **R4**: Solo cosas de gamedev de la Biblioteca de Cosas Chidas y sus fichas en GBrain (ver inventario). Nada copiado de la lista de Noga.
- **R5**: Cada repo: nombre, liga, una línea propia en español llano, licencia, qué compu pide si se sabe, categoría y temas. Estrellas solo con fecha de lectura, o sin estrellas.
- **R6**: Look del brandkit personal y del sitio: tokens 0.3, Outfit e Inter, naranja para la acción, papel y cartón, sin neón.
- **R7**: Textos propios. Nada copiado de Noga.
- **R8**: Moki, si aparece, en escena y escondido como en las demás páginas; nunca pose T, nunca tapa botones.
- **R9**: ES y EN.
- **R10**: Datos en un archivo propio (por ejemplo `repos/repos.json`) para que agregar un repo no toque el diseño.
- **R11**: Nada interno de la flota en la página (rutas, servidores, tokens, notas de instalación).
- **R12**: Publicar solo con revisión de QA bot, gate de Tron y el sí de Jorge. Siempre con rollback.

## Fuera de alcance

- Copiar dibujos, textos, personajes o el candado de Noga.
- Cambiar el Directorio IA o su tope.
- Publicar, fusionar o desplegar desde esta rama.

## SIN DATO

- Nombre final de la entrada del menú y de la ruta.
- Cuántos juegos completos con código abierto hay en la biblioteca (en lo revisado, casi ninguno).
- Licencia de GameDev Craft, OhMyGame, bob y unity-agent-plugin.
- Ligas completas de img2threejs, Motion2Mixamo, dsh-blender y dioramas.
- Si la página lleva versión en inglés desde el día uno (el sitio sí es bilingüe; se asume que sí).

## Preguntas abiertas

1. ¿Ruta `/repos` o `/ia/repos/` (la propuesta del 1-nov)?
2. ¿La sección de juegos para leer se queda aunque la biblioteca casi no tenga juegos completos, o se vuelve «kits y plantillas para leer»?
3. ¿Los repos con veredicto interno «no nos sirve» (Godot, Unity, Bevy, Babylon) entran para el público?
4. ¿Se suma el paso nuevo en la ruta «Ya hago juegos» desde el día uno?
5. ¿Quién arma la página: Gary, que era dueño de la propuesta del 1-nov, u otro?
6. ¿Hay franja jugable con Moki o se omite?
