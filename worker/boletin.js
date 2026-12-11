/*
 * Boletín de gamedev.jorgesuarez.com.mx (ES/EN).
 *
 * Qué hace, sin intervención de nadie:
 *   1. Bienvenida: cuando alguien se apunta por primera vez, le llega un correo con lo que recibe
 *      cada martes y, desde ya, las convocatorias que cierran primero, el kit y la calculadora.
 *   2. Martes: el Worker arma solo el correo de la semana desde los datos del sitio
 *      (data/convocatorias.json, data/noticias/<semana>.json y la lista «Lo nuevo» de la portada)
 *      y lo manda a todos. El lunes en la tarde le llega a BOLETIN_ADMIN una vista previa.
 *   3. Baja: cada correo trae una liga de baja de un clic (y el encabezado List-Unsubscribe).
 *
 * Variables del Worker (Settings > Variables, o wrangler secret put):
 *   RESEND_API_KEY   secreto. Llave de Resend del dominio news.jorgesuarez.com.mx. Sin ella no se manda nada.
 *   BOLETIN_SECRET   secreto. Firma de las ligas de baja. Si falta, se usa IP_HASH_SALT.
 *   BOLETIN_ADMIN    correo que recibe la vista previa del lunes y el resumen de cada envío.
 *   BOLETIN_ACTIVO   "1" para mandar el martes a toda la lista. Con cualquier otro valor, solo a BOLETIN_ADMIN.
 *   BOLETIN_FROM     opcional. Por omisión "Jorge Suárez <hola@news.jorgesuarez.com.mx>".
 *   BOLETIN_REPLY_TO opcional. Buzón que recibe las respuestas. Sin él, el correo no invita a contestar.
 *
 * Cron del Worker (wrangler: triggers.crons). México no tiene horario de verano: UTC-6.
 *   "0 0 * * 2"   lunes 18:00 en México: vista previa a BOLETIN_ADMIN.
 *   "0 14 * * 2"  martes 08:00 en México: envío de la semana.
 *
 * KV (IA_KV, el mismo de los registros): suscriptor = llave <correo> con {ts, lang, src[, baja]}.
 *   boletin:enviado:<AAAA-MM-DD>  candado para no mandar dos veces el mismo martes.
 *   boletin:log:<AAAA-MM-DD>      resumen del envío (cuántos, errores). Nunca guarda correos.
 *   bienvenida:<correo>           marca de bienvenida enviada.
 * Ningún correo se escribe en console.log.
 */

const SITE = 'https://gamedev.jorgesuarez.com.mx';
const FROM_DEFAULT = 'Jorge Suárez <hola@news.jorgesuarez.com.mx>';
const DAY = 86400000;
const EMAIL_KEY_RE = /^[^\s@:]{1,64}@[^\s@:]{1,190}\.[^\s@:]{2,24}$/;
export const CRON_PREVIEW = '0 0 * * 2';
export const CRON_SEND = '0 14 * * 2';

