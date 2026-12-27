# Feature Specification: Página de repos para hacer juegos (`/repos`)

**Canon**: `governance/spec-kit-canon` (Jorge, 7-dic-2026). Formato igual al de `specs/001-estado-actual-game-industry-resources/spec.md`.

**Empresa**: marca personal de Jorge (JorgeSuarez.com.mx), brandkit `brandkit.jorgesuarez.com.mx`.

**Pedido de Jorge**: "Me encantooooooo este sitio! Podemos montar dentro de gamedev.jorgesuarez.com.mx ?!? … No quiero perder nada de lo que ya tenemos. Solo mejorarlo." (27-dic-2026, desde el teléfono). Referencia: https://nogamestudio.xyz/#top

**Aprobación**: Jorge contestó "Sí, arma el spec e invita a Phoenix y Gary" (27-dic-2026). Solo el spec. No autoriza construir ni publicar.

**Forma de deshacer**: borrar la carpeta `specs/002-pagina-repos-gamedev/` en la rama, o cerrar el PR draft sin fusionar. Este spec no cambia ninguna página.

**Feature Branch**: `spec/002-pagina-repos-gamedev`

**Created**: 2026-12-27

**Status**: Borrador. Gary ya mandó su curaduría (27-dic-2026) y quedó metida abajo. Falta el aporte de Phoenix (estructura y sitio), marcado **[PENDIENTE PHOENIX]**. Nada de esto está aprobado por Jorge para construir.

**Input**: Proponer una página nueva de repos y código para hacer juegos, inspirada en el orden y la interacción de Noga, que sume solo lo de gamedev de la biblioteca de cosas chidas y conserve todo lo que ya existe.

## En claro

Hoy gamedev.jorgesuarez.com.mx te dice cómo entrar a la industria, publicar, cobrar, buscar fondos y vender en LATAM. No te enseña código que puedas abrir para construir el juego. Noga hace justo eso con una lista de repos open source.

La propuesta es **una página nueva**, `/repos`, dentro del menú **Hacer**, más **un paso nuevo** en la ruta «Ya hago juegos» de la portada. No se reemplaza la portada ni se quita ninguna página. Se copia el orden y la forma de usar la página de Noga, no sus dibujos, textos, capturas ni su candado. La página queda abierta. Encima de la lista base se suma solo lo de gamedev de la biblioteca de cosas chidas.

## 1. Objetivo

Que una persona que ya hace juegos, o quiere hacerlos, encuentre en un solo lugar código abierto que puede abrir, leer y usar para construir su juego, explicado en una frase y en español, sin salir de la marca personal y sin perder nada de lo que el sitio ya ofrece.

**Para quién**:
- Quien ya tiene un prototipo o un juego en camino (ruta «Ya hago juegos»).
- Quien está aprendiendo a programar juegos y quiere leer juegos reales.
- Quien arma juegos con agentes de código (Claude Code, Codex y similares) y busca skills y repos de gamedev.

## 2. Inventario de lo que existe hoy (se conserva todo)

Revisado en vivo el 27-dic-2026, hora de México. Las 27 URLs del sitemap `https://gamedev.jorgesuarez.com.mx/sitemap.xml` respondieron 200. El repo es `jorgefsb/game-industry-resources`, `main` en `1377fb4` (25-dic-2026).

### Menú (cinco grupos, leídos de la portada)

| Grupo | Ligas |
|---|---|
| Empezar | Cómo entrar (`entrar.html`), Guías (`guias/`), Dónde te metes (`ciclo.html`), El CV perfecto (`guides/cv.html`), Kit de arranque (`kit.html`) |
| Hacer | Calculadora de presupuesto (`presupuesto.html`), Fondos y convocatorias (`convocatorias.html`), Production Tools (`tools.html`), Directorio IA (`ia/`) |
| Vender | Marketing Playbook (`marketing.html`), GameStory (`https://gamestory.jorgesuarez.com.mx/`, externo) |
| Chamba | Jobs & Career (`jobs.html`), Studios DB (`database.html`), Ecosistema MX (`ecosistema.html`), INDI-ES (`mexico-indie.html`) |
| Industria | Radar de la industria (`industria.html`), Noticias (`noticias/`), Actividad (`actividad.html`), Fuentes y gracias (`gracias.html`) |
| Botón | «🎮 Unirme» (`https://club.uetc.mx`), selector ES / EN |

