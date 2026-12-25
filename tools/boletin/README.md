# Boletín de los martes

Hasta el 10-dic-2026 el registro guardaba correos en KV y no mandaba nada. Ahora el Worker (`worker/boletin.js`) lo hace solo, sin que ningún agente gaste tokens cada semana:

1. **Bienvenida** al apuntarse por primera vez: qué llega cada martes, las 3 convocatorias que cierran primero, el kit, la calculadora y las guías.
2. **Vista previa** el lunes a las 18:00 (México) a `BOLETIN_ADMIN`.
3. **Boletín** el martes a las 08:00 (México), armado con datos del sitio:
   - Convocatorias abiertas que cierran en los próximos 21 días (`data/convocatorias.json`, la mantiene la tarea de los miércoles).
   - Una herramienta de IA de la semana (`ia/tools.json`, rota cada semana y nunca toma lo destacado pagado).
   - Lo nuevo del sitio en los últimos 7 días (lista «Lo nuevo» de la portada: kit, guía, sección renovada).
   - Las noticias de la semana (`data/noticias/<semana>.json`, las escribe la tarea de los jueves).
   - Si no hay nada nuevo ni nada por cerrar, no se manda.
4. **Resumen** a `BOLETIN_ADMIN` después de cada envío: cuántos salieron y cuántos fallaron.
5. **Baja** de un clic (`/api/baja`, liga firmada) y encabezado `List-Unsubscribe`.

Pruebas sin red: `node worker/test-boletin.mjs /tmp/vistas` (deja vistas previas HTML en la carpeta).

## Para prenderlo (una sola vez)

En el Worker del sitio (Cloudflare > Workers > el Worker de gamedev > Settings > Variables and Secrets):

| Nombre | Tipo | Valor |
|---|---|---|
| `RESEND_API_KEY` | Secret | Llave nueva de Resend con permiso de envío (la de octubre se perdió) |
| `BOLETIN_SECRET` | Secret | Cualquier texto largo al azar (firma las ligas de baja) |
| `BOLETIN_ADMIN` | Text | El correo de Jorge (recibe vista previa y resumen) |
| `BOLETIN_ACTIVO` | Text | `1` para mandar a toda la lista. Sin él, el martes solo le llega a `BOLETIN_ADMIN` |
| `BOLETIN_REPLY_TO` | Text, opcional | Buzón para respuestas. Sin él, el correo no invita a contestar |

Y en el `wrangler.jsonc` de `~/services/gamedev-deploy` (fuera del repo):

```jsonc
"triggers": { "crons": ["0 0 * * 2", "0 14 * * 2"] }
```

Remitente: `hola@news.jorgesuarez.com.mx` (dominio verificado en Resend el 27-oct-2026). Plan gratis de Resend: 3,000 correos al mes y 100 al día.

## Rollback

- Apagar envíos sin desplegar: borrar `RESEND_API_KEY` o `BOLETIN_ACTIVO` en Cloudflare.
- Código: `~/services/gamedev-deploy/deploy.sh --rollback <versión previa>` o revertir el merge en GitHub.
