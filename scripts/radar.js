/* Radar de la industria: filtros por lugar y tema. Sin dependencias. */
(function () {
  var f = { alcance: '', tema: '' };
  function filtra() {
    var n = 0;
    document.querySelectorAll('.rd-card').forEach(function (c) {
      var ok = (!f.alcance || c.getAttribute('data-alcance') === f.alcance) && (!f.tema || c.getAttribute('data-tema') === f.tema);
      c.hidden = !ok; if (ok) n++;
    });
    var v = document.querySelector('[data-rd-empty]'); if (v) v.hidden = n > 0;
  }
  document.querySelectorAll('[data-rd-filter]').forEach(function (grupo) {
    var k = grupo.getAttribute('data-rd-filter');
    grupo.addEventListener('click', function (ev) {
      var b = ev.target.closest('.cv-chip'); if (!b) return;
      f[k] = b.getAttribute('data-v');
      grupo.querySelectorAll('.cv-chip').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      filtra();
    });
  });
})();
