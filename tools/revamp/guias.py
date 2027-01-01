"""Guías propias (tarea de los viernes). Cada guía es un diccionario en GUIAS; build.py arma guias/<slug>.html y guias/index.html.
Texto: mini marcado [texto](liga) y **negrita**. Cada bloque va en español y en inglés; se muestra uno u otro con data-l (ver revamp.css).
Reglas de contenido: tools/revamp/GUIAS-COLA.md."""
import re, json, html

BASE = "https://gamedev.jorgesuarez.com.mx"
PERSON = "https://jorgesuarez.com.mx/#person"
MESES_ES = ["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"]
MESES_EN = ["January","February","March","April","May","June","July","August","September","October","November","December"]

def fecha_larga(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} de {MESES_ES[int(m)-1]} de {y}", f"{MESES_EN[int(m)-1]} {int(d)}, {y}"

def md(s):
    """[texto](liga) y **negrita** a HTML. Las ligas internas empiezan con ../"""
    s = html.escape(s, quote=False)
    def a(m):
        t, u = m.group(1), m.group(2)
        ext = u.startswith("http")
        return f'<a href="{u}"' + (' target="_blank" rel="noopener"' if ext else '') + f'>{t}</a>'
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", a, s)
    return re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)

def plano(s):
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", s)
    return s.replace("**", "")

def attr(s): return html.escape(s, quote=True)
def bi(tag, es, en, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c} data-l="es">{md(es)}</{tag}>\n          <{tag}{c} data-l="en" lang="en">{md(en)}</{tag}>'
def t(tag, es, en, extra=""):
    return f'<{tag}{extra} data-es="{attr(es)}" data-en="{attr(en)}">{html.escape(es, quote=False)}</{tag}>'

def bloque(b):
    k = b[0]
    if k == "p": return "          " + bi("p", b[1], b[2])
    if k == "nota": return f'          <aside class="gap-note" role="note">\n          {bi("p", b[1], b[2])}\n          </aside>'
    if k in ("ol", "ul"):
        out = []
        for l, i in (("es", 0), ("en", 1)):
            la = ' lang="en"' if l == "en" else ""
            out.append(f'          <{k} class="guia-list" data-l="{l}"{la}>')
            out += [f"            <li>{md(it[i])}</li>" for it in b[1]]
            out.append(f"          </{k}>")
        return "\n".join(out)
    if k == "pasos":
        out = ['          <ol class="guia-steps">']
        for n, (ne, nn, te, tn) in enumerate(b[1], 1):
            out.append(f'            <li id="paso-{n}">{t("h3", ne, nn)}')
            for pe, pn in zip(te, tn):
                out.append("              " + bi("p", pe, pn))
            out.append("            </li>")
        out.append("          </ol>")
        return "\n".join(out)
    if k == "datos":
        out = ['          <dl class="guia-facts">']
        for (ke, kn, ve, vn, fe, fu) in b[1]:
            src = f'<a class="guia-src" href="{fu}" target="_blank" rel="noopener">{html.escape(fe)}</a>' if fu else ""
            out.append(f'            <div>{t("dt", ke, kn)}<dd><span data-l="es">{md(ve)}</span><span data-l="en" lang="en">{md(vn)}</span> {src}</dd></div>')
        out.append("          </dl>")
        return "\n".join(out)
    raise ValueError(k)

def cuerpo(g):
    fe, fn = fecha_larga(g["revisada"])
    o = []
    o.append('  <main id="main">')
    o.append('    <header class="wrap inner-hero">\n      <div class="hero__content">')
    o.append('        ' + t("span", "Guía", "Guide", ' class="hero__badge"'))
    o.append('        ' + t("h1", g["h1_es"], g["h1_en"], ' class="hero__title"'))
    o.append('        ' + t("p", g["sub_es"], g["sub_en"], ' class="hero__subtitle lead"'))
    o.append(f'        <p class="section__description"><span data-es="Por" data-en="By">Por</span> <a href="https://jorgesuarez.com.mx/">Jorge Suárez</a> · <span data-es="Fuentes revisadas el {fe}" data-en="Sources checked on {fn}">Fuentes revisadas el {fe}</span></p>')
    o.append('      </div>\n    </header>\n')
    o.append('    <section class="wrap inner-section">\n      <article class="guide-article guia">')
    o.append('        <section id="respuesta">\n          ' + t("h2", "La respuesta corta", "The short answer"))
    for pe, pn in g["respuesta"]:
        o.append("          " + bi("p", pe, pn))
    o.append("        </section>")
    for sid, he, hn, bloques in g["secciones"]:
        o.append(f'        <section id="{sid}">\n          ' + t("h2", he, hn))
        o += [bloque(b) for b in bloques]
        o.append("        </section>")
    # fuentes
    o.append('        <section id="fuentes">\n          ' + t("h2", "Fuentes", "Sources"))
    o.append(f'          <p><span data-es="Todas abiertas y revisadas el {fe}. Si algo cambió, manda la fuente y lo corregimos." data-en="All opened and checked on {fn}. If something changed, send us the source and we will fix it.">Todas abiertas y revisadas el {fe}. Si algo cambió, manda la fuente y lo corregimos.</span></p>')
    o.append('          <ul class="guia-list guia-sources">')
    for ne, nn, u in g["fuentes"]:
        o.append(f'            <li><a href="{u}" target="_blank" rel="noopener">{t("span", ne, nn)}</a></li>')
    o.append('          </ul>\n        </section>')
    o.append('      </article>\n    </section>\n')
    # siguiente paso
    o.append('    <section class="wrap inner-section" id="siguiente">\n      <div class="section__header">')
    o.append('        ' + t("h2", "Tu siguiente paso", "Your next step", ' class="section__title"'))
    o.append('        ' + t("p", g["sig_es"], g["sig_en"], ' class="section__description"'))
    o.append('      </div>\n      <div class="inner-actions">')
    for i, (u, le, ln) in enumerate(g["siguiente"]):
        o.append(f'        <a href="{u}" class="btn btn--{"primary" if i == 0 else "ghost"}" data-es="{attr(le)}" data-en="{attr(ln)}">{html.escape(le)}</a>')
    o.append('      </div>\n    </section>\n')
    o.append(BOLETIN)
    o.append('  </main>\n')
    return "\n".join(o)

BOLETIN = '''    <section class="wrap rv-section" id="boletin" aria-labelledby="boletin-title">
      <article class="rv-mail">
        <div class="rv-mail__copy">
          <h2 id="boletin-title" data-es="La próxima guía, en tu correo" data-en="The next guide, in your inbox">La próxima guía, en tu correo</h2>
          <ul>
            <li data-es="La guía nueva, con sus fuentes" data-en="The new guide, with its sources">La guía nueva, con sus fuentes</li>
            <li data-es="Una herramienta de IA para hacer juegos" data-en="One AI tool for making games">Una herramienta de IA para hacer juegos</li>
            <li data-es="Lo que pasó en el gamedev de Latinoamérica" data-en="What happened in Latin American gamedev">Lo que pasó en el gamedev de Latinoamérica</li>
          </ul>
        </div>
        <div class="rv-mail__form">
          <form class="ia-form ia-form--inline" data-boletin="home" novalidate>
            <label class="sr-only" for="boletin-email" data-es="Tu correo" data-en="Your email">Tu correo</label>
            <input id="boletin-email" name="email" type="email" required maxlength="254" autocomplete="email" inputmode="email" placeholder="tu@correo.com">
            <div class="ia-hp" aria-hidden="true"><label for="boletin-company">Company</label><input id="boletin-company" name="company" type="text" tabindex="-1" autocomplete="off"></div>
            <button class="btn btn--primary" type="submit" data-es="Apúntame" data-en="Sign me up">Apúntame</button>
            <p class="ia-form__status" role="status" aria-live="polite" data-status></p>
          </form>
          <p class="rv-mail__note" data-es="Llega cada martes, en español. Al apuntarte te mandamos la bienvenida con las convocatorias que cierran primero. Solo guardamos tu correo y te das de baja con un clic." data-en="It lands every Tuesday, in Spanish or English. When you sign up we send a welcome email with the calls closing first. We only keep your email and you can unsubscribe in one click.">Llega cada martes, en español. Al apuntarte te mandamos la bienvenida con las convocatorias que cierran primero. Solo guardamos tu correo y te das de baja con un clic.</p>
        </div>
      </article>
    </section>'''

def indice(guias):
    o = ['  <main id="main">', '    <header class="wrap inner-hero hero--izq">\n      <div class="hero__content">',
         '        ' + t("h1", "Guías para hacer y vender tu juego desde Latinoamérica", "Guides to make and sell your game from Latin America", ' class="hero__title"'),
         '        ' + t("p", "Una pregunta por guía, contestada completa: pasos, costos y tiempos, cada dato con su fuente oficial y la fecha en que la revisamos.", "One question per guide, answered in full: steps, costs and timelines, every fact with its official source and the date we checked it.", ' class="hero__subtitle lead"'),
         '      </div>\n    </header>\n',
         '    <section class="wrap inner-section" aria-labelledby="lista-title">',
         '      ' + t("h2", "Todas las guías", "All guides", ' id="lista-title" class="sr-only"'),
         ]
    orden = sorted(guias, key=lambda x: x["publicada"], reverse=True)
    def f(g):
        y, m, d = g["publicada"].split("-")
        return f"{int(d)} {MESES_ES[int(m)-1][:3]} {y}", f"{MESES_EN[int(m)-1][:3]} {int(d)}, {y}"
    # la más nueva va de portada
    g = orden[0]; de, dn = f(g)
    pasos = [b for s in g["secciones"] for b in s[3] if b[0] == "pasos"]
    o += [f'      <a class="guia-portada" href="{g["slug"]}.html">', '        <div class="guia-portada__copy">',
          f'        <p class="guia-portada__meta">{t("span", "La más nueva", "The newest")} · <time datetime="{g["publicada"]}" data-es="{de}" data-en="{dn}">{de}</time></p>',
          '        ' + t("h3", g["h1_es"], g["h1_en"]), '        ' + t("p", g["sub_es"], g["sub_en"]),
          '        <span class="btn btn--ink">' + t("span", "Leer la guía", "Read the guide") + '</span>', '        </div>']
    if pasos:  # muestra de lo que trae: los pasos de la propia guía
        o += ['        <div class="guia-portada__pasos">', '          ' + t("p", "Los pasos que trae", "The steps inside"), '          <ol>']
        o += ['            ' + t("li", p[0], p[1]) for p in pasos[0][1]] + ['          </ol>', '        </div>']
    o += ['      </a>',
          '      <ul class="rv-new__list guia-index">']
    for g in orden[1:]:
        de, dn = f(g)
        o.append(f'        <li><a href="{g["slug"]}.html"><time datetime="{g["publicada"]}" data-es="{de}" data-en="{dn}">{de}</time><span>{t("b", g["h1_es"], g["h1_en"])}{t("small", g["sub_es"], g["sub_en"])}</span><span aria-hidden="true">→</span></a></li>')
    o += ['      </ul>', '    </section>\n',
          '    <section class="wrap inner-section">\n      <div class="prose">',
          '        ' + t("h2", "Cómo se hace una guía aquí", "How a guide gets made here"),
          '        ' + t("p", "Abrimos la fuente oficial el día que escribimos (la tienda, la autoridad fiscal, el fondo) y ponemos la liga junto a cada dato. Si no hay dato confiable, lo decimos. En temas fiscales y legales solo repetimos lo que dice la fuente: no es asesoría.", "We open the official source the day we write (the store, the tax authority, the fund) and put the link next to each fact. If there is no reliable figure, we say so. On tax and legal topics we only repeat what the source says: it is not advice."),
          '        <div class="inner-actions" style="justify-content:flex-start">',
          '          <a class="btn btn--ghost" href="../kit.html" data-es="Kit de arranque" data-en="Starter kit">Kit de arranque</a>',
          '          <a class="btn btn--ghost" href="../presupuesto.html" data-es="Calculadora de presupuesto" data-en="Budget calculator">Calculadora de presupuesto</a>',
          '          <a class="btn btn--ghost" href="../gracias.html" data-es="Fuentes y gracias" data-en="Sources and thanks">Fuentes y gracias</a>',
          '        </div>\n      </div>\n    </section>\n', BOLETIN, '  </main>\n']
    return "\n".join(o)

def ld(g):
    url = f'{BASE}/guias/{g["slug"]}'
    graph = [{
        "@type": "Article", "@id": url + "#articulo", "headline": g["h1_es"], "description": g["desc"],
        "inLanguage": "es-MX", "datePublished": g["publicada"], "dateModified": g["revisada"],
        "mainEntityOfPage": url, "image": BASE + "/assets/og/gamedev-home.jpg",
        "author": {"@type": "Person", "@id": PERSON, "name": "Jorge Suárez", "url": "https://jorgesuarez.com.mx"},
        "publisher": {"@id": PERSON}, "isPartOf": {"@id": BASE + "/#sitio"},
    }]
    pasos = [b for s in g["secciones"] for b in s[3] if b[0] == "pasos"]
    if pasos:
        graph.append({
            "@type": "HowTo", "@id": url + "#pasos", "name": g["h1_es"], "inLanguage": "es-MX",
            "step": [{"@type": "HowToStep", "position": n, "name": ne, "text": " ".join(plano(x) for x in te), "url": f"{url}#paso-{n}"}
                     for n, (ne, nn, te, tn) in enumerate(pasos[0][1], 1)],
        })
    return '  <script type="application/ld+json">\n  ' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + '\n  </script>\n'

# ---------------------------------------------------------------------------
STEAM = "https://partner.steamgames.com"
D_ONB = STEAM + "/doc/gettingstarted/onboarding"
D_FAQ = STEAM + "/doc/gettingstarted/faq"
D_FEE = STEAM + "/doc/gettingstarted/appfee"
D_TAX = STEAM + "/doc/finance/taxfaq"
D_PAY = STEAM + "/doc/finance/payments_salesreporting/faq"
D_PRICE = STEAM + "/doc/store/pricing"
D_CUR = STEAM + "/doc/store/pricing/currencies"
D_DIRECT = STEAM + "/steamdirect"
IRS_T1 = "https://www.irs.gov/pub/irs-lbi/tax-treaty-table-1.pdf"
IRS_W8 = "https://www.irs.gov/forms-pubs/about-form-w-8-ben"
SAT_RFC = "https://wwwmat.sat.gob.mx/personas/tramites-del-rfc"

