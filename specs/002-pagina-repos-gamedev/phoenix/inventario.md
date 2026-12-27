# Inventario · página nueva de repos para hacer juegos (inspirada en Noga)

**Rama**: `spec/gamedev-repos-noga` (solo spec, nada construido)
**Fecha**: 27-dic-2026, hora de Ciudad de México
**Pedido**: Jorge, vía Moona (ask-o26yeh). No tocar el sitio publicado.
**Estado**: borrador para revisión de Moona y Jorge

Este archivo junta tres cosas: qué tiene y cómo se usa la página de Noga, cómo está armado hoy gamedev.jorgesuarez.com.mx, y qué cosas de gamedev hay en la Biblioteca de Cosas Chidas que podrían entrar a la página nueva.

## Fuentes revisadas

| Fuente | Qué se leyó | Nota |
|---|---|---|
| https://nogamestudio.xyz/ | HTML en vivo del 27-dic-2026, su archivo de datos y su código de interacción; capturas de página completa | Solo lectura |
| Repo `jorgefsb/game-industry-resources` | Copia local en `/workspace/noga-gamedev/repo`, rama main en `1377fb4` (25-dic-2026 05:36 hora de México), igual a origin/main al revisar | Solo lectura |
| Sitio en vivo gamedev.jorgesuarez.com.mx | Portada, menú, sitemap | `/repos`, `/repos/` y `/ia/repos/` responden 404 hoy |
| Brandkit personal | https://brandkit.jorgesuarez.com.mx/ y `brand/0.3/tokens.css` del repo | |
| Biblioteca de Cosas Chidas | GBrain `registry/biblioteca-cosas-chidas` (registro y línea de tiempo) | La búsqueda de GBrain avisó cobertura parcial; se leyó la página completa |
| Propuesta previa de repos | GBrain `plan/gamedev-repos-agentes-2026-11-01` e `inbox/spark-a-gary-ia-repos-2026-11-01` | Proponía `/ia/repos/`, nunca se publicó |
| Listas del 26-dic | GBrain `reference/14-repos-game-studio-2026-12-26` y `reference/m4lkxx-20-repos-3d-game-studio-2026-12-26` | Jorge pidió guardarlas en la biblioteca |
| Drive | Búsqueda de «cosas chidas» y «noga» | Sin documento útil de la biblioteca |

---

## 1. Noga: secciones en orden

Noga es una lista de 300 repos abiertos para hacer juegos, de @defileo. Aquí se anota el orden y la interacción, no sus dibujos ni sus textos.

