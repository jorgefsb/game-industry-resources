#!/usr/bin/env node
// Revisión diaria: abre cada página del estándar en vivo y dice cuál se quedó atrás.
// Corre donde haya red a *.jorgesuarez.com.mx (el server). Revisa el HTML servido, no el diseño en pantalla.
// Uso: node tools/estandar/revisar.mjs [--json salida.json] [--host gamedev.jorgesuarez.com.mx]
import { readFileSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const est = JSON.parse(readFileSync(join(dirname(fileURLToPath(import.meta.url)), 'estandar.json'), 'utf8'));
const args = process.argv.slice(2);
const soloHost = args.includes('--host') ? args[args.indexOf('--host') + 1] : null;
const salida = args.includes('--json') ? args[args.indexOf('--json') + 1] : null;
const J = est.piezas.juice;

export function calificar(html) {
  const versiones = [...new Set([...html.matchAll(/juice\/(\d+\.\d+\.\d+)\//g)].map(m => m[1]))];
  const c = {
    juice: versiones.length === 1 && versiones[0] === J ? 'si' : (versiones.length ? `viejo (${versiones.join(', ')})` : 'no'),
    hardcore: /juice\/[\d.]+\/hardcore\//.test(html) ? 'si' : 'no',
    moki: /juice\/[\d.]+\/moki\//.test(html) ? 'si' : 'no',
    sonido: /data-jz-sound=["']on/.test(html) ? 'si' : 'no',
    fuentes: /Outfit/i.test(html) && /Inter/i.test(html) ? 'si' : 'revisar CSS',
    favicon: /rel=["'](?:shortcut )?icon/.test(html) ? 'si' : 'no',
    es_en: /hreflang=["']en|[?&]lang=en|data-lang|lang-toggle|ES\s*\/\s*EN/i.test(html) ? 'si' : 'no',
    regreso: /href=["']https:\/\/jorgesuarez\.com\.mx\/?["']/.test(html) ? 'si' : 'no',
    footer: /Hecho con amor/.test(html) ? 'si' : 'no',
    sin_neon: /#00ffff|#39ff14/i.test(html) ? 'no' : 'si',
  };
  c.pasa = Object.entries(c).every(([k, v]) => v === 'si' || (k === 'fuentes' && v === 'revisar CSS'));
  return c;
}

async function main() {
  const filas = [];
  for (const p of est.paginas) {
    if (soloHost && p.host !== soloHost) continue;
    for (const r of p.rutas || ['/']) {
      const url = `https://${p.host}${r}`;
      try {
        const res = await fetch(url, { redirect: 'follow', headers: { 'user-agent': 'estandar-revisar/1.0' } });
        const html = await res.text();
        filas.push({ url, http: res.status, ...calificar(html) });
      } catch (e) { filas.push({ url, http: 0, error: String(e.message || e), pasa: false }); }
    }
  }
  for (const f of filas) console.log(`${f.pasa ? 'PASA ' : 'FALLA'} ${f.url} ${f.error || Object.entries(f).filter(([k, v]) => !['url', 'http', 'pasa'].includes(k) && v !== 'si').map(([k, v]) => `${k}=${v}`).join(' ')}`);
  const atras = filas.filter(f => !f.pasa).length;
  console.log(`\n${filas.length - atras} de ${filas.length} páginas al día con el estándar ${est.version} (juice ${J}).`);
  if (salida) writeFileSync(salida, JSON.stringify({ fecha: new Date().toISOString(), estandar: est.version, filas }, null, 2));
  process.exit(atras ? 1 : 0);
}
if (import.meta.url === `file://${process.argv[1]}`) main();
