# Feature Specification: Game Industry Resources · lo que el sitio hace hoy

**Canon**: `governance/spec-kit-canon` (Jorge, 7-dic-2026)

**Empresa**: marca personal de Jorge (JorgeSuarez.com.mx), brandkit `brandkit.jorgesuarez.com.mx`

**Pedido de Jorge**: "hay que ver lo de https://github.com/github/spec-kit para todos los productos que tenemos.. y ponerlos en sus repos de github" (7-dic-2026), aprobado el 7-dic-2026 21:14 MX

**Forma de deshacer**: borrar la carpeta `specs/001-estado-actual-game-industry-resources/` en la rama, o cerrar el PR draft sin fusionar.

**Feature Branch**: `spec-kit/estado-actual`

**Created**: 2026-12-07

**Status**: Borrador · ingeniería inversa del código en main (no es una propuesta de cambio)

**Input**: Describir, solo con lo que dicen los archivos, qué hace hoy el repo público `jorgefsb/game-industry-resources`, que sirve `gamedev.jorgesuarez.com.mx`.

## En claro

Es un sitio gratis con el mapa para hacer videojuegos en Latinoamérica: cifras, estudios, chamba, herramientas, fondos y un directorio de herramientas de IA. No pide registro. Este documento es una foto de lo que hay. No pide ningún cambio.

Cómo leerlo: cada requisito termina con su fuente entre paréntesis. Lo que no se pudo comprobar está en "SIN DATO" al final.

**Quién lo usa** (`README.es.md`, "¿Para quién es?"):

- **Gente que hace o quiere hacer juegos en LATAM**: estudiantes, devs indie, quien busca su primera chamba y quien funda un estudio.
- **Dueños de herramientas de IA** que quieren aparecer o pagar por salir arriba del directorio.
- **Modelos de lenguaje y buscadores**, que leen `llms.txt` y `ia/tools.json`.

**Principios y leyes que aplican** (`_constitucion-main.md`): principio 5 (verdad con fuente), 8 (cada marca con su voz), 10 (lo repetible va a código), 11 (lo mínimo que se deshaga), leyes L4 (spec con PASA/FALLA) y L7 (verdad viva), y reglas C1 (fronteras entre empresas), C5 (brandkit), C6 (bilingüe) y C8 (en claro).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Un gamedev encuentra su sección y la lee en su idioma (Priority: P1)

La persona entra, elige en el menú qué quiere hacer (Empezar, Hacer, Vender, Chamba, Industria) y lee la página en español o en inglés.

**Why this priority**: Es la razón de ser del sitio: juntar en un mapa la información que está regada (`README.es.md`, "¿Qué dolor resuelve?").

**Independent Test**: Servir el repo con `python3 -m http.server 3000`, abrir la portada, cambiar a inglés y entrar a una liga de cada grupo del menú.

**Acceptance Scenarios**:

1. **Given** una página del sitio que no es `/ia/`, **When** carga, **Then** muestra el menú con los cinco grupos y sus ligas.
2. **Given** la liga `?lang=en`, **When** carga la página, **Then** el idioma queda en inglés y se recuerda en ese navegador.
3. **Given** Studios DB, **When** la persona filtra por país o escribe en el buscador, **Then** solo quedan las tarjetas que coinciden.

---

### User Story 2 - Elegir una herramienta de IA y salir a su sitio oficial (Priority: P2)

La persona busca en el directorio de IA, filtra por categoría y pica la liga de la herramienta. El sitio cuenta el clic y la manda al sitio oficial.

**Why this priority**: Es la única parte con servidor propio y la única que cobra (Destacado).

**Independent Test**: Correr `node worker/test-go.mjs` y `node worker/local-ia.mjs`, y abrir `/ia/go/<id>` con un id que exista y con uno que no.

**Acceptance Scenarios**:

1. **Given** un id que está en `ia/tools.json`, **When** se pide `GET /ia/go/<id>`, **Then** responde 302 a la liga de afiliado si existe, o a la oficial, y suma un clic del día.
2. **Given** un id que no está en el catálogo, **When** se pide `/ia/go/<id>`, **Then** responde 404. Nunca redirige a una dirección libre.
3. **Given** `/ia/?lang=en`, **When** un robot sin JavaScript lee la página, **Then** recibe título, descripción y canónica en inglés.