GUIAS = [
{
  "slug": "publicar-juego-en-steam-desde-mexico",
  "publicada": "2026-11-13", "revisada": "2026-11-13",
  "title": "Cómo publicar tu juego en Steam desde México: cuota, impuestos y pagos | Jorge Suárez",
  "desc": "Paso a paso para publicar en Steam desde México: alta en Steamworks, cuota de 100 dólares, entrevista fiscal con tu RFC, tiempos de espera y cómo te paga Steam. Cada dato con su fuente oficial.",
  "h1_es": "Cómo publicar tu juego en Steam desde México",
  "h1_en": "How to publish your game on Steam from Mexico",
  "sub_es": "Alta en Steamworks, cuota de Steam Direct, entrevista fiscal y cómo te pagan. Cada dato con su fuente oficial.",
  "sub_en": "Steamworks signup, the Steam Direct fee, the tax interview and how you get paid. Every fact with its official source.",
  "nuevo_es": "Cuota de 100 dólares, entrevista fiscal con tu RFC, 21 días de espera y pago en dólares. Con fuente oficial en cada dato.",
  "nuevo_en": "The 100-dollar fee, the tax interview with your RFC, the 21-day wait and payment in dollars. Official source on every fact.",
  "respuesta": [
    ("Sí puedes publicar en Steam desde México como persona física, sin empresa y sin cuenta de banco en Estados Unidos. Necesitas una cuenta de Steamworks con tu nombre legal, pagar 100 dólares por juego (la cuota de Steam Direct), contestar una entrevista fiscal en línea y registrar una cuenta de banco a tu nombre que reciba transferencias SWIFT en dólares.",
     "Yes, you can publish on Steam from Mexico as an individual, with no company and no US bank account. You need a Steamworks account under your legal name, 100 dollars per game (the Steam Direct fee), an online tax interview and a bank account in your name that can receive SWIFT wires in US dollars."),
    ("Entre el pago de la cuota y el lanzamiento pasan al menos 21 días. En ese tiempo tu página «Próximamente» debe estar pública dos semanas y Steam revisa tu página y tu build, lo que tarda de 1 a 5 días. Steam paga en dólares, a más tardar el día 30 del mes siguiente a tus ventas, y puede guardar el pago hasta que juntes 100 dólares.",
     "At least 21 days pass between paying the fee and releasing. In that window your \"Coming soon\" page has to be public for two weeks and Steam reviews your page and your build, which takes 1 to 5 days. Steam pays in US dollars by the 30th of the month after your sales, and may hold the payment until you reach 100 dollars."),
  ],
  "secciones": [
    ("pasos", "Los pasos, en orden", "The steps, in order", [
      ("pasos", [
        ("Decide a nombre de quién vas a publicar", "Decide whose name you publish under",
         [f"Steam acepta personas y empresas. Si el juego es tuyo, en el formulario eliges «Sole Proprietorship» y escribes tu nombre y apellidos legales como nombre de la compañía. No se vale un alias ni el nombre de tu estudio si ese estudio no existe como entidad legal ([incorporación de Steamworks]({D_ONB})).",
          f"Ese nombre tiene que ser idéntico al de tu cuenta de banco y al de tus documentos fiscales. Escríbelo sin acentos ni ñ: la documentación pide no usar caracteres propios de otro idioma que no sea el inglés ([preguntas frecuentes de incorporación]({D_FAQ})).",
          "Si piensas constituir una empresa, hazlo antes. Cambiar de nombre legal después obliga a abrir otra cuenta de socio con banco e impuestos nuevos."],
         [f"Steam accepts individuals and companies. If the game is yours, you pick \"Sole Proprietorship\" in the form and enter your legal first and last name as the company name. An alias or a studio name does not work if that studio is not a legal entity ([Steamworks onboarding]({D_ONB})).",
          f"That name has to match your bank account and your tax documents exactly. Type it without accents or ñ: the documentation asks you not to use characters unique to a language other than English ([onboarding FAQ]({D_FAQ})).",
          "If you plan to incorporate, do it first. Changing the legal name later means opening a new partner account with new banking and tax information."]),
        ("Ten a la mano tu RFC y los datos de tu banco", "Have your RFC and bank details ready",
         [f"Para pedir la tasa reducida del tratado fiscal, Steam exige un número de identificación fiscal, de Estados Unidos o de tu país ([preguntas frecuentes de impuestos]({D_TAX})). En México ese número es tu RFC, que se tramita en el [SAT]({SAT_RFC}).",
          f"La cuenta de banco debe estar a tu nombre y poder recibir una transferencia SWIFT en dólares. Steam no paga a cuentas de terceros ni por otro medio ([pagos y reportes]({D_PAY})). Pregunta a tu banco qué datos dar para recibir una transferencia internacional y cuánto cobra por recibirla. Qué cuenta puedes tener y cómo te llegan esos dólares está en [cómo cobrar en dólares desde México](cobrar-en-dolares-desde-mexico.html)."],
         [f"To claim the reduced treaty rate, Steam requires a tax identification number, either a US one or one from your country ([tax FAQ]({D_TAX})). In Mexico that number is your RFC, issued by the [SAT]({SAT_RFC}).",
          f"The bank account must be in your name and able to receive a SWIFT wire in US dollars. Steam does not pay third-party accounts or use any other method ([reporting and payments]({D_PAY})). Ask your bank which details to give for an incoming international wire and what it charges to receive one. Which account you can hold and how those dollars reach you is in [how to get paid in dollars from Mexico](cobrar-en-dolares-desde-mexico.html)."]),
        ("Crea tu cuenta de Steamworks y firma el papeleo", "Create your Steamworks account and sign the paperwork",
         [f"Entras a [partner.steamgames.com]({STEAM}/) con tu cuenta de Steam y firmas en línea dos documentos: el acuerdo de confidencialidad y el Acuerdo de Distribución de Steam. Te piden identificación legal de quien firma, datos bancarios y datos fiscales ([incorporación de Steamworks]({D_ONB}))."],
         [f"Go to [partner.steamgames.com]({STEAM}/) with your Steam account and sign two documents online: the non-disclosure agreement and the Steam Distribution Agreement. You are asked for legal identification of the signer, bank details and tax details ([Steamworks onboarding]({D_ONB}))."]),
        ("Paga la cuota de Steam Direct", "Pay the Steam Direct fee",
         [f"Son 100 dólares, o su equivalente, por cada juego. Se paga con cualquier método que Steam acepte en tu país, menos el saldo de la Cartera de Steam. No es reembolsable ([cuota de Steam Direct]({D_FEE})).",
          "El crédito queda pegado a la cuenta de Steam que pagó y solo esa persona puede activarlo, así que paga con la cuenta que va a administrar el juego. La cuota regresa en el pago posterior a que tu juego llegue a 1,000 dólares de ingreso bruto ajustado."],
         [f"It is 100 dollars, or the equivalent, per game. You can pay with any method Steam supports in your country except Steam Wallet funds. It is not refundable ([Steam Direct fee]({D_FEE})).",
          "The credit is attached to the Steam account that paid and only that person can activate it, so pay with the account that will manage the game. The fee comes back in the payment made after your game reaches 1,000 dollars in adjusted gross revenue."]),
        ("Contesta la entrevista fiscal", "Take the tax interview",
         [f"Es un cuestionario en línea de 5 a 10 minutos que llena por ti el formulario W-8BEN, el de quienes no pagan impuestos en Estados Unidos. No se puede guardar a medias y va con el mismo nombre que diste en el alta ([preguntas frecuentes de incorporación]({D_FAQ})).",
          "Al terminar te muestra tu tasa de retención. La verificación tarda de 2 a 7 días hábiles y pueden pedirte más documentos por correo. Mientras dura no puedes cambiar tus datos fiscales, y sin datos bancarios y fiscales válidos no puedes lanzar."],
         [f"It is a 5 to 10 minute online questionnaire that fills in form W-8BEN for you, the one for people who are not US taxpayers. You cannot save it halfway and it must use the same name you gave at signup ([onboarding FAQ]({D_FAQ})).",
          "At the end it shows your withholding rate. Verification takes 2 to 7 business days and you may be asked for more documents by email. While it runs you cannot change your tax information, and without valid bank and tax information you cannot release."]),
        ("Arma tu página de tienda y ponla en «Próximamente»", "Build your store page and set it to \"Coming soon\"",
         [f"En tus primeros juegos, Steam pide que la página «Próximamente» esté pública al menos dos semanas antes de lanzar. Antes de salir pasa por una revisión de 1 a 5 días ([incorporación de Steamworks]({D_ONB})).",
          f"El precio lo pones tú. Eliges un precio en dólares y Steam te propone el de las demás monedas, que puedes editar una por una. El peso mexicano está entre las monedas con precio local ([precios]({D_PRICE}), [monedas]({D_CUR})). La revisión del precio suele tardar uno o dos días hábiles.",
          "Para no dejar huecos en la página, usa el [checklist de página de tienda del kit](../kit.html)."],
         [f"For your first few games, Steam requires the \"Coming soon\" page to be public for at least two weeks before release. Before it goes live it passes a 1 to 5 day review ([Steamworks onboarding]({D_ONB})).",
          f"You set the price. You pick a price in US dollars and Steam proposes the other currencies, which you can edit one by one. The Mexican peso is among the currencies with local pricing ([pricing]({D_PRICE}), [currencies]({D_CUR})). Price review usually takes one or two business days.",
          "To leave no gaps on the page, use the [store page checklist in the kit](../kit.html)."]),
        ("Sube tu build, pasa la revisión y lanza", "Upload your build, pass review and release",
         [f"Steam corre tu juego para confirmar que funciona, que está bien configurado y que no hace nada dañino. Esa revisión también tarda de 1 a 5 días ([incorporación de Steamworks]({D_ONB})).",
          "No puedes lanzar antes de que pasen 21 días desde que pagaste la cuota. Pon tu fecha de salida contando ese plazo, las dos semanas de «Próximamente» y las revisiones."],
         [f"Steam runs your game to confirm it works, is configured correctly and does nothing harmful. That review also takes 1 to 5 days ([Steamworks onboarding]({D_ONB})).",
          "You cannot release before 21 days have passed since you paid the fee. Set your release date counting that wait, the two weeks of \"Coming soon\" and the reviews."]),
      ]),
    ]),
    ("costos", "Costos y tiempos, con fuente", "Costs and timelines, with sources", [
      ("datos", [
        ("Cuota de Steam Direct", "Steam Direct fee", "100 dólares (o equivalente) por juego. No reembolsable.", "100 dollars (or equivalent) per game. Not refundable.", "Steamworks", D_FEE),
        ("Cuándo recuperas la cuota", "When the fee comes back", "En el pago posterior a que el juego llegue a 1,000 dólares de ingreso bruto ajustado.", "In the payment after the game reaches 1,000 dollars in adjusted gross revenue.", "Steamworks", D_FEE),
        ("Papeleo y verificación de identidad", "Paperwork and identity verification", "De 15 a 30 días, según la página de Steam Direct.", "15 to 30 days, according to the Steam Direct page.", "Steam Direct", D_DIRECT),
        ("Entrevista fiscal", "Tax interview", "De 5 a 10 minutos. La verificación tarda de 2 a 7 días hábiles.", "5 to 10 minutes. Verification takes 2 to 7 business days.", "Steamworks", D_FAQ),
        ("Espera entre la cuota y el lanzamiento", "Wait between the fee and release", "21 días en tus primeros juegos.", "21 days for your first few games.", "Steamworks", D_ONB),
        ("Página «Próximamente»", "\"Coming soon\" page", "Pública al menos dos semanas antes de lanzar.", "Public for at least two weeks before release.", "Steamworks", D_ONB),
        ("Revisión de página y de build", "Store page and build review", "De 1 a 5 días.", "1 to 5 days.", "Steamworks", D_ONB),
        ("Cuándo paga Steam", "When Steam pays", "A más tardar el día 30 del mes siguiente a las ventas. Puede tardar unos días hábiles más en verse en tu banco.", "By the 30th of the month after the sales. It can take a few more business days to post to your bank.", "Steamworks", D_PAY),
        ("Mínimo para que te paguen", "Minimum payout", "Steam puede guardar el pago hasta que juntes 100 dólares. Tú puedes subir ese mínimo.", "Steam may hold the payment until you reach 100 dollars. You can raise that minimum.", "Steamworks", D_PAY),
        ("Moneda y medio de pago", "Currency and payment method", "Solo dólares, por transferencia SWIFT fuera de Estados Unidos.", "US dollars only, by SWIFT wire outside the United States.", "Steamworks", D_PAY),
        ("Comisiones bancarias", "Bank fees", "Valve no te cobra el envío. Los bancos intermediarios y tu banco sí pueden cobrar, y no hay una cifra pública única: pregúntale al tuyo.", "Valve does not charge you for the wire. Intermediary banks and your own bank may, and there is no single public figure: ask yours.", "Steamworks", D_PAY),
        ("Porcentaje que se queda Steam", "Steam's share", "La documentación abierta no lo dice. Viene en el Acuerdo de Distribución que firmas. Léelo ahí antes de calcular.", "The open documentation does not state it. It is in the Distribution Agreement you sign. Read it there before you run numbers.", "Steamworks", D_PAY),
      ]),
    ]),
    ("impuestos", "Impuestos: qué te retiene Steam", "Taxes: what Steam withholds", [
      ("nota", "Esto no es asesoría fiscal ni legal. Aquí solo está lo que dicen Valve, el IRS y el SAT en sus páginas. Tu caso lo ve tu contador.", "This is not tax or legal advice. This only repeats what Valve, the IRS and the SAT say on their pages. Your case is for your accountant."),
      ("p", f"Valve trata tus pagos como regalías. La retención de Estados Unidos se calcula solo sobre la parte de tu pago que viene de ventas hechas en ese país, que en tu reporte mensual aparece como «US Share» ([preguntas frecuentes de impuestos]({D_TAX})).",
            f"Valve treats your payments as royalties. US withholding is calculated only on the part of your payment that comes from sales made in that country, shown as \"US Share\" on your monthly report ([tax FAQ]({D_TAX}))."),
      ("p", f"La tasa va de 0% a 30% y te la muestra la entrevista fiscal al terminar. Sin tratado, o sin dar un número de identificación fiscal, es 30%. México sí tiene tratado con Estados Unidos: la [tabla de tratados del IRS]({IRS_T1}) (revisión de mayo de 2023) marca 10% para regalías de derechos de autor. La tasa que cuenta es la que te salga a ti en la entrevista.",
            f"The rate runs from 0% to 30% and the tax interview shows it at the end. With no treaty, or with no tax identification number, it is 30%. Mexico does have a treaty with the United States: the [IRS treaty table]({IRS_T1}) (May 2023 revision) lists 10% for copyright royalties. The rate that counts is the one the interview gives you."),
      ("p", f"Pon tu RFC desde la primera vez. Si lo agregas después y tu tasa baja, Valve no devuelve lo que ya retuvo. Cada año, antes del 15 de marzo, Valve te manda el formulario 1042-S con tu ingreso de fuente estadounidense y lo retenido. El formulario W-8BEN está explicado en la [página del IRS]({IRS_W8}).",
            f"Enter your RFC the first time. If you add it later and your rate drops, Valve does not refund what it already withheld. Each year, by March 15, Valve sends you form 1042-S with your US-source income and the amount withheld. Form W-8BEN is explained on the [IRS page]({IRS_W8})."),
      ("p", "Lo que declaras en México por ese ingreso, y si puedes acreditar lo que te retuvieron allá, no lo resuelve Steam. Su documentación te manda con tu asesor fiscal, y nosotros también.",
            "What you report in Mexico for that income, and whether you can credit what was withheld abroad, is not something Steam settles. Its documentation sends you to your tax advisor, and so do we."),
    ]),
    ("errores", "Errores comunes", "Common mistakes", [
      ("p", "Estos salen de las advertencias de la propia documentación de Steamworks. Todos cuestan tiempo o dinero.", "These come from the warnings in the Steamworks documentation itself. Each one costs time or money."),
      ("ul", [
        ("**Registrarte con el nombre de tu estudio** cuando no es una entidad legal. El nombre debe ser el tuyo o el de una empresa constituida.", "**Signing up with your studio name** when it is not a legal entity. The name must be yours or a registered company's."),
        ("**Escribir tu nombre con acentos o ñ.** Después no coincide con el banco ni con la entrevista fiscal.", "**Typing your name with accents or ñ.** Then it does not match the bank or the tax interview."),
        ("**Dejar vacío el número fiscal en la entrevista.** Te quedas en 30% y lo retenido no regresa.", "**Leaving the tax number blank in the interview.** You stay at 30% and what was withheld does not come back."),
        ("**Dar una cuenta de banco que no está a tu nombre** o que no recibe SWIFT en dólares.", "**Giving a bank account that is not in your name** or that cannot receive SWIFT in US dollars."),
        ("**Pagar la cuota con otra cuenta de Steam** o querer pagarla con saldo de la Cartera.", "**Paying the fee from a different Steam account** or trying to pay it with Wallet funds."),
        ("**Anunciar fecha de salida sin contar los plazos:** 21 días desde la cuota, dos semanas de «Próximamente» y las revisiones.", "**Announcing a release date without counting the waits:** 21 days from the fee, two weeks of \"Coming soon\" and the reviews."),
        ("**Cambiar de banco después del día 15.** El pago de ese mes se puede quedar detenido hasta el siguiente ciclo.", "**Changing banks after the 15th.** That month's payment can be held until the next cycle."),
        (f"**Planear un juego que vive de anuncios o de criptomonedas y NFT.** Steam no los acepta ([incorporación de Steamworks]({D_ONB})).", f"**Planning a game that lives on ads or on crypto and NFTs.** Steam does not accept them ([Steamworks onboarding]({D_ONB}))."),
      ]),
    ]),
  ],
  "sig_es": "Antes de pagar la cuota, saca cuántas copias necesitas vender para recuperar tu juego. La calculadora ya trae la comisión de tienda como casilla: cámbiala por la de tu contrato.",
  "sig_en": "Before paying the fee, work out how many copies you need to sell to earn your game back. The calculator has the store cut as a field: change it to the one in your agreement.",
  "siguiente": [("../presupuesto.html", "Abrir la calculadora", "Open the calculator"), ("../kit.html", "Checklist de página de tienda", "Store page checklist"), ("cuanto-cuesta-hacer-un-videojuego-indie.html", "Cuánto cuesta hacer tu juego", "What your game costs"), ("cobrar-en-dolares-desde-mexico.html", "Cómo cobrar en dólares", "Getting paid in dollars"), ("./", "Más guías", "More guides")],
  "fuentes": [
    ("Steamworks: incorporación (pasos, plazos y qué no acepta Steam)", "Steamworks: onboarding (steps, waits and what Steam does not accept)", D_ONB),
    ("Steamworks: preguntas frecuentes de incorporación (nombre legal, entrevista fiscal)", "Steamworks: onboarding FAQ (legal name, tax interview)", D_FAQ),
    ("Steamworks: cuota de Steam Direct", "Steamworks: Steam Direct fee", D_FEE),
    ("Steam Direct: resumen del proceso", "Steam Direct: process overview", D_DIRECT),
    ("Steamworks: preguntas frecuentes de impuestos", "Steamworks: taxes FAQ", D_TAX),
    ("Steamworks: preguntas frecuentes de pagos y reportes", "Steamworks: reporting and payments FAQ", D_PAY),
    ("Steamworks: precios", "Steamworks: pricing", D_PRICE),
    ("Steamworks: monedas con precio local", "Steamworks: supported currencies", D_CUR),
    ("IRS: tabla 1 de tratados fiscales (revisión de mayo de 2023)", "IRS: tax treaty table 1 (May 2023 revision)", IRS_T1),
    ("IRS: formulario W-8BEN", "IRS: form W-8BEN", IRS_W8),
    ("SAT: trámites del RFC", "SAT: RFC procedures", SAT_RFC),
  ],
},
]