const T = {
  es: {
    lang: 'es',
    welcomeSubject: 'Ya estás dentro: esto te llega cada martes',
    weeklySubject: (n, first) => n > 0
      ? `${n} ${n === 1 ? 'convocatoria cierra' : 'convocatorias cierran'} pronto${first ? `: ${first}` : ''}`
      : 'Lo nuevo de esta semana para hacer videojuegos en LATAM',
    hello: '¡Qué onda!',
    welcomeIntro: 'Gracias por apuntarte. Cada martes te llega un correo corto: las convocatorias, fondos y festivales que cierran pronto, una herramienta de IA para hacer juegos, lo que entró nuevo al sitio (como la plantilla nueva del kit) y las noticias de la semana para quien hace videojuegos en Latinoamérica. Nada de relleno.',
    welcomeNow: 'Para que no esperes al martes, esto ya te sirve hoy:',
    weeklyIntro: 'Lo de esta semana para quien hace videojuegos en Latinoamérica.',
    closing: 'Cierran pronto',
    closingWhy: 'Dinero, festivales, programas y jams con fecha límite. Si te enteras tarde, ya no entras.',
    closesIn: (d) => d <= 0 ? 'cierra hoy' : d === 1 ? 'cierra mañana' : `cierra en ${d} días`,
    allCalls: 'Ver todas las convocatorias',
    whatsNew: 'Lo nuevo en el sitio',
    news: 'Noticias de la semana',
    aiTool: 'Herramienta de IA de la semana',
    aiMore: 'Ver el directorio de IA para hacer juegos',
    allNews: 'Ver todas las noticias',
    tools: 'Herramientas para hoy',
    kit: 'Kit de arranque: plantillas de GDD, press kit, tráiler y correo a publishers',
    calc: 'Calculadora: cuánto cuesta tu juego y cuántas copias tienes que vender',
    guides: 'Guías: Steam desde México y cuánto cuesta hacer un indie',
    sign: 'Nos leemos el martes.\nJorge y el equipo de JorgeSuarez.com.mx',
    reply: 'Si algo te sirvió o falta algo, contesta este correo. Lo leemos.',
    why: 'Te llega porque te apuntaste en gamedev.jorgesuarez.com.mx.',
    unsub: 'Darme de baja',
    tipos: { fondo: 'Fondo', programa: 'Programa', festival: 'Festival', evento: 'Evento', jam: 'Jam' }
  },
  en: {
    lang: 'en',
    welcomeSubject: "You're in: this lands every Tuesday",
    weeklySubject: (n, first) => n > 0
      ? `${n} open ${n === 1 ? 'call closes' : 'calls close'} soon${first ? `: ${first}` : ''}`
      : "This week's news for making games in Latin America",
    hello: 'Hi!',
    welcomeIntro: 'Thanks for signing up. Every Tuesday you get a short email: the open calls, funds and festivals closing soon, one AI tool for making games, what is new on the site (like the new kit template), and the week news for people making games in Latin America. No filler.',
    welcomeNow: "So you don't have to wait for Tuesday, this is useful today:",
    weeklyIntro: 'This week for people making games in Latin America.',
    closing: 'Closing soon',
    closingWhy: 'Money, festivals, programs and jams with a deadline. Find out late and you are out.',
    closesIn: (d) => d <= 0 ? 'closes today' : d === 1 ? 'closes tomorrow' : `closes in ${d} days`,
    allCalls: 'See all open calls',
    whatsNew: 'New on the site',
    news: 'This week news',
    aiTool: 'AI tool of the week',
    aiMore: 'See the AI directory for making games',
    allNews: 'See all news',
    tools: 'Tools for today',
    kit: 'Starter kit: GDD, press kit, trailer and publisher email templates',
    calc: 'Calculator: what your game costs and how many copies you need to sell',
    guides: 'Guides: Steam from Mexico and what an indie game costs',
    sign: 'See you Tuesday.\nJorge and the JorgeSuarez.com.mx team',
    reply: 'If something helped or something is missing, reply to this email. We read it.',
    why: 'You get this because you signed up at gamedev.jorgesuarez.com.mx.',
    unsub: 'Unsubscribe',
    tipos: { fondo: 'Fund', programa: 'Program', festival: 'Festival', evento: 'Event', jam: 'Jam' }
  }
};

/* ---------- utilidades ---------- */

