/* Directorio de México: filtros por ciudad y tipo. Se puede compartir: ecosistema?ciudad=gdl&tipo=evento. Sin dependencias. */
(function () {
  var f = { ciudad: '', tipo: '' };
  function filtra() {
    var n = 0;
    document.querySelectorAll('[data-ciudad]').forEach(function (c) {
      var ok = (!f.ciudad || c.getAttribute('data-ciudad').split(' ').indexOf(f.ciudad) > -1) && (!f.tipo || c.getAttribute('data-tipo') === f.tipo);
      c.hidden = !ok; if (ok) n++;
    });
    var v = document.querySelector('[data-eco-empty]'); if (v) v.hidden = n > 0;
  }
  var q = new URLSearchParams(location.search);
  document.querySelectorAll('[data-eco-filter]').forEach(function (grupo) {
    var k = grupo.getAttribute('data-eco-filter');
    function elige(b) {
      f[k] = b.getAttribute('data-v');
      grupo.querySelectorAll('.cv-chip').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      filtra();
    }
    grupo.addEventListener('click', function (ev) {
      var b = ev.target.closest('.cv-chip'); if (!b) return;
      elige(b);
      var u = new URL(location.href);
      if (f[k]) u.searchParams.set(k, f[k]); else u.searchParams.delete(k);
      history.replaceState(null, '', u);
    });
    grupo.querySelectorAll('.cv-chip').forEach(function (b) { if (b.getAttribute('data-v') && b.getAttribute('data-v') === q.get(k)) elige(b); });
  });
})();