| # | Sección | Qué muestra | Interacción |
|---|---|---|---|
| 0 | Barra superior | Logo, saltos a Games, Starter packs y All 300, cambio de tema claro/oscuro, liga a @defileo | Los saltos llevan a cada sección. El tema se guarda en el navegador |
| 1 | Portada con conteo | Título grande, frase de entrada, dos botones («See the games», «Get a starter pack»), fecha de revisión contra GitHub, tarjeta «What's inside» con tres conteos (300 repos, 2.7M estrellas, 16 categorías) | Los conteos suben animados al cargar. **A la derecha está el candado**: un formulario de 3 pasos que pide pegar la liga del último post de @defileo. Mientras no se pega, la lista completa está cerrada |
| 2 | Franja jugable de héroes | Personajes pixel que caminan sobre una línea; cada uno carga el nombre de un repo | Se puede tocar un héroe, aventarlo y juntar monedas. Botón «Say hi». Es decoración jugable |
| 3 | «What a repo can become» | 22 juegos reales con código abierto, en mosaico de capturas con nombre, una línea, motor y estrellas | Filtro por tamaño: todos, proyectos grandes, medianos, chicos y fáciles de leer. Cada tarjeta abre el repo en GitHub (bloqueado si no se abrió el candado) |
| 4 | «Starter packs by game» | 8 packs. Lista lateral de packs; al centro la imagen del juego base; a la derecha el pack: juego base más cinco repos, cada uno con una línea | Se cambia de pack con clic o con flechas del teclado. Botón para copiar el pedido para tu agente y botón «Add all to my stack». El botón de copiar dice «Unlock this pack» si el candado sigue cerrado |
| 5 | «Play the good parts» | Cinco ideas que casi todo juego usa, corriendo en vivo dentro de una consola dibujada: Movement, Pathfinding, Caves, Physics, Particles | Pestañas con clic o flechas. Perillas (deslizadores) que cambian el comportamiento, por ejemplo salto y gravedad. Se juega con flechas y botones A y B en pantalla o teclado. Contadores en vivo (monedas, tiempo en el aire). Abajo, ligas a repos relacionados |
| 6 | Tarjetas de categoría destacadas | Tres tarjetas grandes de color con conteo (por ejemplo agentes, pixeles y modelos, jugar juntos) | Llevan al estante o filtro correspondiente |
| 7 | «Find your repo» | Buscador de texto, fichas por categoría con conteo, filtros de licencia, lenguaje y tema, orden (juegos primero, más estrellas, actualizado hace poco, nombre), contador de resultados | Busca mientras escribes. La tecla «/» enfoca el buscador. Muestra 24 y luego «Show more». Cada tarjeta: imagen, autor, nombre, una línea, estrellas, lenguaje, licencia, fecha, botón copiar y botón «+» para tu pila. Sin candado abierto solo se ven 8 y el botón dice «Unlock all» |
| 8 | «By category» | Dieciséis estantes, ordenados por estrellas | Cada estante agrupa sus repos |
| 9 | «By topic» | 24 temas que cruzan categorías (2D, 3D, Pixel art, Shaders, Physics, Multiplayer, Procedural, AI agents, etc.) | Cada tema filtra la lista |
| 10 | «Questions» | Seis preguntas plegables: por qué se pega la liga del post, qué significa verificado, cómo se escogieron, si se pueden usar en un juego que vendes, qué hace el botón «+», si están afiliados | Se abren y cierran |
| 11 | Pie | Crédito, fecha de lectura de números, volver arriba | |
| 12 | Barra flotante de la pila | Aparece abajo cuando tienes repos en tu pila: cuántos, «Copy prompt», «Copy clones», limpiar | La pila se guarda solo en ese navegador |

**Candado (no se copia)**: pide la liga del post de @defileo, revisa solo que la liga tenga la forma correcta y recuerda la apertura en ese navegador. Sin abrir, bloquea las ligas a GitHub, los botones de copiar y sumar, y deja ver solo 8 repos.

**Otras notas de interacción**: respeta «movimiento reducido» del sistema. Las tarjetas sin imagen usan un icono pixel dibujado a partir del nombre del repo.

**Datos de Noga (solo como referencia de estructura)**: cada repo trae nombre, una línea, categoría, estrellas, lenguaje, fecha, licencia, tipo de licencia (permisiva, copyleft o «léela primero») y temas. Los juegos traen imagen, título, motor, tamaño y una línea.

---

## 2. gamedev.jorgesuarez.com.mx hoy

### Menú por intención (desde el 10-nov-2026)

| Grupo | Entradas |
|---|---|
| Empezar | Cómo entrar · Guías · Dónde te metes · El CV perfecto · Kit de arranque |
| **Hacer** | Calculadora de presupuesto · Fondos y convocatorias · Plantillas para producir (tools.html, «Production Tools» en textos previos) · Directorio IA (ia/) |
| Vender | Cómo dar a conocer tu juego · GameStory |
| Chamba | Empleo y carrera · Estudios · Ecosistema MX · INDI-ES |
| Industria | Radar de la industria · Noticias · Actividad · Fuentes y gracias · Unirme |

Además: selector ES / EN, botón «Unirme» y liga a JorgeSuarez.com.mx. El pie repite «Todo el mapa» con las mismas entradas.

### Portada

1. «¿Dónde estás hoy?» con tres rutas:
   - **01 Quiero entrar**: Lee cómo entrar · Ve dónde te metes · Arma tu CV · Busca chamba.
   - **02 Ya hago juegos**: Publica en Steam desde México · Llévate el kit de arranque · Busca fondos y convocatorias · Calcula cuánto cuesta · Súmale IA donde sí sirve · Vende tu juego.
   - **03 Tengo un estudio**: Ubica el volumen · Conoce el ecosistema · Mira a otros estudios · Sigue lo que se mueve.
