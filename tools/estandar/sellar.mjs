#!/usr/bin/env node
// Revisa que ninguna versión publicada de juice ni de papacito-shell se haya editado: cada archivo debe coincidir con su manifest.json.
// Uso: node tools/estandar/sellar.mjs --check   (sale con 1 si alguna versión no conocida está rota)
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..', '..');
// Versiones que ya se sabe que se editaron después de publicarse. No se arreglan: se reemplazan por una versión nueva.
const ROTAS_CONOCIDAS = { '1.2.0': 'moki/moki.js editado el 6-dic-2026; usar 1.2.1' };

let falla = false;
for (const pkg of ['juice', 'papacito-shell']) for (const v of readdirSync(join(root, pkg)).sort()) {
  const mf = join(root, pkg, v, 'manifest.json');
  if (!existsSync(mf)) continue;
  const m = JSON.parse(readFileSync(mf, 'utf8'));
  const malos = Object.entries(m.files).filter(([f, { sha256 }]) => {
    const p = join(root, pkg, v, f);
    return !existsSync(p) || createHash('sha256').update(readFileSync(p)).digest('hex') !== sha256;
  }).map(([f]) => f);
  if (!malos.length) console.log(`PASA  ${pkg} ${v}`);
  else if (pkg === 'juice' && ROTAS_CONOCIDAS[v]) console.log(`AVISO juice ${v}: ${malos.join(', ')} (${ROTAS_CONOCIDAS[v]})`);
  else { falla = true; console.log(`FALLA ${pkg} ${v}: ${malos.join(', ')} no coincide con su manifest. Saca una versión nueva.`); }
}
process.exit(falla ? 1 : 0);
