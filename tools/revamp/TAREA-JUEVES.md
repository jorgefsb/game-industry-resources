# Tarea de los jueves: cambio pendiente (9-dic-2026)

Del 12-nov al 9-dic no salió ningún digest de noticias. La tarea de los jueves esperaba un PR de otro agente que nunca llegó, y su instrucción dice que no escriba noticias por su cuenta. El último digest es la semana 46.

La tarea vive en el proyecto «Marca JorgeSuarez.com.mx» (pestaña de tareas programadas) y solo se edita desde ahí. Hay que cambiarle dos pasos:

## Paso 3, nuevo: noticias de la semana

Lee `data/noticias/README.md` y el último archivo de `data/noticias/` para copiar el formato exacto. Si hay un PR abierto con el digest de esta semana (ramas `jevopus/noticias-w*`), revísalo y fusiónalo. Si no lo hay, escríbelo tú en `data/noticias/<AAAA>-W<semana ISO>.json`: de 5 a 8 notas de los últimos 7 días sobre hacer videojuegos en México y Latinoamérica (lanzamientos de estudios de la región, fondos y convocatorias, eventos, estudios que abren, cierran o levantan dinero, cambios de las tiendas que afectan a quien publica desde LATAM).

Reglas duras: cada nota sale de una fuente primaria o de un medio con fecha; abres la liga hoy y confirmas que responde 200 y que dice lo que escribes; la fecha de la nota cae dentro de la semana; resumen propio de una o dos líneas, sin copiar texto; nada de rumores; nada de Amber, Arden, Sparkplug, TecniMoto ni clientes como promoción. Si no hay 5 notas verificables, publica las que haya (mínimo 3) y dilo. Nunca inventes una nota. Si `/convocatorias` tiene algo que cierra esta semana, va como nota con liga interna.

## Paso nuevo: una sección vieja por semana

Estas páginas no se han mejorado desde antes del 10-nov: tools, marketing, jobs, database, entrar, guides/cv, mexico-indie, actividad. Toma la que lleve más tiempo sin cambio de contenido (git log) y mejórala en una sola pasada: quita lo que ya no sirve o no tiene fuente, agrega de 2 a 4 recursos verificados hoy con liga oficial, enlázala con el kit, la calculadora, `/convocatorias` y las guías donde aplique, y pon «Revisado el <fecha>» visible. Sin cifras inventadas. Anota cuál tocaste en `tools/revamp/SECCIONES.md` para rotar.

## Medición

Usa Pulso en lugar de los contadores de KV: `curl -s -H "x-pulso-clave: $(cat ~/services/pulso/.clave)" "https://pulso.jorgesuarez.com.mx/api/resumen?dias=7"`. El campo `robots` va aparte, nunca sumado a las visitas.

## Estado (10-dic-2026)

- La tarea estaba **apagada** en el proyecto. Se volvió a prender el 10-dic.
- El prompt nuevo (pasos de noticias propias, sección vieja por semana, medición con Pulso y «Lo nuevo» que alimenta el boletín de los martes) ya se mandó; queda en espera de que Jorge lo apruebe en una conversación ligada a amber-imac. Mientras tanto corre con el prompt viejo.