# --- Guía 2 (27-nov-2026): cuánto cuesta hacer un videojuego indie en Latinoamérica ---
D_SHARE = "https://steamcommunity.com/groups/steamworks/announcements/detail/1697191267930157838"
APPLE_PROG = "https://developer.apple.com/programs/"
APPLE_SBP = "https://developer.apple.com/app-store/small-business-program/"
GP_ALTA = "https://support.google.com/googleplay/android-developer/answer/6112435?hl=es-419"
GP_FEES = "https://support.google.com/googleplay/android-developer/answer/112622?hl=es-419"
ITCH_FAQ = "https://itch.io/docs/creators/faq"
ITCH_PAY = "https://itch.io/docs/creators/payments"
EPIC_DIST = "https://store.epicgames.com/en-US/distribution"
UNITY_PLANS = "https://unity.com/products/compare-plans"
UE_LIC = "https://www.unrealengine.com/en-US/license"
GODOT_LIC = "https://godotengine.org/license/"
GM_GET = "https://gamemaker.io/en/get"
FMOD_LIC = "https://www.fmod.com/licensing"
NIN_FAQ = "https://developer.nintendo.com/faq"
BANXICO = "https://www.banxico.org.mx/tipcamb/main.do?page=tip&idioma=sp"
G_STEAM_MX = "publicar-juego-en-steam-desde-mexico.html"

