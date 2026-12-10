#!/usr/bin/env node
/* Pruebas del boletín sin red: Resend y KV simulados, datos reales del repo.
 * Uso: node worker/test-boletin.mjs [carpeta-para-vistas-previas] */
import { readFileSync, existsSync, mkdirSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import worker from './ia-api.js';
import { gatherIssue, renderWelcome, renderWeekly, isoWeek, closingSoon, unsubUrl } from './boletin.js';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const OUT = process.argv[2];
const NOW = new Date('2026-12-15T14:00:00Z'); // martes 8:00 en México

function assert(cond, msg) { if (!cond) throw new Error(msg); }

const kv = new Map();
const sent = [];
const logs = [];
console.log = (...a) => logs.push(a.join(' '));
globalThis.fetch = async (url, init) => {
  assert(String(url).startsWith('https://api.resend.com/'), 'solo se habla con Resend: ' + url);
  assert(init.headers.authorization === 'Bearer re_test', 'falta la llave');
  sent.push({ path: new URL(url).pathname, body: JSON.parse(init.body) });
  return new Response('{"id":"x"}', { status: 200 });
};

const env = {
  RESEND_API_KEY: 're_test',
  BOLETIN_SECRET: 'secreto-de-prueba',
  BOLETIN_ADMIN: 'admin@example.com',
  IP_HASH_SALT: 'sal',
  IA_KV: {
    async get(k) { return kv.has(k) ? kv.get(k) : null; },
    async put(k, v) { kv.set(k, String(v)); },
    async list() { return { keys: [...kv.keys()].map((name) => ({ name })), list_complete: true }; }
  },
  ASSETS: {
    async fetch(req) {
      const path = decodeURIComponent(new URL(req.url).pathname);
      const file = join(ROOT, path.endsWith('/') ? path + 'index.html' : path);
      if (!file.startsWith(ROOT) || !existsSync(file)) return new Response('no', { status: 404 });
      return new Response(readFileSync(file));
    }
  }
};
const ctx = { jobs: [], waitUntil(p) { this.jobs.push(p); } };
async function req(path, init = {}) {
  return worker.fetch(new Request('https://gamedev.jorgesuarez.com.mx' + path, { headers: { 'cf-connecting-ip': '203.0.113.9', ...(init.headers || {}) }, ...init }), env, ctx);
}
async function flush() { await Promise.all(ctx.jobs.splice(0)); }

// Semana ISO
assert(isoWeek('2026-12-15') === '2026-W51', 'semana ISO ' + isoWeek('2026-12-15'));
assert(isoWeek('2027-01-01') === '2026-W53', 'semana ISO fin de año ' + isoWeek('2027-01-01'));

// Contenido real
const issue = await gatherIssue(env, NOW);
assert(issue.today === '2026-12-15', 'fecha MX ' + issue.today);
const conv = JSON.parse(readFileSync(join(ROOT, 'data/convocatorias.json'), 'utf8'));
assert(closingSoon(conv, '2026-12-15').every((e) => e.dias >= 0 && e.dias <= 21), 'ventana de 21 días');
assert(issue.closing.length > 0, 'debería haber convocatorias por cerrar el 15-dic');
assert(issue.next.length === 3, 'la bienvenida lleva 3 convocatorias');

// Alta nueva => bienvenida
let r = await req('/ia/api/subscribe', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ email: 'Ana@Example.com', lang: 'es', src: 'home' }) });
assert(r.status === 200, 'alta ' + r.status);
await flush();
assert(sent.length === 1 && sent[0].path === '/emails', 'bienvenida enviada');
const w = sent[0].body;
assert(w.to[0] === 'ana@example.com', 'correo en minúsculas');
assert(w.headers['List-Unsubscribe'].includes('/api/baja?e=ana%40example.com&t='), 'List-Unsubscribe');
assert(w.html.includes('Cierran pronto') && w.html.includes('/kit'), 'bienvenida con valor');
assert(!/[—]/.test(w.text), 'sin guiones largos');

// Alta repetida => sin segundo correo
await req('/ia/api/subscribe', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ email: 'ana@example.com', lang: 'es' }) });
await flush();
assert(sent.length === 1, 'no repite bienvenida');

kv.set('bob@example.com', JSON.stringify({ ts: 'x', lang: 'en', src: 'ia' }));
kv.set('rl:abc:1', '1');
kv.set('evento:kit:2026-12-01', '3');

// Vista previa del lunes: solo admin
await worker.scheduled({ cron: '0 0 * * 2' }, env, ctx); await flush();
const prev = sent[sent.length - 1];
assert(prev.path === '/emails/batch' && prev.body.length === 1 && prev.body[0].to[0] === 'admin@example.com', 'vista previa solo a admin');
assert(prev.body[0].subject.startsWith('[Vista previa]'), 'asunto de vista previa');

// Martes sin BOLETIN_ACTIVO: solo admin
const before = sent.length;
await worker.scheduled({ cron: '0 14 * * 2' }, env, ctx); await flush();
assert(sent.length === before + 1 && sent[sent.length - 1].body.every((m) => m.to[0] === 'admin@example.com'), 'apagado: solo admin');

// Martes activo: a toda la lista, una vez
env.BOLETIN_ACTIVO = '1';
const { runWeekly } = await import('./boletin.js');
const res = await runWeekly(env, 'send', NOW);
assert(res.sent === 2 && res.failed === 0, 'envío a 2: ' + JSON.stringify(res));
const batch = sent.filter((s) => s.path === '/emails/batch').pop().body;
assert(batch.find((m) => m.to[0] === 'bob@example.com').html.includes('lang="en"'), 'Bob en inglés');
assert(sent[sent.length - 1].body.to[0] === 'admin@example.com', 'resumen a Jorge');
const again = await runWeekly(env, 'send', NOW);
assert(again.skipped === 'ya-enviado', 'candado del martes');

// Baja con liga firmada
const link = new URL(await unsubUrl(env, 'bob@example.com'));
r = await req(link.pathname + link.search);
assert(r.status === 200, 'baja ' + r.status);
assert(JSON.parse(kv.get('bob@example.com')).baja, 'marcado como baja');
r = await req('/api/baja?e=bob%40example.com&t=00000000000000000000000000000000');
assert(r.status === 400, 'token falso rechazado');

// Re-alta después de baja
await req('/ia/api/subscribe', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ email: 'bob@example.com', lang: 'en' }) });
await flush();
assert(!JSON.parse(kv.get('bob@example.com')).baja, 're-alta limpia la baja');

// Sin llave no sale nada
const quiet = { ...env, RESEND_API_KEY: '' };
assert((await runWeekly(quiet, 'send', NOW)).skipped === 'sin-llave', 'sin llave no manda');

// Ningún correo en los logs
assert(!logs.some((l) => /@example\.com/.test(l)), 'los logs no guardan correos');

if (OUT) {
  mkdirSync(OUT, { recursive: true });
  const u = await unsubUrl(env, 'tu@correo.com');
  writeFileSync(join(OUT, 'bienvenida-es.html'), renderWelcome(issue, 'es', u).html);
  writeFileSync(join(OUT, 'bienvenida-en.html'), renderWelcome(issue, 'en', u).html);
  writeFileSync(join(OUT, 'martes-es.html'), renderWeekly(issue, 'es', u).html);
  writeFileSync(join(OUT, 'martes-en.html'), renderWeekly(issue, 'en', u).html);
  writeFileSync(join(OUT, 'martes-es.txt'), renderWeekly(issue, 'es', u).subject + '\n\n' + renderWeekly(issue, 'es', u).text);
}
process.stdout.write('test-boletin ok\n');