2. Lo nuevo (novedades semanales).
3. Boletín.
4. Kit de arranque «Paga con un post» (la primera plantilla es libre; las demás se abren al compartir o con tu correo).
5. Directorio IA, Productos, Radar, Fuentes y gracias.

### Look del sitio

- Tokens de marca 0.3 en el repo: fondo #0A0A0A, tarjeta #161616, naranja #FF6B35, ámbar #FFA500, papel #F4E8D5, kraft #B99168, tinta #22211F. Titulares Outfit, texto Inter.
- Brandkit personal: «Usar naranja para guiar la acción; evitar neón, RGB y acabados plásticos». Papel, cartón, fibras y sombras de contacto. Moki es el alter ego de Jorge (cartón naranja, casco crema, visor oscuro, parche MOKI en su oreja derecha). Prohibido Moki en pose T o pegado de catálogo en piezas finales.
- El archivo `BRAND-GUIDELINES.md` del repo todavía describe el estilo viejo «Retro Arcade Terminal» con neón. No se usa como guía: manda el brandkit personal.
- Paquete juice 1.2.0: menú «Juega», sonidos cortos y Moki escondido. En la portada hay 7 escondites de Moki y se muestran 5 por día. Reglas de juice: Moki nunca se espeja, nunca tapa un botón y no usa loops permanentes; todo respeta movimiento reducido.
- Bilingüe: cada texto trae su versión en `data-es` / `data-en`, y hay `?lang=en`.
- Se sirve como archivos estáticos de un Worker de Cloudflare. Hay sitemap, llms.txt y robots abierto.

### Antecedente: la página de repos que se propuso el 1-nov

Jorge pidió el 1-nov-2026 una página nueva `/ia/repos/`, «Código abierto para hacer juegos con agentes», con tarjetas del Directorio IA, ligada desde /ia/ y desde ciclo.html. Cada tarjeta: nombre, liga, qué hace en una línea, licencia, qué compu pide (marca si pide tarjeta NVIDIA) y etapa del ciclo. Hoy `/ia/repos/` responde 404: no se publicó. La página nueva de este spec puede absorber esa propuesta (ver preguntas abiertas).

---

## 3. Candidatos de gamedev en la Biblioteca de Cosas Chidas

Regla: solo entra lo que está en la biblioteca o en fichas de GBrain que Jorge pidió guardar en ella. No se copia la lista de Noga. Licencia y estrellas son las que anotó la biblioteca en su fecha; antes de publicar hay que volver a revisarlas en GitHub. Donde falta el dato dice SIN DATO.

### 3a. Repos y herramientas de gamedev