GUIAS.append({
  "slug": "cuanto-cuesta-hacer-un-videojuego-indie",
  "publicada": "2026-11-27", "revisada": "2026-11-27",
  "title": "Cuánto cuesta hacer un videojuego indie en Latinoamérica | Jorge Suárez",
  "desc": "Qué se paga de verdad para hacer y vender un juego indie desde Latinoamérica: cuotas de Steam, Apple, Google, Epic e itch.io, licencias de motor y cómo sacar tu número. Cada precio con su fuente oficial.",
  "h1_es": "Cuánto cuesta hacer un videojuego indie en Latinoamérica",
  "h1_en": "How much it costs to make an indie game in Latin America",
  "sub_es": "Las cuotas y licencias que sí tienen precio público, lo que no lo tiene y la cuenta para sacar tu propio número.",
  "sub_en": "The fees and licenses that do have a public price, the ones that do not, and the math to get your own number.",
  "nuevo_es": "Cuotas de tienda y licencias de motor con su fuente oficial, y la cuenta en 8 pasos para sacar el número de tu juego.",
  "nuevo_en": "Store fees and engine licenses with their official source, and the 8-step math to get your game's number.",
  "respuesta": [
    ("No existe una cifra única, y los rangos que circulan casi nunca dicen de dónde salen. Lo que sí tiene precio público son las cuotas y las licencias, y son la parte chica: poner un juego a la venta en Steam cuesta 100 dólares, en itch.io cero, y puedes hacerlo con un motor que no cobra nada (Godot) o que no cobra hasta que ganes dinero (Unity Personal, Unreal).",
     "There is no single figure, and the ranges you see around almost never say where they come from. What does have a public price are the fees and licenses, and they are the small part: putting a game on sale costs 100 dollars on Steam and nothing on itch.io, and you can build it with an engine that charges nothing (Godot) or nothing until you make money (Unity Personal, Unreal)."),
    ("Lo demás es tiempo de personas: los meses que dura el proyecto por lo que necesita cobrar cada quien, empezando por ti. Ese número cambia con cada equipo y cada ciudad, así que aquí no te damos un rango: te damos los precios que sí se pueden comprobar hoy y la cuenta para sacar el tuyo en diez minutos con la [calculadora](../presupuesto.html).",
     "The rest is people's time: the months the project lasts times what each person needs to earn, starting with you. That number changes with every team and every city, so we do not give you a range here: we give you the prices you can check today and the math to get yours in ten minutes with the [calculator](../presupuesto.html)."),
  ],
  "secciones": [
    ("pasos", "La cuenta, en orden", "The math, in order", [
      ("pasos", [
        ("Fija el alcance y los meses", "Fix the scope and the months",
         ["Todo el presupuesto se multiplica por los meses. Antes de sumar nada, escribe qué lleva el juego y qué se queda fuera, y pon una fecha de salida.",
          "Si todavía no lo tienes en papel, el [kit de arranque](../kit.html) trae un GDD de una página para dejarlo cerrado."],
         ["The whole budget gets multiplied by the months. Before adding anything up, write down what goes into the game and what stays out, and set a release date.",
          "If you do not have it on paper yet, the [starter kit](../kit.html) has a one-page GDD to lock it down."]),
        ("Ponle precio al tiempo de cada persona, empezando por ti", "Put a price on each person's time, starting with yours",
         ["Aunque hoy no te pagues, anota lo que necesitas cobrar al mes para vivir. Si lo dejas en cero, el presupuesto dice que tu juego es gratis y no lo es.",
          "No encontramos una fuente pública, con fecha y método, de sueldos de desarrollo de videojuegos en Latinoamérica, así que no publicamos ninguna cifra. Usa números reales: lo que tú necesitas, lo que te pide cada persona del equipo y la cotización por escrito de quien contrates por proyecto. En el [Radar de la industria](../industria.html) está qué informes de sueldos existen y por qué ninguno sirve para la región."],
         ["Even if you are not paying yourself today, write down what you need to earn per month to live. If you leave it at zero, the budget says your game is free, and it is not.",
          "We did not find a public source, with a date and a method, for game development salaries in Latin America, so we publish no figure. Use real numbers: what you need, what each team member asks for, and a written quote from anyone you hire per project. The [Industry radar](../industria.html) lists which pay reports exist and why none of them works for the region."]),
        ("Elige motor y lee su licencia", "Pick an engine and read its license",
         [f"Godot es gratis, de código abierto y no cobra regalías: el juego es tuyo ([licencia de Godot]({GODOT_LIC})). Unity Personal es gratis mientras tus ingresos y los fondos que hayas levantado en los últimos 12 meses no pasen de 200,000 dólares. Arriba de eso toca Unity Pro, desde 2,310 dólares al año ([planes de Unity]({UNITY_PLANS})).",
          f"Unreal no cobra por usarlo para hacer juegos. Cobra 5% de regalía sobre lo que tu juego ingrese en bruto después del primer millón de dólares, y lo que vendas dentro de Epic Games Store no paga regalía ([licencia de Unreal]({UE_LIC})).",
          f"GameMaker es gratis solo para uso no comercial. Para vender necesitas la licencia Professional, un pago único de 99.99 dólares que cubre escritorio, web y móvil. Exportar a consolas pide la suscripción Enterprise ([licencias de GameMaker]({GM_GET}))."],
         [f"Godot is free, open source and charges no royalties: the game is yours ([Godot license]({GODOT_LIC})). Unity Personal is free as long as your revenue and the funds you raised in the last 12 months stay under 200,000 dollars. Above that you need Unity Pro, from 2,310 dollars a year ([Unity plans]({UNITY_PLANS})).",
          f"Unreal does not charge you to use it for games. It charges a 5% royalty on your game's gross revenue past the first million dollars, and what you sell inside the Epic Games Store pays no royalty ([Unreal license]({UE_LIC})).",
          f"GameMaker is free for non-commercial use only. To sell you need the Professional license, a one-time payment of 99.99 dollars that covers desktop, web and mobile. Console export requires the Enterprise subscription ([GameMaker licenses]({GM_GET}))."]),
        ("Suma las herramientas, licencia por licencia", "Add the tools, license by license",
         [f"Cada herramienta tiene su letra chica, y muchas traen un nivel gratis para proyectos chicos con un tope. Un ejemplo: el audio con FMOD es gratis si ganas menos de 200,000 dólares al año y tu presupuesto de desarrollo es menor a 600,000. Fuera de ese caso son 2,000 dólares por juego ([licencias de FMOD]({FMOD_LIC})).",
          "Haz la lista de lo que usa tu equipo (arte, audio, control de versiones, gestión de tareas) y abre la página de precios de cada una. Anota el costo por mes y multiplícalo por los meses del paso 1. Si vas a usar herramientas de IA, el [directorio de IA](../ia/) dice cuáles tienen plan gratis."],
         [f"Every tool has its fine print, and many have a free tier for small projects with a cap. One example: audio with FMOD is free if you make under 200,000 dollars a year and your development budget is under 600,000. Outside that case it is 2,000 dollars per game ([FMOD licensing]({FMOD_LIC})).",
          "List what your team uses (art, audio, version control, task tracking) and open each pricing page. Write down the monthly cost and multiply it by the months from step 1. If you plan to use AI tools, the [AI directory](../ia/) says which ones have a free plan."]),
        ("Suma la cuota de cada tienda donde vas a salir", "Add the fee of every store you will launch on",
         [f"Steam cobra 100 dólares por juego y los regresa cuando el juego pasa de 1,000 dólares de ingreso bruto ajustado ([cuota de Steam Direct]({D_FEE})). Epic Games Store también cobra 100 dólares por juego, recuperables ([distribución en Epic]({EPIC_DIST})). Subir tu juego a itch.io no cuesta nada ([preguntas frecuentes de itch.io]({ITCH_FAQ})).",
          f"En móvil, Google Play cobra 25 dólares una sola vez por la cuenta de desarrollador ([alta en Play Console]({GP_ALTA})) y Apple cobra 99 dólares cada año por su programa de desarrolladores ([Apple Developer Program]({APPLE_PROG})). Lo de Apple es un gasto que se repite mientras tu juego siga en la tienda.",
          f"Si vas a Steam desde México, el trámite completo está en [la guía de Steam]({G_STEAM_MX})."],
         [f"Steam charges 100 dollars per game and returns it once the game passes 1,000 dollars in adjusted gross revenue ([Steam Direct fee]({D_FEE})). The Epic Games Store also charges 100 dollars per game, recoupable ([Epic distribution]({EPIC_DIST})). Uploading your game to itch.io costs nothing ([itch.io creator FAQ]({ITCH_FAQ})).",
          f"On mobile, Google Play charges 25 dollars once for the developer account ([Play Console signup]({GP_ALTA})) and Apple charges 99 dollars every year for its developer program ([Apple Developer Program]({APPLE_PROG})). Apple's is a cost that repeats for as long as your game stays on the store.",
          f"If you are heading to Steam from Mexico, the full process is in [the Steam guide]({G_STEAM_MX})."]),
        ("Cotiza lo que vas a encargar fuera", "Get quotes for what you will outsource",
         ["Música, localización, tráiler, contabilidad, registro legal y viajes a eventos no tienen precio de lista. Pide dos o tres cotizaciones por escrito para cada cosa y anota la más probable, no la más barata.",
          "Para eventos y viajes, revisa primero las [convocatorias abiertas](../convocatorias.html): hay becas y fondos que cubren parte de ese gasto."],
         ["Music, localization, a trailer, accounting, legal registration and travel to events have no list price. Ask for two or three written quotes for each and write down the most likely one, not the cheapest.",
          "For events and travel, check the [open calls](../convocatorias.html) first: some grants and funds cover part of that cost."]),
        ("Pasa todo a una sola moneda y agrega un colchón", "Convert everything to one currency and add a cushion",
         [f"Las cuotas y las licencias se cobran en dólares y tu equipo cobra en moneda local. Elige una moneda para todo el presupuesto y convierte con un tipo de cambio oficial, anotando la fecha. En México es el tipo de cambio FIX que publica el [Banco de México]({BANXICO}). En otros países, el del banco central.",
          "Encima del total, agrega un porcentaje para imprevistos. La calculadora trae 20% de entrada y lo puedes mover."],
         [f"Fees and licenses are charged in US dollars and your team is paid in local currency. Pick one currency for the whole budget and convert with an official exchange rate, noting the date. In Mexico that is the FIX rate published by [Banco de México]({BANXICO}). In other countries, the central bank's.",
          "On top of the total, add a percentage for surprises. The calculator starts at 20% and you can change it."]),
        ("Saca cuántas copias necesitas vender", "Work out how many copies you need to sell",
         ["El presupuesto solo no dice nada hasta que lo comparas con lo que te queda por copia. Al precio de tu juego réstale la comisión de la tienda, la parte del publisher si hay, y los descuentos, impuestos y devoluciones. Divide el presupuesto entre eso.",
          "La [calculadora](../presupuesto.html) hace esa división con tus números y se guarda solo en tu navegador."],
         ["The budget alone says nothing until you compare it with what you keep per copy. From your game's price subtract the store's cut, the publisher's share if there is one, and discounts, taxes and refunds. Divide the budget by that.",
          "The [calculator](../presupuesto.html) does that division with your numbers and saves only in your browser."]),
      ]),
    ]),
    ("ejemplo", "Un ejemplo para ver la cuenta", "An example to see the math", [
      ("nota", "Los números de este ejemplo son inventados para enseñar la operación. No son sueldos de referencia ni una predicción de ventas.", "The numbers in this example are made up to show the operation. They are not reference salaries or a sales forecast."),
      ("ul", [
        ("Equipo: 2 personas por 12 meses, cada una con 1,000 dólares al mes. Son 24,000 dólares.", "Team: 2 people for 12 months, each at 1,000 dollars a month. That is 24,000 dollars."),
        ("Otros gastos: 100 dólares de la cuota de Steam más 1,900 de música y tráiler por encargo. Son 2,000 dólares.", "Other costs: 100 dollars for the Steam fee plus 1,900 for commissioned music and a trailer. That is 2,000 dollars."),
        ("Colchón de 20% sobre 26,000: 5,200 dólares. Presupuesto total: 31,200 dólares.", "A 20% cushion on 26,000: 5,200 dollars. Total budget: 31,200 dollars."),
        ("Venta: precio de 10 dólares, 20% menos por descuentos, impuestos y devoluciones, y 30% de comisión de tienda. Quedan 5.60 dólares por copia.", "Sales: a 10-dollar price, 20% off for discounts, taxes and refunds, and a 30% store cut. You keep 5.60 dollars per copy."),
        ("31,200 entre 5.60 da 5,572 copias para recuperar el juego.", "31,200 divided by 5.60 gives 5,572 copies to earn the game back."),
      ]),
      ("p", "En este ejemplo, las cuotas y licencias con precio público suman 100 dólares de 31,200. El resto es tiempo de personas, y por eso los dos números que más mueven el resultado son los meses y el tamaño del equipo.",
            "In this example, the fees and licenses with a public price add up to 100 dollars out of 31,200. The rest is people's time, which is why the two numbers that move the result the most are the months and the size of the team."),
    ]),
    ("costos", "Lo que sí tiene precio público", "What does have a public price", [
      ("datos", [
        ("Steam: cuota por juego", "Steam: fee per game", "100 dólares. Regresa cuando el juego pasa de 1,000 dólares de ingreso bruto ajustado.", "100 dollars. It comes back once the game passes 1,000 dollars in adjusted gross revenue.", "Steamworks", D_FEE),
        ("Epic Games Store: cuota por juego", "Epic Games Store: fee per game", "100 dólares, recuperables. Epic no cobra comisión sobre el primer millón de dólares de ingreso neto por producto al año. Después se queda 12%.", "100 dollars, recoupable. Epic takes no cut on the first million dollars of net revenue per product per year. After that it keeps 12%.", "Epic Games Store", EPIC_DIST),
        ("itch.io: subir y vender", "itch.io: uploading and selling", "Gratis. Tú eliges qué porcentaje de tus ventas le dejas a itch.io, de 0% a 100%. Viene en 10%. El procesador de pago cobra aparte, en la mayoría de los casos 0.30 dólares más 2.9% por venta.", "Free. You choose what percentage of your sales goes to itch.io, from 0% to 100%. It starts at 10%. The payment processor charges separately, in most cases 0.30 dollars plus 2.9% per sale.", "itch.io", ITCH_PAY),
        ("Google Play: cuenta de desarrollador", "Google Play: developer account", "25 dólares, una sola vez. Las cuentas personales nuevas tienen que cumplir requisitos de prueba antes de publicar.", "25 dollars, one time. New personal accounts must meet testing requirements before publishing.", "Play Console", GP_ALTA),
        ("Google Play: comisión", "Google Play: service fee", "15% sobre el primer millón de dólares al año si te inscribes en ese nivel, y 30% arriba de eso.", "15% on the first million dollars per year if you enroll in that tier, and 30% above it.", "Play Console", GP_FEES),
        ("Apple: programa de desarrolladores", "Apple: developer program", "99 dólares al año.", "99 dollars per year.", "Apple Developer", APPLE_PROG),
        ("Apple: comisión reducida", "Apple: reduced commission", "15% si te inscribes al App Store Small Business Program, para quienes ganan hasta un millón de dólares al año.", "15% if you enroll in the App Store Small Business Program, for those earning up to one million dollars a year.", "Apple Developer", APPLE_SBP),
        ("Godot", "Godot", "Gratis, licencia MIT, sin regalías.", "Free, MIT license, no royalties.", "Godot Engine", GODOT_LIC),
        ("Unity", "Unity", "Personal: gratis con menos de 200,000 dólares de ingresos o fondos en 12 meses. Pro: desde 2,310 dólares al año.", "Personal: free under 200,000 dollars in revenue or funding over 12 months. Pro: from 2,310 dollars a year.", "Unity", UNITY_PLANS),
        ("Unreal Engine", "Unreal Engine", "Gratis para hacer juegos. 5% de regalía sobre el ingreso bruto del juego arriba de un millón de dólares. Lo vendido en Epic Games Store no paga regalía.", "Free for making games. A 5% royalty on the game's gross revenue above one million dollars. Sales on the Epic Games Store pay no royalty.", "Unreal Engine", UE_LIC),
        ("GameMaker", "GameMaker", "Gratis para uso no comercial. Professional: 99.99 dólares, pago único. Consolas: suscripción Enterprise.", "Free for non-commercial use. Professional: 99.99 dollars, one-time. Consoles: Enterprise subscription.", "GameMaker", GM_GET),
        ("FMOD (audio)", "FMOD (audio)", "Gratis con menos de 200,000 dólares de ingreso al año y presupuesto menor a 600,000. Si no, 2,000 dólares por juego en el nivel indie.", "Free under 200,000 dollars of revenue per year and a budget under 600,000. Otherwise 2,000 dollars per game at the indie tier.", "FMOD", FMOD_LIC),
      ]),
    ]),
    ("sin-precio", "Lo que no tiene precio público", "What has no public price", [
      ("ul", [
        ("**Sueldos.** No hay una fuente pública con fecha y método para Latinoamérica que podamos enlazar. Si conoces una, mándala y la revisamos.", "**Salaries.** There is no public source with a date and a method for Latin America that we can link. If you know one, send it and we will review it."),
        (f"**Kits de desarrollo de consola.** Registrarte en el portal de desarrolladores de Nintendo y bajar las herramientas es gratis. El costo del hardware de desarrollo solo se ve dentro del portal ([preguntas frecuentes de Nintendo]({NIN_FAQ})). Cuenta con un gasto ahí y pregunta antes de prometer una versión de consola.", f"**Console development kits.** Signing up for the Nintendo Developer Portal and downloading the tools is free. The cost of development hardware is only shown inside the portal ([Nintendo FAQ]({NIN_FAQ})). Expect a cost there and ask before you promise a console version."),
        (f"**La comisión base de Steam.** La documentación abierta no la dice: viene en el Acuerdo de Distribución que firmas. Lo que Valve sí publicó en 2018 es que la comisión baja a 25% sobre lo que un juego gane arriba de 10 millones de dólares y a 20% arriba de 50 millones ([anuncio de Steamworks]({D_SHARE})). La calculadora trae 30% de entrada. Cámbialo por el de tu contrato.", f"**Steam's base cut.** The open documentation does not state it: it is in the Distribution Agreement you sign. What Valve did publish in 2018 is that the cut drops to 25% on what a game earns above 10 million dollars and to 20% above 50 million ([Steamworks announcement]({D_SHARE})). The calculator starts at 30%. Change it to the one in your agreement."),
        ("**Música, localización, tráiler, legal y contabilidad.** Dependen de quién lo haga y de cuánto pidas. Se resuelven con cotizaciones.", "**Music, localization, a trailer, legal and accounting.** They depend on who does the work and how much you ask for. Quotes settle them."),
      ]),
    ]),
    ("impuestos", "Lo que te descuentan antes de cobrar", "What gets taken out before you are paid", [
      ("nota", "Esto no es asesoría fiscal ni legal. Aquí solo está lo que dicen las tiendas en sus páginas. Tu caso lo ve tu contador.", "This is not tax or legal advice. This only repeats what the stores say on their pages. Your case is for your accountant."),
      ("p", f"Las tiendas de Estados Unidos retienen impuesto a quienes cobran desde otro país. En itch.io, si cobras con su sistema de pagos acumulados, la retención es de 30% y puede bajar si tu país tiene tratado fiscal con Estados Unidos y das tu número de identificación fiscal ([pagos en itch.io]({ITCH_PAY})). En Steam funciona parecido y lo explicamos en [la guía de Steam desde México]({G_STEAM_MX}#impuestos).",
            f"US stores withhold tax from people who get paid from another country. On itch.io, if you use its collected payouts, the withholding is 30% and can go down if your country has a tax treaty with the United States and you provide your tax identification number ([itch.io payments]({ITCH_PAY})). Steam works in a similar way and we explain it in [the Steam from Mexico guide]({G_STEAM_MX}#impuestos)."),
      ("p", "Para el presupuesto, esto va en la casilla de impuestos, descuentos y devoluciones de la calculadora. No la dejes en cero.",
            "For the budget, this goes in the calculator's taxes, discounts and refunds field. Do not leave it at zero."),
    ]),
    ("errores", "Errores comunes", "Common mistakes", [
      ("p", "Casi todos salen de la letra chica de las licencias y cuotas de arriba.", "Almost all of them come from the fine print of the licenses and fees above."),
      ("ul", [
        ("**Dejar tu tiempo en cero.** El presupuesto sale chico y el número de copias, también.", "**Leaving your own time at zero.** The budget comes out small, and so does the number of copies."),
        ("**Creer que Unity Personal no tiene tope.** El límite de 200,000 dólares cuenta ingresos y también fondos levantados. Un premio o un adelanto grande puede pasarte a Pro.", "**Assuming Unity Personal has no cap.** The 200,000-dollar limit counts revenue and also funds raised. A big prize or advance can move you to Pro."),
        ("**Vender un juego hecho con la licencia gratis de GameMaker.** Esa licencia es no comercial.", "**Selling a game made with GameMaker's free license.** That license is non-commercial."),
        ("**Anotar la cuota de Apple una sola vez.** Son 99 dólares cada año.", "**Writing down Apple's fee only once.** It is 99 dollars every year."),
        ("**Presupuestar en pesos lo que se cobra en dólares** y no anotar el tipo de cambio ni la fecha.", "**Budgeting in pesos for what is charged in dollars** without noting the exchange rate or the date."),
        ("**Calcular las copias a precio completo,** sin comisión, descuentos ni retención.", "**Counting copies at full price,** with no store cut, discounts or withholding."),
        ("**Usar el rango de un artículo como si fuera tu presupuesto.** Si no dice de dónde sale ni de qué año es, no te sirve para decidir.", "**Using a range from an article as if it were your budget.** If it does not say where it comes from or what year it is from, it cannot help you decide."),
        ("**Prometer versión de consola sin saber cuánto cuesta el kit.** Ese precio solo lo ves ya registrado.", "**Promising a console version without knowing what the kit costs.** You only see that price once you are registered."),
      ]),
    ]),
  ],
  "sig_es": "Abre la calculadora y pon tus números: equipo, meses, gastos y precio. En diez minutos tienes tu presupuesto y cuántas copias necesitas vender. Si el número asusta, recorta meses o alcance y vuelve a ver.",
  "sig_en": "Open the calculator and enter your numbers: team, months, costs and price. In ten minutes you have your budget and how many copies you need to sell. If the number is scary, cut months or scope and look again.",
  "siguiente": [("../presupuesto.html", "Abrir la calculadora", "Open the calculator"), ("../convocatorias.html", "Fondos y convocatorias", "Funds and open calls"), ("../kit.html", "Kit de arranque", "Starter kit"), ("como-presentar-tu-juego-a-un-publisher.html", "Cómo presentar tu juego a un publisher", "How to pitch your game to a publisher"), ("./", "Más guías", "More guides")],
  "fuentes": [
    ("Steamworks: cuota de Steam Direct", "Steamworks: Steam Direct fee", D_FEE),
    ("Steamworks: anuncio de niveles de reparto de ingresos (30 de noviembre de 2018)", "Steamworks: revenue share tiers announcement (November 30, 2018)", D_SHARE),
    ("Epic Games Store: distribución, cuota y reparto", "Epic Games Store: distribution, fee and revenue share", EPIC_DIST),
    ("itch.io: preguntas frecuentes para creadores", "itch.io: creator FAQ", ITCH_FAQ),
    ("itch.io: pagos, reparto abierto y retención", "itch.io: payments, open revenue sharing and withholding", ITCH_PAY),
    ("Google Play Console: alta y cuota de registro", "Google Play Console: signup and registration fee", GP_ALTA),
    ("Google Play Console: comisiones de servicio", "Google Play Console: service fees", GP_FEES),
    ("Apple Developer Program: membresía anual", "Apple Developer Program: annual membership", APPLE_PROG),
    ("Apple: App Store Small Business Program", "Apple: App Store Small Business Program", APPLE_SBP),
    ("Godot Engine: licencia", "Godot Engine: license", GODOT_LIC),
    ("Unity: planes y precios", "Unity: plans and pricing", UNITY_PLANS),
    ("Unreal Engine: opciones de licencia", "Unreal Engine: licensing options", UE_LIC),
    ("GameMaker: licencias de exportación", "GameMaker: export licences", GM_GET),
    ("FMOD: licencias", "FMOD: licensing", FMOD_LIC),
    ("Nintendo Developer Portal: preguntas frecuentes", "Nintendo Developer Portal: FAQ", NIN_FAQ),
    ("Banco de México: tipo de cambio", "Banco de México: exchange rate", BANXICO),
  ],
})

