import test from 'node:test';
import assert from 'node:assert/strict';
import { calificar } from './revisar.mjs';

const bueno = `<html lang="es" data-jz-sound="on"><link rel="icon" href="/favicon.svg"><link rel="alternate" hreflang="en" href="?lang=en">
<style>body{font-family:Outfit,Inter}</style><link href="/juice/1.2.1/juice.css"><script src="/juice/1.2.1/hardcore/hardcore.js"></script>
<script src="/juice/1.2.1/moki/moki.js"></script><a href="https://jorgesuarez.com.mx/">←</a><footer>Hecho con amor ❤️🎮 por JorgeSuarez.com.mx</footer>`;

test('página completa pasa', () => assert.equal(calificar(bueno).pasa, true));
test('juice viejo falla', () => {
  const c = calificar(bueno.replaceAll('1.2.1', '1.0.1'));
  assert.equal(c.juice, 'viejo (1.0.1)'); assert.equal(c.pasa, false);
});
test('dos versiones a la vez falla', () => assert.equal(calificar(bueno + '<link href="/juice/1.2.0/juice.css">').pasa, false));
test('neón falla', () => assert.equal(calificar(bueno + '<style>a{color:#00FFFF}</style>').sin_neon, 'no'));
test('sin footer falla', () => assert.equal(calificar(bueno.replace('Hecho con amor', 'Hecho')).pasa, false));