### Portada «¿Dónde estás hoy?»

- **01 Quiero entrar**: Lee cómo entrar · Ve dónde te metes · Arma tu CV · Busca chamba.
- **02 Ya hago juegos**: Publica en Steam desde México · Llévate el kit de arranque · Busca fondos y convocatorias · Calcula cuánto cuesta · Súmale IA donde sí sirve · Vende tu juego.
- **03 Tengo un estudio**: Ubica el volumen · Conoce el ecosistema · Mira a otros estudios · Sigue lo que se mueve.
- Bloques: Lo nuevo, Boletín («Un correo a la semana para avanzar tu juego»), Kit de arranque («Paga con un post», siete plantillas), Directorio IA, Productos, Radar de la industria, «Este mapa se arma con trabajo de otros», Todo el mapa (pie con los cinco grupos).

### Las 27 URLs del sitemap

| # | URL | Título o encabezado en vivo |
|---|---|---|
| 1 | `/` | ¿Dónde estás hoy? |
| 2 | `/ia/` | Las herramientas de IA que sí sirven para hacer tu juego |
| 3 | `/ia/patrocina/` | Pon tu herramienta frente a gamedevs de Latinoamérica |
| 4 | `/ia/destacado-grok-bot/` | Destacado for Grok Bot |
| 5 | `/ia/llms.txt` | (texto para modelos) |
| 6 | `/tools` | PRODUCTION TOOLS |
| 7 | `/jobs` | LEVEL UP YOUR CAREER |
| 8 | `/database` | LATAM STUDIOS DB |
| 9 | `/marketing` | MARKETING PLAYBOOK |
| 10 | `/guides/cv` | El CV Perfecto |
| 11 | `/industria` | Radar de la industria: qué informes hay y qué dicen |
| 12 | `/ecosistema` | Ecosistema MX |
| 13 | `/ciclo` | Dónde te metes |
| 14 | `/noticias/` | Noticias gamedev MX y LATAM |
| 15 | `/historico/2024-2025/` | Archivo: Pulso 2024-2025 |
| 16 | `/kit` | Paga con un post |
| 17 | `/gracias` | Fuentes y gracias |
| 18 | `/presupuesto` | ¿Cuánto cuesta tu juego? |
| 19 | `/entrar` | Cómo entrar a gamedev en LATAM (sin humo) |
| 20 | `/mexico-indie` | INDI-ES no entra como nuestra base. |
| 21 | `/actividad` | Esto no es la verdad de la industria. |
| 22 | `/guias/publicar-juego-en-steam-desde-mexico` | Cómo publicar tu juego en Steam desde México |
| 23 | `/guias/` | Guías para hacer y vender tu juego desde Latinoamérica |
| 24 | `/convocatorias` | Fondos, convocatorias y eventos |
| 25 | `/guias/cuanto-cuesta-hacer-un-videojuego-indie` | Cuánto cuesta hacer un videojuego indie en Latinoamérica |
| 26 | `/guias/cobrar-en-dolares-desde-mexico` | Cómo cobrar en dólares desde México por tu juego o tu trabajo |
| 27 | `/guias/como-presentar-tu-juego-a-un-publisher` | Cómo presentar tu juego a un publisher: qué piden y qué mandar |

### Vivas pero fuera del sitemap (también se conservan)

| URL | Encabezado | Nota |
|---|---|---|
| `/productos/` | Productos | Ligada desde el bloque Productos de la portada |
| `/productos/cheatcode1k/` | CheatCode1k | Producto |
| `/productos/disenador-sitios/` | Diseñador para sitios | Producto |

`/repos` respondió 404 el 27-dic-2026: la ruta está libre.

**Regla de conservación**: ninguna de estas páginas, ligas, textos, datos, formularios ni el kit cambian por esta función, salvo dos añadidos: una liga nueva en el grupo Hacer del menú y del pie, y un paso nuevo en la ruta «Ya hago juegos».

## 3. Estructura propuesta

### 3.1 Dónde vive

