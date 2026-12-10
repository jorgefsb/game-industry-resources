#!/usr/bin/env node
// Cascada: pone una página (su repo ya clonado) en la versión del estándar.
// 1) copia byte por byte juice/<nueva>/ junto a cada carpeta juice/<x.y.z>/ que ya tenga el repo;
// 2) cambia en HTML/JS/CSS/TS/TOML las rutas juice/<cualquier versión>/ por juice/<nueva>/;
// No borra versiones viejas (son el rollback) ni toca textos. Si el repo no tiene juice, lo dice: esa página se instala a mano la primera vez.
// Uso: node tools/estandar/cascada.mjs --repo-dir ../muro [--juice 1.2.1] [--dry-run]
import { readFileSync, writeFileSync, readdirSync, statSync, existsSync, cpSync } from 'node:fs';
import { join, dirname, relative } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const est = JSON.parse(readFileSync(join(here, 'estandar.json'), 'utf8'));
const a = process.argv.slice(2);
const opt = k => (a.includes(k) ? a[a.indexOf(k) + 1] : null);
const repo = opt('--repo-dir');
const nueva = opt('--juice') || est.piezas.juice;
const dry = a.includes('--dry-run');
const paquete = join(here, '..', '..', 'juice', nueva);
if (!repo || !existsSync(repo)) { console.error('Falta --repo-dir'); process.exit(2); }
if (!existsSync(join(paquete, 'manifest.json'))) { console.error(`No existe el paquete juice ${nueva}`); process.exit(2); }

const SALTAR = new Set(['.git', 'node_modules', 'dist', '.wrangler', 'respaldo', 'backup', 'scripts', 'tools', 'test', 'tests', 'specs', 'docs']);
const EXT = /\.(html?|njk|astro|jsx?|tsx?)$/i; // solo donde se cargan los archivos; comentarios de CSS y verificadores no se tocan
const carpetasJuice = [], archivos = [];
(function walk(d) {
  for (const n of readdirSync(d)) {
    if (SALTAR.has(n) || n.startsWith('respaldo')) continue;
    const p = join(d, n), s = statSync(p);
    if (s.isDirectory()) {
      if (n === 'juice' && readdirSync(p).some(v => /^\d+\.\d+\.\d+$/.test(v) && existsSync(join(p, v, 'manifest.json')))) carpetasJuice.push(p);
      else if (/^\d+\.\d+\.\d+$/.test(n) && dirname(p).endsWith('juice')) continue;
      walk(p);
    } else if (EXT.test(n) && s.size < 2_000_000) archivos.push(p);
  }
})(repo);

if (!carpetasJuice.length) { console.log(`SIN JUICE  ${repo}: no tiene carpeta juice/<versión>/. Primera instalación a mano.`); process.exit(3); }

const cambios = [];
for (const c of carpetasJuice) {
  const destino = join(c, nueva);
  if (!existsSync(destino)) { cambios.push(`copia ${relative(repo, destino)}/`); if (!dry) cpSync(paquete, destino, { recursive: true }); }
}
const re = /(?<![\w-])(juice\/)(\d+\.\d+\.\d+)(\/)/g; // «papacito-juice/1.0.1/» no cuenta
for (const f of archivos) {
  if (f.includes(`/juice/`) && /\/juice\/\d+\.\d+\.\d+\//.test(f)) continue; // nunca editar archivos de un paquete
  const s = readFileSync(f, 'utf8');
  const t = s.replace(re, (m, p1, v, p3) => (v === nueva ? m : p1 + nueva + p3));
  if (t !== s) { cambios.push(`edita ${relative(repo, f)}`); if (!dry) writeFileSync(f, t); }
}
console.log(`${dry ? 'PRUEBA' : 'LISTO'}  ${repo} → juice ${nueva}\n  ${cambios.join('\n  ') || 'ya estaba al día'}`);