export function esc(s) {
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

function decodeEntities(s) {
  return String(s || '')
    .replace(/&#x([0-9a-f]+);/gi, (_, h) => String.fromCodePoint(parseInt(h, 16)))
    .replace(/&#(\d+);/g, (_, d) => String.fromCodePoint(parseInt(d, 10)))
    .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
}

function mxDate(now) {
  // Fecha del día en México (UTC-6, sin horario de verano).
  return new Date(now.getTime() - 6 * 3600000).toISOString().slice(0, 10);
}

function daysUntil(isoDate, today) {
  return Math.round((Date.parse(isoDate + 'T00:00:00Z') - Date.parse(today + 'T00:00:00Z')) / DAY);
}

export function isoWeek(isoDate) {
  const d = new Date(isoDate + 'T00:00:00Z');
  const day = d.getUTCDay() || 7;
  d.setUTCDate(d.getUTCDate() + 4 - day);
  const yearStart = Date.UTC(d.getUTCFullYear(), 0, 1);
  const week = Math.ceil(((d - yearStart) / DAY + 1) / 7);
  return `${d.getUTCFullYear()}-W${String(week).padStart(2, '0')}`;
}

async function hmacHex(secret, text) {
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(text));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, '0')).join('').slice(0, 32);
}

function unsubSecret(env) {
  return env.BOLETIN_SECRET || env.IP_HASH_SALT || '';
}

export async function unsubUrl(env, email) {
  const secret = unsubSecret(env);
  if (!secret) return `${SITE}/#boletin`;
  const t = await hmacHex(secret, 'baja:' + email);
  return `${SITE}/api/baja?e=${encodeURIComponent(email)}&t=${t}`;
}

/* ---------- datos del sitio ---------- */

async function assetText(env, path) {
  if (!env.ASSETS) return null;
  try {
    const res = await env.ASSETS.fetch(new Request(SITE + path));
    if (!res.ok) return null;
    return await res.text();
  } catch (_) {
    return null;
  }
}

async function assetJson(env, path) {
  const text = await assetText(env, path);
  if (!text) return null;
  try { return JSON.parse(text); } catch (_) { return null; }
}

export function closingSoon(convocatorias, today, days = 21) {
  const list = (convocatorias && convocatorias.entradas) || [];
  return list
    .filter((e) => e.estado === 'abierta' && e.cierra && e.liga)
    .map((e) => ({ ...e, dias: daysUntil(e.cierra, today) }))
    .filter((e) => e.dias >= 0 && e.dias <= days)
    .sort((a, b) => a.dias - b.dias || String(a.nombre).localeCompare(String(b.nombre)));
}

export function nextOpen(convocatorias, today, n = 3) {
  const list = (convocatorias && convocatorias.entradas) || [];
  return list
    .filter((e) => e.estado === 'abierta' && e.cierra && e.liga)
    .map((e) => ({ ...e, dias: daysUntil(e.cierra, today) }))
    .filter((e) => e.dias >= 0)
    .sort((a, b) => a.dias - b.dias)
    .slice(0, n);
}

export function parseLoNuevo(html, today, days = 7) {
  if (!html) return [];
  const block = html.match(/data-new-list[^>]*>([\s\S]*?)<\/ul>/);
  if (!block) return [];
  const items = [];
  const liRe = /<li data-date="(\d{4}-\d{2}-\d{2})"><a href="([^"]+)">[\s\S]*?<b data-es="([^"]*)" data-en="([^"]*)"[\s\S]*?<small data-es="([^"]*)" data-en="([^"]*)"/g;
  let m;
  while ((m = liRe.exec(block[1]))) {
    const age = daysUntil(today, m[1]);
    if (age < 0 || age > days) continue;
    const href = /^https?:\/\//.test(m[2]) ? m[2] : `${SITE}/${m[2].replace(/^\//, '')}`;
    items.push({ date: m[1], href, es: decodeEntities(m[3]), en: decodeEntities(m[4]), es_small: decodeEntities(m[5]), en_small: decodeEntities(m[6]) });
  }
  return items;
}

async function latestNews(env, today) {
  // Esta semana o la anterior; noticias de más de 9 días no van al correo.
  const weeks = [isoWeek(today), isoWeek(new Date(Date.parse(today) - 7 * DAY).toISOString().slice(0, 10))];
  for (const w of weeks) {
    const data = await assetJson(env, `/data/noticias/${w}.json`);
    if (data && Array.isArray(data.items) && data.items.length) {
      const fresh = data.items.filter((it) => it.url && it.date && daysUntil(today, it.date) <= 9);
      if (fresh.length) return { week: w, items: fresh.slice(0, 4) };
    }
  }
  return { week: null, items: [] };
}