# --- Guía 3 (11-dic-2026): cómo cobrar en dólares desde México ---
BX_C3 = "https://www.banxico.org.mx/marco-normativo/normativa-emitida-por-el-banco-de-mexico/circular-3-2012/%7B4E0281A4-7AD8-1462-BC79-7F2925F3171D%7D.pdf"
CFF = "https://www.diputados.gob.mx/LeyesBiblio/pdf/CFF.pdf"
LIVA = "https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf"
SAT_XEXX = "https://wwwmat.sat.gob.mx/articulo/16302/regla-2.7.1.26"
G_COSTO = "cuanto-cuesta-hacer-un-videojuego-indie.html"

GUIAS.append({
  "slug": "cobrar-en-dolares-desde-mexico",
  "publicada": "2026-12-11", "revisada": "2026-12-11",
  "title": "Cómo cobrar en dólares desde México por tu juego o tu trabajo | Jorge Suárez",
  "desc": "Cómo te pagan Steam, itch.io y un cliente de fuera si vives en México: quién puede tener cuenta en dólares según Banxico, SWIFT, PayPal y Payoneer, factura con RFC genérico y tipo de cambio para el SAT. Cada dato con su fuente oficial.",
  "h1_es": "Cómo cobrar en dólares desde México por tu juego o tu trabajo",
  "h1_en": "How to get paid in US dollars from Mexico for your game or your work",
  "sub_es": "Qué cuenta puedes tener, cómo pagan Steam e itch.io, cómo facturarle a un cliente de fuera y cómo se cuenta ese dinero en pesos. Cada dato con su fuente oficial.",
  "sub_en": "Which account you can hold, how Steam and itch.io pay, how to invoice a client abroad and how that money is counted in pesos. Every fact with its official source.",
  "nuevo_es": "Quién puede tener cuenta en dólares según Banxico, cómo pagan Steam e itch.io, la factura con RFC genérico y el tipo de cambio para el SAT.",
  "nuevo_en": "Who can hold a dollar account under Banxico rules, how Steam and itch.io pay, invoicing with the generic RFC and the exchange rate for the SAT.",
  "respuesta": [
    (f"Sí puedes cobrar en dólares desde México como persona física, sin empresa. Lo que casi seguro no vas a tener es una cuenta en dólares en un banco mexicano: las reglas del Banco de México solo la permiten a personas físicas que viven en la franja de 20 kilómetros junto a la frontera norte o en Baja California y Baja California Sur. Las empresas con domicilio en México sí pueden tenerla en cualquier parte del país ([Circular 3/2012, artículo 46]({BX_C3})).",
     f"Yes, you can get paid in US dollars from Mexico as an individual, with no company. What you almost certainly won't have is a dollar account at a Mexican bank: Banco de México rules only allow it for individuals living in the 20-kilometer strip along the northern border or in Baja California and Baja California Sur. Companies domiciled in Mexico can hold one anywhere in the country ([Circular 3/2012, article 46]({BX_C3}))."),
    (f"Así que el dinero te llega por una de dos vías: una transferencia SWIFT en dólares a tu cuenta, que es la única forma en que paga Steam ([pagos de Steamworks]({D_PAY})), o una plataforma que guarda tu saldo y te lo manda, como PayPal o Payoneer, que es como paga itch.io ([pagos de itch.io]({ITCH_PAY})). Para el SAT ese ingreso se cuenta en pesos, con el tipo de cambio que marca el [Código Fiscal de la Federación]({CFF}) en su artículo 20.",
     f"So the money reaches you one of two ways: a SWIFT wire in dollars to your account, which is the only way Steam pays ([Steamworks payments]({D_PAY})), or a platform that holds your balance and sends it on, like PayPal or Payoneer, which is how itch.io pays ([itch.io payments]({ITCH_PAY})). For the SAT that income counts in pesos, using the exchange rate set by article 20 of the [Federal Tax Code]({CFF})."),
  ],
  "secciones": [
    ("pasos", "Paso a paso", "Step by step", [
      ("pasos", [
        ("Saca tu RFC antes de cobrar el primer dólar", "Get your RFC before you collect your first dollar",
         [f"Lo vas a necesitar en todos lados. Steam pide un número de identificación fiscal para darte la tasa reducida del tratado entre México y Estados Unidos, y sin él te retiene 30% ([impuestos de Steamworks]({D_TAX})). El RFC se tramita en el [SAT]({SAT_RFC}).",
          "Usa el mismo nombre legal en el SAT, en tu banco y en cada plataforma. Si no coinciden, los pagos se detienen."],
         [f"You will need it everywhere. Steam asks for a tax identification number to give you the reduced rate under the Mexico and US treaty, and without it withholds 30% ([Steamworks taxes]({D_TAX})). The RFC is issued by the [SAT]({SAT_RFC}).",
          "Use the same legal name at the SAT, at your bank and on every platform. If they don't match, payments stall."]),
        ("Pregunta a tu banco cómo recibe una transferencia en dólares", "Ask your bank how it receives a dollar wire",
         [f"Si vives lejos de la frontera, tu cuenta personal es en pesos. Pídele a tu banco los datos para recibir una transferencia internacional (código SWIFT o BIC y número de cuenta), qué tipo de cambio aplica al convertir y cuánto cobra por recibirla. Esa comisión no tiene una cifra pública única: cada banco pone la suya.",
          f"Steam lo dice así: algunos desarrolladores encuentran más barato tener una cuenta en dólares, y te toca a ti investigar si te conviene ([pagos de Steamworks]({D_PAY})). Si tienes empresa en México, esa cuenta sí está a tu alcance en cualquier ciudad ([Circular 3/2012, artículo 46]({BX_C3}))."],
         [f"If you live away from the border, your personal account is in pesos. Ask your bank for the details to receive an international wire (SWIFT or BIC code and account number), which exchange rate it applies when converting and what it charges to receive it. That fee has no single public figure: each bank sets its own.",
          f"Steam puts it this way: some developers find a dollar-denominated account cheaper, and it is up to you to research whether it pays off ([Steamworks payments]({D_PAY})). If you have a company in Mexico, that account is available to you in any city ([Circular 3/2012, article 46]({BX_C3}))."]),
        ("Configura Steam: SWIFT en dólares a tu nombre", "Set up Steam: SWIFT in dollars, in your name",
         [f"Steam paga solo en dólares y, fuera de Estados Unidos, solo por transferencia SWIFT. No paga en moneda local ni por otro medio, y la cuenta debe estar a tu nombre: no acepta cuentas «para abono a» un tercero (FFB o FFC) ([pagos de Steamworks]({D_PAY})).",
          f"Paga a más tardar el día 30 del mes siguiente a tus ventas y puede guardar el pago hasta que juntes 100 dólares. Valve no te pasa el costo del envío, pero los bancos intermediarios y el tuyo sí pueden cobrar. Para que la comisión no se coma los pagos chicos, en Steamworks puedes subir el mínimo con la opción «Holding Payment». El trámite completo de alta está en [la guía de Steam desde México]({G_STEAM_MX})."],
         [f"Steam pays in US dollars only and, outside the United States, only by SWIFT wire. It does not pay in local currency or by any other method, and the account must be in your name: it does not accept \"for further benefit\" or \"for further credit\" accounts ([Steamworks payments]({D_PAY})).",
          f"It pays by the 30th of the month after your sales and may hold the payment until you reach 100 dollars. Valve does not pass the wire cost on to you, but intermediary banks and yours may charge. So fees don't eat small payments, you can raise the minimum in Steamworks under \"Holding Payment\". The full signup is in [the Steam from Mexico guide]({G_STEAM_MX})."]),
        ("Configura itch.io: elige cómo quieres cobrar", "Set up itch.io: choose how you get paid",
         [f"itch.io tiene dos modos ([pagos de itch.io]({ITCH_PAY})). En «Collected by itch.io» la tienda cobra por ti en dólares, tú contestas una entrevista fiscal ahí mismo y pides tu pago por PayPal o Payoneer cuando tienes al menos 5 dólares. El dinero de cada venta se libera 7 días después y la revisión de cada pago tarda por lo general de 10 a 14 días.",
          "En «Direct to you» conectas tu propia cuenta de PayPal o Stripe y cada venta cae ahí al momento. A cambio, tú eres el vendedor ante el comprador: respondes por los contracargos y por cobrar el IVA europeo, aunque itch.io te deja activar que lo cobre por ti."],
         [f"itch.io has two modes ([itch.io payments]({ITCH_PAY})). In \"Collected by itch.io\" the store collects for you in dollars, you take a tax interview there and request your payout through PayPal or Payoneer once you have at least 5 dollars. Money from each sale is released 7 days later and each payout review usually takes 10 to 14 days.",
          "In \"Direct to you\" you connect your own PayPal or Stripe account and each sale lands there right away. In exchange, you are the seller of record: you answer for chargebacks and for collecting EU VAT, although itch.io lets you turn on collecting it for you."]),
        ("Si cobras a un cliente de fuera, factúrale con el RFC genérico", "If you bill a client abroad, invoice with the generic RFC",
         [f"Cuando haces arte, código o diseño para un estudio de otro país, la factura (CFDI) lleva la clave genérica XEXX010101000 en el RFC del cliente si no está inscrito en el RFC ([regla del SAT sobre RFC genérico]({SAT_XEXX})).",
          f"Si el cliente es de Estados Unidos y te pide el formulario W-8BEN, el IRS dice que se le entrega a quien te paga, no al IRS, y que se llena cuando lo pide aunque no reclames ninguna tasa reducida ([formulario W-8BEN]({IRS_W8}))."],
         [f"When you make art, code or design for a studio in another country, the invoice (CFDI) carries the generic key XEXX010101000 as the client's RFC if they are not registered in the RFC ([SAT generic RFC rule]({SAT_XEXX})).",
          f"If the client is in the United States and asks for form W-8BEN, the IRS says it goes to whoever pays you, not to the IRS, and that you fill it in when asked even if you claim no reduced rate ([form W-8BEN]({IRS_W8}))."]),
        ("Anota cada cobro en pesos con su tipo de cambio", "Record each payment in pesos with its exchange rate",
         [f"Los impuestos se calculan y se pagan en pesos. El Código Fiscal dice que se usa el tipo de cambio al que adquiriste la moneda y, si no hubo adquisición, el que el Banco de México publique en el Diario Oficial el día anterior ([CFF, artículo 20]({CFF})). El dato diario está en la [página de tipo de cambio de Banxico]({BANXICO}).",
          "Guarda el estado de cuenta donde se ve cuántos pesos te entraron por cada pago. Tu contador lo va a pedir."],
         [f"Taxes are calculated and paid in pesos. The Tax Code says you use the exchange rate at which you acquired the currency and, if there was no acquisition, the one Banco de México publishes in the Official Gazette the day before ([CFF, article 20]({CFF})). The daily figure is on [Banxico's exchange rate page]({BANXICO}).",
          "Keep the bank statement that shows how many pesos came in for each payment. Your accountant will ask for it."]),
      ]),
    ]),
    ("costos", "Costos y tiempos, con fuente", "Costs and timelines, with sources", [
      ("datos", [
        ("Cuenta en dólares para persona física", "Dollar account for an individual", "Solo si vives en la franja de 20 km de la frontera norte o en Baja California o Baja California Sur.", "Only if you live in the 20 km strip along the northern border or in Baja California or Baja California Sur.", "Banxico", BX_C3),
        ("Cuenta en dólares para empresa", "Dollar account for a company", "Permitida a personas morales con domicilio en México, en todo el país.", "Allowed for companies domiciled in Mexico, anywhere in the country.", "Banxico", BX_C3),
        ("Cómo paga Steam", "How Steam pays", "Solo dólares, por SWIFT fuera de Estados Unidos, a una cuenta a tu nombre.", "US dollars only, by SWIFT outside the United States, to an account in your name.", "Steamworks", D_PAY),
        ("Cuándo y desde cuánto paga Steam", "When and from how much Steam pays", "A más tardar el día 30 del mes siguiente. Puede esperar a que juntes 100 dólares.", "By the 30th of the following month. It may wait until you reach 100 dollars.", "Steamworks", D_PAY),
        ("Comisión del procesador en itch.io", "Payment processor fee on itch.io", "Por lo general 30 centavos de dólar más 2.9% por venta, de PayPal o Stripe.", "Usually 30 cents plus 2.9% per sale, from PayPal or Stripe.", "itch.io", ITCH_PAY),
        ("Parte de itch.io", "itch.io's share", "La eliges tú, de 0% a 100%. La que viene puesta es 10%.", "You choose it, from 0% to 100%. The default is 10%.", "itch.io", ITCH_PAY),
        ("Pago de itch.io", "itch.io payout", "Por PayPal o Payoneer, desde 5 dólares. Cada venta se libera a los 7 días y la revisión suele tardar de 10 a 14 días.", "Through PayPal or Payoneer, from 5 dollars. Each sale is released after 7 days and review usually takes 10 to 14 days.", "itch.io", ITCH_PAY),
        ("Comisión de tu banco por recibir", "Your bank's fee to receive", "No hay cifra pública única. Pregúntale al tuyo, junto con el tipo de cambio que aplica.", "There is no single public figure. Ask yours, along with the exchange rate it applies.", "Steamworks", D_PAY),
        ("Tipo de cambio para impuestos", "Exchange rate for taxes", "El de adquisición o, si no la hubo, el que Banxico publica en el DOF el día anterior.", "The acquisition rate or, if there was none, the one Banxico publishes in the Official Gazette the day before.", "CFF art. 20", CFF),
      ]),
    ]),
    ("impuestos", "Impuestos: lo que dicen las fuentes", "Taxes: what the sources say", [
      ("nota", "Esto no es asesoría fiscal ni legal. Aquí solo está lo que dicen el Banco de México, el Código Fiscal, la Ley del IVA, el SAT, el IRS y las tiendas. Tu caso lo ve tu contador.", "This is not tax or legal advice. This only repeats what Banco de México, the Federal Tax Code, the VAT Law, the SAT, the IRS and the stores say. Your case is for your accountant."),
      ("p", f"Steam trata tus pagos como regalías y la retención de Estados Unidos va de 0% a 30%. La [tabla de tratados del IRS]({IRS_T1}) (revisión de mayo de 2023) marca 10% para regalías de derechos de autor en el caso de México. La tasa que cuenta es la que te dé la entrevista fiscal de cada tienda ([impuestos de Steamworks]({D_TAX})).",
            f"Steam treats your payments as royalties and US withholding runs from 0% to 30%. The [IRS treaty table]({IRS_T1}) (May 2023 revision) lists 10% for copyright royalties in Mexico's case. The rate that counts is the one each store's tax interview gives you ([Steamworks taxes]({D_TAX}))."),
      ("p", f"La [Ley del IVA]({LIVA}) lista en su artículo 29 qué cuenta como exportación con tasa de 0%, entre ellos ciertos servicios que se aprovechan en el extranjero y el uso de bienes intangibles fuera del país. La lista es cerrada y algunos casos tienen condiciones. Si tu servicio o tu juego entra ahí, lo decide tu contador con la ley en la mano.",
            f"Article 29 of the [VAT Law]({LIVA}) lists what counts as an export at a 0% rate, including certain services used abroad and the use of intangible goods outside the country. The list is closed and some cases carry conditions. Whether your service or your game fits there is for your accountant to decide with the law in hand."),
    ]),
    ("errores", "Errores comunes", "Common mistakes", [
      ("p", "Salen de las reglas y advertencias de las propias fuentes. Todos cuestan tiempo o dinero.", "They come from the rules and warnings in the sources themselves. Each one costs time or money."),
      ("ul", [
        ("**Ir al banco a pedir una cuenta en dólares a tu nombre** cuando vives lejos de la frontera. La regla de Banxico no lo permite; pregunta mejor cómo recibes dólares en tu cuenta en pesos.", "**Going to the bank for a personal dollar account** when you live away from the border. The Banxico rule doesn't allow it; ask instead how your peso account receives dollars."),
        ("**Dar la cuenta de un familiar o una «para abono a».** Steam paga solo a una cuenta a tu nombre.", "**Giving a relative's account or a \"for further credit\" one.** Steam only pays an account in your name."),
        ("**Dejar que la comisión se coma los pagos chicos.** En Steam sube el mínimo de pago; en itch.io pide tu pago una vez al mes, como recomienda la tienda.", "**Letting fees eat small payments.** On Steam raise the payout minimum; on itch.io request your payout once a month, as the store recommends."),
        ("**Vender a 1 dólar en itch.io.** La parte fija de 30 centavos es 30% de esa venta. itch.io recomienda cobrar al menos 2 dólares.", "**Selling for 1 dollar on itch.io.** The fixed 30 cents is 30% of that sale. itch.io recommends charging at least 2 dollars."),
        ("**Dejar tu saldo en itch.io más de un año.** La tienda dice que no es un banco y puede cobrar una cuota por el dinero sin reclamar.", "**Leaving your itch.io balance for over a year.** The store says it is not a bank and may charge a fee on unclaimed money."),
        ("**Mandar el W-8BEN al IRS.** Va con quien te paga.", "**Sending the W-8BEN to the IRS.** It goes to whoever pays you."),
        ("**Facturar a un cliente de fuera sin el RFC genérico** o no guardar el estado de cuenta con los pesos que te entraron.", "**Invoicing a client abroad without the generic RFC** or not keeping the bank statement with the pesos you received."),
      ]),
    ]),
  ],
  "sig_es": "Antes de poner precio, saca cuánto te queda de cada venta después de la tienda, el procesador y tu banco. La calculadora trae la comisión como casilla: ponle la de tu caso.",
  "sig_en": "Before setting a price, work out what you keep from each sale after the store, the processor and your bank. The calculator has the fee as a field: enter yours.",
  "siguiente": [("../presupuesto.html", "Abrir la calculadora", "Open the calculator"), (G_STEAM_MX, "Publicar en Steam desde México", "Publish on Steam from Mexico"), (G_COSTO, "Cuánto cuesta hacer tu juego", "What your game costs"), ("./", "Más guías", "More guides")],
  "fuentes": [
    ("Banco de México: Circular 3/2012, texto compilado (artículo 46, quién puede tener depósitos en divisas)", "Banco de México: Circular 3/2012, consolidated text (article 46, who can hold foreign currency deposits)", BX_C3),
    ("Steamworks: preguntas frecuentes de pagos y reportes", "Steamworks: reporting and payments FAQ", D_PAY),
    ("Steamworks: preguntas frecuentes de impuestos", "Steamworks: taxes FAQ", D_TAX),
    ("itch.io: cómo aceptar pagos y cobrar", "itch.io: accepting payments and getting paid", ITCH_PAY),
    ("SAT: trámites del RFC", "SAT: RFC procedures", SAT_RFC),
    ("SAT: regla sobre RFC genérico en CFDI con residentes en el extranjero", "SAT: rule on the generic RFC in CFDI with foreign residents", SAT_XEXX),
    ("Código Fiscal de la Federación (artículo 20, tipo de cambio), Cámara de Diputados", "Federal Tax Code (article 20, exchange rate), Chamber of Deputies", CFF),
    ("Ley del Impuesto al Valor Agregado (artículo 29, exportación), Cámara de Diputados", "VAT Law (article 29, exports), Chamber of Deputies", LIVA),
    ("Banco de México: tipo de cambio", "Banco de México: exchange rate", BANXICO),
    ("IRS: formulario W-8BEN", "IRS: form W-8BEN", IRS_W8),
    ("IRS: tabla 1 de tratados fiscales (revisión de mayo de 2023)", "IRS: tax treaty table 1 (May 2023 revision)", IRS_T1),
  ],
})

