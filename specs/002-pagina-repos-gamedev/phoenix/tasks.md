# Tareas · página nueva de repos para hacer juegos

**Rama**: `spec/gamedev-repos-noga`
**Plan**: [plan.md](./plan.md)
**Estado**: ninguna tarea empezada. Nada publicado.

Marca cada tarea al terminarla. Cada tarea dice cómo se sabe que pasó.

## Fase 0 · Decisiones (antes de construir)

- [ ] T001 Jorge o Moona deciden la ruta: `/repos` o `/ia/repos/`. PASA si queda escrita en el spec.
- [ ] T002 Decidir el nombre de la entrada en «Hacer». PASA si queda escrito.
- [ ] T003 Decidir si la sección de juegos para leer se vuelve «kits y plantillas para leer». PASA si queda escrito.
- [ ] T004 Decidir si entran repos con veredicto interno «no nos sirve» (Godot, Unity, Bevy, Babylon). PASA si queda escrito.
- [ ] T005 Decidir si se suma el paso nuevo en la ruta «Ya hago juegos». PASA si queda escrito.
- [ ] T006 Decidir quién construye (Gary u otro). PASA si queda escrito.

## Fase 1 · Lista final

- [ ] T010 Revisar en GitHub cada candidato del inventario 3a: existe, no archivado, licencia. PASA si cada repo tiene licencia y fecha de revisión, o queda fuera con motivo.
- [ ] T011 Completar ligas SIN DATO de img2threejs, Motion2Mixamo, dsh-blender y dioramas, o dejarlos fuera. PASA si no queda liga SIN DATO publicada.
- [ ] T012 Completar licencias SIN DATO de GameDev Craft, OhMyGame, bob y unity-agent-plugin. PASA igual que T010.
- [ ] T013 Escribir una línea propia en español llano y su versión en inglés por repo. PASA si ninguna línea es copia de Noga.
- [ ] T014 Quitar cualquier nota interna de la flota. PASA si no aparecen rutas, servidores, tokens ni notas de instalación.

## Fase 2 · Datos

- [ ] T020 Crear `repos/repos.json` con repos, categorías, temas, paquetes y preguntas. PASA si el archivo es válido y cada paquete solo nombra repos de la lista.
- [ ] T021 Calcular conteos desde el archivo. PASA si los conteos de la portada coinciden con el archivo.

## Fase 3 · Página

- [ ] T030 Crear `repos/index.html` con el menú, pie, tokens y juice del sitio. PASA si se ve como el resto del sitio.
- [ ] T031 Portada con conteos y «Empieza por aquí». PASA si no hay candado ni «Unlock» en ninguna parte.
- [ ] T032 Sección de juegos o kits con filtro por tamaño. PASA criterios de la Historia 2.
- [ ] T033 Paquetes de arranque con lista lateral, flechas, copiar pedido y sumar a la pila. PASA criterios de la Historia 3.
- [ ] T034 Ideas jugables propias con pestañas, perillas y botones. PASA criterios de la Historia 4.
- [ ] T035 Buscador con fichas, filtros, orden, «/» y «ver más». PASA criterios de la Historia 5.
- [ ] T036 Pila con barra flotante. PASA si copia bien y se guarda solo en ese navegador.
- [ ] T037 Estantes por categoría y por tema. PASA criterios de la Historia 6.
- [ ] T038 Preguntas plegables propias. PASA criterios de la Historia 7.
- [ ] T039 ES y EN en todos los textos. PASA si no queda texto sin traducir.

## Fase 4 · Enganche al sitio

- [ ] T040 Sumar la entrada en «Hacer» y en «Todo el mapa» en todas las páginas con menú. PASA si todas las páginas la tienen y ninguna entrada se perdió.
- [ ] T041 Paso nuevo en la ruta 02, solo si T005 lo aprueba. PASA si la portada no cambia en nada más.
- [ ] T042 Sumar la página a `sitemap.xml` y `llms.txt`. PASA si aparece en ambos.

## Fase 5 · Revisión y publicación

- [ ] T050 Revisión propia a 390 y 1440 px, teclado y movimiento reducido. PASA criterios de la Historia 8.
- [ ] T051 QA bot revisa la vista previa. PASA si QA bot da verde.
- [ ] T052 Gate de Tron. PASA si Tron lo aprueba.
- [ ] T053 Sí de Jorge para publicar. PASA si queda registrado.
- [ ] T054 Publicar con rollback listo: anotar versión previa del Worker. PASA si la página responde 200 en vivo y se puede volver atrás.
- [ ] T055 Comprobar que el resto del sitio sigue igual. PASA criterios de la Historia 9.
