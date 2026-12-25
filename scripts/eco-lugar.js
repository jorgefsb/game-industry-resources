/* Le hace lugar al botón flotante «Laboratorio» de la barra común (#js-eco, lo pone eco/barra.js).
   En pantallas sin margen libre a la izquierda el botón tapaba las tarjetas. Aquí reservamos una franja
   al final de la página y el botón se ve sólo cuando esa franja está en pantalla. Con teclado se ve al
   recibir el foco. No toca la barra ni su panel. Estilos en ia/ia.css. */
(function (d) {
  'use strict';
  if (!('IntersectionObserver' in window)) return;
  function boot() {
    var root = d.documentElement;
    var lugar = d.createElement('div');
    lugar.className = 'eco-lugar';
    lugar.setAttribute('aria-hidden', 'true');
    d.body.appendChild(lugar);
    root.classList.add('eco-cuida');
    var enPie = false;
    function host() { return d.getElementById('js-eco'); }
    function abierto() { var h = host(); return !!(h && h.querySelector('[aria-expanded="true"]')); }
    function pintar() { root.classList.toggle('eco-visible', enPie || abierto()); }
    new IntersectionObserver(function (es) {
      var antes = enPie;
      enPie = es[es.length - 1].intersectionRatio >= 0.9;
      /* Al subir, un clic viejo no debe dejar el botón encendido por foco. */
      if (antes && !enPie && !abierto()) {
        var h = host(), a = d.activeElement;
        if (h && a && h.contains(a)) a.blur();
      }
      pintar();
    }, { threshold: [0, 0.9, 1] }).observe(lugar);
    d.addEventListener('click', function () { setTimeout(pintar, 0); });
    d.addEventListener('keyup', pintar);
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', boot);
  else boot();
})(document);
