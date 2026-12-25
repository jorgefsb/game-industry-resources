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

  function ficha(s) {
    var card = el('article', 'st-card' + (s.hiring ? ' is-hiring' : ''));
    var top = el('div', 'st-card__top');
    var ini = el('span', 'st-card__ini', s.name.charAt(0));
    ini.setAttribute('aria-hidden', 'true');
    var tit = el('div');
    tit.appendChild(el('h2', '', s.name));
    var meta = el('p', 'st-card__pais', pais(s));
    if (s.hiring) meta.appendChild(el('span', 'ia-badge', L('Contratando', 'Hiring')));
    tit.appendChild(meta);
    top.appendChild(ini); top.appendChild(tit);
    card.appendChild(top);
    card.appendChild(el('p', 'st-card__desc', L(s.description, s.description_en || s.description)));
    if (s.pulse != null) card.appendChild(el('p', 'st-card__desc', L('Señales de actividad: ', 'Signs of activity: ') + s.pulse + L(' de 4', ' out of 4')));
    var tags = el('div', 'studio-tags');
    s.tags.forEach(function (t) { tags.appendChild(el('span', '', en() ? t : (ETIQUETA[t] || t))); });
    card.appendChild(tags);
    if (s.revenue) {
      var d = el('details', 'st-card__cifra');
      d.appendChild(el('summary', '', L('Facturación pública', 'Public revenue')));
      var p = el('p', '', L(s.revenue.es, s.revenue.en) + ' ');
      p.appendChild(liga(s.revenue.source, L('Ver la fuente ↗', 'See the source ↗')));
      d.appendChild(p);
      card.appendChild(d);
    }
    if (s.url) {
      var a = liga(s.url, L('Ir a su sitio ↗', 'Visit their site ↗'), 'st-card__sitio');
      a.setAttribute('aria-label', L('Ir al sitio de ', 'Visit ') + s.name + L('', "'s site"));
      card.appendChild(a);
    } else if (s.urlNote) {
      card.appendChild(el('p', 'st-card__nota', s.urlNote[en() ? 'en' : 'es']));
    }
    return card;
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
      }).sort(function (a, b) { return (b.hiring ? 1 : 0) - (a.hiring ? 1 : 0); });
      grid.textContent = '';
      lista.forEach(function (s) { grid.appendChild(ficha(s)); });
      if (count) count.textContent = lista.length === 1 ? L('1 estudio', '1 studio') : lista.length + L(' estudios', ' studios');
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