| # | Nombre | Liga | Licencia anotada | Para qué sirve, en una línea | Estado en la biblioteca | Fuente |
|---|---|---|---|---|---|---|
| 1 | three.js | github.com/mrdoob/three.js | MIT | Librería 3D para juegos en el navegador | Sirve ahora (ya es motor de Moki) | reference/m4lkxx-20 |
| 2 | React Three Fiber | github.com/pmndrs/react-three-fiber | MIT | three.js dentro de React | Sirve después | reference/m4lkxx-20 |
| 3 | drei | github.com/pmndrs/drei | MIT | Ayudas para React Three Fiber | Sirve después | reference/m4lkxx-20 |
| 4 | PlayCanvas engine | github.com/playcanvas/engine | MIT | Motor 3D web | No nos sirve (interno) | reference/m4lkxx-20 |
| 5 | Babylon.js | github.com/BabylonJS/Babylon.js | Apache-2.0 | Motor 3D web completo | No nos sirve (interno) | reference/m4lkxx-20 |
| 6 | Godot | github.com/godotengine/godot | MIT | Motor 2D y 3D | No nos sirve (interno) | reference/m4lkxx-20 |
| 7 | Bevy | github.com/bevyengine/bevy | Apache-2.0 o MIT | Motor en Rust | No nos sirve (interno) | reference/m4lkxx-20 |
| 8 | Rapier | github.com/dimforge/rapier | Apache-2.0 | Física 2D y 3D, con versión para navegador | Sirve después | reference/m4lkxx-20 |
| 9 | postprocessing | github.com/pmndrs/postprocessing | Zlib | Efectos de imagen para three.js | Sirve después | reference/m4lkxx-20 |
| 10 | three.quarks | github.com/Alchemist0823/three.quarks | MIT | Partículas para three.js | Sirve después | reference/m4lkxx-20 |
| 11 | Tone.js | github.com/Tonejs/Tone.js | MIT | Audio y música en el navegador | Sirve después | reference/m4lkxx-20 |
| 12 | Playwright | github.com/microsoft/playwright | Apache-2.0 | Pruebas automáticas de navegador | Sirve ahora (para revisar juegos) | reference/m4lkxx-20 |
| 13 | mcp-for-blender | github.com/ahujasid/mcp-for-blender | GPL-3.0 | IA que controla Blender | Sirve después | reference/14 y m4lkxx-20 |
| 14 | unity-mcp | github.com/CoplayDev/unity-mcp | MIT | IA conectada a Unity | No nos sirve (interno) | reference/14 |
| 15 | Unreal_mcp | github.com/ChiR24/Unreal_mcp | MIT | IA conectada a Unreal | No nos sirve (interno) | reference/14 |
| 16 | godot-mcp | github.com/Coding-Solo/godot-mcp | MIT | IA conectada a Godot | No nos sirve (interno) | reference/m4lkxx-20 |
| 17 | genex-desktop | github.com/genex-games/genex-desktop | MIT | Probador de juegos | Sirve después | reference/14 |
| 18 | rigby2d | github.com/jaisurya-dev-art/rigby2d | MIT o Apache-2.0 | Animación 2D | Sirve después | reference/14 |
| 19 | jsfxr | github.com/chr15m/jsfxr | Unlicense | Efectos de sonido en el navegador | Sirve ahora | reference/14 |
| 20 | kokoro | github.com/hexgrad/kokoro | Apache-2.0 | Voces | Sirve después | reference/14 |
| 21 | ACE-Step 1.5 | github.com/ACE-Music/ACE-Step-1.5 | MIT | Música desde texto | Sirve después | reference/14 y biblioteca 9-nov |
| 22 | Claude Code Game Studios | github.com/Donchitos/Claude-Code-Game-Studios | MIT | Plantilla de estudio con agentes para Claude Code | Sirve después, backlog | reference/14 y biblioteca |
| 23 | awesome-gamedev-agent-skills | github.com/gamedev-skills/awesome-gamedev-agent-skills | Apache-2.0 | Skills de desarrollo de juegos para agentes | Sirve ahora (solo leer) | reference/14 y biblioteca |
| 24 | Material Maker | github.com/RodZill4/material-maker | MIT | Texturas procedurales con nodos | Piloto para Moki Studio | reference/14 y biblioteca 1-nov |
| 25 | TRELLIS.2 | github.com/microsoft/TRELLIS.2 | MIT | Imagen a 3D, pide NVIDIA de 24 GB | No nos sirve (interno) | reference/14 y spark 1-nov |
| 26 | UniRig | github.com/VAST-AI-Research/UniRig | MIT | Esqueleto automático 3D, pide NVIDIA | No nos sirve (interno) | reference/14 y spark 1-nov |
| 27 | HY-Motion 1.0 | github.com/Tencent-Hunyuan/HY-Motion-1.0 | Licencia Tencent | Animación 3D desde texto, pide NVIDIA | No nos sirve (interno) | reference/14 y spark 1-nov |
| 28 | Hunyuan3D 2.x | github.com/Tencent-Hunyuan/Hunyuan3D-2 | Licencia Tencent (no aplica en UE, Reino Unido ni Corea) | Imagen o texto a 3D, pide NVIDIA | No nos sirve (interno) | reference/m4lkxx-20 y spark 1-nov |
| 29 | JoltPhysics | github.com/jrouwe/JoltPhysics | MIT | Física 3D | Referencia gamedev | biblioteca 1-nov (Mnilax) |
| 30 | ozz-animation | github.com/guillaumeblanc/ozz-animation | MIT | Animación de esqueletos | Referencia gamedev | biblioteca 1-nov |
| 31 | recastnavigation | github.com/recastnavigation/recastnavigation | Zlib | Mallas de navegación y caminos | Referencia gamedev | biblioteca 1-nov |
| 32 | Terrain3D | github.com/TokisanGames/Terrain3D | MIT | Terrenos para Godot 4 | Referencia gamedev | biblioteca 1-nov |
| 33 | godot_voxel | github.com/Zylann/godot_voxel | MIT | Mundos de vóxeles en Godot | Referencia gamedev | biblioteca 1-nov |
| 34 | FastNoise2 | github.com/Auburn/FastNoise2 | MIT | Ruido procedural | Referencia gamedev | biblioteca 1-nov |
| 35 | Effekseer | github.com/effekseer/Effekseer | MIT | Editor de partículas | Referencia gamedev | biblioteca 1-nov |
| 36 | The Forge | github.com/ConfettiFX/The-Forge | Apache-2.0 | Base de render multiplataforma | Referencia gamedev | biblioteca 1-nov |
| 37 | meshoptimizer | github.com/zeux/meshoptimizer | MIT | Simplifica y comprime modelos 3D | Referencia gamedev | biblioteca 1-nov |
| 38 | agent-sprite-forge | github.com/0x0funky/agent-sprite-forge | MIT | De una imagen a sprites y animaciones | Piloto aprobado en Moki Studio | biblioteca 1-nov |
| 39 | agent-game-forge | github.com/0x0funky/agent-game-forge | Apache-2.0 | IDE local para juegos 2D con agentes (en desarrollo) | Guardado como referencia | biblioteca 1-nov |
| 40 | img2threejs | SIN DATO (la biblioteca no anota la liga completa) | SIN DATO | Pack de 7 repos de IA para video y 3D | HOLD 3D | biblioteca 26-oct (romandevz) |
| 41 | Motion2Mixamo | SIN DATO | SIN DATO | Mismo pack | HOLD 3D | biblioteca 26-oct |
| 42 | dsh-blender | SIN DATO | SIN DATO | Mismo pack | HOLD 3D | biblioteca 26-oct |
| 43 | dioramas | SIN DATO | SIN DATO | Mismo pack | HOLD 3D | biblioteca 26-oct |
| 44 | video-shotcraft | github.com/Vincentwei1021/video-shotcraft | Apache-2.0 | Trailers y videos con Remotion | Instalado | spark 1-nov |
| 45 | Reference to Game | github.com/gokayfem/reference-to-game | MIT el código | De una imagen o idea a un juego jugable con su estilo | Guardado condicionado; propuesto en PR draft #49 | biblioteca 9-nov |
| 46 | Shader Skills | github.com/gokayfem/shader-skills | MIT | Skill y librería de efectos visuales | Evaluado | biblioteca 9-nov |
| 47 | animation-principles | github.com/dylantarre/animation-principles | MIT | 144 skills de los 12 principios de animación, también para juegos | Instalado parcial | biblioteca 27-nov |
| 48 | OpenGame | github.com/nexu-io/opengame | Apache-2.0 | Estudio de juegos con agentes y plantillas jugables; trae telemetría prendida | Evaluado | biblioteca 26-nov |
| 49 | 67.js | github.com/codepawl/67.js | MIT | Motor 3D manejado por agentes | En espera | biblioteca 8-nov |
| 50 | Game-Anything | github.com/HKUDS/Game-Anything | MIT | Kit para que un agente arme juegos de navegador | Tomar ideas y plantillas | biblioteca 12-dic |
| 51 | GameDev Craft | github.com/ndragun92/gamedev-craft | SIN DATO | 19 skills y 60 lecciones de gamedev | En cola | biblioteca 18-dic |
| 52 | OhMyGame | github.com/WhiteTowerAI/ohmygame | SIN DATO | Estudio de juegos con IA | Backlog | biblioteca 8-dic |
| 53 | bob | github.com/Bndrwe/bob | SIN DATO | Motor 3D ligero para agentes | Backlog de pruebas | biblioteca 20-dic |
| 54 | Ludo CLI | github.com/Ludo-AI/ludo-cli | MIT | Caja de herramientas gratis para sprites; generar es de pago | Instalado | biblioteca 12-nov |
| 55 | earshot | github.com/Leonxlnx/earshot | MIT | Efectos de sonido desde una frase | Instalación pedida | biblioteca 21-nov |
| 56 | Xsolla AI Toolkit | github.com/xsolla/xsolla-ai-kit | Por confirmar | Skills para tienda, login y pagos de juegos | Guardado | biblioteca 16-nov |
| 57 | scenario-labs/skills | github.com/scenario-labs/skills | MIT | Skills de arte para juegos; casi todas piden servicio de pago | Guardado | biblioteca 4-nov |
| 58 | unity-agent-plugin | github.com/Unity-Technologies/unity-agent-plugin | SIN DATO | Plugin oficial de Unity para agentes | Guardado condicionado | biblioteca 4-oct y 7-dic |
| 59 | Claude Code | github.com/anthropics/claude-code | Propietaria | Agente de código | Sirve ahora | reference/m4lkxx-20 |
| 60 | anthropics/skills | github.com/anthropics/skills | Sin licencia única | Skills de ejemplo, nada de juegos | Sirve después | reference/m4lkxx-20 |