# --- Guía 4 (18-dic-2026): cómo presentar tu juego a un publisher ---
RF_HOW = "https://rawfury.com/how-to-pitch-to-raw-fury/"
RF_TALK = "https://rawfury.com/talk/"
TB_HOW = "https://www.tinybuild.com/how-to-pitch-your-game"
KIN = "https://kineticgames.co.uk/publishing/pitch-to-us"
ARMOR = "https://armorgamesstudios.com/publishing"
XSEED = "https://marvelous-usa.com/pitch-us-your-game/"
JANDU = "https://www.jandusoft.com/pitchusyourgame/"
KIT_PITCH = "../kit.html#pitch"
KIT_PUB = "../kit.html#publisher"

GUIAS.append({
  "slug": "como-presentar-tu-juego-a-un-publisher",
  "publicada": "2026-12-18", "revisada": "2026-12-18",
  "title": "Cómo presentar tu juego a un publisher: qué piden y qué mandar | Jorge Suárez",
  "desc": "Qué piden seis publishers en sus propias páginas de pitch (Raw Fury, tinyBuild, Kinetic Games, Armor Games Studios, XSEED y JanduSoft): build, video, deck, presupuesto y calendario. Pasos, errores comunes y la liga oficial de cada uno.",
  "h1_es": "Cómo presentar tu juego a un publisher: qué piden y qué mandar",
  "h1_en": "How to pitch your game to a publisher: what they ask for and what to send",
  "sub_es": "Leímos las páginas de pitch de seis publishers. Esto es lo que todos piden, lo que cambia entre uno y otro y cómo armarlo desde Latinoamérica.",
  "sub_en": "We read the pitch pages of six publishers. This is what all of them ask for, what changes from one to the next and how to put it together from Latin America.",
  "nuevo_es": "Lo que piden Raw Fury, tinyBuild, Kinetic Games, Armor Games Studios, XSEED y JanduSoft en sus propias páginas, con la liga a cada formulario.",
  "nuevo_en": "What Raw Fury, tinyBuild, Kinetic Games, Armor Games Studios, XSEED and JanduSoft ask for on their own pages, with a link to each form.",
  "respuesta": [
    (f"Un publisher te pide casi siempre cuatro cosas: algo jugable, un video, un deck que diga qué es el juego y qué necesitas, y un presupuesto con calendario. Lo confirman las páginas de pitch de [Raw Fury]({RF_HOW}), [Kinetic Games]({KIN}), [Armor Games Studios]({ARMOR}) y [XSEED]({XSEED}). Se manda por el formulario o el correo que cada uno publica, en inglés, y ninguna de esas páginas cobra por recibirlo.",
     f"A publisher almost always asks for four things: something playable, a video, a deck that says what the game is and what you need, and a budget with a schedule. The pitch pages of [Raw Fury]({RF_HOW}), [Kinetic Games]({KIN}), [Armor Games Studios]({ARMOR}) and [XSEED]({XSEED}) confirm it. You send it through the form or email each one publishes, in English, and none of those pages charges to receive it."),
    (f"Lo que cambia es el detalle. Raw Fury quiere el presupuesto solo de desarrollo, en dólares. Kinetic Games solo ve juegos a 12 o 18 meses de terminarse y no acepta juegos hechos con IA generativa. tinyBuild pide que lo interesante del video salga en los primeros 5 segundos ([tinyBuild]({TB_HOW})). Por eso no se manda el mismo paquete a todos: se arma una base y se ajusta a lo que pide cada página.",
     f"What changes is the detail. Raw Fury wants a development-only budget, in US dollars. Kinetic Games only looks at games 12 to 18 months from completion and does not accept games made with generative AI. tinyBuild asks for the interesting part of the video to show up in the first 5 seconds ([tinyBuild]({TB_HOW})). That's why you don't send the same package to everyone: you build a base and adjust it to what each page asks for."),
  ],
  "secciones": [
    ("pasos", "Paso a paso", "Step by step", [
      ("pasos", [
        ("Elige a quién y lee su página de pitch completa", "Pick who to pitch and read their whole pitch page",
         [f"Antes de escribir, revisa que el publisher saque juegos como el tuyo y lee lo que pide. Cada página tiene filtros: Kinetic Games solo ve proyectos de PC y consola sin publicar ([Kinetic Games]({KIN})); XSEED pregunta a qué país se mandarían la inversión y las ganancias ([XSEED]({XSEED})); JanduSoft deja marcar si buscas publicación, porteo o marketing ([JanduSoft]({JANDU})).",
          "Si tiene formulario, usa el formulario. Raw Fury, Kinetic Games, XSEED y JanduSoft reciben por formulario; tinyBuild y Armor Games Studios, por correo."],
         [f"Before you write, check that the publisher releases games like yours and read what it asks for. Each page has filters: Kinetic Games only looks at unreleased PC and console projects ([Kinetic Games]({KIN})); XSEED asks which country investment and earnings would be sent to ([XSEED]({XSEED})); JanduSoft lets you tick whether you want publishing, porting or marketing ([JanduSoft]({JANDU})).",
          "If there is a form, use the form. Raw Fury, Kinetic Games, XSEED and JanduSoft take pitches through a form; tinyBuild and Armor Games Studios, by email."]),
        ("Prepara un build que se pueda jugar solo", "Prepare a build that can be played on its own",
         [f"Raw Fury lo dice directo: sin build no pueden jugarlo ni tomar una decisión concreta, y lo más probable es que solo lo jueguen una vez. Pide un build de PC y sugiere cinemáticas que se puedan saltar, puntos de guardado si dura más de 10 minutos, subtítulos en inglés y el esquema de controles ([Raw Fury]({RF_HOW})).",
          f"Armor Games Studios acepta el demo como archivo para compartir o como 8 llaves del juego ([Armor Games Studios]({ARMOR})). tinyBuild pide un vertical slice que alguien entienda sin que se lo expliquen y recomienda mandarlo por Dropbox ([tinyBuild]({TB_HOW}))."],
         [f"Raw Fury says it plainly: without a build they can't play it or make a concrete decision, and they will most likely play it only once. It asks for a PC build and suggests skippable cutscenes, checkpoints if it runs longer than 10 minutes, English subtitles and the control scheme ([Raw Fury]({RF_HOW})).",
          f"Armor Games Studios takes the demo as a shareable file or as 8 game keys ([Armor Games Studios]({ARMOR})). tinyBuild asks for a vertical slice someone can understand without being told how and recommends sending it through Dropbox ([tinyBuild]({TB_HOW}))."]),
        ("Graba un video que enganche desde el principio", "Record a video that hooks from the start",
         [f"Kinetic Games y XSEED piden liga a un video de gameplay y aceptan que sea oculto (unlisted) ([Kinetic Games]({KIN}), [XSEED]({XSEED})). XSEED pide además que muestre el build más reciente.",
          f"tinyBuild pide un GIF de menos de 2 MB dentro del correo y una liga directa de YouTube donde lo interesante se vea en los primeros 5 segundos ([tinyBuild]({TB_HOW}))."],
         [f"Kinetic Games and XSEED ask for a link to a gameplay video and accept an unlisted one ([Kinetic Games]({KIN}), [XSEED]({XSEED})). XSEED also asks that it show the most recent build.",
          f"tinyBuild asks for a GIF under 2 MB in the body of the email and a direct YouTube link where the interesting part shows up in the first 5 seconds ([tinyBuild]({TB_HOW}))."]),
        ("Arma el deck con lo que todos preguntan", "Build the deck around what everyone asks",
         [f"Raw Fury resume su deck en seis preguntas: qué haces, por qué, quiénes son, a dónde quieren llegar, qué necesitan y cuándo van a terminar. Seis láminas con una respuesta cada una le bastan ([Raw Fury]({RF_HOW})). Kinetic Games exige en el deck presupuesto deseado, calendario de producción, nombre del estudio, título y video ([Kinetic Games]({KIN})).",
          f"Di qué le pides al publisher: XSEED y Kinetic Games lo piden en el deck y Armor Games Studios lo pone entre lo esencial ([Armor Games Studios]({ARMOR})). Para el orden de las láminas usa el [pitch en 10 láminas del kit]({KIT_PITCH})."],
         [f"Raw Fury boils its deck down to six questions: what you're making, why, who you are, where you want to go, what you need and when you'll be done. Six slides with one answer each are enough for them ([Raw Fury]({RF_HOW})). Kinetic Games requires the deck to include the desired budget, production schedule, studio name, title and video ([Kinetic Games]({KIN})).",
          f"Say what you want from the publisher: XSEED and Kinetic Games ask for it in the deck and Armor Games Studios lists it as essential ([Armor Games Studios]({ARMOR})). For the slide order use the [10-slide pitch in the kit]({KIT_PITCH})."]),
        ("Saca el presupuesto de desarrollo", "Work out the development budget",
         [f"Raw Fury pide solo el costo de desarrollo de un build de PC, en dólares, sin marketing ni porteos: lo que gastas al mes multiplicado por los meses que te faltan. El marketing y los servicios externos los calculan con ellos después ([Raw Fury]({RF_HOW})).",
          f"Para sacar ese número usa la [calculadora de presupuesto](../presupuesto.html). Si cobras o gastas en pesos, pásalo a dólares y di qué tipo de cambio usaste."],
         [f"Raw Fury asks only for the development cost of one PC build, in US dollars, without marketing or ports: what you spend per month times the months you have left. Marketing and external services are worked out with them later ([Raw Fury]({RF_HOW})).",
          f"To get that number use the [budget calculator](../presupuesto.html). If you earn or spend in pesos, convert to dollars and say which exchange rate you used."]),
        ("Mándalo corto y a una sola puerta", "Send it short and through one door",
         [f"tinyBuild pide correos cortos: frase de una línea, GIF, liga al video, viñetas con motor, plataforma y qué necesitas, y el build ([tinyBuild]({TB_HOW})). Ese mismo esqueleto está listo para copiar en el [correo a un publisher del kit]({KIT_PUB}).",
          "Todo en inglés. Ninguna de las seis páginas publica en cuánto tiempo contesta, así que no cuentes con una fecha de respuesta para planear tu calendario."],
         [f"tinyBuild asks for short emails: a one-line hook, a GIF, the video link, bullet points with engine, platform and what you need, and the build ([tinyBuild]({TB_HOW})). That same skeleton is ready to copy in the [publisher email in the kit]({KIT_PUB}).",
          "Everything in English. None of the six pages publishes how long it takes to reply, so don't count on a response date when planning your schedule."]),
      ]),
    ]),
    ("piden", "Qué pide cada publisher, según su página", "What each publisher asks for, per its page", [
      ("datos", [
        ("Raw Fury", "Raw Fury", "Formulario. Build de PC, deck con las seis preguntas, ventana de lanzamiento, presupuesto de desarrollo en dólares y video, capturas o GIFs.", "Form. PC build, deck with the six questions, launch window, development budget in US dollars and video, screenshots or GIFs.", "Raw Fury", RF_TALK),
        ("tinyBuild", "tinyBuild", "Correo a pitches@tinybuild.com. Frase corta, GIF de menos de 2 MB, video de YouTube, viñetas con lo que necesitas y build.", "Email to pitches@tinybuild.com. Short hook, GIF under 2 MB, YouTube video, bullet points with what you need, and a build.", "tinyBuild", TB_HOW),
        ("Kinetic Games", "Kinetic Games", "Formulario. PC y consola, sin publicar, a 12 o 18 meses de terminar. Deck con presupuesto y calendario; demo opcional. No acepta blockchain, web3 ni juegos hechos con IA generativa.", "Form. PC and console, unreleased, 12 to 18 months from completion. Deck with budget and schedule; demo optional. No blockchain, web3 or generative AI games.", "Kinetic Games", KIN),
        ("Armor Games Studios", "Armor Games Studios", "Correo. Esencial: resumen, qué buscas de ellos, video, arte y demo (archivo u 8 llaves). Deseable: equipo, plataformas, calendario y presupuesto.", "Email. Essential: summary, what you want from them, footage, art and a demo (file or 8 keys). Nice to have: team, platforms, schedule and budget.", "Armor Games", ARMOR),
        ("XSEED (Marvelous USA)", "XSEED (Marvelous USA)", "Formulario. Pitch corto, video del build más reciente y deck con hoja de ruta financiera, qué quieres del publisher y demo.", "Form. Quick pitch, video of the latest build and a deck with financial roadmap, what you want from the publisher and a demo.", "XSEED", XSEED),
        ("JanduSoft", "JanduSoft", "Formulario. Explicación del juego, calendario, cuánto necesitas, arte, capturas, GIFs y tráiler, todo en una liga de Google Drive.", "Form. Game explanation, timeline, how much you need, art, screenshots, GIFs and a trailer, all in one Google Drive link.", "JanduSoft", JANDU),
        ("Costo de mandar un pitch", "Cost of sending a pitch", "Ninguna de las seis páginas menciona un cobro.", "None of the six pages mentions a fee.", "Raw Fury", RF_TALK),
        ("Tiempo de respuesta", "Response time", "Ninguna de las seis páginas publica un plazo.", "None of the six pages publishes a timeframe.", "Armor Games", ARMOR),
      ]),
    ]),
    ("errores", "Errores comunes", "Common mistakes", [
      ("p", "Salen de lo que estas mismas páginas piden o advierten.", "They come from what these same pages ask for or warn about."),
      ("ul", [
        ("**Mandar solo la idea.** Sin algo jugable, Raw Fury dice que no puede tomar una decisión.", "**Sending just the idea.** Without something playable, Raw Fury says it can't make a decision."),
        ("**Un build con intro larga que no se salta** o sin subtítulos en inglés. Puede que lo jueguen una sola vez.", "**A build with a long intro you can't skip** or without English subtitles. They may play it only once."),
        ("**Meter marketing y porteos en el presupuesto** cuando el publisher pide solo desarrollo.", "**Putting marketing and ports in the budget** when the publisher asks for development only."),
        ("**Un video que tarda en arrancar.** tinyBuild pide lo interesante en los primeros 5 segundos.", "**A video that takes a while to start.** tinyBuild wants the interesting part in the first 5 seconds."),
        ("**Un correo largo.** tinyBuild pide frases cortas y viñetas.", "**A long email.** tinyBuild asks for short sentences and bullet points."),
        ("**No decir qué necesitas:** dinero, marketing, porteo o todo junto. Tres de las seis páginas lo piden explícito.", "**Not saying what you need:** money, marketing, porting or all of it. Three of the six pages ask for it explicitly."),
        ("**Mandar a quien no encaja:** un juego ya lanzado o hecho con IA generativa a Kinetic Games, por ejemplo.", "**Pitching someone who isn't a fit:** a released game, or one made with generative AI, to Kinetic Games, for example."),
      ]),
      ("nota", "Si un publisher te ofrece contrato, léelo con un abogado antes de firmar. Esto no es asesoría legal.", "If a publisher offers you a contract, read it with a lawyer before signing. This is not legal advice."),
    ]),
  ],
  "sig_es": "Arma el paquete con las plantillas del kit: el pitch en 10 láminas y el correo listo para copiar. Si te falta dinero para llegar al build, revisa los fondos abiertos.",
  "sig_en": "Put the package together with the kit templates: the 10-slide pitch and the ready-to-copy email. If you need money to reach the build, check the open funds.",
  "siguiente": [(KIT_PITCH, "Abrir el pitch del kit", "Open the kit pitch"), (KIT_PUB, "Correo a un publisher", "Email to a publisher"), ("../convocatorias.html", "Fondos y convocatorias", "Funds and open calls"), ("./", "Más guías", "More guides")],
  "fuentes": [
    ("Raw Fury: cómo hacerle un pitch a Raw Fury", "Raw Fury: how to pitch to Raw Fury", RF_HOW),
    ("Raw Fury: contacto y requisitos del formulario de pitch", "Raw Fury: contact and pitch form requirements", RF_TALK),
    ("tinyBuild: cómo presentar tu juego", "tinyBuild: how to pitch your game", TB_HOW),
    ("Kinetic Games: Pitch to Us", "Kinetic Games: Pitch to Us", KIN),
    ("Armor Games Studios: publicación y pitch", "Armor Games Studios: publishing and pitch", ARMOR),
    ("XSEED Games (Marvelous USA): Pitch Us Your Game", "XSEED Games (Marvelous USA): Pitch Us Your Game", XSEED),
    ("JanduSoft: Pitch us your game", "JanduSoft: Pitch us your game", JANDU),
  ],
})