- **URL**: `/repos` (archivo `repos.html`, con la misma regla de URL limpia que ya usa `/tools`). **[PENDIENTE PHOENIX: confirmar ruta y nombre visible, por ejemplo «Repos para hacer juegos» o «Código para tu juego».]**
- **Menú**: grupo **Hacer**, después de Directorio IA. También en «Todo el mapa» del pie y en el pie de las páginas internas que repiten el menú. **[PENDIENTE PHOENIX: confirmar orden dentro de Hacer y en qué archivos vive el menú repetido.]**
- **Portada**: un paso nuevo en «02 Ya hago juegos», por ejemplo «Abre código para tu juego · Repos open source explicados en una frase». La portada no cambia de diseño. **[PENDIENTE PHOENIX: posición del paso dentro de la ruta.]**
- **Directorio IA (`/ia/`)** se queda aparte: es de herramientas con precio verificado. `/repos` es de código y repos. Cada página puede tener una liga a la otra, sin mezclar catálogos.

### 3.2 Orden de la página (emula a Noga)

1. **Portada de la página**: título, una frase de qué hay y el conteo de repos, sacado de nuestros datos, con la fecha en que se revisaron.
2. **Juegos reales que se pueden leer**: juegos con código abierto, para elegir el más parecido al tuyo.
3. **Packs de arranque por juego**: un juego que ya funciona más los repos para hacer tu versión. Aquí pueden entrar packs armados con la biblioteca (por ejemplo, skills de agentes para gamedev).
4. **Mecánicas jugables**: demos chicas que corren en la página. **[PENDIENTE PHOENIX: si entran en la primera versión o después.]**
5. **Buscador y filtros**: texto, licencia, lenguaje, tema y orden.
6. **Estantes por categoría**.
7. **Por tema**.
8. **Preguntas**: qué significa verificado, cómo se eligieron, si se pueden usar en un juego que vendes, a quién pertenecen los repos.
9. **Estante propio «De la biblioteca de Jorge»**: piezas de gamedev de la biblioteca de cosas chidas, con su fuente. Puede ir arriba, como lo nuestro, o como filtro. **[PENDIENTE PHOENIX + GARY]**

### 3.3 Idioma y marca

- Español por defecto e inglés con `?lang=en`, igual que el resto del sitio (`data-es` / `data-en`).
- Estilos con los tokens y juice que ya usa el sitio (`brand/0.3`, `juice/1.2.0`). Nada de otra marca.

## 4. Qué se emula de Noga y qué no se copia

Lo que se vio en https://nogamestudio.xyz/ el 27-dic-2026: H1 «300 open-source repos for making games», secciones «What a repo can become», «Starter packs by game», «Play the good parts», «Find your repo», «By category», «By topic» y «Questions». Su `repos.js` trae 300 repos, 16 categorías y 24 temas, y 22 juegos en su lista de juegos. Tiene un candado: `config.js` pide pegar la liga de un post de @defileo.

| Se emula (orden e interacción) | No se copia |
|---|---|
| Portada con conteo y fecha de revisión | Personajes pixel y «héroes» dibujados por ellos |
| Juegos reales que se pueden leer | Capturas y clips de su sitio |
| Packs de arranque por juego | Sus textos, frases y nombres de sección tal cual |
| Mecánicas jugables en la página | El candado que pide pegar un post de @defileo |
| Buscador con filtros de licencia, lenguaje y tema, y orden | Su marca, logo y nombre «nogamestudio» |
| Estantes por categoría y por tema | Sus descripciones de una frase copiadas palabra por palabra |
| Preguntas frecuentes | |
| Botón «＋» para armar tu stack y copiar comandos (opcional) | |

**Lista base**: los datos de repos de Noga (nombres, estrellas, licencias) son hechos públicos de GitHub, pero su selección y sus textos son de ellos. **[PENDIENTE: decisión de Jorge sobre usar su lista como base o rehacer la selección desde GitHub con criterios propios. Recomendación: rehacer o reverificar desde GitHub y escribir descripciones propias en español.]**

**Candado**: la recomendación es página abierta. El kit ya usa «paga con un post» para las plantillas; si algún día se quiere un candado aquí, sería esa mecánica propia y con el sí de Jorge. Fuera de esta versión.

## 5. Cómo entra la biblioteca (solo gamedev)

