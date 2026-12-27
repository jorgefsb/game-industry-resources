# Tasks: Página de repos para hacer juegos (`/repos`)

**Spec**: `specs/002-pagina-repos-gamedev/spec.md` · **Plan**: `specs/002-pagina-repos-gamedev/plan.md`
**Created**: 2026-12-27 · **Status**: Borrador. Ninguna tarea de construcción empieza sin el sí de Jorge.

## Fase 0 · Cerrar el spec

- [ ] T001 [PHOENIX] Confirmar ruta `/repos`, nombre visible y orden dentro de Hacer.
- [ ] T002 [PHOENIX] Confirmar posición del paso nuevo en «Ya hago juegos» y que la portada no cambia de diseño.
- [ ] T003 [PHOENIX] Confirmar orden de secciones, lugar del estante de la biblioteca y si las mecánicas jugables entran en la primera versión.
- [ ] T004 [PHOENIX] Listar los archivos que repiten el menú y el pie.
- [ ] T005 [GARY] Entregar la lista final de piezas de gamedev de `registry/biblioteca-cosas-chidas`, con fuente por pieza.
- [ ] T006 [GARY] Definir el criterio para el público (los veredictos del 26-dic son para Moki Studio interno).
- [ ] T007 [GARY] Marcar piezas sin liga pública o internas que no se publican.
- [ ] T008 [JORGE] Decidir si la lista base usa la de Noga o se rehace desde GitHub.
- [ ] T009 Meter los aportes en `spec.md` y pedir el sí de Jorge.

## Fase 1 · Respaldo e inventario

- [ ] T010 Anotar el commit de `main` en vivo.
- [ ] T011 Guardar código de respuesta de las 27 URLs del sitemap y de `/productos/`, `/productos/cheatcode1k/`, `/productos/disenador-sitios/`.
- [ ] T012 Crear rama de construcción desde `main` (separada de la del spec si conviene).

## Fase 2 · Datos

- [ ] T013 Crear `repos/repos.json` con descripciones propias ES/EN.
- [ ] T014 Script de validación y conteo; falla si falta liga https, descripción o hay duplicados.
- [ ] T015 Verificar repos en GitHub y guardar fecha de revisión.
- [ ] T016 Marcar piezas de la biblioteca aprobadas por Gary; sin duplicados con la base.

## Fase 3 · Página

- [ ] T017 [US1] `repos.html` con encabezado, menú y pie del sitio.
- [ ] T018 [US3] Secciones de juegos reales y packs de arranque.
- [ ] T019 [US2] Buscador, filtros, orden y estado sin resultados.
- [ ] T020 Estantes por categoría y por tema, y preguntas.
- [ ] T021 [US4] Estante de la biblioteca.
- [ ] T022 Mecánicas jugables (solo si T003 las aprueba).
- [ ] T023 [US5] ES/EN, estilos del sitio, sin candado, celular 375 px.

## Fase 4 · Enganches

- [ ] T024 [US1] Liga a `/repos` en Hacer, menú y pie, en todos los archivos que lo repiten.
- [ ] T025 [US1] Paso nuevo en «Ya hago juegos».
- [ ] T026 Agregar `/repos` a `sitemap.xml`.

## Fase 5 · Revisión y entrega

- [ ] T027 Comparar inventario antes y después: todas las URLs responden igual.
- [ ] T028 Correr `npm test` y el script de T014.
- [ ] T029 Capturas de celular y escritorio, ES y EN, para revisión de marca.
- [ ] T030 Abrir PR draft con evidencia. No fusionar ni desplegar sin el sí de Jorge.
- [ ] T031 Probar el rollback: revertir el commit en la rama y comprobar que el sitio vuelve al inventario.