# --- Guía 5: primer trabajo en videojuegos desde Latinoamérica ---
RIOT_PAS = "https://www.riotgames.com/es-419/student-internships"
RIOT_TIPS = "https://www.riotgames.com/en/news/art-portfolio-tips-internships-study-guide-riot-vol-3"
RIOT_PORT = "https://www.riotgames.com/en/portfolio-and-reel-suggestions"
RIOT_INT = "https://www.riotgames.com/en/work-with-us/interviewing-at-riot"
MASSIVE = "https://www.massive.se/blog/news/massive/how-to-get-into-the-games-industry-your-top-questions-answered/"
AUROCH = "https://aurochdigital.com/blog/2020/2/28/how-to-get-a-job-in-video-games"
WILD_INT = "https://careers.wildlifestudios.com/internship/"
WILD_FAKE = "https://wildlifestudios.com/careers/fake-recruitment-alert/"
ETERMAX = "https://www.etermax.com/careers"
HITM = "https://hitmarker.net/career-advice/how-to-get-a-job-in-the-video-game-industry-in-2024"
RGJ = "https://remotegamejobs.com/"
ITCH_JAMS = "https://itch.io/jams"
JCF_ROP = "https://sidof.segob.gob.mx/notas/docFuente/5777674"
JCF = "https://jovenesconstruyendoelfuturo.stps.gob.mx/"