export function aiToolOfWeek(catalog, today) {
  const tools = ((catalog && catalog.tools) || []).filter((t) => t.id && t.name && t.description);
  if (!tools.length) return null;
  const featured = new Set(((catalog && catalog.featured) || []).map((f) => (typeof f === 'string' ? f : f && f.id)));
  const pool = tools.filter((t) => !featured.has(t.id)); // lo destacado pagado no se cuela como recomendación
  const list = pool.length ? pool : tools;
  const n = Math.floor(Date.parse(today + 'T00:00:00Z') / (7 * DAY));
  const t = list[n % list.length];
  return { id: t.id, name: t.name, es: t.description.es || '', en: t.description.en || t.description.es || '', href: `${SITE}/ia/go/${t.id}` };
}

export async function gatherIssue(env, now = new Date()) {
  const today = mxDate(now);
  const [conv, home, news, catalog] = await Promise.all([
    assetJson(env, '/data/convocatorias.json'),
    assetText(env, '/index.html'),
    latestNews(env, today),
    assetJson(env, '/ia/tools.json')
  ]);
  return {
    today,
    closing: closingSoon(conv, today).slice(0, 6),
    next: nextOpen(conv, today),
    nuevo: parseLoNuevo(home, today).slice(0, 5),
    news: news.items,
    newsWeek: news.week,
    ai: aiToolOfWeek(catalog, today)
  };
}

/* ---------- plantillas ---------- */

const C = { ink: '#141414', paper: '#F6F1E7', card: '#FFFFFF', orange: '#FF6B35', orangeText: '#B8431A', muted: '#5C5650', line: '#E4DCCD' };
const FONT_H = "'Outfit','Trebuchet MS',Arial,sans-serif";
const FONT_B = "'Inter',Arial,Helvetica,sans-serif";

function h2(text) {
  return `<h2 style="margin:28px 0 8px;font-family:${FONT_H};font-weight:700;font-size:20px;line-height:1.25;color:${C.ink}">${esc(text)}</h2>`;
}

function p(text, style = '') {
  return `<p style="margin:0 0 12px;font-family:${FONT_B};font-size:16px;line-height:1.55;color:${C.ink};${style}">${esc(text)}</p>`;
}

function linkBtn(href, text) {
  return `<p style="margin:8px 0 0"><a href="${esc(href)}" style="font-family:${FONT_B};font-size:15px;font-weight:700;color:${C.orangeText};text-decoration:underline">${esc(text)} &rarr;</a></p>`;
}

function callCard(e, t) {
  const que = t.lang === 'en' ? (e.que_da_en || e.que_da) : e.que_da;
  const quien = t.lang === 'en' ? (e.para_quien_en || e.para_quien) : e.para_quien;
  const tipo = t.tipos[e.tipo] || e.tipo || '';
  return `<tr><td style="padding:12px 14px;border:1px solid ${C.line};border-radius:10px;background:${C.card}">
    <p style="margin:0 0 4px;font-family:${FONT_B};font-size:12px;letter-spacing:.04em;text-transform:uppercase;color:${C.muted}">${esc(tipo)} · <b style="color:${C.orangeText}">${esc(t.closesIn(e.dias))}</b> (${esc(e.cierra)})</p>
    <p style="margin:0 0 4px;font-family:${FONT_H};font-weight:700;font-size:17px;line-height:1.3"><a href="${esc(e.liga)}" style="color:${C.ink};text-decoration:none">${esc(e.nombre)}</a></p>
    ${que ? `<p style="margin:0 0 2px;font-family:${FONT_B};font-size:14px;line-height:1.5;color:${C.ink}">${esc(que)}</p>` : ''}
    ${quien ? `<p style="margin:0;font-family:${FONT_B};font-size:13px;line-height:1.5;color:${C.muted}">${esc(quien)}</p>` : ''}
  </td></tr><tr><td style="height:8px;line-height:8px;font-size:0">&nbsp;</td></tr>`;
}

