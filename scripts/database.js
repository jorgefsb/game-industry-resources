/* Directorio de estudios. Los datos están en scripts/studios.js.
   Sólo se muestra lo que se sabe: si falta un dato, no se menciona. */
(function () {
  'use strict';

  var PAIS = { MX: ['México', 'Mexico'], CO: ['Colombia', 'Colombia'], AR: ['Argentina', 'Argentina'], BR: ['Brasil', 'Brazil'],
    UY: ['Uruguay', 'Uruguay'], CL: ['Chile', 'Chile'], PE: ['Perú', 'Peru'], LATAM: ['Latinoamérica', 'Latin America'] };
  var ETIQUETA = { 'Hand-Drawn': 'Dibujado a mano', Culture: 'Cultura', Action: 'Acción', Mobile: 'Móvil', Multiplayer: 'Multijugador',
    Strategy: 'Estrategia', Tech: 'Tecnología', Engineering: 'Ingeniería', Racing: 'Carreras' };

  function en() { return document.documentElement.lang === 'en'; }
  function L(es, e) { return en() ? e : es; }
  function pais(s) { var p = PAIS[s.country]; return p ? p[en() ? 1 : 0] : s.country; }
  /* «mexico» encuentra «México» */
  function plano(t) { return String(t).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }
  function liga(href, text, cls) {
    var a = el('a', cls, text);
    a.href = href; a.target = '_blank'; a.rel = 'noopener';
    return a;
  }

  /* Un renglón por estudio: quién es, qué juegos hizo (lo que más pesa) y a dónde ir. */
  function ficha(s) {
    var fila = el('article', 'st-fila' + (s.hiring ? ' is-hiring' : ''));
    var quien = el('div', 'st-fila__quien');
    quien.appendChild(el('h2', '', s.name));
    var meta = el('p', 'st-fila__pais', pais(s));
    if (s.hiring) meta.appendChild(el('span', 'st-estado', L('Contratando', 'Hiring')));
    quien.appendChild(meta);
    fila.appendChild(quien);

    var obra = el('div', 'st-fila__obra');
    var juegos = en() ? (s.games_en || s.games) : s.games;
    if (juegos) {
      var ul = el('ul', 'st-fila__juegos');
      ul.setAttribute('aria-label', L('Juegos', 'Games'));
      juegos.forEach(function (j) { ul.appendChild(el('li', '', j)); });
      obra.appendChild(ul);
    } else {
      obra.appendChild(el('p', 'st-fila__lead', L(s.lead, s.lead_en) || L(s.description, s.description_en)));
    }
    var nota = L(s.note, s.note_en);
    if (nota) obra.appendChild(el('p', 'st-fila__nota', nota));
    if (s.pulse != null) obra.appendChild(el('p', 'st-fila__nota', L('Señales de actividad: ', 'Signs of activity: ') + s.pulse + L(' de 4', ' out of 4')));
    obra.appendChild(el('p', 'st-fila__tags', s.tags.map(function (t) { return en() ? t : (ETIQUETA[t] || t); }).join(', ')));
    if (s.revenue) {
      var d = el('details', 'st-fila__cifra');
      d.appendChild(el('summary', '', L('Facturación pública', 'Public revenue')));
      var p = el('p', '', L(s.revenue.es, s.revenue.en) + ' ');
      p.appendChild(liga(s.revenue.source, L('Ver la fuente ↗', 'See the source ↗')));
      d.appendChild(p);
      obra.appendChild(d);
    }
    fila.appendChild(obra);

    if (s.url) {
      var a = liga(s.url, L('Ir a su sitio ↗', 'Visit their site ↗'), 'st-fila__sitio');
      a.setAttribute('aria-label', L('Ir a su sitio, ', 'Visit their site, ') + s.name);
      fila.appendChild(a);
    } else if (s.urlNote) {
      fila.appendChild(el('p', 'st-fila__sin', s.urlNote[en() ? 'en' : 'es']));
    }
    return fila;
  }

  document.addEventListener('DOMContentLoaded', function () {
    var grid = document.getElementById('studiosGrid');
    if (!grid || typeof studios === 'undefined') return;
    var search = document.getElementById('studioSearch');
    var count = document.getElementById('studiosCount');
    var chips = Array.prototype.slice.call(document.querySelectorAll('[data-filter]'));

    function filtro() {
      var on = chips.filter(function (b) { return b.getAttribute('aria-pressed') === 'true'; })[0];
      return on ? on.getAttribute('data-filter') : 'TODO';
    }
    function elegir(f) {
      chips.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-filter') === f)); });
    }
    function pintar() {
      var f = filtro();
      var q = plano(search ? search.value.trim() : '');
      var lista = studios.filter(function (s) {
        if (f === 'HIRING' ? !s.hiring : (f !== 'TODO' && s.country !== f)) return false;
        var blob = [s.name, s.description, s.description_en || '', s.tags.join(' '),
          s.tags.map(function (t) { return ETIQUETA[t] || ''; }).join(' '), (PAIS[s.country] || [s.country]).join(' ')].join(' ');
        return plano(blob).indexOf(q) >= 0;
      }).sort(function (a, b) { return (b.hiring ? 2 : 0) + (b.games ? 1 : 0) - (a.hiring ? 2 : 0) - (a.games ? 1 : 0); });
      grid.textContent = '';
      lista.forEach(function (s) { grid.appendChild(ficha(s)); });
      if (count) count.textContent = lista.length === 1 ? L('1 estudio.', '1 studio.') : lista.length + L(' estudios.', ' studios.');
      if (!lista.length) {
        var v = el('div', 'st-vacio');
        v.appendChild(el('p', '', L('No hay estudios con esa búsqueda.', 'No studios match that search.')));
        var b = el('button', 'btn btn--ghost', L('Ver todos', 'Show all'));
        b.type = 'button';
        b.addEventListener('click', function () { if (search) search.value = ''; elegir('TODO'); pintar(); });
        v.appendChild(b);
        grid.appendChild(v);
      }
    }
    function idioma() {
      if (search) search.placeholder = search.getAttribute(en() ? 'data-ph-en' : 'data-ph-es');
      pintar();
    }

    chips.forEach(function (b) {
      b.addEventListener('click', function () { elegir(b.getAttribute('data-filter')); pintar(); });
    });
    if (search) {
      search.addEventListener('input', pintar);
      search.form.addEventListener('submit', function (e) { e.preventDefault(); });
    }
    document.addEventListener('gamedev:lang', idioma);
    idioma();
  });
})();