Fuente: GBrain `registry/biblioteca-cosas-chidas` (registro y timeline), leída el 27-dic-2026. La biblioteca mezcla de todo (video, SEO, ventas, voz). Solo entra lo que es de hacer juegos. Esta lista es de candidatos sacados de esa fuente; **la lista final la decide Gary**.

| Pieza | Qué es (según la fuente) | Dónde está en la fuente |
|---|---|---|
| Curso «How to Build your own Game in Unity with Claude Opus 5.5» (@rewind02) | Curso para conectar Claude al editor de Unity | Registro, 2026-12-07 |
| OpenGame (nexu-io/opengame) | Estudio de juegos con agentes, plantillas jugables HTML5/Three.js | Registro, 2026-11-26 |
| Consola de desarrollo dentro del juego | Método: panel de depuración dentro del juego | Registro, 2026-11-26 |
| GameDev Craft (ndragun92/gamedev-craft) | 19 Agent Skills + 60 lecciones de gamedev | Timeline, 2026-12-18 |
| Agent Sprite Forge (0x0funky/agent-sprite-forge) | Sprites, animaciones y mapas con IA | Timeline, 2026-11-01 |
| Agent Game Forge (0x0funky/agent-game-forge) | IDE local para armar juegos 2D con agentes | Timeline, 2026-11-01 |
| Pixel Art Atlas 1.4M (Angais, Hugging Face) | Sprites 16x16, CC0, marcado USABLE por Jorge | Timeline, 2026-11-08 |
| Pixel Art Lighter | Normales y máscaras de luz desde un sprite | Timeline, 2026-11-06 |
| Claude Code Game Studios (Donchitos) | Agentes y flujos como un estudio | Timeline, 2026-11-08 y 2026-12-08 |
| awesome-gamedev-agent-skills (gamedev-skills) | Skills de desarrollo de juegos para agentes | Timeline, 2026-11-21 y 2026-12-08 |
| gamedev-skills importadas | 3 skills de gamedev importadas | Timeline, 2026-11-06 |
| Reference to Game (gokayfem) | De una imagen o idea a un juego jugable | Registro, 2026-11-09 |
| OhMyGame (WhiteTowerAI/ohmygame) | Estudio de juegos con IA open source | Timeline, 2026-12-08 |
| Game-Anything (HKUDS/Game-Anything) | De un tema a un juego de navegador con un agente | Timeline, 2026-12-12 |
| 10 repos «AAA» de Mnilax | Jolt, ozz-animation, Recast, Terrain3D, godot_voxel, FastNoise2, Material Maker, Effekseer, The Forge, meshoptimizer | Timeline, 2026-11-01 |
| Bonsai: imagen a héroe 3D animado | Pipeline Meshy, Tripo, TRELLIS.2, Hunyuan3D, UniRig, Mixamo | Timeline, 2026-11-01 |
| 20 repos de estudio de videojuegos (@cryptowluha) | UniRig, Bevy, PlayCanvas, OBS y otros, en 6 grupos | Timeline, sección 2026-12-20 |
| 3D OS / scenario-labs/skills | Skills de arte 3D para juegos | Timeline, 2026-12-20 |
| Stack de 10 repos para equipo autónomo de gamedev (@0xChaseTM) | just, pixelmatch, Blender, Dear ImGui y otros | Timeline, 2026-12-21 |
| UniMate | Animación y rigging 3D | Timeline, 2026-12-21 |
| Humanoit 1.2 | Personajes 3D desde fotos | Timeline, 2026-12-20 |
| 14 repos de estudio de juego (@HoodieFade_) | Detalle en `reference/14-repos-game-studio-2026-12-26` | Timeline, 2026-12-26 |
| 20 repos de estudio 3D (@m4lkxx) | Detalle en `reference/m4lkxx-20-repos-3d-game-studio-2026-12-26` | Timeline, 2026-12-26 |
| Pack de prompts y playbook de juegos 3D con Opus 5.6, gameprompts.pages.dev (@cryptowluha) | Prompts para juegos 3D hechos con código | Timeline, 2026-12-25 |