function listItem(href, title, small) {
  return `<li style="margin:0 0 10px;font-family:${FONT_B};font-size:15px;line-height:1.5;color:${C.ink}"><a href="${esc(href)}" style="color:${C.ink};font-weight:700">${esc(title)}</a>${small ? `<br><span style="color:${C.muted};font-size:14px">${esc(small)}</span>` : ''}</li>`;
}

function toolsBlock(t) {
  return h2(t.tools) + `<ul style="margin:0;padding-left:20px">
    ${listItem(`${SITE}/kit`, t.kit)}
    ${listItem(`${SITE}/presupuesto`, t.calc)}
    ${listItem(`${SITE}/guias/`, t.guides)}
  </ul>`;
}

function layout({ t, preheader, body, unsub, reply }) {
  const sign = t.sign.split('\n').map(esc).join('<br>');
  return `<!DOCTYPE html><html lang="${t.lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>${esc(preheader)}</title></head>
<body style="margin:0;padding:0;background:${C.paper}">
<span style="display:none;max-height:0;overflow:hidden;opacity:0">${esc(preheader)}</span>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:${C.paper}"><tr><td align="center" style="padding:24px 12px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px">
<tr><td style="padding:0 4px 16px;border-bottom:3px solid ${C.orange}">
  <p style="margin:0;font-family:${FONT_H};font-weight:700;font-size:22px;color:${C.ink}">JorgeSuarez<span style="color:${C.orangeText}">.com.mx</span></p>
  <p style="margin:2px 0 0;font-family:${FONT_B};font-size:13px;color:${C.muted}">gamedev · ${t.lang === 'en' ? 'Tuesday letter' : 'boletín de los martes'}</p>
</td></tr>
<tr><td style="padding:20px 4px 8px">${body}
  <p style="margin:28px 0 12px;font-family:${FONT_B};font-size:16px;line-height:1.55;color:${C.ink}">${sign}</p>
  ${reply ? p(t.reply, `color:${C.muted};font-size:14px`) : ''}
</td></tr>
<tr><td style="padding:16px 4px;border-top:1px solid ${C.line}">
  <p style="margin:0;font-family:${FONT_B};font-size:12px;line-height:1.5;color:${C.muted}">${esc(t.why)} <a href="${esc(unsub)}" style="color:${C.muted}">${esc(t.unsub)}</a></p>
</td></tr>
</table></td></tr></table></body></html>`;
}

function textVersion(lines) {
  return lines.filter((l) => l != null).join('\n');
}

export function renderWelcome(issue, lang, unsub, reply = false) {
  const t = T[lang === 'en' ? 'en' : 'es'];
  let body = p(t.hello, 'font-weight:700') + p(t.welcomeIntro) + p(t.welcomeNow);
  const txt = [t.hello, '', t.welcomeIntro, '', t.welcomeNow, ''];
  if (issue.next.length) {
    body += h2(t.closing) + p(t.closingWhy, `color:${C.muted};font-size:14px`);
    body += `<table role="presentation" width="100%" cellpadding="0" cellspacing="0">${issue.next.map((e) => callCard(e, t)).join('')}</table>`;
    body += linkBtn(`${SITE}/convocatorias`, t.allCalls);
    txt.push(t.closing.toUpperCase());
    issue.next.forEach((e) => txt.push(`- ${e.nombre} (${t.closesIn(e.dias)}): ${e.liga}`));
    txt.push(`${t.allCalls}: ${SITE}/convocatorias`, '');
  }
  body += toolsBlock(t);
  txt.push(t.tools.toUpperCase(), `- ${t.kit}: ${SITE}/kit`, `- ${t.calc}: ${SITE}/presupuesto`, `- ${t.guides}: ${SITE}/guias/`, '');
  txt.push(t.sign, '', reply ? t.reply : null, reply ? '' : null, `${t.why} ${t.unsub}: ${unsub}`);
  return { subject: t.welcomeSubject, html: layout({ t, preheader: t.welcomeIntro.slice(0, 110), body, unsub, reply }), text: textVersion(txt) };
}

