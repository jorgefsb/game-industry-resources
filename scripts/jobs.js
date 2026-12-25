(function () {
  'use strict';
  document.addEventListener('DOMContentLoaded', function () {
    var track = document.getElementById('tickerTrack');
    if (!track || typeof studios === 'undefined') return;
    var hiring = studios.filter(function (s) { return s.hiring && s.url; });
    if (!hiring.length) return;
    function pintar() {
      var dice = document.documentElement.lang === 'en' ? ': hiring' : ': contratando';
      var html = hiring.map(function (s) {
        return '<a href="' + s.url + '" target="_blank" rel="noopener" class="job-ticker-item">' +
          s.name + ' (' + s.country + ')' + dice + '</a>';
      }).join('');
      track.innerHTML = html + html;
    }
    document.addEventListener('gamedev:lang', pintar);
    pintar();
  });
})();