**Cruce con la lista de Noga** (hecho con el `repos.js` público de Noga, 27-dic-2026): de 65 repos de gamedev nombrados en esas entradas de la biblioteca, 23 ya están en los 300 de Noga (por ejemplo three.js, godot, Bevy, Claude-Code-Game-Studios, awesome-gamedev-agent-skills, Agent Sprite Forge, OhMyGame) y 42 no están (por ejemplo OpenGame, GameDev Craft, Agent Game Forge, Game-Anything, jsfxr). Los que ya están no se duplican: se marcan como «de la biblioteca». Los que no están son el valor extra de la biblioteca.

**Reglas de entrada**:
1. Solo piezas de hacer juegos. Nada de video general, SEO, ventas ni voz.
2. Los veredictos «sirve ahora / después / no» de las fichas del 26-dic son para Moki Studio interno, no para el público. Un repo marcado «no nos sirve» para Moki (por ejemplo Godot o Unity) puede servirle a un visitante. Gary lo confirmó el 27-dic. En la página pública no se muestra ese veredicto, o se muestra solo con el contexto «para nuestros juegos de navegador». Unity, Godot y Unreal no salen como «no».
3. Cada pieza lleva su liga original y, si es repo, licencia y fecha de revisión. No se inventan conteos: el número que se muestre sale de contar los datos publicados.
4. Piezas internas o sin liga pública no se publican. Gary marcó `one-line-3d-game` como guardado condicionado, piloto 3D con candados: no va a la página pública mientras no tenga liga pública clara.
5. No se publican notas internas de la biblioteca (veredictos, hardware, nombres de servidores).

### Curaduría de Gary (27-dic-2026)

Gary leyó `registry/biblioteca-cosas-chidas` completa y las fichas `reference/14-repos-game-studio-2026-12-26`, `reference/m4lkxx-20-repos-3d-game-studio-2026-12-26` y `reference/rewind02-unity-guia-2026-12-07`. Es su aporte al spec, no una decisión de Jorge.

**Entra, porque es de gamedev**
- Curso Unity con Claude Opus 5.5 (@rewind02). Evaluado, en biblioteca, sin instalar.
- OpenGame. Adoptar el método. No se instala el Studio.
- GameDev Craft. En cola para Moki.
- Agent Sprite Forge. Piloto aprobado por Jorge el 1-nov.
- Pixel Art Atlas 1.4M. Usable por canon del 8-nov, con condiciones: revisar cada sprite, nada de marcas ajenas, revisar licencia de Krea. Bajarlo necesita el OK de Jorge, así que no se publica el archivo, solo la referencia si tiene liga pública.
- 14 repos del 26-dic (@HoodieFade_) y 20 repos del estudio 3D del 26-dic (@m4lkxx), incluidos los que para Moki salieron «no», porque ese «no» no es para el visitante.
- También: Shader Skills, animation-principles, Reference to Game, consola de desarrollo dentro del juego, Ludo CLI (solo la caja gratis), earshot, Pixel Art Lighter, scenario-labs/skills de side-scroller, gamedev-skills, Bonsai mascota en Three.js, Game Development Cheat Sheet y Deconstructor of Fun, pack de prompts y playbook de juegos 3D con Opus 5.6 y gameprompts.pages.dev, Agent Game Forge, Game-Anything (ideas, no motor), OhMyGame, 67.js, Polyfork, plugin oficial de Unity para Grok Build, Xsolla AI Toolkit, Humanoit 1.2, 3D OS, UniMate, stack 3D del 22-dic, 20 repos del 20-dic, stack de 10 repos del 21-dic, 10 repos AAA de Mnilax, y Motor de Juegos ecosistema (es un sitio, no un repo).

**Se queda fuera**
- Pagos, SEO y marketing: Dodo vs Stripe, seo-skills, marketingskills, OpenAEO.
- Video y motion: rea-video, Buzzy, Motion Lab, motion-video-kit, video-shotcraft, Video to CSS, DualView.
- Diseño web: ScrollWorld, ScrollCraft, Himanshu, awesome-design-md, Stageshow, FlashForward, extracción de estilo.
- Herramientas de la flota: ActivityWatch, Roma, Herdr, Spec Kit, OpenHands, ComfyUI, notebooklm-py, Hermes Voice, PWA/Tauri, Remate.
- Image to Sculpt y el resto de gokayfem archivado. AudioGhost AI, descartado. Bonsai de imagen a héroe 3D, solo referencia interna. BytePlus GameForge, es una presentación. git-filter-repo y Graphify. xQc por voz y la elicitación de diálogos.

