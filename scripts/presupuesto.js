/* Calculadora «¿Cuánto cuesta tu juego?». Todo se calcula y se guarda en tu navegador. */
(function () {
  'use strict';
  var form = document.querySelector('[data-calc]');
  if (!form) return;
  var KEY = 'gd_presupuesto_v1';
  var rowsBox = form.querySelector('[data-rows]');
  /* El mismo ejemplo inventado de la guía «Cuánto cuesta hacer un videojuego indie». Da 31,200 dólares y 5,572 copias. */
  var EJEMPLO = {
    rows: { es: ['Programación', 'Arte'], en: ['Programming', 'Art'], people: 1, cost: 1000, months: 12 },
    moneda: 'USD', audio: 1900, legal: 100, buffer: 20, price: 10, cut: 30, leak: 20, pub: 0
  };
  var modo = ''; /* 'ejemplo': sin tocar · 'mezcla': partió del ejemplo y ya cambió algo · '': números propios */
  var DEFAULT_ROLES = { es: ['Programación', 'Arte', 'Diseño y producción'], en: ['Programming', 'Art', 'Design and production'] };

  function en() { return document.documentElement.lang === 'en'; }
  function L(es, e) { return en() ? e : es; }
  function num(v) { var n = parseFloat(String(v).replace(',', '.')); return isFinite(n) && n > 0 ? n : 0; }
  function pct(v) { return Math.min(100, num(v)); }
  function cur() { return form.elements.moneda.value || 'MXN'; }
  function money(n, dec) {
    try { return new Intl.NumberFormat(en() ? 'en-US' : 'es-MX', { style: 'currency', currency: cur(), maximumFractionDigits: dec || 0, minimumFractionDigits: dec || 0 }).format(n); }
    catch (_) { return Math.round(n) + ' ' + cur(); }
  }
  function int(n) { return new Intl.NumberFormat(en() ? 'en-US' : 'es-MX').format(n); }

  function rowEl(data) {
    var d = document.createElement('div');
    d.className = 'calc__row';
    function field(cls, labelEs, labelEn, input) {
      var l = document.createElement('label'); l.className = 'calc__field ' + cls;
      var s = document.createElement('span'); s.setAttribute('data-es', labelEs); s.setAttribute('data-en', labelEn); s.textContent = L(labelEs, labelEn);
      l.appendChild(s); l.appendChild(input); return l;
    }
    function input(type, name, value, ph) {
      var i = document.createElement('input'); i.type = type; i.setAttribute('data-k', name);
      if (type === 'number') { i.min = '0'; i.step = 'any'; i.inputMode = 'decimal'; i.placeholder = ph || '0'; }
      if (value !== undefined && value !== null && value !== '') i.value = value;
      return i;
    }
    d.appendChild(field('calc__field--role', 'Rol', 'Role', input('text', 'role', data.role)));
    d.appendChild(field('', 'Personas', 'People', input('number', 'people', data.people)));
    d.appendChild(field('', 'Costo mensual c/u', 'Monthly cost each', input('number', 'cost', data.cost)));
    d.appendChild(field('', 'Meses', 'Months', input('number', 'months', data.months)));
    var rm = document.createElement('button'); rm.type = 'button'; rm.className = 'calc__rm';
    rm.setAttribute('aria-label', L('Quitar rol', 'Remove role')); rm.textContent = '×';
    rm.addEventListener('click', function () { d.remove(); tocado(); update(); });
    d.appendChild(rm);
    return d;
  }
  function addRow(data) { rowsBox.appendChild(rowEl(data || { role: '', people: 1, cost: '', months: '' })); }

  function readRows() {
    return Array.prototype.map.call(rowsBox.querySelectorAll('.calc__row'), function (r) {
      var o = {}; r.querySelectorAll('[data-k]').forEach(function (i) { o[i.getAttribute('data-k')] = i.value; }); return o;
    });
  }
  function state() {
    var s = { rows: readRows(), v: 2, modo: modo };
    ['moneda', 'tools', 'months', 'audio', 'loc', 'mkt', 'legal', 'events', 'buffer', 'price', 'cut', 'leak', 'pub'].forEach(function (k) { s[k] = form.elements[k].value; });
    return s;
  }
  function calc() {
    var s = state();
    var team = s.rows.reduce(function (a, r) { return a + num(r.people) * num(r.cost) * num(r.months); }, 0);
    var other = num(s.tools) * num(s.months) + num(s.audio) + num(s.loc) + num(s.mkt) + num(s.legal) + num(s.events);
    var buffer = (team + other) * pct(s.buffer) / 100;
    var total = team + other + buffer;
    var net = num(s.price) * (1 - pct(s.leak) / 100) * (1 - pct(s.cut) / 100) * (1 - pct(s.pub) / 100);
    var copies = net > 0 && total > 0 ? Math.ceil(total / net) : 0;
    return { s: s, team: team, other: other, buffer: buffer, total: total, net: net, copies: copies };
  }
  function set(k, v) { document.querySelectorAll('[data-out="' + k + '"]').forEach(function (el) { el.textContent = v; }); }
  function mezcla(c) {
    var box = form.querySelector('[data-mix]');
    if (!box) return;
    box.hidden = c.total === 0;
    [['team', c.team], ['other', c.other], ['buffer', c.buffer]].forEach(function (x) {
      var i = box.querySelector('[data-mix-k="' + x[0] + '"]');
      if (i) i.style.flexGrow = c.total > 0 ? String(Math.round(x[1] / c.total * 1000)) : '0';
    });
  }
  function update() {
    var c = calc();
    set('total', money(c.total)); set('team', money(c.team)); set('other', money(c.other)); set('buffer', money(c.buffer));
    set('net', c.net > 0 ? money(c.net, 2) : L('Falta el precio', 'Add a price'));
    set('copies', c.copies > 0 ? int(c.copies) : (c.net > 0 ? '0' : L('Falta el precio', 'Add a price')));
    set('kicker', modo === 'ejemplo' ? L('Ejemplo con números inventados', 'Example with made-up numbers') : L('Tu presupuesto', 'Your budget'));
    form.classList.toggle('es-ejemplo', modo === 'ejemplo');
    form.querySelectorAll('[data-solo-ejemplo]').forEach(function (n) { n.hidden = modo !== 'ejemplo'; });
    form.querySelectorAll('[data-solo-propio]').forEach(function (n) { n.hidden = modo === 'ejemplo'; });
    mezcla(c);
    var msg = '';
    if (c.total === 0) msg = L('Empieza por el equipo: personas, costo mensual y meses.', 'Start with the team: people, monthly cost and months.');
    else if (c.net === 0) msg = L('Pon el precio de tu juego para ver cuántas copias necesitas.', 'Enter your game\'s price to see how many copies you need.');
    else if (modo === 'mezcla') msg = L('Partiste del ejemplo: revisa que las demás casillas también sean tuyas.', 'You started from the example: check that the other boxes are yours too.');
    else if (num(c.s.leak) === 0) msg = L('Tienes en 0 los impuestos, descuentos y devoluciones. Así te salen menos copias de las que vas a necesitar.', 'Taxes, discounts and refunds are at 0. That gives you fewer copies than you will actually need.');
    else msg = L('Eso es recuperar lo invertido. Ganancia empieza en la copia siguiente.', 'That earns back what you put in. Profit starts with the next copy.');
    set('msg', msg);
    if (modo !== 'ejemplo') { try { localStorage.setItem(KEY, JSON.stringify(c.s)); } catch (_) {} }
    return c;
  }
  function summary() {
    var c = calc();
    var lines = [
      modo === 'ejemplo' ? L('Ejemplo de presupuesto, con números inventados', 'Sample budget, with made-up numbers') : L('Presupuesto de mi juego', 'My game budget'),
      L('Equipo: ', 'Team: ') + money(c.team),
      L('Otros gastos: ', 'Other expenses: ') + money(c.other),
      L('Colchón: ', 'Buffer: ') + money(c.buffer),
      'Total: ' + money(c.total)
    ];
    if (c.net > 0) {
      lines.push(L('Me queda por copia: ', 'I keep per copy: ') + money(c.net, 2));
      lines.push(L('Copias para recuperarlo: ', 'Copies to earn it back: ') + int(c.copies));
    }
    lines.push('', L('Hecho con ', 'Made with ') + 'https://gamedev.jorgesuarez.com.mx/presupuesto');
    return lines.join('\n');
  }
  function poner(k, v) { if (form.elements[k]) form.elements[k].value = v; }
  function vacio() {
    modo = '';
    rowsBox.innerHTML = '';
    form.reset();
    DEFAULT_ROLES[en() ? 'en' : 'es'].forEach(function (r) { addRow({ role: r, people: 1, cost: '', months: '' }); });
    update();
  }
  function ejemplo() {
    modo = 'ejemplo';
    rowsBox.innerHTML = '';
    form.reset();
    var r = EJEMPLO.rows;
    r[en() ? 'en' : 'es'].forEach(function (n) { addRow({ role: n, people: r.people, cost: r.cost, months: r.months }); });
    Object.keys(EJEMPLO).forEach(function (k) { if (k !== 'rows') poner(k, EJEMPLO[k]); });
    update();
  }
  /* Antes de la versión 2 se guardaba todo vacío en la primera visita: eso no cuenta como trabajo tuyo. */
  function conAlgo(s) {
    if (s.v === 2) return true;
    return s.rows.some(function (r) { return num(r.cost) > 0 || num(r.months) > 0; }) ||
      ['tools', 'months', 'audio', 'loc', 'mkt', 'legal', 'events', 'price'].some(function (k) { return num(s[k]) > 0; });
  }
  function load() {
    var s = null;
    try { s = JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (_) {}
    if (!s || !s.rows || !conAlgo(s)) { ejemplo(); return; }
    modo = s.modo === 'mezcla' ? 'mezcla' : '';
    rowsBox.innerHTML = '';
    s.rows.forEach(addRow);
    Object.keys(s).forEach(function (k) { if (k !== 'rows' && k !== 'v' && k !== 'modo') poner(k, s[k]); });
    update();
  }
  function tocado() { if (modo === 'ejemplo') modo = 'mezcla'; }

  /* Van antes que update: al cambiar un número, el ejemplo deja de ser ejemplo. */
  form.addEventListener('input', tocado);
  form.addEventListener('change', tocado);
  form.addEventListener('input', update);
  form.addEventListener('change', update);
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  form.querySelector('[data-add-row]').addEventListener('click', function () { addRow(); tocado(); update(); var last = rowsBox.lastElementChild; if (last) last.querySelector('input').focus(); });
  form.querySelectorAll('[data-calc-reset]').forEach(function (b) {
    b.addEventListener('click', function () {
      vacio();
      var bloque = document.getElementById('numeros');
      var quieto = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (bloque && bloque.scrollIntoView) bloque.scrollIntoView({ behavior: quieto ? 'auto' : 'smooth', block: 'start' });
      var i = rowsBox.querySelector('[data-k="cost"]'); if (i) i.focus({ preventScroll: true });
    });
  });
  var copyBtn = form.querySelector('[data-calc-copy]');
  copyBtn.addEventListener('click', function () {
    try { if (window.pulso) window.pulso('presupuesto_copia'); } catch (_) {}
    try { fetch('/api/evento', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ e: 'presupuesto_copia' }), keepalive: true }).catch(function () {}); } catch (_) {}
    var done = function () {
      copyBtn.textContent = L('Copiado', 'Copied');
      setTimeout(function () { copyBtn.textContent = copyBtn.getAttribute(en() ? 'data-en' : 'data-es'); }, 1600);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(summary()).then(done, done); else done();
  });
  var printBtn = form.querySelector('[data-print]');
  if (printBtn) printBtn.addEventListener('click', function () { window.print(); });
  document.addEventListener('gamedev:lang', function () {
    rowsBox.querySelectorAll('.calc__rm').forEach(function (b) { b.setAttribute('aria-label', L('Quitar rol', 'Remove role')); });
    /* El ejemplo sigue el idioma; tus roles no se tocan. */
    if (modo === 'ejemplo') ejemplo(); else update();
  });
  load();

  /* Tira fija con el total mientras llenas: sale después del primer scroll y se quita cuando el resultado está en pantalla. */
  var tira = document.querySelector('[data-calc-tira]');
  var salida = form.querySelector('.calc__out');
  var bloques = form.querySelector('.calc__main');
  if (tira && salida && bloques && 'IntersectionObserver' in window) {
    var ve = { main: false, out: true }, bajo = false;
    var pinta = function () { tira.classList.toggle('is-on', bajo && ve.main && !ve.out); };
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { ve[e.target === bloques ? 'main' : 'out'] = e.isIntersecting; });
      pinta();
    });
    io.observe(bloques); io.observe(salida);
    window.addEventListener('scroll', function () { if (!bajo) { bajo = true; pinta(); } }, { passive: true });
  }
})();