### 3b. Recursos que no son repos de GitHub

| Nombre | Liga | Qué es | Fuente |
|---|---|---|---|
| Pixel Art Lighter | moonfell-rpg.com/pixel-lighter.html | Herramienta de navegador, MIT, normales y luz desde un sprite | biblioteca 6-nov |
| Pixel Art Atlas 1.4M | huggingface.co/datasets/Angais/pixel-art-atlas-1.4m | Sprites 16x16, CC0 con condiciones | biblioteca 8-nov |
| Polyfork | polyfork.dev | Modelos 3D low-poly | biblioteca 7-nov |
| Game Development Cheat Sheet | gamedev-cheatsheet.com | 34 conceptos con animación; sin licencia a la vista | biblioteca 31-oct |
| Deconstructor of Fun | deconstructoroffun.com/deconstructions | Desarmados de juegos; se tomó el método | biblioteca 31-oct |
| gameprompts | gameprompts.pages.dev | 18 prompts para juegos 3D | biblioteca 25-dic |
| Curso Unity con Opus | x.com/rewind02 (artículo) | Curso | biblioteca 7-dic |
| Consola de desarrollo dentro del juego | post de X | Método, no repo | biblioteca 26-nov |
| one-line-3d-game | sin liga | Skill sin autor ni licencia a la vista | biblioteca 11-nov |
| Mixamo | mixamo.com | Servicio gratis de animación | spark 1-nov |