---

### User Story 3 - Dejar el correo o proponer una herramienta (Priority: P3)

La persona se apunta al boletín desde la portada, el kit o el directorio. El dueño de una herramienta la propone o pide el Destacado.

**Why this priority**: Es el único dato de personas que el sitio guarda.

**Independent Test**: Mandar un `POST` JSON a `/ia/api/subscribe` con correo válido, con correo malo y con el campo trampa lleno.

**Acceptance Scenarios**:

1. **Given** un correo válido, **When** se manda a `/ia/api/subscribe`, **Then** se guarda una sola vez con fecha, idioma y origen, y responde `ok:true`.
2. **Given** el campo trampa `company` con texto, **When** se manda cualquier formulario, **Then** responde 400 y no guarda nada.
3. **Given** más de 5 envíos en una hora desde la misma conexión, **When** llega otro, **Then** responde 429.

---

### User Story 4 - Abrir el kit y calcular un presupuesto sin cuenta (Priority: P4)

La persona abre las plantillas del kit compartiendo un post o dejando su correo, y calcula cuánto cuesta su juego. Todo queda en su navegador.

**Why this priority**: Son las dos herramientas que la persona usa, no solo lee.

**Independent Test**: En `/kit`, picar un botón de compartir y recargar. En `/presupuesto`, llenar roles y recargar.

**Acceptance Scenarios**:

1. **Given** el kit cerrado, **When** la persona pica compartir o registra su correo, **Then** el kit se abre y sigue abierto al recargar en ese navegador.
2. **Given** la calculadora, **When** la persona llena roles, personas, costo y meses, **Then** ve el costo en la moneda elegida y sus datos se guardan en su navegador.

---

### User Story 5 - Quien mantiene el sitio actualiza datos con scripts y deja rastro en git (Priority: P5)

Quien mantiene edita un archivo de datos, corre un script que valida y rearma las páginas, y sube el cambio por PR.

**Why this priority**: Sin esto los datos se hacen viejos. Es lo que protege la regla de no inventar.

**Independent Test**: Correr `python3 ia/build.py` con una herramienta sin descripción en inglés y comprobar que falla.

**Acceptance Scenarios**:

1. **Given** una herramienta sin `https`, sin descripción ES y EN, o con una marca prohibida, **When** corre `ia/build.py`, **Then** termina con `FAIL` y no regenera.
2. **Given** un cargo confirmado de Destacado, **When** se corre `tools/destacado/destacar.py <id>`, **Then** solo agrega el id a `featured` y corre `ia/build.py`.
3. **Given** un cambio en los archivos de juice ya publicados, **When** corre `npm test`, **Then** las pruebas de huella fallan.

---

### Edge Cases

- **Sin el almacén `IA_KV`:** los formularios responden 503; `/api/evento` responde `ok:true, counted:false`. (`worker/ia-api.js`, `handleForm`, `handleEvento`)
- **Sin la sal `IP_HASH_SALT`:** el límite de envíos se salta; los formularios siguen aceptando. (`worker/ia-api.js`, cabecera)
- **Catálogo ilegible:** `/ia/go/*` responde 503 en vez de redirigir. (`worker/ia-api.js`, `handleOutbound`)
- **Más de 200 eventos contados en un día:** los siguientes ya no se cuentan. (`worker/ia-api.js`, `EVENTOS_MAX_DIA`)
- **Cuerpo que no es JSON o pasa de 4096 caracteres:** se rechaza con 400. (`worker/ia-api.js`, `readBody`)
- **Convocatoria que ya cerró:** la tarjeta dice "ya cerró"; lo cerrado se queda 30 días y luego se borra. (`scripts/convocatorias.js`; `data/convocatorias.json`, `nota`)
- **Botones que no llevan a ningún lado:** las guías de Marketing y las tres plantillas de Production Tools apuntan a `#`. (`marketing.html`, `tools.html`; `README.es.md`, "Hasta dónde llegamos")
- **Compartir el kit no se verifica:** el kit se abre al picar; no se revisa que el post exista. (`scripts/unlock.js`, línea 1)
- **Sin cifras 2026:** el pulso 2026 dice `[SIN DATO]` y próximo corte enero 2027. (`data/pulsos/2026.json`)