export function hasContent(issue) {
  return issue.closing.length > 0 || issue.nuevo.length > 0 || issue.news.length > 0;
}

export function renderWeekly(issue, lang, unsub, reply = false) {
  const t = T[lang === 'en' ? 'en' : 'es'];
  const en = t.lang === 'en';
  let body = p(t.hello, 'font-weight:700') + p(t.weeklyIntro);
  const txt = [t.hello, '', t.weeklyIntro, ''];
  if (issue.closing.length) {
    body += h2(t.closing) + p(t.closingWhy, `color:${C.muted};font-size:14px`);
    body += `<table role="presentation" width="100%" cellpadding="0" cellspacing="0">${issue.closing.map((e) => callCard(e, t)).join('')}</table>`;
    body += linkBtn(`${SITE}/convocatorias`, t.allCalls);
    txt.push(t.closing.toUpperCase());
    issue.closing.forEach((e) => txt.push(`- ${e.nombre} (${t.closesIn(e.dias)}): ${e.liga}`));
    txt.push(`${t.allCalls}: ${SITE}/convocatorias`, '');
  }
  if (issue.ai) {
    body += h2(t.aiTool) + `<p style="margin:0 0 4px;font-family:${FONT_H};font-weight:700;font-size:17px"><a href="${esc(issue.ai.href)}" style="color:${C.ink}">${esc(issue.ai.name)}</a></p>` + p(en ? issue.ai.en : issue.ai.es);
    body += linkBtn(`${SITE}/ia/`, t.aiMore);
    txt.push(t.aiTool.toUpperCase(), `${issue.ai.name}: ${en ? issue.ai.en : issue.ai.es} ${issue.ai.href}`, '');
  }
  if (issue.nuevo.length) {
    body += h2(t.whatsNew) + `<ul style="margin:0;padding-left:20px">${issue.nuevo.map((n) => listItem(n.href, en ? n.en : n.es, en ? n.en_small : n.es_small)).join('')}</ul>`;
    txt.push(t.whatsNew.toUpperCase());
    issue.nuevo.forEach((n) => txt.push(`- ${en ? n.en : n.es}: ${n.href}`));
    txt.push('');
  }
  if (issue.news.length) {
    body += h2(t.news) + `<ul style="margin:0;padding-left:20px">${issue.news.map((n) => listItem(n.url, en ? (n.title_en || n.title_es) : n.title_es, `${n.source || ''}${n.date ? ' · ' + n.date : ''}`)).join('')}</ul>`;
    body += linkBtn(`${SITE}/noticias/`, t.allNews);
    txt.push(t.news.toUpperCase());
    issue.news.forEach((n) => txt.push(`- ${en ? (n.title_en || n.title_es) : n.title_es} (${n.source}): ${n.url}`));
    txt.push(`${t.allNews}: ${SITE}/noticias/`, '');
  }
  body += toolsBlock(t);
  txt.push(t.tools.toUpperCase(), `- ${t.kit}: ${SITE}/kit`, `- ${t.calc}: ${SITE}/presupuesto`, '');
  txt.push(t.sign, '', reply ? t.reply : null, reply ? '' : null, `${t.why} ${t.unsub}: ${unsub}`);
  const first = issue.closing[0] ? issue.closing[0].nombre : '';
  const subject = t.weeklySubject(issue.closing.length, first.length <= 40 ? first : '');
  return { subject, html: layout({ t, preheader: t.weeklyIntro, body, unsub, reply }), text: textVersion(txt) };
}