La búsqueda de GBrain venía degradada. Gary dice que leyó la página de la biblioteca completa, pero puede haber alguna entrada suelta.

## 6. User Stories y criterios de aceptación

### User Story 1 - Encontrar la página sin perder el mapa (P1)

La persona entra por el menú Hacer o por la ruta «Ya hago juegos» y llega a `/repos`.

**Acceptance Scenarios**:
1. **Given** cualquier página que hoy muestra el menú, **When** carga después del cambio, **Then** el menú tiene las mismas ligas de hoy más una liga a `/repos` en Hacer, y ninguna liga de hoy falta.
2. **Given** la portada, **When** carga, **Then** «¿Dónde estás hoy?», las tres rutas, Lo nuevo, el boletín, el kit, Directorio IA, Productos y el radar siguen igual, y «Ya hago juegos» tiene un paso más que lleva a `/repos`.
3. **Given** las 27 URLs del sitemap y las 3 de `/productos/`, **When** se comparan antes y después, **Then** todas responden igual que hoy.

### User Story 2 - Buscar y filtrar repos (P1)

**Acceptance Scenarios**:
1. **Given** `/repos`, **When** la persona escribe en el buscador o elige licencia, lenguaje o tema, **Then** solo quedan los repos que coinciden, y el conteo visible coincide con las tarjetas mostradas.
2. **Given** un filtro sin resultados, **When** se aplica, **Then** la página lo dice y ofrece limpiar filtros.
3. **Given** `/repos?lang=en`, **When** carga, **Then** los textos están en inglés.

### User Story 3 - Leer un juego real y armar un pack (P2)

**Acceptance Scenarios**:
1. **Given** la sección de juegos reales, **When** la persona pica un juego, **Then** llega al repo original en su sitio.
2. **Given** un pack de arranque, **When** se abre, **Then** muestra el juego base y los repos del pack, cada uno con su liga.

### User Story 4 - Ver lo de la biblioteca, solo gamedev (P2)

**Acceptance Scenarios**:
1. **Given** el estante de la biblioteca, **When** carga, **Then** cada pieza está en la lista aprobada por Gary y tiene su liga original.
2. **Given** una pieza de la biblioteca que ya está en la lista base, **When** se muestra, **Then** aparece una sola vez, marcada como de la biblioteca.

### User Story 5 - Página abierta y en la marca (P1)

**Acceptance Scenarios**:
1. **Given** `/repos`, **When** carga, **Then** no pide registro, correo ni post para ver la lista.
2. **Given** `/repos`, **When** se revisa el diseño, **Then** usa los tokens y estilos del sitio y no tiene dibujos, capturas ni textos de Noga.
3. **Given** un celular de 375 px de ancho, **When** carga, **Then** no hay scroll horizontal y los filtros se pueden usar.

## 7. Fuera de alcance

- Cambiar la portada, las rutas o cualquier página existente, salvo los dos añadidos dichos.
- Publicar, fusionar o desplegar. Todo vive en rama y PR draft hasta el sí de Jorge.
- Candado o pago con post en esta página.
- Mezclar con el Directorio IA o cambiar su catálogo.
- Copiar dibujos, capturas, textos o código de Noga.
- Cuentas de usuario, comentarios o guardar favoritos en servidor.

## 8. Rollback

- **Del spec**: borrar `specs/002-pagina-repos-gamedev/` o cerrar el PR draft.
- **De la página, cuando exista**: como es una página nueva más dos añadidos, se revierte el commit que la agrega. Se quitan `repos.html`, sus datos y estilos propios, la liga del menú y el paso de la ruta. Ninguna otra página depende de ella.
- Antes de publicar, guardar el commit de `main` que está en vivo para volver a él.

## 9. SIN DATO / pendiente

1. Aporte de Phoenix sobre estructura, ruta, nombre y orden del menú.
2. Aporte de Gary: recibido el 27-dic-2026 y metido en la sección 5. Falta que Jorge lo vea.
3. Decisión de Jorge sobre usar la lista de Noga como base o rehacerla desde GitHub.
4. Si las mecánicas jugables entran en la primera versión.
5. Cómo se despliega el sitio (ya estaba como SIN DATO en el spec 001).