GUIAS.append({
  "slug": "primer-trabajo-en-videojuegos-latinoamerica",
  "publicada": "2026-12-31", "revisada": "2026-12-31",
  "title": "Cómo conseguir tu primer trabajo en videojuegos desde Latinoamérica | Jorge Suárez",
  "desc": "Qué piden los estudios a quien empieza, según sus propias páginas de empleo: portafolio, game jams, entrevistas y pasantías en México y Brasil. Pasos, errores comunes y cómo reconocer una oferta falsa.",
  "h1_es": "Cómo conseguir tu primer trabajo en videojuegos desde Latinoamérica",
  "h1_en": "How to get your first job in video games from Latin America",
  "sub_es": "Leímos lo que Riot Games, Massive, Auroch Digital, Wildlife y etermax publican para quien quiere entrar. Aquí está junto, con lo que cambia si vives en Latinoamérica.",
  "sub_en": "We read what Riot Games, Massive, Auroch Digital, Wildlife and etermax publish for people who want in. Here it is in one place, with what changes if you live in Latin America.",
  "nuevo_es": "Qué revisan los estudios en un portafolio, dónde hay pasantías en México y Brasil, qué filtro aplicar a las vacantes remotas y cómo reconocer una oferta falsa.",
  "nuevo_en": "What studios check in a portfolio, where the internships in Mexico and Brazil are, how to filter remote openings and how to spot a fake offer.",
  "respuesta": [
    (f"Elige un solo puesto, junta pocas piezas terminadas que demuestren que lo sabes hacer y postúlate a vacantes que acepten gente de tu país. Massive, el estudio de Ubisoft en Suecia, dice que para puestos junior y de pasante busca sobre todo potencial y pasión, y recomienda incluir proyectos personales ([Massive]({MASSIVE})). Riot Games acepta en el portafolio trabajos de escuela, proyectos propios, game jams y hasta fan art ([Riot Games]({RIOT_TIPS})).",
     f"Pick one role, gather a few finished pieces that prove you can do it and apply to openings that take people from your country. Massive, Ubisoft's studio in Sweden, says that for junior and intern positions it mainly looks for potential and passion, and it recommends including hobby projects ([Massive]({MASSIVE})). Riot Games accepts coursework, passion projects, game jams and even fan art in a portfolio ([Riot Games]({RIOT_TIPS}))."),
    (f"Desde Latinoamérica el filtro que más pesa es dónde te pueden contratar. Riot publica pasantías en Ciudad de México y São Paulo, todas pagadas ([Riot Games]({RIOT_PAS})). Wildlife tiene las suyas en São Paulo y pide inglés avanzado ([Wildlife]({WILD_INT})). En las vacantes remotas, revisa la región y el horario antes de escribir una sola línea de tu carta.",
     f"From Latin America, the filter that weighs the most is where they can hire you. Riot posts internships in Mexico City and São Paulo, all of them paid ([Riot Games]({RIOT_PAS})). Wildlife runs its own in São Paulo and requires advanced English ([Wildlife]({WILD_INT})). For remote openings, check the region and time zone before you write a single line of your cover letter."),
  ],
  "secciones": [
    ("pasos", "Paso a paso", "Step by step", [
      ("pasos", [
        ("Elige un puesto, uno solo", "Pick one role, just one",
         [f"Programación, arte, diseño, audio, producción, QA y marketing son trabajos distintos y cada uno pide pruebas distintas. Massive lo dice sin rodeos: busca especialistas, no generalistas ([Massive]({MASSIVE})).",
          f"Si no sabes cuál es el tuyo, entra a una game jam y prueba un papel diferente en cada una. Es de los primeros consejos de Auroch Digital, y sales con un juego para enseñar ([Auroch Digital]({AUROCH})). El calendario de jams de itch.io es público ([itch.io]({ITCH_JAMS}))."],
         [f"Programming, art, design, audio, production, QA and marketing are different jobs, and each one asks for different proof. Massive says it plainly: it looks for specialists, not generalists ([Massive]({MASSIVE})).",
          f"If you don't know which one is yours, join a game jam and try a different role in each. It's one of Auroch Digital's first tips, and you walk away with a game to show ([Auroch Digital]({AUROCH})). The itch.io jam calendar is public ([itch.io]({ITCH_JAMS}))."]),
        ("Lee diez vacantes antes de armar nada", "Read ten openings before you build anything",
         [f"Busca diez vacantes junior de ese puesto y apunta lo que se repite: motor, lenguaje, programas, idioma. Eso es lo que tu portafolio tiene que demostrar. En programación de gameplay, por ejemplo, lo primero que Massive revisa es que sepas C++ ([Massive]({MASSIVE})). Diez es un número nuestro, para que alcances a ver el patrón.",
          "Si algo sale en casi todas y no lo sabes, ya tienes tema para tu siguiente proyecto."],
         [f"Look up ten junior openings for that role and write down what repeats: engine, language, software, spoken language. That's what your portfolio has to prove. In gameplay programming, for example, the first thing Massive checks is that you know C++ ([Massive]({MASSIVE})). Ten is our number, so you get to see the pattern.",
          "If something shows up in almost all of them and you don't know it, that's the topic of your next project."]),
        ("Arma un portafolio corto y que abra", "Build a short portfolio that opens",
         [f"Pocas piezas y las mejores hasta arriba. Riot prefiere un portafolio en línea, sin contraseña salvo que haya trabajo bajo NDA, y un reel de alrededor de un minuto si haces animación, VFX o rigging ([Riot Games]({RIOT_PORT})). También aclara que no necesitas gastar una fortuna en alojarlo ([Riot Games]({RIOT_TIPS})).",
          f"Enseña el proceso: bocetos, pruebas, decisiones. En proyectos de equipo, escribe qué hiciste tú. Massive lo pide de forma expresa ([Massive]({MASSIVE})).",
          "Abre tus ligas desde otro celular, sin tu sesión iniciada. Si te pide permiso, a quien recluta también."],
         [f"A few pieces, the best ones at the top. Riot prefers an online portfolio, with no password unless there's work under NDA, and a reel of around one minute if you do animation, VFX or rigging ([Riot Games]({RIOT_PORT})). It also says you don't need to spend a fortune on hosting it ([Riot Games]({RIOT_TIPS})).",
          f"Show the process: sketches, tests, decisions. On team projects, write down what you did. Massive asks for this explicitly ([Massive]({MASSIVE})).",
          "Open your links from another phone, logged out. If it asks you for permission, it will ask the recruiter too."]),
        ("Busca donde sí te pueden contratar", "Look where they can hire you",
         [f"Empieza por los estudios con oficina en la región. Riot publica pasantías en Ciudad de México y São Paulo de forma continua ([Riot Games]({RIOT_PAS})). etermax recibe CV en su página y en jobs@etermax.com, y lista Argentina, Uruguay, México y Brasil entre sus ubicaciones ([etermax]({ETERMAX})). En nuestra [base de estudios](../database.html) hay más para revisar uno por uno.",
          f"Para trabajo remoto, Remote Game Jobs marca la región y la zona horaria de cada vacante y tiene filtro para nivel de entrada ([Remote Game Jobs]({RGJ})). «Remoto» no quiere decir desde cualquier país: Riot espera que la mayoría de su gente viva en el mismo país que su oficina ([Riot Games]({RIOT_INT})) y Massive pide trabajar en su estudio de Malmö ([Massive]({MASSIVE}))."],
         [f"Start with studios that have an office in the region. Riot posts internships in Mexico City and São Paulo on a rolling basis ([Riot Games]({RIOT_PAS})). etermax takes CVs on its page and at jobs@etermax.com, and lists Argentina, Uruguay, Mexico and Brazil among its locations ([etermax]({ETERMAX})). Our [studio database](../database.html) has more to go through one by one.",
          f"For remote work, Remote Game Jobs shows the region and time zone of each opening and has an entry-level filter ([Remote Game Jobs]({RGJ})). \"Remote\" doesn't mean from any country: Riot expects most of its people to live in the same country as their office ([Riot Games]({RIOT_INT})) and Massive requires working at its Malmö studio ([Massive]({MASSIVE}))."]),
        ("Mándale a cada estudio su propia solicitud", "Send each studio its own application",
         [f"Pon la liga del portafolio hasta arriba y explica con las palabras de la vacante por qué encajas. Massive recomienda usar el anuncio como guía y releerlo antes de enviar, para que no falte ningún documento ([Massive]({MASSIVE})).",
          f"Riot avisa que postularte a todas las vacantes que encuentres no es buena señal, y que después de enviar ya no puedes corregir ([Riot Games]({RIOT_INT})). Para el currículum, usa nuestra página del [CV](../guides/cv.html)."],
         [f"Put your portfolio link at the very top and explain why you fit using the words in the opening. Massive recommends using the ad as support and reading it once more before you send, so no document is missing ([Massive]({MASSIVE})).",
          f"Riot warns that applying to every opening you find is not a good sign, and that you can't edit an application once it's sent ([Riot Games]({RIOT_INT})). For your résumé, use our [CV page](../guides/cv.html)."]),
        ("Prepara la entrevista y la prueba", "Prepare for the interview and the test",
         [f"En Riot, algunos puestos de arte, diseño, escritura e ingeniería llevan una prueba para hacer en casa. Para contestar, sugieren contar la situación, qué hiciste y qué resultó ([Riot Games]({RIOT_INT})). Wildlife hace al menos tres etapas con sus pasantes: reclutamiento, parte técnica y la persona que lidera el equipo ([Wildlife]({WILD_INT})).",
          f"Juega algo del estudio antes de hablar con ellos. Auroch Digital lo pone entre sus consejos: si quieres que se interesen en ti, interésate en ellos ([Auroch Digital]({AUROCH})). Si te dicen que no, Riot permite volver a postularte cuando hayas avanzado."],
         [f"At Riot, some art, design, writing and engineering roles include a take-home test. For your answers, they suggest covering the situation, what you did and how it turned out ([Riot Games]({RIOT_INT})). Wildlife runs at least three stages with its interns: recruiter, technical and the person who leads the team ([Wildlife]({WILD_INT})).",
          f"Play something by the studio before you talk to them. Auroch Digital lists it among its tips: if you want them to take an interest in you, take an interest in them ([Auroch Digital]({AUROCH})). If they say no, Riot lets you apply again once you've leveled up."]),
      ]),
    ]),
    ("puertas", "Puertas de entrada, con sus condiciones", "Ways in, with their conditions", [
      ("datos", [
        ("Pasantías de Riot Games", "Riot Games internships", "Ciudad de México y São Paulo, entre otras sedes. Pagadas. Se publican todo el año y la duración depende del puesto.", "Mexico City and São Paulo, among other offices. Paid. Posted year-round, and the length depends on the role.", "Riot Games", RIOT_PAS),
        ("Pasantía regular de Wildlife", "Wildlife regular internship", "Híbrida en São Paulo, 30 horas a la semana. Para universitarios que se gradúan este año o el siguiente, con al menos 6 meses disponibles e inglés avanzado. Las solicitudes abren en el segundo semestre del año anterior.", "Hybrid in São Paulo, 30 hours a week. For undergraduates finishing this year or the next, with at least 6 months available and advanced English. Applications open in the second half of the year before.", "Wildlife", WILD_INT),
        ("Pasantía de vacaciones de Wildlife", "Wildlife break internship", "8 semanas, presencial en São Paulo. Una edición en verano y otra en invierno.", "8 weeks, on site in São Paulo. One edition in summer and one in winter.", "Wildlife", WILD_INT),
        ("QA, probar juegos", "QA, testing games", "Hitmarker, bolsa de trabajo del sector, la describe como una entrada muy común: en nivel junior suele pedir mente analítica e interés por el juego.", "Hitmarker, an industry job board, describes it as a very common way in: at junior level it usually asks for an analytical mindset and interest in the game.", "Hitmarker", HITM),
        ("Jóvenes Construyendo el Futuro (México)", "Jóvenes Construyendo el Futuro (Mexico)", "Capacitación de hasta 12 meses para personas de 18 a 29 años que no estudian ni trabajan, con apoyo de $9,582.47 pesos al mes según las reglas publicadas el 31 de diciembre de 2025. El registro es gratuito.", "Training for up to 12 months for people aged 18 to 29 who are neither studying nor working, with a monthly grant of 9,582.47 Mexican pesos under the rules published on December 31, 2025. Registration is free.", "Diario Oficial", JCF_ROP),
      ]),
      ("nota", f"El monto y las reglas de Jóvenes Construyendo el Futuro pueden cambiar en 2027. Antes de contar con eso, revisa en la [plataforma oficial]({JCF}) si el registro está abierto y si hay un estudio inscrito como centro de trabajo cerca de ti. No verificamos cuáles participan. Esto no es asesoría fiscal ni legal.",
               f"The amount and rules of Jóvenes Construyendo el Futuro may change in 2027. Before you count on it, check on the [official platform]({JCF}) whether registration is open and whether a studio near you is listed as a workplace. We did not verify which ones take part. This is not tax or legal advice."),
      ("p", "No ponemos sueldos: no encontramos una fuente pública, con fecha y método, para puestos junior en la región. Tampoco hay un plazo confiable de cuánto tarda en salir el primer trabajo.",
            "We don't list salaries: we found no public source, with a date and a method, for junior roles in the region. There's no reliable figure for how long a first job takes to land either."),
    ]),
    ("falsas", "Cómo reconocer una oferta falsa", "How to spot a fake offer", [
      ("p", f"Hay gente que se hace pasar por reclutadores de estudios en LinkedIn, Telegram y correo. Wildlife publicó un aviso con las señales ([Wildlife]({WILD_FAKE})):",
            f"Some people pose as studio recruiters on LinkedIn, Telegram and email. Wildlife published a notice with the signs ([Wildlife]({WILD_FAKE})):"),
      ("ul", [
        ("**Te piden dinero** para visa, impuestos o viaje. Wildlife dice que nunca lo pide.", "**They ask you for money** for a visa, taxes or travel. Wildlife says it never does."),
        ("**Te piden datos del banco, tarjeta o pasaporte** durante el proceso.", "**They ask for bank, card or passport details** during the process."),
        ("**El correo no viene del dominio del estudio.** Compáralo con el de su página oficial, letra por letra.", "**The email doesn't come from the studio's domain.** Compare it with the one on its official site, letter by letter."),
      ]),
      ("p", "Si dudas, no contestes ese mensaje. Entra tú a la página de empleo del estudio y busca la vacante ahí.", "If in doubt, don't reply to that message. Go to the studio's careers page yourself and look for the opening there."),
    ]),
    ("errores", "Errores comunes", "Common mistakes", [
      ("ul", [
        ("**Enseñar todo lo que has hecho.** Riot prefiere unas cuantas piezas buenas.", "**Showing everything you've ever made.** Riot prefers a few good pieces."),
        ("**Ligas rotas o con permiso.** Massive y Riot piden revisar que el portafolio abra.", "**Broken or locked links.** Massive and Riot both ask you to check that the portfolio opens."),
        ("**No decir qué hiciste tú** en un proyecto de equipo.", "**Not saying what you did** on a team project."),
        ("**El mismo correo para todos.** Auroch Digital pide no mandar mensajes genéricos.", "**The same email for everyone.** Auroch Digital asks you not to send generic messages."),
        ("**Ignorar la región de la vacante** y enterarte al final de que no contratan en tu país.", "**Ignoring the region of the opening** and finding out at the end that they don't hire in your country."),
        ("**Dejar el inglés para después.** Wildlife lo exige avanzado hasta para pasantes.", "**Leaving English for later.** Wildlife requires it at an advanced level even for interns."),
      ]),
    ]),
  ],
  "sig_es": "Si todavía no tienes una pieza terminada, empieza por ahí: busca una jam con fecha cercana y saca un juego chico. Si ya la tienes, arma tu CV y revisa qué estudios hay en tu país.",
  "sig_en": "If you don't have a finished piece yet, start there: find a jam coming up soon and ship a small game. If you already do, put your CV together and see which studios are in your country.",
  "siguiente": [("../convocatorias.html", "Ver jams y convocatorias", "See jams and open calls"), ("../database.html", "Estudios de la región", "Studios in the region"), ("../guides/cv.html", "Tu CV para videojuegos", "Your games CV"), ("./", "Más guías", "More guides")],
  "fuentes": [
    ("Riot Games: programas para talentos emergentes", "Riot Games: early talent programs (in Spanish)", RIOT_PAS),
    ("Riot Games: consejos de portafolio, guía de pasantías vol. 3", "Riot Games: portfolio tips, internship study guide vol. 3", RIOT_TIPS),
    ("Riot Games: sugerencias de portafolio y reel", "Riot Games: portfolio and reel suggestions", RIOT_PORT),
    ("Riot Games: proceso de entrevistas y preguntas frecuentes", "Riot Games: interview process and FAQ", RIOT_INT),
    ("Massive Entertainment (Ubisoft): cómo entrar a la industria", "Massive Entertainment (Ubisoft): how to get into the games industry", MASSIVE),
    ("Auroch Digital: cómo conseguir trabajo en videojuegos", "Auroch Digital: how to get a job in video games", AUROCH),
    ("Wildlife Studios: pasantías", "Wildlife Studios: internships", WILD_INT),
    ("Wildlife Studios: aviso de reclutamiento falso", "Wildlife Studios: fake recruitment alert", WILD_FAKE),
    ("etermax: empleo", "etermax: careers", ETERMAX),
    ("Hitmarker: cómo conseguir trabajo en la industria", "Hitmarker: how to get a job in the industry", HITM),
    ("Remote Game Jobs: vacantes remotas", "Remote Game Jobs: remote openings", RGJ),
    ("itch.io: calendario de game jams", "itch.io: game jam calendar", ITCH_JAMS),
    ("Reglas de Operación de Jóvenes Construyendo el Futuro, DOF, 31 de diciembre de 2025", "Jóvenes Construyendo el Futuro operating rules, DOF, December 31, 2025 (in Spanish)", JCF_ROP),
    ("Jóvenes Construyendo el Futuro: plataforma oficial", "Jóvenes Construyendo el Futuro: official platform (in Spanish)", JCF),
  ],
})