/* ---------- envío (Resend) ---------- */

function fromAddr(env) {
  return env.BOLETIN_FROM || FROM_DEFAULT;
}

function message(env, to, mail, unsub, tag) {
  return {
    from: fromAddr(env),
    to: [to],
    subject: mail.subject,
    html: mail.html,
    text: mail.text,
    headers: {
      'List-Unsubscribe': `<${unsub}>`,
      'List-Unsubscribe-Post': 'List-Unsubscribe=One-Click'
    },
    ...(env.BOLETIN_REPLY_TO ? { reply_to: env.BOLETIN_REPLY_TO } : {}),
    tags: [{ name: 'tipo', value: tag }]
  };
}

async function resend(env, path, payload) {
  const res = await fetch('https://api.resend.com' + path, {
    method: 'POST',
    headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' },
    body: JSON.stringify(payload)
  });
  return res.status;
}

export async function sendWelcome(env, email, lang) {
  if (!env.RESEND_API_KEY || !env.IA_KV) return 'sin-llave';
  const mark = 'bienvenida:' + email;
  if (await env.IA_KV.get(mark)) return 'ya';
  const issue = await gatherIssue(env);
  const unsub = await unsubUrl(env, email);
  const status = await resend(env, '/emails', message(env, email, renderWelcome(issue, lang, unsub, !!env.BOLETIN_REPLY_TO), unsub, 'bienvenida'));
  if (status >= 200 && status < 300) {
    await env.IA_KV.put(mark, new Date().toISOString());
    console.log(JSON.stringify({ event: 'boletin_bienvenida', ok: true }));
    return 'ok';
  }
  console.log(JSON.stringify({ event: 'boletin_bienvenida', ok: false, status }));
  return 'error';
}

export async function listSubscribers(env) {
  const out = [];
  let cursor;
  do {
    const page = await env.IA_KV.list({ cursor, limit: 1000 });
    for (const k of page.keys) {
      if (!EMAIL_KEY_RE.test(k.name)) continue;
      const raw = await env.IA_KV.get(k.name);
      let data = {};
      try { data = JSON.parse(raw || '{}'); } catch (_) { /* registro viejo */ }
      if (data.baja) continue;
      out.push({ email: k.name, lang: data.lang === 'en' ? 'en' : 'es' });
    }
    cursor = page.list_complete ? undefined : page.cursor;
  } while (cursor);
  return out;
}

/* mode: 'preview' (solo BOLETIN_ADMIN) o 'send' (toda la lista si BOLETIN_ACTIVO=1). */
export async function runWeekly(env, mode, now = new Date()) {
  const result = { mode, sent: 0, failed: 0, skipped: null };
  if (!env.RESEND_API_KEY || !env.IA_KV) { result.skipped = 'sin-llave'; return result; }
  const issue = await gatherIssue(env, now);
  if (!hasContent(issue)) { result.skipped = 'sin-contenido'; }
  const lockKey = `boletin:enviado:${issue.today}`;
  let recipients;
  if (mode === 'preview' || env.BOLETIN_ACTIVO !== '1') {
    recipients = env.BOLETIN_ADMIN ? [{ email: env.BOLETIN_ADMIN, lang: 'es' }] : [];
  } else {
    if (await env.IA_KV.get(lockKey)) { result.skipped = 'ya-enviado'; return result; }
    if (result.skipped) return result;
    recipients = await listSubscribers(env);
    await env.IA_KV.put(lockKey, new Date().toISOString(), { expirationTtl: 90 * 86400 });
  }
  if (result.skipped && mode !== 'preview') return result;

  const batch = [];
  for (const r of recipients) {
    const unsub = await unsubUrl(env, r.email);
    const mail = renderWeekly(issue, r.lang, unsub, !!env.BOLETIN_REPLY_TO);
    if (mode === 'preview') mail.subject = `[Vista previa] ${mail.subject}`;
    batch.push(message(env, r.email, mail, unsub, mode === 'preview' ? 'vista-previa' : 'martes'));
  }
  for (let i = 0; i < batch.length; i += 100) {
    const chunk = batch.slice(i, i + 100);
    const status = await resend(env, '/emails/batch', chunk);
    if (status >= 200 && status < 300) result.sent += chunk.length; else result.failed += chunk.length;
  }
  result.closing = issue.closing.length;
  result.nuevo = issue.nuevo.length;
  result.news = issue.news.length;
  await env.IA_KV.put(`boletin:log:${issue.today}:${mode}`, JSON.stringify(result), { expirationTtl: 365 * 86400 });
  console.log(JSON.stringify({ event: 'boletin_semanal', ...result }));

  // Resumen a Jorge después del envío real, para que sepa que salió.
  if (mode === 'send' && env.BOLETIN_ACTIVO === '1' && env.BOLETIN_ADMIN) {
    const lines = [
      `Salió el boletín del ${issue.today}.`,
      `Enviados: ${result.sent}. Fallidos: ${result.failed}.`,
      `Convocatorias que cierran pronto: ${result.closing}. Lo nuevo: ${result.nuevo}. Noticias: ${result.news}.`
    ];
    await resend(env, '/emails', {
      from: fromAddr(env), to: [env.BOLETIN_ADMIN],
      subject: `Boletín enviado: ${result.sent} correos`, text: lines.join('\n')
    });
  }
  return result;
}