## PASA / FALLA *(obligatorio, L4)*

Como es ingeniería inversa, estas pruebas dicen si esta foto describe bien lo que hay.

| # | Prueba | PASA si | Evidencia (dónde) |
|---|---|---|---|
| P1 | Cada ruta del Worker citada aquí existe en el código | 0 rutas que no estén en `worker/ia-api.js` | `worker/ia-api.js`, `fetch` |
| P2 | Cada requisito FR trae su fuente | 0 FR sin archivo citado | este archivo |
| P3 | No hay secretos | 0 tokens, llaves, ids de cuenta, ligas de pago o correos privados | este archivo |
| P4 | Cada página citada existe en el repo | 0 páginas citadas sin archivo `.html` | árbol del repo |

## Requirements *(mandatory)*

### Functional Requirements

#### Sitio y páginas

- **FR-001**: El sitio DEBE ser estático, sin paso de build para verlo, y poder servirse en local con `python3 -m http.server 3000`. (`README.es.md`, "Para quien construye")
- **FR-002**: En producción se sirve como assets estáticos de un Worker de Cloudflare; no se suben `.git/`, `tools/`, `node_modules/`, `package.json`, `package-lock.json` ni los archivos de build y prueba de juice 1.0.0. (`README.es.md`; `.assetsignore`)
- **FR-003**: El dominio declarado es `gamedev.jorgesuarez.com.mx`. (`CNAME`; `sitemap.xml`)
- **FR-004**: El menú DEBE tener cinco grupos (Empezar, Hacer, Vender, Chamba, Industria) y armarse con `tools/revamp/build.py` en todas las páginas menos `/ia/`, que conserva su encabezado. (`tools/revamp/build.py`, `GROUPS` y docstring)
- **FR-005**: El sitio DEBE ofrecer las páginas del mapa del sitio: portada, `/tools`, `/jobs`, `/database`, `/marketing`, `/guides/cv`, `/industria`, `/ecosistema`, `/ciclo`, `/noticias/`, `/historico/2024-2025/`, `/kit`, `/gracias`, `/presupuesto`, `/entrar`, `/mexico-indie`, `/actividad`, `/convocatorias`, `/guias/` con dos guías, y `/ia/` con `/ia/patrocina/` y `/ia/destacado-grok-bot/`. (`sitemap.xml`, 25 direcciones)
- **FR-006**: Cada página DEBE estar en español e inglés. El idioma se elige con `?lang=` o con el botón y se guarda en el navegador como `gamedev_lang`. (`i18n.js`, líneas 668 a 721; `ia/ia.js`, líneas 262 a 310)
- **FR-007**: `robots.txt` DEBE permitir todo el sitio, nombrar a los robots de IA y apuntar al mapa del sitio. (`robots.txt`)
- **FR-008**: `llms.txt` DEBE listar las secciones y el directorio de IA para modelos de lenguaje. (`llms.txt`)

#### Worker (`worker/ia-api.js`)