### 3c. Fuera, con motivo

- audioghost-ai: abandonado, solo Windows con NVIDIA (spark 1-nov).
- vibehq-hub: abre una terminal a la red (spark 1-nov).
- modelcontextprotocol/servers: no trae nada de juegos (reference/m4lkxx-20).
- FangEngine, RattleSnake, rpui, music-box-tracker: experimentos muy verdes (biblioteca 20-dic).

### 3d. Lectura del inventario de candidatos

- Hay **alrededor de 60 repos** de gamedev en la biblioteca y sus fichas. El número exacto depende de si entran los 4 del pack romandevz sin liga completa y los que no son de juegos (Claude Code, anthropics/skills, Playwright).
- **No hay juegos completos con código abierto** anotados en la biblioteca, salvo kits y plantillas (Game-Anything, OpenGame, agent-game-forge). La sección «juegos que puedes abrir y leer» quedaría casi vacía si solo entra la biblioteca. Ver preguntas abiertas.
- El veredicto «no nos sirve» es interno (para Moki Studio). Para un público de gamedevs de LATAM, Godot, Unity o Bevy sí pueden servir. No se debe publicar ese veredicto tal cual.
- Hay cosas internas que no deben salir: rutas de la flota, tokens, nombres de servidores y notas de instalación.

---

## 4. Conteos que la página podría mostrar

Los conteos de la portada se calculan de los datos publicados, nunca se escriben a mano. Hasta cerrar la lista final, los conteos son **SIN DATO**.