/* ---------- baja ---------- */

function page(lang, ok) {
  const es = lang !== 'en';
  const title = ok ? (es ? 'Listo, ya no te llegan correos' : 'Done, no more emails') : (es ? 'Esa liga no sirve' : 'That link does not work');
  const msg = ok
    ? (es ? 'Te dimos de baja del boletín. Si fue un error, te puedes volver a apuntar en la portada.' : 'You are unsubscribed. If that was a mistake, you can sign up again on the home page.')
    : (es ? 'La liga de baja está incompleta. Contesta cualquier correo del boletín y te damos de baja a mano.' : 'The unsubscribe link is incomplete. Reply to any newsletter email and we will remove you by hand.');
  return new Response(`<!DOCTYPE html><html lang="${es ? 'es' : 'en'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>${title}</title></head><body style="margin:0;background:${C.paper};font-family:${FONT_B};color:${C.ink}"><main style="max-width:520px;margin:15vh auto;padding:0 20px"><h1 style="font-family:${FONT_H};font-weight:700">${title}</h1><p style="line-height:1.55">${msg}</p><p><a href="${SITE}/" style="color:${C.orangeText};font-weight:700">gamedev.jorgesuarez.com.mx</a></p></main></body></html>`, {
    status: ok ? 200 : 400,
    headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'x-robots-tag': 'noindex' }
  });
}

export async function handleBaja(request, env) {
  const url = new URL(request.url);
  const email = String(url.searchParams.get('e') || '').trim().toLowerCase();
  const token = String(url.searchParams.get('t') || '');
  const secret = unsubSecret(env);
  if (!env.IA_KV || !secret || !EMAIL_KEY_RE.test(email) || !/^[0-9a-f]{32}$/.test(token)) return page('es', false);
  const expected = await hmacHex(secret, 'baja:' + email);
  if (expected !== token) return page('es', false);
  const raw = await env.IA_KV.get(email);
  let data = {};
  try { data = JSON.parse(raw || '{}'); } catch (_) { /* nada */ }
  // GET muestra confirmación y da de baja (un clic). POST es el one-click de los clientes de correo.
  if (raw && !data.baja) {
    data.baja = new Date().toISOString();
    await env.IA_KV.put(email, JSON.stringify(data));
    console.log(JSON.stringify({ event: 'boletin_baja' }));
  }
  if (request.method === 'POST') return new Response('ok', { status: 200, headers: { 'cache-control': 'no-store' } });
  return page(data.lang, true);
}