- **FR-009**: El Worker solo corre cuando ningún archivo estático coincide; atiende sus rutas y pasa lo demás a los assets. (`worker/ia-api.js`, cabecera)
- **FR-010**: `POST /ia/api/subscribe` DEBE guardar el correo una sola vez con fecha, idioma y origen (`ia`, `home` o `kit`). (`worker/ia-api.js`, `handleForm`)
- **FR-011**: `POST /ia/api/featured` y `POST /ia/api/submit` DEBEN guardar nombre, sitio y correo bajo la llave `<tipo>:<host>:<correo>`. (`worker/ia-api.js`, `handleForm`)
- **FR-012**: Los formularios DEBEN validar correo, nombre (máximo 80) y sitio, rechazar el campo trampa `company` y limitar a 5 envíos por hora. La IP nunca se guarda ni se imprime; se usa una huella con sal. (`worker/ia-api.js`, `rateLimited`, cabecera)
- **FR-013**: `GET /ia/go/<id>` DEBE redirigir con 302 solo a ligas `https` del catálogo y contar el clic en `clicks:<id>:<día UTC>`. (`worker/ia-api.js`, `handleOutbound`, `countClick`)
- **FR-014**: `POST /api/evento` DEBE contar solo los 15 nombres permitidos (uso del kit y de la calculadora), sin datos de la persona. (`worker/ia-api.js`, `EVENTOS`)
- **FR-015**: Con `?lang=en` en `/ia/`, `/ia/patrocina/` y `/ia/destacado-grok-bot/`, el Worker DEBE reescribir título, descripciones, canónica y textos `data-en` al inglés. (`worker/ia-api.js`, `englishMeta`, `META_EN`)
- **FR-016**: `/tools.json` DEBE redirigir con 301 a `/ia/tools.json`; `/llms.txt`, `/ia/llms.txt` y `/ia/tools.json` salen con `charset=utf-8`. (`worker/ia-api.js`, `fetch`)
- **FR-017**: El Worker NO manda correos ni envía datos a otro lado. (`worker/ia-api.js`, cabecera)

#### Directorio de IA y Destacado

- **FR-018**: El directorio DEBE leer `tools.json`, pintar tarjetas con buscador y filtros por categoría, y mandar los clics por `/ia/go/<id>`. (`ia/ia.js`, líneas 453 y 525)
- **FR-019**: `ia/build.py` DEBE validar el catálogo (25 a 60 herramientas, id único, categoría válida, `https`, descripción ES y EN, precio con fuente y fecha, sin marcas prohibidas) y regenerar `llms.txt`. (`ia/build.py`, `main` y docstring)
- **FR-020**: El Destacado cuesta USD 49 al mes, se cobra con una liga de pago de Stripe [liga omitida] y se coloca a mano en 24 horas o menos. No hay webhook. (`ia/ia.js`, cabecera y textos `dg.*`; `tools/destacado/README.md`)
- **FR-021**: `tools/destacado/destacar.py` solo toca la lista `featured`; no toca Stripe, no manda correos y no despliega. Hoy `featured` está vacío. (`tools/destacado/README.md`; `ia/tools.json`)

#### Herramientas en el navegador

- **FR-022**: El kit DEBE abrirse al compartir (X, LinkedIn, WhatsApp, Facebook, copiar) o al registrar correo, y recordarlo en el navegador como `gd_kit_abierto`. (`scripts/unlock.js`)
- **FR-023**: La calculadora DEBE calcular y guardar todo en el navegador (`gd_presupuesto_v1`), con moneda por defecto MXN. (`scripts/presupuesto.js`)
- **FR-024**: "Lo nuevo" DEBE marcar lo que entró desde la última visita, guardada en el navegador. (`scripts/novedades.js`)
- **FR-025**: Studios DB DEBE filtrar por Todo, Contratando, MX, CO, AR y BR, buscar por texto y decir "sin dato público" cuando no hay cifra de facturación. (`scripts/database.js`; lista en `scripts/studios.js`)
- **FR-026**: Convocatorias DEBE mostrar los días que faltan para el cierre y filtrar por tipo y país. El Radar filtra por lugar y tema. (`scripts/convocatorias.js`; `scripts/radar.js`)

#### Datos y cómo se actualizan

- **FR-027**: `convocatorias.html` DEBE armarse desde `data/convocatorias.json`; no se escribe a mano. Cada entrada trae liga oficial y fecha de verificación. (`tools/revamp/build.py`, línea 357; `data/convocatorias.json`)
- **FR-028**: Las noticias van en un JSON por semana, con fuente y liga verificables y texto ES y EN. Lo que falta se marca `[SIN DATO]`. (`data/noticias/README.md`)
- **FR-029**: El pulso de cifras es trimestral. Las cifras 2024-2025 son un corte histórico. (`data/noticias/README.md`; `data/pulsos/2026.json`; `README.es.md`)
- **FR-030**: `scripts/scout-devuego.py` DEBE bajar estudios activos y cerrados de DeVuego y escribir `data/devuego/estudios.json`. No publica solo; el cambio entra por git. (`scripts/scout-devuego.py`; `data/devuego/PROCESO.md`)
- **FR-031**: DeVuego es referencia, no fuente de verdad. Hay tres niveles de dato: visto, citado y señal. (`data/devuego/QUE-CUENTA.md`)

