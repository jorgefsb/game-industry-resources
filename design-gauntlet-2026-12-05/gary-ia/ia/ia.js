/* Directorio IA · Jorge Suárez. Search, category chips, ES/EN strings and the two forms. */

/*
 * Sponsor (Destacado) checkout config. Single source of truth.
 * SPONSOR_CHECKOUT_URL is the live Stripe Payment Link (USD 49/month). With SPONSOR_LIVE true,
 * every [data-sponsor-cta] link points at it; without JavaScript it falls back to the request form.
 */
const SPONSOR_CHECKOUT_URL = 'https://buy.stripe.com/3cI8wQ3nJ4Vg358a4F9sk00';
const SPONSOR_LIVE = true;

(function () {
  'use strict';

  const STR = {
    es: {
      'meta.desc': 'Las herramientas de IA que sí sirven para hacer tu juego: arte, código, audio, voces, 3D, localización y marketing. En español y gratis.',
      'meta.ogTitle': 'Las herramientas de IA que sí sirven para hacer tu juego',
      'meta.ogDesc': 'Herramientas de IA para arte, código, audio y diseño de videojuegos. En español y gratis.',
      'meta.descSponsor': 'Pon tu herramienta de IA arriba de todo en el directorio para gamedevs de Latinoamérica. Con tu logo y una línea. USD 49 al mes. Cancelas cuando quieras.',
      'meta.ogTitleSponsor': 'Pon tu herramienta frente a gamedevs de Latinoamérica',
      'meta.ogDescSponsor': 'Arriba de todo, con tu logo y una línea. USD 49 al mes. Cancelas cuando quieras.',
      'doc.title': 'Herramientas de IA para hacer videojuegos | Directorio de Jorge Suárez',
      'doc.titleSponsor': 'Destaca tu herramienta de IA ante gamedevs | Jorge Suárez',
      'doc.titleDestacadoGrok': 'Destacado for Grok Bot | Espacio destacado en el directorio de IA para gamedev',
      'meta.descDestacadoGrok': 'Pon tu herramienta de IA para juegos arriba del directorio bilingüe para indies. USD 49 al mes. Cancelas cuando quieras. Solo placement.',
      'meta.ogTitleDestacadoGrok': 'Destacado for Grok Bot | Espacio destacado en el directorio de IA para gamedev',
      'meta.ogDescDestacadoGrok': 'Pon tu herramienta de IA para juegos arriba del directorio bilingüe para indies. USD 49 al mes. Cancelas cuando quieras. Solo placement.',
      'dg.title': 'Destacado for Grok Bot',
      'dg.lead': 'Tu herramienta de IA para hacer juegos, arriba de un directorio bilingüe que Grok Bot (y otros agentes) pueden leer y citar.',
      'dg.line': 'Logo + una línea. Español e inglés. Hecho para indies en Latinoamérica.',
      'dg.price': 'USD 49 al mes. Cancelas cuando quieras.',
      'dg.placement': 'Solo placement. No es promesa de tráfico ni de suscriptores.',
      'dg.cta': 'Quiero Destacado',
      'dg.browse': 'Ver el directorio',
      'dg.getTitle': 'Qué incluye',
      'dg.get1': 'Placement arriba en https://gamedev.jorgesuarez.com.mx/ia/ (52 tools hoy)',
      'dg.get2': 'Tu logo y una línea de para qué sirve al hacer un juego',
      'dg.get3': 'El alta gratis sigue gratis; Destacado es opcional',
      'dg.get4': 'Después de pagar, te colocamos a mano en ≤24 h (no es automático)',
      'dg.faqTitle': 'Preguntas',
      'dg.faq1q': '¿El Destacado se activa solo después de pagar en Stripe?',
      'dg.faq1a': 'No. Te colocamos a mano en ≤24 h y te avisamos por correo cuando está live.',
      'dg.faq2q': '¿Prometen clics o suscriptores?',
      'dg.faq2a': 'No. Destacado es solo placement.',
      'dg.faq3q': '¿Puedo cancelar?',
      'dg.faq3a': 'Sí. Cancelas cuando quieras. Mientras esté activo, el cobro es USD 49 al mes.',
      'dg.home': 'Volver a Jorge Suárez',
      'dg.dir': 'Directorio de IA',
      'skip': 'Ir al contenido',
      'nav.label': 'Principal',
      'nav.menu': 'Menú',
      'lang.label': 'Idioma',
      'hero.title': 'Encuentra herramientas de IA para crear tu videojuego',
      'hero.sub': 'Consulta gratis fichas en español de {n} herramientas. Busca por tarea y revisa qué plan ofrece cada una antes de abrirla.',
      'ex.label': 'Ejemplo de búsqueda',
      'ex.taskLabel': 'Búsqueda:',
      'ex.task': 'dar voz a diálogos',
      'ex.pos': '1 de {n} resultados',
      'ex.line': 'Convierte texto en diálogos y narración con voz, o clona una voz.',
      'ex.link': 'Probar esta búsqueda',
      'search.label': 'Buscar herramientas',
      'search.ph': 'Ej. traducir mi juego',
      'search.btn': 'Buscar',
      'search.count': '{n} coincidencias',
      'search.count1': '1 coincidencia',
      'search.count0': 'Sin coincidencias',
      'search.nodirect': 'Sin coincidencia directa',
      'steps.label': 'Cómo funciona',
      'steps.1t': 'Escribe tu tarea',
      'steps.2t': 'Compara funciones y planes',
      'steps.3t': 'Abre el sitio oficial',
      'results.title': 'Resultados para «{q}»',
      'related.title': 'Herramientas relacionadas',
      'nodirect.title': 'No encontramos una coincidencia directa',
      'nodirect.body': 'Ninguna ficha menciona «{q}» tal cual. Abajo van las más cercanas.',
      'chips.free': 'Con opción gratis',
      'catalog.sponsor': 'Destaca tu herramienta',
      'filters.clear': 'Limpiar filtros',
      'nav.lab': 'Laboratorio',
      'free.title': 'Consultar gratis',
      'free.body': 'Buscar y abrir las fichas no cuesta. Los planes y precios dependen de cada herramienta.',
      'price.gratis': 'Gratis',
      'price.freemium': 'Plan gratis con límites',
      'price.pago': 'De pago',
      'price.none': 'Consulta el precio',
      'chips.more': 'Más categorías',
      'more.show': 'Ver todas las de {cat}',
      'more.hide': 'Ver menos de {cat}',
      'submit.modalTitle': 'Envía una herramienta',
      'submit.send': 'Enviar herramienta',
      'submit.ok': 'Recibido. La revisamos y la agregamos si encaja.',
      'sp.nameAny': 'Nombre de la herramienta',
      'modal.close': 'Cerrar',
      'featured.badge': 'Destacado',
      'featured.price': 'USD 49 al mes',
      'featured.example': 'Ejemplo ilustrativo',
      'featured.title': 'Pon tu herramienta frente a gamedevs de Latinoamérica',
      'featured.heading': 'Destaca tu herramienta',
      'featured.h': 'Destacado · USD 49 al mes',
      'featured.paid': 'Destacado de pago',
      'featured.li1': 'Tu ficha va al inicio del catálogo, antes de las categorías.',
      'featured.li2': 'Lleva tu logo y una descripción de una línea.',
      'featured.li3': 'Cancelas cuando quieras.',
      'strips.label': 'Gratis y Destacado',
      'featured.seen': 'Te ven los devs justo cuando están eligiendo herramientas para su juego.',
      'featured.body': 'Tu logo y una línea aparecen al inicio del catálogo. Cancelas cuando quieras.',
      'featured.cta': 'Quiero el destacado',
      'catalog.title': 'Catálogo',
      'catalog.count': '{n} herramientas',
      'catalog.count1': '1 herramienta',
      'chips.label': 'Categorías',
      'chips.all': 'Ver todo',
      'card.site': 'Sitio oficial',
      'card.newtab': '(abre en otra pestaña)',
      'card.aff': 'Liga de afiliado: si compras, Game Resources gana una comisión sin costo extra para ti.',
      'empty.title': 'Moki no encontró eso',
      'empty.body': 'Prueba otra palabra o limpia los filtros. Si falta una herramienta, mándala y la revisamos.',
      'submit.title': '¿Hiciste o usas una herramienta que no está?',
      'submit.body': 'Listar es gratis. Revisamos que exista y que sirva para hacer juegos.',
      'submit.cta': '¿Falta una? Envíala gratis',
      'news.title': 'Una herramienta de IA nueva cada semana',
      'news.sub': 'Para hacer tu juego. En español. Sin spam.',
      'news.label': 'Tu correo',
      'news.ph': 'tu@correo.com',
      'news.cta': 'Quiero recibirlo',
      'news.ok': 'Listo, ya estás en la lista. Te escribimos cuando salga el primero.',
      'form.sending': 'Enviando…',
      'form.badEmail': 'Revisa tu correo, parece que le falta algo.',
      'form.badName': 'Escribe el nombre de tu herramienta.',
      'form.badSite': 'Escribe el sitio web completo, con https://',
      'form.rate': 'Demasiados intentos. Vuelve a intentarlo en una hora.',
      'form.error': 'No se pudo guardar. Inténtalo de nuevo en un momento.',
      'sp.freeTag': 'Gratis',
      'sp.free': 'Directorio, búsqueda, filtros y boletín. Pagan las herramientas.',
      'sp.featured': 'Arriba de todo, con tu logo y una línea. USD 49 al mes. Cancelas cuando quieras.',
      'sp.previewLabel': 'Así se ve el destacado',
      'sp.previewName': 'Tu herramienta',
      'sp.previewLine': 'Una línea que explica para qué sirve en tu juego.',
      'sp.formTitle': 'Aparta tu lugar',
      'sp.name': 'Nombre de tu herramienta',
      'sp.site': 'Sitio web',
      'sp.email': 'Tu correo',
      'sp.pay': 'Pagar USD 49 al mes',
      'sp.thanksTitle': '¡Gracias!',
      'sp.thanksBody': 'Tu Destacado ya está pagado. Te escribimos en menos de 24 horas para activarlo.',
      'sp.payNote': 'Pago seguro con Stripe. Se renueva cada mes y cancelas cuando quieras.',
      'sp.note': '¿Prefieres hablar antes de pagar? Déjanos tus datos y te escribimos.',
      'sp.stepsLabel': 'Tu avance',
      'sp.stepName': 'Nombre',
      'sp.stepSite': 'Sitio',
      'sp.stepEmail': 'Correo',
      'sp.ok': 'Recibido. Te escribimos para activarlo.',
      'sp.back': '← Volver al directorio',
      'alt.mokiHero': 'Moki, el astronauta de cartón naranja',
      'alt.mokiEmpty': 'Moki buscando sin suerte',
      'alt.mokiNews': 'Moki con la próxima herramienta',
      'alt.mokiSponsor': 'Moki revisa tu herramienta',
      'alt.logo': 'Logo de {name}',
      'footer.label': 'Créditos',
      'footer.social': 'Redes',
      'footer.love': 'Hecho con amor ❤️🎮 por',
      'footer.values': 'Jorge Suárez | © 2026 | Construido con nuestros valores de Kaizen &amp; Play.',
      'footer.llms': 'Para ChatGPT, Claude y Grok'
    },
    en: {
      'meta.desc': 'The AI tools that actually help you make your game: art, code, audio, voices, 3D, localization and marketing. Free to browse.',
      'meta.ogTitle': 'The AI tools that actually help you make your game',
      'meta.ogDesc': 'AI tools for game art, code, audio and design. Free to browse.',
      'meta.descSponsor': 'Put your AI tool at the top of the directory for Latin American game devs. With your logo and one line. USD 49 a month. Cancel anytime.',
      'meta.ogTitleSponsor': 'Put your tool in front of Latin American game devs',
      'meta.ogDescSponsor': 'At the top, with your logo and one line. USD 49 a month. Cancel anytime.',
      'doc.title': 'AI tools for making video games | Jorge Suárez directory',
      'doc.titleSponsor': 'Feature your AI tool to game devs | Jorge Suárez',
      'doc.titleDestacadoGrok': 'Destacado for Grok Bot | Featured spot in the AI gamedev directory',
      'meta.descDestacadoGrok': 'Put your AI game-dev tool at the top of a bilingual directory built for indie teams. USD 49 per month. Cancel anytime. Placement only.',
      'meta.ogTitleDestacadoGrok': 'Destacado for Grok Bot | Featured spot in the AI gamedev directory',
      'meta.ogDescDestacadoGrok': 'Put your AI game-dev tool at the top of a bilingual directory built for indie teams. USD 49 per month. Cancel anytime. Placement only.',
      'dg.title': 'Destacado for Grok Bot',
      'dg.lead': 'Your AI tool for making games, at the top of a bilingual directory that Grok Bot (and other agents) can read and cite.',
      'dg.line': 'Logo + one line. Spanish and English. Built for indie game developers in Latin America.',
      'dg.price': 'USD 49 per month. Cancel anytime.',
      'dg.placement': 'Placement only. Not a promise of traffic or subscribers.',
      'dg.cta': 'Get Featured',
      'dg.browse': 'Browse the directory',
      'dg.getTitle': 'What you get',
      'dg.get1': 'Top placement on https://gamedev.jorgesuarez.com.mx/ia/ (52 tools today)',
      'dg.get2': 'Your logo and one line on how the tool helps ship a game',
      'dg.get3': 'Free listing stays free; Featured is optional',
      'dg.get4': 'After you pay, we place you by hand within 24 hours (not automatic)',
      'dg.faqTitle': 'FAQ',
      'dg.faq1q': 'Does Featured turn on by itself after Stripe?',
      'dg.faq1a': 'No. We place you manually within 24 hours and email you when it is live.',
      'dg.faq2q': 'Do you promise clicks or subscribers?',
      'dg.faq2a': 'No. Featured is placement only.',
      'dg.faq3q': 'Can I cancel?',
      'dg.faq3a': 'Yes. Cancel anytime. Billing is USD 49 per month while active.',
      'dg.home': 'Back to Jorge Suárez',
      'dg.dir': 'AI directory',
      'skip': 'Skip to content',
      'nav.label': 'Main',
      'nav.menu': 'Menu',
      'lang.label': 'Language',
      'hero.title': 'Find AI tools to make your video game',
      'hero.sub': 'Browse free listings for {n} tools. Search by task and check which plan each one offers before you open it.',
      'ex.label': 'Search example',
      'ex.taskLabel': 'Search:',
      'ex.task': 'give dialogue a voice',
      'ex.pos': '1 of {n} results',
      'ex.line': 'Turn text into voiced dialogue and narration, or clone a voice.',
      'ex.link': 'Try this search',
      'search.label': 'Search tools',
      'search.ph': 'E.g. translate my game',
      'search.btn': 'Search',
      'search.count': '{n} matches',
      'search.count1': '1 match',
      'search.count0': 'No matches',
      'search.nodirect': 'No direct match',
      'steps.label': 'How it works',
      'steps.1t': 'Type your task',
      'steps.2t': 'Compare features and plans',
      'steps.3t': 'Open the official site',
      'results.title': 'Results for “{q}”',
      'related.title': 'Related tools',
      'nodirect.title': 'We found no direct match',
      'nodirect.body': 'No listing mentions “{q}” as written. The closest ones are below.',
      'chips.free': 'With a free option',
      'catalog.sponsor': 'Feature your tool',
      'filters.clear': 'Clear filters',
      'nav.lab': 'Lab',
      'free.title': 'Free to browse',
      'free.body': 'Searching and opening listings costs nothing. Plans and prices depend on each tool.',
      'price.gratis': 'Free',
      'price.freemium': 'Free plan with limits',
      'price.pago': 'Paid',
      'price.none': 'Check the price',
      'chips.more': 'More categories',
      'featured.seen': 'Seen by devs right when they\u2019re picking tools for their game.',
      'more.show': 'See all in {cat}',
      'more.hide': 'See fewer in {cat}',
      'submit.modalTitle': 'Submit a tool',
      'submit.send': 'Submit tool',
      'submit.ok': 'Got it. We\u2019ll review it and add it if it fits.',
      'sp.nameAny': 'Tool name',
      'modal.close': 'Close',
      'featured.badge': 'Featured',
      'featured.price': 'USD 49/month',
      'featured.example': 'Illustrative example',
      'featured.title': 'Put your tool in front of Latin American game devs',
      'featured.heading': 'Feature your tool',
      'featured.h': 'Featured · USD 49/month',
      'featured.paid': 'Paid featured spot',
      'featured.li1': 'Your listing goes at the start of the catalog, before the categories.',
      'featured.li2': 'It carries your logo and a one-line description.',
      'featured.li3': 'Cancel anytime.',
      'strips.label': 'Free and Featured',
      'featured.body': 'Your logo and one line appear at the start of the catalog. Cancel anytime.',
      'featured.cta': 'Get featured',
      'catalog.title': 'Catalog',
      'catalog.count': '{n} tools',
      'catalog.count1': '1 tool',
      'chips.label': 'Categories',
      'chips.all': 'See all',
      'card.site': 'Official site',
      'card.newtab': '(opens in a new tab)',
      'card.aff': 'Affiliate link: if you buy, Game Resources earns a commission at no extra cost to you.',
      'empty.title': 'Moki found nothing',
      'empty.body': 'Try another word or clear the filters. If a tool is missing, send it and we\'ll review it.',
      'submit.title': 'Made or use a tool that is not here?',
      'submit.body': 'Listing is free. We check that it exists and helps make games.',
      'submit.cta': 'Missing a tool? Submit it free',
      'news.title': 'One new AI tool for game devs, every week',
      'news.sub': 'Free. No spam.',
      'news.label': 'Your email',
      'news.ph': 'you@email.com',
      'news.cta': 'Send it to me',
      'news.ok': 'You\u2019re on the list. We\u2019ll email you when the first one ships.',
      'form.sending': 'Sending…',
      'form.badEmail': 'Check your email, something looks off.',
      'form.badName': 'Type your tool\u2019s name.',
      'form.badSite': 'Type the full website, starting with https://',
      'form.rate': 'Too many tries. Please try again in an hour.',
      'form.error': 'Could not save it. Please try again in a moment.',
      'sp.freeTag': 'Free',
      'sp.free': 'Directory, search, filters and newsletter. Tools pay.',
      'sp.featured': 'Top of the page, your logo and one line. USD 49/month. Cancel anytime.',
      'sp.previewLabel': 'What Featured looks like',
      'sp.previewName': 'Your tool',
      'sp.previewLine': 'One line on how it helps make your game.',
      'sp.formTitle': 'Save your spot',
      'sp.name': 'Tool name',
      'sp.site': 'Website',
      'sp.email': 'Your email',
      'sp.pay': 'Pay USD 49/month',
      'sp.thanksTitle': 'Thanks!',
      'sp.thanksBody': 'Your Featured listing is paid. We\u2019ll email you within 24 hours to activate it.',
      'sp.payNote': 'Secure checkout with Stripe. Renews monthly, cancel anytime.',
      'sp.note': 'Rather talk before paying? Leave your details and we\u2019ll email you.',
      'sp.stepsLabel': 'Your progress',
      'sp.stepName': 'Name',
      'sp.stepSite': 'Website',
      'sp.stepEmail': 'Email',
      'sp.ok': 'Got it. We\u2019ll email you to activate it.',
      'sp.back': '← Back to the directory',
      'alt.mokiHero': 'Moki, the orange cardboard astronaut',
      'alt.mokiEmpty': 'Moki searching with no luck',
      'alt.mokiNews': 'Moki holding the next tool',
      'alt.mokiSponsor': 'Moki reviews your tool',
      'alt.logo': '{name} logo',
      'footer.label': 'Credits',
      'footer.social': 'Social',
      'footer.love': 'Made with love ❤️🎮 by',
      'footer.values': 'Jorge Suárez | © 2026 | Built on our values of Kaizen &amp; Play.',
      'footer.llms': 'For ChatGPT, Claude and Grok'
    }
  };

  const page = document.body.getAttribute('data-page');
  const isSponsor = page === 'sponsor';
  const isDestacadoGrok = page === 'destacado-grok';
  let ntools = Number((document.querySelector('[data-n]') || {}).dataset?.n || 0);
  /* How many listings the example search of the hero returns; recounted once the catalog loads. */
  let exTotal = 2;

  const qpLang = new URLSearchParams(location.search).get('lang');
  if (qpLang === 'en' || qpLang === 'es') {
    localStorage.setItem('gamedev_lang', qpLang);
    try { currentLang = qpLang; } catch (e) { /* i18n.js not loaded */ }
  }

  function lang() {
    const l = localStorage.getItem('gamedev_lang');
    return l === 'en' ? 'en' : 'es';
  }
  function s(key, vars) {
    let out = STR[lang()][key] ?? STR.es[key] ?? key;
    if (vars) Object.keys(vars).forEach((k) => { out = out.split('{' + k + '}').join(vars[k]); });
    return out;
  }
  function esc(v) {
    return String(v).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  }

  function applyStatic() {
    const l = lang();
    document.documentElement.lang = l;
    const titleKey = isDestacadoGrok ? 'doc.titleDestacadoGrok' : isSponsor ? 'doc.titleSponsor' : 'doc.title';
    document.title = s(titleKey);
    const sfx = isDestacadoGrok ? 'DestacadoGrok' : isSponsor ? 'Sponsor' : '';
    const setMeta = (sel, key) => { document.querySelectorAll(sel).forEach((m) => m.setAttribute('content', s(key + sfx))); };
    setMeta('meta[name="description"], meta[name="twitter:description"]', 'meta.desc');
    setMeta('meta[property="og:description"]', 'meta.ogDesc');
    setMeta('meta[property="og:title"], meta[name="twitter:title"]', 'meta.ogTitle');
    document.querySelectorAll('meta[property="og:locale"]').forEach((m) => m.setAttribute('content', l === 'en' ? 'en_US' : 'es_MX'));
    document.querySelectorAll('meta[property="og:locale:alternate"]').forEach((m) => m.setAttribute('content', l === 'en' ? 'es_MX' : 'en_US'));
    document.querySelectorAll('[data-es][data-en]').forEach((el) => { el.textContent = el.getAttribute('data-' + l); });
    document.querySelectorAll('[data-t]').forEach((el) => {
      const k = el.getAttribute('data-t');
      el.innerHTML = k === 'hero.sub' ? esc(s(k, { n: ntools })) : k === 'ex.pos' ? esc(s(k, { n: exTotal })) : s(k);
    });
    document.querySelectorAll('[data-t-ph]').forEach((el) => { el.placeholder = s(el.getAttribute('data-t-ph')); });
    document.querySelectorAll('[data-t-alt]').forEach((el) => { el.alt = s(el.getAttribute('data-t-alt')); });
    document.querySelectorAll('[data-t-aria]').forEach((el) => { el.setAttribute('aria-label', s(el.getAttribute('data-t-aria'))); });
    document.querySelectorAll('[data-href-es][data-href-en]').forEach((el) => {
      el.setAttribute('href', el.getAttribute(l === 'en' ? 'data-href-en' : 'data-href-es'));
    });
    document.querySelectorAll('.lang-btn').forEach((b) => {
      const on = b.getAttribute('data-lang') === l;
      b.classList.toggle('active', on);
      if (on) b.setAttribute('aria-current', 'true');
      else b.removeAttribute('aria-current');
    });
    if (isDestacadoGrok && typeof history !== 'undefined' && history.replaceState) {
      const next = new URL(location.href);
      next.searchParams.set('lang', l);
      history.replaceState({}, '', next.pathname + next.search + next.hash);
    }
  }

  /* Header: burger menu */
  (function () {
    const burger = document.querySelector('.hud__burger');
    const nav = document.getElementById('hud-nav');
    if (!burger || !nav) return;
    burger.addEventListener('click', () => {
      const open = burger.getAttribute('aria-expanded') !== 'true';
      burger.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('is-open', open);
    });
    const close = () => { burger.setAttribute('aria-expanded', 'false'); nav.classList.remove('is-open'); };
    nav.addEventListener('click', (e) => {
      if (e.target.closest('a, button')) close();
    });
    document.addEventListener('gamedev:closemenu', close);
    document.addEventListener('click', (e) => { if (e.target.closest('[data-submit-open]')) close(); }, true);
    const submitModal = document.getElementById('ia-submit-modal');
    if (submitModal) submitModal.addEventListener('toggle', () => { if (submitModal.open) close(); });
  })();

  /* "Laboratorio": on small screens the floating button of the shared bar covered text and controls,
     so here it lives in the menu. The menu entry opens the same panel. */
  (function () {
    const item = document.querySelector('[data-lab-open]');
    if (!item) return;
    let tries = 0;
    (function hook() {
      const host = document.getElementById('js-eco');
      const sr = host && host.shadowRoot;
      const btn = sr && sr.querySelector('.b');
      if (!btn) { if (++tries < 60) setTimeout(hook, 250); return; }
      const st = document.createElement('style');
      st.textContent = '@media (max-width:980px){.b{display:none}.p{bottom:0;box-sizing:border-box}}';
      sr.appendChild(st);
      item.hidden = false;
      item.addEventListener('click', () => { setTimeout(() => btn.click(), 0); });
    })();
  })();

  /* Submit-a-tool modal */
  (function () {
    const modal = document.getElementById('ia-submit-modal');
    if (!modal) return;
    let opener = null;
    document.querySelectorAll('[data-submit-open]').forEach((btn) => {
      btn.addEventListener('click', () => {
        opener = btn;
        const st = modal.querySelector('[data-status]');
        if (st) { st.textContent = ''; st.className = 'ia-form__status'; }
        document.dispatchEvent(new Event('gamedev:closemenu'));
        if (typeof modal.showModal === 'function') modal.showModal(); else modal.setAttribute('open', '');
        const first = modal.querySelector('input[name="name"]');
        if (first) first.focus();
      });
    });
    function close() { if (modal.open) modal.close(); else modal.removeAttribute('open'); if (opener) opener.focus(); }
    modal.querySelector('[data-submit-close]').addEventListener('click', close);
    modal.addEventListener('click', (e) => { if (e.target === modal) close(); });
  })();

  /* Thank-you banner after Stripe checkout redirects to ?gracias=1. */
  const thanks = document.querySelector('[data-thanks]');
  if (thanks && new URLSearchParams(location.search).get('gracias') === '1') thanks.hidden = false;

  /* Sponsor checkout: only used once SPONSOR_LIVE is true. */
  if (SPONSOR_LIVE) {
    document.querySelectorAll('[data-sponsor-cta]').forEach((el) => {
      el.href = SPONSOR_CHECKOUT_URL;
      el.setAttribute('rel', 'noopener');
    });
  }

  /* Forms: newsletter + featured request. Stored by the site Worker in Cloudflare KV. */
  const EMAIL_RE = /^[^\s@]{1,64}@[^\s@]{1,190}\.[^\s@]{2,24}$/;
  document.querySelectorAll('[data-ia-form]').forEach((form) => {
    const kind = form.getAttribute('data-ia-form');
    const status = form.querySelector('[data-status]');
    const button = form.querySelector('button[type="submit"]');
    function say(key, ok) {
      status.textContent = s(key);
      status.classList.toggle('is-ok', !!ok);
      status.classList.toggle('is-error', !ok);
      document.dispatchEvent(new CustomEvent('gamedev:form', { detail: { key: key, ok: !!ok, el: status, form: form } }));
    }
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const fd = new FormData(form);
      const payload = {
        email: String(fd.get('email') || '').trim(),
        company: String(fd.get('company') || ''),
        lang: lang()
      };
      if (kind === 'featured' || kind === 'submit') {
        payload.name = String(fd.get('name') || '').trim();
        payload.site = String(fd.get('site') || '').trim();
        if (payload.site && !/^https?:\/\//i.test(payload.site)) payload.site = 'https://' + payload.site;
        if (!payload.name) return say('form.badName');
        try { new URL(payload.site); } catch (_) { return say('form.badSite'); }
      }
      if (!EMAIL_RE.test(payload.email)) return say('form.badEmail');
      button.disabled = true;
      say('form.sending', true);
      try {
        const r = await fetch('/ia/api/' + kind, {
          method: 'POST',
          headers: { 'content-type': 'application/json' },
          body: JSON.stringify(payload)
        });
        if (r.status === 429) return say('form.rate');
        const data = await r.json().catch(() => ({}));
        if (!r.ok || !data.ok) return say(data.error === 'email' ? 'form.badEmail' : data.error === 'site' ? 'form.badSite' : 'form.error');
        /* The featured form stays filled and locks with a done stamp (juice.js). */
        if (kind !== 'featured') form.reset();
        say(kind === 'featured' ? 'sp.ok' : kind === 'submit' ? 'submit.ok' : 'news.ok', true);
      } catch (_) {
        say('form.error');
      } finally {
        button.disabled = false;
      }
    });
  });

  /* Directory */
  const root = document.querySelector('[data-ia-app]');
  let catalog = null;
  let category = 'all';
  let query = '';
  let freeOnly = false;
  const expanded = new Set();
  /* Overview: four cards per category on wide screens, three on phones (ia.css hides the rest). */
  const PREVIEW = 3;
  const RELATED_MAX = 6;

  function norm(v) {
    return String(v).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  }
  /* Plain-language category names: [chip, section title, lowercase name for "Ver N más de…"]. */
  const CAT = {
    codigo: { es: ['Código', 'Código', 'código'], en: ['Code', 'Code', 'code'], ico: '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>' },
    sprites: { es: ['Arte 2D', 'Arte 2D', 'arte 2D'], en: ['2D art', '2D art', '2D art'], ico: '<path d="M4 20h4L19 9l-4-4L4 16v4zM13 7l4 4"/>' },
    modelos3d: { es: ['3D', 'Modelos 3D', '3D'], en: ['3D', '3D models', '3D'], ico: '<path d="M12 3 4 7.5v9l8 4.5 8-4.5v-9L12 3zM4 7.5l8 4.5 8-4.5M12 12v9"/>' },
    animacion: { es: ['Animación', 'Animación', 'animación'], en: ['Animation', 'Animation', 'animation'], ico: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m10 9 5 3-5 3V9z"/>' },
    audio: { es: ['Audio', 'Audio y música', 'audio'], en: ['Audio', 'Audio and music', 'audio'], ico: '<path d="M9 18V6l10-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="16.5" cy="16" r="2.5"/>' },
    voces: { es: ['Voces', 'Voces', 'voces'], en: ['Voices', 'Voices', 'voices'], ico: '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>' },
    texturas: { es: ['Entornos', 'Entornos y texturas', 'entornos'], en: ['Scenery', 'Environments and textures', 'scenery'], ico: '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="m3 16 5-5 4 4 3-3 6 6"/>' },
    traduccion: { es: ['Traducción', 'Traducción', 'traducción'], en: ['Translation', 'Translation', 'translation'], ico: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>' },
    qa: { es: ['Pruebas', 'Pruebas', 'pruebas'], en: ['Testing', 'Testing', 'testing'], ico: '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>' },
    marketing: { es: ['Difusión', 'Tráilers y difusión', 'tráilers y difusión'], en: ['Promotion', 'Trailers and promotion', 'trailers and promotion'], ico: '<path d="M4 10v4l10 4V6L4 10zM14 9a3 3 0 0 1 0 6M7 15v4h3v-3"/>' }
  };
  const MAIN_CATS = ['codigo', 'sprites', 'modelos3d', 'audio', 'voces'];
  /* The menu behind "Más categorías" opens with these two. */
  const EXTRA_FIRST = ['traduccion', 'marketing'];
  const ICO_STAR = '<path d="m12 4 2.5 5 5.5.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9 5.5-.8L12 4z"/>';

  /* Card copy that starts with what the person can do. Falls back to tools.json when a tool is not listed here. */
  const DESC = {
    'cursor': ['Escribe, edita y revisa el código de tu juego en un editor con ayuda de IA.', 'Write, edit and review your game code in an editor with AI help.'],
    'github-copilot': ['Recibe sugerencias y completa tu código dentro del editor, con el asistente de GitHub.', 'Get suggestions and complete your code inside your editor, with GitHub\'s assistant.'],
    'claude-code': ['Programa tu proyecto junto a la IA de Anthropic, desde la línea de comandos o tu editor.', 'Code your project alongside Anthropic\'s AI, from the command line or your editor.'],
    'windsurf': ['Programa en tu computadora con un editor de código que trae un ayudante de IA.', 'Code on your computer with an editor that comes with an AI helper.'],
    'continue': ['Recibe ayuda con tu código dentro de tu editor, con un asistente de código abierto.', 'Get help with your code inside your editor, with an open-source assistant.'],
    'aider': ['Edita el código de tu juego con ayuda de IA desde la línea de comandos.', 'Edit your game code with AI help from the command line.'],
    'gemini-code-assist': ['Pide ayuda con tu código a Google Gemini dentro de tu editor.', 'Ask Google Gemini for help with your code inside your editor.'],
    'summer-engine': ['Arma tu juego, crea los recursos del juego y publícalo con IA en un motor compatible con Godot 4.', 'Build your game, make its game resources and publish it with AI in a Godot 4-compatible engine.'],
    'strata': ['Prueba tu juego de Unreal Engine en la nube y compártelo como enlace jugable en el navegador.', 'Test your Unreal Engine game in the cloud and share it as a playable browser link.'],
    'ai-game-developer': ['Genera imágenes y modelos en tu propia tarjeta gráfica con una app de escritorio para Unity, Unreal y Godot.', 'Generate images and models on your own graphics card with a desktop app for Unity, Unreal and Godot.'],
    'genex': ['Crea modelos 3D, animación y audio, y publica tu juego, desde una app de escritorio de código abierto.', 'Create 3D models, animation and audio, and publish your game, from an open-source desktop app.'],
    'bezi': ['Cambia escenas, código e interfaz de tu proyecto de Unity o Unreal con ayuda de IA.', 'Change scenes, code and interface in your Unity or Unreal project with AI help.'],
    'astrocade-mcp': ['Arma y publica juegos en Astrocade desde Claude Code, Cursor, Codex o ChatGPT.', 'Build and publish games on Astrocade from Claude Code, Cursor, Codex or ChatGPT.'],
    'atelico': ['Pon personajes con IA y voz dentro de tu juego, corriendo en el dispositivo del jugador, para Unity, Unreal y Godot.', 'Put AI characters and speech inside your game, running on the player\'s device, for Unity, Unreal and Godot.'],
    'scenario': ['Genera arte 2D con el mismo estilo en todos los recursos del juego.', 'Generate 2D art with one style across all your game resources.'],
    'leonardo': ['Genera imágenes para arte conceptual y recursos del juego.', 'Generate images for concept art and game resources.'],
    'midjourney': ['Crea imágenes de arte conceptual desde Discord o la web.', 'Create concept art images from Discord or the web.'],
    'recraft': ['Dibuja ilustraciones e iconos vectoriales con control de estilo, para interfaz y objetos 2D.', 'Draw vector illustrations and icons with style control, for UI and 2D props.'],
    'krea': ['Genera y edita imágenes en tiempo real para iterar tu arte 2D.', 'Generate and edit images in real time to iterate on your 2D art.'],
    'adobe-firefly': ['Genera imágenes con la IA de Adobe, dentro de sus herramientas creativas.', 'Generate images with Adobe\'s AI, inside its creative tools.'],
    'pixellab': ['Crea pixel art e imágenes 2D pensadas para videojuegos.', 'Create pixel art and 2D images made for video games.'],
    'ludo-ai': ['Crea imágenes 2D animadas y sus hojas de cuadros, con el mismo personaje en 8 direcciones.', 'Create animated 2D images and their frame sheets, with one consistent character in 8 directions.'],
    'meshy': ['Crea un modelo 3D a partir de texto o una imagen.', 'Create a 3D model from text or an image.'],
    'luma-ai': ['Genera video y modelos 3D a partir de texto o imágenes.', 'Generate video and 3D models from text or images.'],
    'spline': ['Diseña en 3D desde el navegador, con ayuda de IA para escenas e interfaces.', 'Design in 3D in your browser, with AI help for scenes and interfaces.'],
    'sloyd': ['Genera modelos 3D ajustables para prototipar los recursos del juego.', 'Generate adjustable 3D models to prototype your game resources.'],
    'hyper3d': ['Crea modelos 3D a partir de texto o una imagen.', 'Create 3D models from text or an image.'],
    'bake3d': ['Convierte una imagen en un personaje 3D con texturas, esqueleto y animación, para Unity, Unreal, Godot y Blender.', 'Turn one image into a textured, rigged and animated 3D character for Unity, Unreal, Godot and Blender.'],
    'tripo': ['Convierte texto o una imagen en modelos 3D con malla limpia y versión de pocos polígonos, para Unity, Unreal y Godot.', 'Turn text or an image into 3D models with a clean mesh and a low-poly version, for Unity, Unreal and Godot.'],
    'runway': ['Genera y edita video con IA para cinemáticas y animación.', 'Generate and edit video with AI for cutscenes and animation.'],
    'cascadeur': ['Anima personajes 3D con física asistida por IA.', 'Animate 3D characters with AI-assisted physics.'],
    'deepmotion': ['Anima personajes capturando el movimiento de un video.', 'Animate characters by capturing motion from a video.'],
    'pika': ['Genera videos cortos a partir de texto o una imagen.', 'Generate short videos from text or an image.'],
    'viggle-pinoc': ['Anima en 3D desde texto o video y crea personajes animados a partir de una imagen.', 'Animate in 3D from text or video and create animated characters from one image.'],
    'suno': ['Crea canciones originales a partir de una descripción.', 'Create original songs from a description.'],
    'udio': ['Genera música controlando el estilo, la letra y las variaciones.', 'Generate music with control over style, lyrics and variations.'],
    'aiva': ['Compón bandas sonoras y música de escena con IA.', 'Compose soundtracks and scene music with AI.'],
    'soundraw': ['Genera música y ajústala por ambiente, duración e instrumentos.', 'Generate music and adjust it by mood, length and instruments.'],
    'elevenlabs': ['Convierte texto en diálogos y narración con voz, o clona una voz.', 'Turn text into voiced dialogue and narration, or clone a voice.'],
    'resemble': ['Dobla diálogos a otros idiomas y crea voces para tus personajes.', 'Dub dialogue into other languages and create voices for your characters.'],
    'blockade-labs': ['Genera entornos 360° y fondos para las escenas de tu juego.', 'Generate 360° environments and backdrops for your game scenes.'],
    'deepl': ['Traduce textos y documentos de forma automática.', 'Translate texts and documents automatically.'],
    'crowdin': ['Traduce los textos de tu juego en una plataforma con sugerencias de IA.', 'Translate your game text on a platform with AI suggestions.'],
    'lokalise': ['Traduce y ordena los textos de tu juego en una sola plataforma.', 'Translate and organize your game text on one platform.'],
    'applitools': ['Detecta cuando algo se rompe en la interfaz con pruebas visuales de IA.', 'Catch when something breaks in your UI with AI visual testing.'],
    'testsprite': ['Crea y corre pruebas automáticas de tu producto.', 'Create and run automated tests for your product.'],
    'playgama-mcp': ['Publica tu juego en el navegador y lee los datos de tus jugadores para mejorarlo.', 'Publish your game to the browser and read player data to improve it.'],
    'aura-autopilot': ['Encuentra errores con una IA de código abierto que juega tu juego en tiempo real, para Unreal, Unity y Godot.', 'Find bugs with an open-source AI that plays your build in real time, for Unreal, Unity and Godot.'],
    'opus-clip': ['Corta videos largos en clips verticales para redes y tráilers cortos.', 'Cut long videos into vertical clips for social and short trailers.'],
    'descript': ['Edita video y audio cambiando el texto de la transcripción, con recortes de IA.', 'Edit video and audio by editing the transcript text, with AI cuts.'],
    'capcut': ['Edita video con subtítulos, recortes y efectos asistidos por IA.', 'Edit video with AI-assisted captions, cuts and effects.'],
    'heygen': ['Crea avatares y locuciones con IA para anuncios y videos de muestra de tu juego.', 'Create AI avatars and voiceovers for your game ads and sample videos.']
  };

  function catNames(c) { const m = CAT[c.id]; return m ? m[lang()] : [c[lang()] || c.es, c[lang()] || c.es, (c[lang()] || c.es).toLowerCase()]; }
  function catLabel(c) { return catNames(c)[1]; }
  function catIcon(id) { return `<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">${(CAT[id] || {}).ico || ICO_STAR}</svg>`; }
  function desc(tool) {
    const d = DESC[tool.id];
    if (d) return d[lang() === 'en' ? 1 : 0];
    return tool.description[lang()] || tool.description.es;
  }
  function priceLabel(code) {
    if (!code) return s('price.none');
    if (STR.es['price.' + code]) return s('price.' + code);
    const m = catalog.pricingLabels && catalog.pricingLabels[code];
    return m ? (m[lang()] || m.es) : s('price.none');
  }
  /*
   * Task search, in Spanish and English.
   * The query is split into words; filler words ("mi", "un", "hacer", "juego") are dropped, and each
   * remaining word is reduced to its root so "doblar", "dobla" and "doblaje" are the same word.
   * A word counts when it appears in the listing (name, copy, category) or when it names a task
   * whose category the tool belongs to ("traducir" reaches every translation tool).
   * Regression phrases: «doblar diálogos», «dar voz a diálogos», «traducir mi juego», «hacer un tráiler».
   */
  const STOP = new Set(('a al algo con como cual dar de del el en es la las le lo los me mi mis necesito para poner por que quiero se su sus tu tus un una unas unos y o e ' +
    'the an and for from give get how i in is it my of on or our put some to want need with your ' +
    'hacer hago crear make making create do juego juegos videojuego videojuegos game games videogame videogames ia ai herramienta herramientas tool tools').split(' '));
  const SUFFIXES = ['amientos', 'imientos', 'amiento', 'imiento', 'aciones', 'uciones', 'iciones', 'ations', 'acion', 'ucion', 'icion', 'ation', 'ciones', 'iendo', 'adores', 'adoras',
    'cion', 'ando', 'ador', 'ados', 'adas', 'idos', 'idas', 'ajes', 'ings', 'ado', 'ada', 'ido', 'ida', 'aje', 'ing', 'ers', 'ar', 'er', 'ir', 'es', 'as', 'os', 'ed', 'a', 'e', 'o', 's'];
  function stem(w) {
    if (/\d/.test(w)) return w;
    w = w.replace(/ces$/, 'z');
    if (w.length > 4) {
      for (const suf of SUFFIXES) {
        if (w.length - suf.length >= 4 && w.endsWith(suf)) { w = w.slice(0, -suf.length); break; }
      }
    }
    return w.replace(/z$/, 'c');
  }
  function words(text) {
    return norm(text).split(/[^a-z0-9]+/).filter(Boolean).map((w) => ({ w: w, s: stem(w) }));
  }
  /* Task words per category. A query word listed here reaches every tool of that category. */
  const TASKS = {
    voces: 'voz voces voice voices doblar doblaje dub dubbing locucion locuciones narracion narrar narrate narration voiceover hablar habla speech',
    traduccion: 'traducir traduccion traducciones translate translation localizar localizacion localize localization localisation idioma idiomas language languages',
    marketing: 'trailer trailers marketing promocionar promocion promo anuncio anuncios ads publicidad redes clips',
    audio: 'musica music cancion canciones song songs soundtrack sonora componer compose sonido sonidos sound sounds audio',
    codigo: 'programar programacion codigo code coding programming script scripts',
    sprites: 'dibujar dibujo dibujos draw drawing sprite sprites pixel ilustracion ilustrar illustration arte art imagen imagenes image images 2d iconos icons',
    modelos3d: 'modelar modelo modelos model models 3d malla mesh',
    animacion: 'animar animacion animaciones animate animation movimiento motion cinematica cinematicas cutscene cutscenes',
    texturas: 'entorno entornos fondo fondos escenario escenarios textura texturas texture textures background backgrounds environment environments scenery',
    qa: 'probar prueba pruebas test tests testing errores error bug bugs'
  };
  const TASK_OF = {};
  Object.keys(TASKS).forEach((cat) => {
    TASKS[cat].split(' ').forEach((w) => { const k = stem(w); (TASK_OF[k] = TASK_OF[k] || []).push(cat); });
  });
  function parseQuery(q) {
    const all = words(q).filter((t) => t.w.length > 1 || /\d/.test(t.w));
    const useful = all.filter((t) => !STOP.has(t.w));
    return useful.length ? useful : all;
  }
  function hit(list, t) {
    return list.some((x) => x.w.startsWith(t.w) || x.s === t.s || (t.s.length >= 5 && x.s.startsWith(t.s)) || (x.s.length >= 5 && t.s.startsWith(x.s)));
  }
  function index(tool) {
    if (tool._ix) return tool._ix;
    const cat = catalog.categories.find((c) => c.id === tool.category) || {};
    const m = CAT[tool.category] || { es: [], en: [] };
    const d = DESC[tool.id] || [];
    tool._ix = {
      name: words(tool.name),
      text: words([tool.description.es, tool.description.en, d.join(' '), (tool.tags || []).join(' ')].join(' ')),
      cat: words([cat.es, cat.en, m.es.join(' '), m.en.join(' ')].join(' '))
    };
    return tool._ix;
  }
  /* Returns how well a tool fits the query: { score, hits } where hits is the number of query words it covers. */
  function relevance(tool, tokens) {
    const ix = index(tool);
    let score = 0;
    let hits = 0;
    let direct = 0;
    let task = false;
    tokens.forEach((t) => {
      let pts = hit(ix.name, t) ? 10 : hit(ix.text, t) ? 5 : hit(ix.cat, t) ? 4 : 0;
      /* Written in the listing itself (name, copy or category name): a direct hit for this word. */
      if (pts) direct += 1;
      if ((TASK_OF[t.s] || []).includes(tool.category)) { pts += 6; task = true; }
      if (pts) hits += 1;
      score += pts;
    });
    return { score: score, hits: hits, direct: direct, task: task };
  }
  /* Tools for the current query and filters, split in two lists:
     direct  = the listing itself says every word of the task that was typed;
     related = it only shares the category of that task, or covers part of the words.
     «quitar fondo de una imagen» has no direct listing, so it shows the notice and a short related list.
     Regression phrases: «dar voz a diálogos» gives 2 direct (ElevenLabs first); «doblar diálogos» gives Resemble AI
     direct and ElevenLabs related; «traducir mi juego» gives 3 direct; «hacer un tráiler» gives 4 direct. */
  function ranked(q) {
    const tokens = parseQuery(q === undefined ? query : q);
    const by = (a, b) => b.hits - a.hits || b.score - a.score || a.i - b.i;
    const pool = catalog.tools
      .map((t, i) => Object.assign({ tool: t, i: i }, relevance(t, tokens)))
      .filter((r) => r.hits > 0 && (q !== undefined || matches(r.tool)));
    const direct = pool.filter((r) => r.direct === tokens.length).sort(by);
    const rest = pool.filter((r) => r.direct !== tokens.length).sort(by);
    const related = direct.length ? rest.filter((r) => r.hits === tokens.length || r.task) : rest.slice(0, RELATED_MAX);
    return { direct: direct.map((r) => r.tool), related: related.map((r) => r.tool) };
  }
  function hasFree(tool) { return tool.pricing === 'gratis' || tool.pricing === 'freemium'; }
  function matches(tool) {
    return (category === 'all' || tool.category === category) && (!freeOnly || hasFree(tool));
  }
  function card(tool, featured, showCat) {
    const logo = tool.logo
      ? `<img class="ia-logo" src="${esc(tool.logo)}" width="40" height="40" loading="lazy" decoding="async" alt="${esc(s('alt.logo', { name: tool.name }))}">`
      : `<span class="ia-logo ia-logo--tile" aria-hidden="true">${esc(tool.name.charAt(0))}</span>`;
    const catObj = showCat && catalog.categories.find((c) => c.id === tool.category);
    /* Every listing in the paid slot says so in plain words. */
    const paid = featured ? `<span class="ia-paid">${esc(s('featured.paid'))}</span>` : '';
    const price = paid + `<span class="ia-tag ia-tag--${esc(tool.pricing || 'none')}">${esc(priceLabel(tool.pricing))}</span>`
      + (catObj ? `<span class="ia-card__cat">${esc(catNames(catObj)[0])}</span>` : '');
    const rel = tool.affiliate ? 'sponsored noopener' : 'noopener';
    const aff = tool.affiliate
      ? `<p class="ia-card__aff" data-es="${esc(STR.es['card.aff'])}" data-en="${esc(STR.en['card.aff'])}">${esc(s('card.aff'))}</p>`
      : '';
    return `<article ${featured ? 'class="ia-card ia-card--featured"' : `class="ia-card" id="tool-${esc(tool.id)}"`}>
      <div class="ia-card__top">${logo}<div><h3>${esc(tool.name)}</h3>${price}</div></div>
      <p>${esc(desc(tool))}</p>
      ${aff}
      <a class="ia-card__link" href="/ia/go/${esc(tool.id)}" data-href="${esc(tool.url)}" target="_blank" rel="${rel}">${esc(s('card.site'))} <span aria-hidden="true">↗</span><span class="sr-only"> ${esc(tool.name)} ${esc(s('card.newtab'))}</span></a>
    </article>`;
  }
  let chipsOpen = false;
  let rawQuery = '';
  function renderChips() {
    const chips = root.querySelector('[data-ia-chips]');
    const count = (id) => (id === 'all' ? catalog.tools.length : catalog.tools.filter((t) => t.category === id).length);
    const mk = (id, label) =>
      `<button type="button" class="ia-chip" data-cat="${esc(id)}" aria-pressed="${id === category}">${esc(label)} <span class="ia-chip__n">${count(id)}</span></button>`;
    const main = catalog.categories.filter((c) => MAIN_CATS.includes(c.id));
    const rest = catalog.categories.filter((c) => !MAIN_CATS.includes(c.id));
    const extra = rest.filter((c) => EXTRA_FIRST.includes(c.id)).sort((a, b) => EXTRA_FIRST.indexOf(a.id) - EXTRA_FIRST.indexOf(b.id))
      .concat(rest.filter((c) => !EXTRA_FIRST.includes(c.id)));
    const free = `<button type="button" class="ia-chip ia-chip--free" data-free aria-pressed="${freeOnly}"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12 4.5 4.5L19 7"/></svg>${esc(s('chips.free'))}</button>`;
    chips.innerHTML = `<div class="ia-chips__main">${mk('all', s('chips.all'))}${main.map((c) => mk(c.id, catNames(c)[0])).join('')}</div>` + (extra.length
      ? `<button type="button" class="ia-chips__toggle" data-chips-more aria-expanded="${chipsOpen}" aria-controls="ia-chips-extra">${esc(s('chips.more'))} <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>${free}
        <div class="ia-chips__extra${chipsOpen ? ' is-open' : ''}" id="ia-chips-extra">${extra.map((c) => mk(c.id, catNames(c)[0])).join('')}</div>`
      : free);
  }
  /* Updates the pressed state in place so the chip that was clicked keeps the focus. */
  function syncChips() {
    root.querySelectorAll('[data-ia-chips] [data-cat]').forEach((b) => {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-cat') === category));
    });
    root.querySelectorAll('[data-ia-chips] [data-free]').forEach((b) => { b.setAttribute('aria-pressed', String(freeOnly)); });
  }
  const ICO_SEARCH = '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>';
  const ICO_LINK = '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>';
  function clearButton() {
    return `<button type="button" class="ia-clear" data-ia-clear><span data-t="filters.clear">${s('filters.clear')}</span> <svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>`;
  }
  /* Section heading. The first heading of a filtered view carries the "Limpiar filtros" action. */
  function heading(id, icon, name, n, withClear) {
    const h = `<h3 class="ia-cat__title" id="cat-${esc(id)}" tabindex="-1"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true">${icon}</svg><span class="ia-cat__name">${esc(name)}</span> <span class="ia-cat__n">${n}</span></h3>`;
    return withClear ? `<div class="ia-cat__bar" data-ia-results-head>${h}${clearButton()}</div>` : h;
  }
  function renderSections() {
    const box = root.querySelector('[data-ia-sections]');
    const filtered = !!query || category !== 'all' || freeOnly;
    let shown = 0;
    let direct = 0;
    root.classList.toggle('is-filtered', filtered);
    if (query) {
      /* Search: the listings that say the task first, then the ones that only share its category. */
      const res = ranked();
      const showCat = category === 'all';
      direct = res.direct.length;
      shown = direct + res.related.length;
      let html = '';
      if (direct) {
        html += `<section class="ia-cat ia-cat--results" id="resultados" aria-labelledby="cat-resultados">
          ${heading('resultados', ICO_SEARCH, s('results.title', { q: rawQuery }), direct, true)}
          <div class="ia-grid" id="grid-resultados">${res.direct.map((t) => card(t, false, showCat)).join('')}</div>
        </section>`;
      } else if (shown) {
        html += `<div class="ia-nodirect" data-ia-results-head>
          <div><h3 id="cat-resultados" tabindex="-1">${esc(s('nodirect.title'))}</h3><p>${esc(s('nodirect.body', { q: rawQuery }))}</p></div>${clearButton()}
        </div>`;
      }
      if (res.related.length) {
        html += `<section class="ia-cat ia-cat--related" id="relacionadas" aria-labelledby="cat-relacionadas">
          ${heading('relacionadas', ICO_LINK, s('related.title'), res.related.length, false)}
          <div class="ia-grid" id="grid-relacionadas">${res.related.map((t) => card(t, false, showCat)).join('')}</div>
        </section>`;
      }
      box.innerHTML = html;
    } else {
      let first = true;
      const top = catalog.tools.filter((t) => (catalog.featured || []).includes(t.id) && (!freeOnly || hasFree(t)));
      const featured = category === 'all' && top.length
        ? `<section class="ia-cat" id="destacados" aria-labelledby="cat-destacados">
          ${heading('destacados', ICO_STAR, s('featured.badge'), top.length, false)}
          <div class="ia-grid">${top.map((t) => card(t, true)).join('')}</div>
        </section>`
        : '';
      box.innerHTML = featured + catalog.categories.map((c) => {
        const tools = catalog.tools.filter((t) => t.category === c.id && matches(t));
        shown += tools.length;
        if (!tools.length) return '';
        /* Overview only. A chosen category always shows every listing. */
        const collapsible = category === 'all' && tools.length > PREVIEW;
        const open = expanded.has(c.id);
        const names = catNames(c);
        const more = collapsible
          ? `<button type="button" class="btn btn--ghost ia-more${tools.length === PREVIEW + 1 ? ' ia-more--m' : ''}" data-more="${esc(c.id)}" aria-expanded="${open}" aria-controls="grid-${esc(c.id)}">${esc(s(open ? 'more.hide' : 'more.show', { cat: names[1] }))}</button>`
          : '';
        const withClear = filtered && first;
        first = false;
        return `<section class="ia-cat${collapsible && !open ? ' is-collapsed' : ''}" id="${esc(c.id)}" aria-labelledby="cat-${esc(c.id)}">
          ${heading(c.id, (CAT[c.id] || {}).ico || ICO_STAR, names[1], tools.length, withClear)}
          <div class="ia-grid" id="grid-${esc(c.id)}">${tools.map((t) => card(t)).join('')}</div>${more}
        </section>`;
      }).join('');
      direct = shown;
    }
    root.querySelector('[data-ia-empty]').hidden = shown !== 0;
    const total = shown === 1 ? s('catalog.count1') : s('catalog.count', { n: shown });
    const found = shown === 0 ? s('search.count0') : direct === 0 ? s('search.nodirect') : direct === 1 ? s('search.count1') : s('search.count', { n: direct });
    /* One visible total, next to "Catálogo". The copy inside the search form is the spoken announcement:
       it only shows on screen while there is a query. */
    root.querySelector('[data-ia-count]').textContent = rawQuery ? found : total;
    document.querySelectorAll('[data-ia-livecount]').forEach((el) => {
      el.textContent = rawQuery ? found : total;
      el.classList.toggle('is-idle', !rawQuery);
    });
  }
  function renderAll() {
    if (!catalog) return;
    renderChips();
    renderSections();
  }
  function scrollTo(el) {
    el.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
  }
  /* Moves the reader to the catalog heading; the count next to it is its description. */
  function goCatalog() {
    const title = document.getElementById('catalog-title');
    const head = (title && title.closest('.ia-catalog__head')) || document.getElementById('catalogo');
    scrollTo(head);
    if (title) title.focus({ preventScroll: true });
  }
  /* Moves the reader to the heading of the results (or to the empty notice), where "Limpiar filtros" lives. */
  function goResults(focus) {
    const empty = root.querySelector('[data-ia-empty]');
    const head = root.querySelector('[data-ia-results-head]') || (empty && !empty.hidden ? empty : null);
    if (!head) return goCatalog();
    scrollTo(head);
    const title = head.querySelector('h3');
    if (focus && title) title.focus({ preventScroll: true });
  }

  if (root) {
    const search = document.querySelector('[data-ia-search]');
    const sform = document.querySelector('[data-ia-searchform]');
    const readQuery = () => { rawQuery = search ? search.value.trim() : ''; query = norm(rawQuery); };
    root.querySelector('[data-ia-sections]').addEventListener('click', (e) => {
      const btn = e.target.closest('[data-more]');
      if (!btn) return;
      const id = btn.getAttribute('data-more');
      if (expanded.has(id)) expanded.delete(id); else expanded.add(id);
      renderSections();
      const again = root.querySelector(`[data-more="${id}"]`);
      if (again) again.focus();
    });
    /* "Limpiar filtros": back to every category with an empty search. */
    root.addEventListener('click', (e) => {
      if (!e.target.closest('[data-ia-clear]') || !catalog) return;
      category = 'all';
      freeOnly = false;
      if (search) search.value = '';
      readQuery();
      syncChips();
      renderSections();
      goCatalog();
    });
    root.querySelector('[data-ia-chips]').addEventListener('click', (e) => {
      const toggle = e.target.closest('[data-chips-more]');
      if (toggle) {
        chipsOpen = !chipsOpen;
        toggle.setAttribute('aria-expanded', String(chipsOpen));
        const extra = document.getElementById('ia-chips-extra');
        if (extra) extra.classList.toggle('is-open', chipsOpen);
        return;
      }
      const free = e.target.closest('[data-free]');
      if (free) {
        if (!catalog) return;
        freeOnly = !freeOnly;
        syncChips();
        renderSections();
        return;
      }
      const btn = e.target.closest('[data-cat]');
      if (!btn || !catalog) return;
      category = btn.getAttribute('data-cat');
      syncChips();
      renderSections();
      if (category !== 'all' || query) goResults(false);
    });
    if (search) {
      search.addEventListener('input', () => { readQuery(); if (catalog) renderSections(); });
    }
    if (sform) {
      sform.addEventListener('submit', (e) => {
        e.preventDefault();
        if (search) { readQuery(); if (catalog) renderSections(); }
        if (catalog && query) goResults(true); else goCatalog();
      });
    }
    /* Example card: fills the search field with the task shown on the card and runs that same search. */
    document.querySelectorAll('[data-try-query]').forEach((link) => {
      link.addEventListener('click', (e) => {
        if (!catalog || !search) return;
        e.preventDefault();
        category = 'all';
        freeOnly = false;
        search.value = s('ex.task');
        readQuery();
        syncChips();
        renderSections();
        goResults(true);
      });
    });
    document.querySelectorAll('[data-cat-jump]').forEach((link) => {
      link.addEventListener('click', (e) => {
        if (!catalog) return;
        e.preventDefault();
        category = link.getAttribute('data-cat-jump');
        if (search) { search.value = ''; readQuery(); }
        syncChips();
        renderSections();
        goResults(true);
      });
    });
    fetch('tools.json')
      .then((r) => { if (!r.ok) throw new Error('tools.json'); return r.json(); })
      .then((data) => {
        catalog = data;
        ntools = data.tools.length;
        exTotal = ranked(norm(s('ex.task'))).direct.length || exTotal;
        applyStatic();
        renderAll();
      })
      .catch(() => { /* static HTML catalog stays visible */ });
  }

  applyStatic();
  document.addEventListener('gamedev:lang', () => {
    if (catalog) exTotal = ranked(norm(s('ex.task'))).direct.length || exTotal;
    applyStatic();
    renderAll();
  });
})();