#### Marca, juice y pruebas

- **FR-032**: El repo guarda el paquete de interacción `juice` en versiones 1.0.0, 1.0.1, 1.0.2 y 1.2.0. Las páginas del sitio cargan la 1.2.0 con Hardcore y Moki. (`README.es.md`; carpeta `juice/`; etiquetas `<script>` de las páginas)
- **FR-033**: Los colores y letras salen de `brand/0.3/tokens.css`, copia fijada del brandkit con huella en `manifest.json`. (`brand/0.3/manifest.json`)
- **FR-034**: `npm test` DEBE correr seis pruebas de juice con Playwright; `npm run test:install` instala Chromium. (`package.json`; `tools/juice-1.0.2/README.md`)
- **FR-035**: El Worker tiene prueba propia (`worker/test-go.mjs`) y servidor local (`worker/local-ia.mjs`). (`worker/`)

### Lo que está en obra o no existe

- **Guías del Marketing Playbook** y **tres plantillas de Production Tools**: sus botones no llevan a ningún lado. (`README.es.md`; `marketing.html`; `tools.html`)
- **`/productos/`** (Diseñador para sitios y CheatCode1k): existe, lleva `noindex`, no está en el mapa del sitio y usa juice 1.0.0. (`productos/index.html`; `sitemap.xml`)
- **Licencia**: no hay archivo de licencia; todos los derechos reservados. (`README.es.md`, "Licencia")
- **`gamification.js`**: existe en la raíz y `WALKTHROUGH.md` lo describe (XP, niveles, robot guía), pero ninguna página `.html` lo carga. (búsqueda en el repo; `WALKTHROUGH.md`)

### Key Entities *(include if feature involves data)*

- **Herramienta de IA**: `id`, nombre, liga oficial, liga de afiliado opcional, categoría, descripción ES y EN, precio con fuente y fecha. (`ia/build.py`; `ia/tools.json`)
- **Categoría**: diez, de "Código / agentes" a "Marketing / tráiler". (`ia/tools.json`)
- **Suscriptor**: correo, fecha, idioma y origen. (`worker/ia-api.js`)
- **Solicitud** (Destacado o alta): nombre, sitio, correo, idioma y fecha. (`worker/ia-api.js`)
- **Contador**: clics por herramienta y día; eventos por nombre y día. (`worker/ia-api.js`)
- **Estudio**: nombre, país, tipo, descripción, etiquetas, si contrata, liga y cifra con fuente opcional. (`scripts/studios.js`)
- **Convocatoria**: nombre, tipo, quién, países, para quién, qué da, fechas, liga, fecha de verificación y estado. (`data/convocatorias.json`)
- **Noticia**: título y resumen ES y EN, liga, fuente, fecha y región. (`data/noticias/README.md`)

## Success Criteria *(mandatory)*

Cada criterio es algo que las fuentes ya afirman y que se puede volver a medir.

### Measurable Outcomes

- **SC-001**: `python3 ia/build.py` termina sin `FAIL` con el catálogo de main. PASA si no imprime `FAIL`. (`ia/build.py`)
- **SC-002**: `npm test` pasa las seis pruebas de juice. PASA si las seis pasan. (`package.json`)
- **SC-003**: `/ia/go/<id>` nunca redirige fuera del catálogo. PASA si un id desconocido da 404. (`worker/ia-api.js`)
- **SC-004**: Ningún formulario guarda la IP. PASA si las llaves `rl:` solo traen la huella de 16 caracteres. (`worker/ia-api.js`, `rlToken`)
- **SC-005**: El mapa del sitio lista 25 direcciones y cada página propia tiene su archivo. (`sitemap.xml`)
- **SC-006**: Cada convocatoria trae liga oficial y `fuente_fecha`. PASA si 0 entradas sin esos campos. (`data/convocatorias.json`)

## Assumptions

- Se leyó el clon del 7-dic-2026. Se asume que es igual a `main`; no se comparó contra GitHub.
- Un README no es prueba de producción. No se abrió el sitio en vivo (L7: NO VERIFICADO en vivo).
- Las cifras (5 por hora, 200 al día, 25 a 60, USD 49, 24 horas) se copian de las fuentes; no se volvieron a medir.
- `data/devuego/estudios.json` es muy grande; no se leyó completo.

## Fuentes

| Archivo | Qué aportó |
|---|---|
| `README.md`, `README.es.md` | Qué es, para quién, secciones, lo que falta, cómo se sirve, licencia |
| `worker/ia-api.js` | Rutas, formularios, redirección, contadores, límite, metadatos en inglés |
| `ia/build.py`, `ia/ia.js`, `ia/tools.json` | Reglas del catálogo, directorio, Destacado |
| `tools/revamp/build.py` | Menú por grupos, títulos, armado de convocatorias |
| `tools/destacado/README.md` | Flujo manual del Destacado y su rollback |
| `scripts/*.js`, `scripts/scout-devuego.py`, `i18n.js` | Kit, boletín, calculadora, filtros, idioma, scout |
| `data/` (convocatorias, noticias, pulsos, devuego) | Formatos, cadencias y reglas de dato |
| `sitemap.xml`, `robots.txt`, `llms.txt`, `CNAME`, `.assetsignore`, `package.json` | Páginas, robots, dominio, qué se sube, pruebas |
| `juice/1.2.0/README.md`, `brand/0.3/manifest.json`, `WALKTHROUGH.md`, `IMPLEMENTATION_PLAN.md` | Juice, tokens de marca, contexto viejo |

No se leyeron: `styles/`, `juice-demo/`, `kit.html` y demás páginas completas, `TASKS.md`, `FINAL-SUMMARY.md`, `DESIGN-AUDIT.md`, `BRAND-GUIDELINES.md`, `tools/revamp/guias.py` y `radar.py`.

## SIN DATO

1. **Cómo se despliega.** No hay archivo `wrangler` en el repo. `tools/destacado/README.md` dice "merge no despliega, ver upload-session en el README del proyecto", pero el README no lo explica.
2. **Dónde se sirve hoy.** El README dice Worker de Cloudflare; `IMPLEMENTATION_PLAN.md` dice GitHub Pages y existe `CNAME`. No se comprobó en vivo.
3. **Si el secreto `IP_HASH_SALT` y el almacén `IA_KV` están puestos en producción.** Sin ellos el límite o los formularios no funcionan.
4. **Cuántas herramientas tiene el directorio.** Un texto de `ia/ia.js` dice 52; no se contó el catálogo.
5. **Cómo llega el JSON semanal a `/noticias/`.** Ninguna página ni script leído cita `data/noticias`.
6. **Qué página usa `data/devuego/estudios.json`.** Ningún `.html` o `.js` lo cita.
7. **Build de juice 1.2.0.** Su README pide `tools/juice-1.2.0/build.mjs`; esa carpeta no está en el repo. Tampoco hay carpeta `juice/1.1.0`, aunque el README la nombra.
8. **Qué hacen `barra.js` y `pulso.js`.** Las páginas los cargan desde otros subdominios de Jorge; su código no está en este repo.
9. **Frontera entre empresas (regla C1).** `ia/build.py` prohíbe nombrar otras empresas de Jorge en el catálogo de IA, pero `scripts/studios.js` lista una de ellas como estudio público. No se sabe si es intencional.
10. **Si alguien ya pagó un Destacado** y si el plazo de 24 horas se ha medido.
11. **Correo de contacto del README.** Es un correo personal: [secreto omitido].
12. **Si las pruebas corren solas.** No hay carpeta `.github/` ni otro CI en el repo.
