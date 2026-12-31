"""Radar de la industria (industria.html). Reescritura del 4-dic-2026: antes era «Pulso MX», armado sobre la estructura de otra fuente.
Aquí va qué informes existen, de quién, de qué fecha, cómo se hicieron y qué dicen, con liga a cada uno. No se repiten sus tablas.
build.py arma la página con cuerpo() y ld(). Reglas de contenido: tools/revamp/GUIAS-COLA.md.
Cada informe: abrir la fuente el día de la revisión; lo que no se pudo leer va en NO_LEIDOS, sin cifras."""
import json, html
from guias import md, bi, t, attr, fecha_larga, BOLETIN, BASE, PERSON

REVISADA = "2026-12-04"
PUBLICADA = "2026-12-04"
TITLE = "Industria de videojuegos en México y Latinoamérica: qué informes hay y qué dicen | Jorge Suárez"
DESC = ("Radar de la industria de videojuegos: 20 informes sobre México, Latinoamérica y el mundo, con quién los hizo, "
        "de qué fecha son, cómo se midieron, qué dicen y la liga a cada uno. Revisados el 4 de diciembre de 2026.")
H1 = ("Radar de la industria: qué informes hay y qué dicen", "Industry radar: which reports exist and what they say")
SUB = ("Veinte informes sobre hacer y vender videojuegos en México, Latinoamérica y el mundo. De cada uno: quién lo hizo, de qué fecha es, cómo se midió, qué dice y dónde leerlo.",
       "Twenty reports on making and selling games in Mexico, Latin America and the world. For each one: who made it, its date, how it was measured, what it says and where to read it.")

ALCANCES = [("mx", "México", "Mexico"), ("latam", "Latinoamérica", "Latin America"), ("es", "España", "Spain"), ("global", "Global", "Global")]
TEMAS = [("hacer", "Quién hace juegos", "Who makes games"), ("jugar", "Jugadores y mercado", "Players and market"),
         ("trabajo", "Trabajo", "Work"), ("dinero", "Tiendas e inversión", "Stores and investment")]

RESPUESTA = [
    ("No hay una cifra oficial de cuánta gente hace videojuegos en México ni en Latinoamérica. Lo dice el propio BID en su nota técnica de 2025: la estadística oficial sobre el sector es muy limitada y no separa ingresos ni empleo. Lo que sí hay son informes de asociaciones, universidades, empresas y consultoras, y cada uno cuenta algo distinto con un método distinto.",
     "There is no official figure for how many people make games in Mexico or Latin America. The IDB says so itself in its 2025 technical note: official statistics on the sector are very limited and do not break out revenue or jobs. What does exist are reports from associations, universities, companies and consultancies, and each one counts something different with a different method."),
    ("Si solo vas a leer tres: para México, el diagnóstico de Motor de Juegos (febrero de 2026); para la región, la nota técnica del BID (septiembre de 2025); para decidir qué juego hacer y en qué plataforma, la encuesta de GDC de noviembre de 2026. Abajo están los veinte que abrimos el 4 de diciembre de 2026, con lo que dice cada uno y con sus límites.",
     "If you only read three: for Mexico, the Motor de Juegos assessment (February 2026); for the region, the IDB technical note (September 2025); to decide what game to make and for which platform, the GDC survey from November 2026. Below are the twenty we opened on December 4, 2026, with what each one says and where it falls short."),
]

# (id, alcance, tema, título original, quién ES, quién EN, fecha ES, fecha EN, mide ES/EN, método ES/EN, [(dice ES, dice EN)], ojo ES/EN, acceso ES/EN, liga, etiqueta de liga)
INFORMES = [
  dict(id="motor-de-juegos", alcance="mx", tema="hacer",
       titulo="Diagnóstico de la Industria Mexicana de Desarrollo de Videojuegos 2024-2025",
       quien=("Motor de Juegos (Gonzalo «Phill» Sánchez, BigMiniMentor)", "Motor de Juegos (Gonzalo \"Phill\" Sánchez, BigMiniMentor)"),
       fecha=("1 de febrero de 2026", "February 1, 2026"),
       mide=("Empresas, empleo, condiciones de trabajo y escena independiente de desarrollo en México, 2024 y 2025.", "Companies, jobs, working conditions and the independent development scene in Mexico, 2024 and 2025."),
       metodo=("Encuesta en línea entre junio y octubre de 2025 con 292 participantes (134 empleados, 82 independientes, 67 entusiastas y 9 empresarios). El conteo de empresas y empleos sale de LinkedIn y de los sitios de los estudios.", "Online survey between June and October 2025 with 292 participants (134 employees, 82 independents, 67 enthusiasts and 9 business owners). The company and job counts come from LinkedIn and the studios' own sites."),
       dice=[("Identifica 222 entidades que desarrollan juegos digitales, 154 de ellas constituidas como empresa, y unos 3,765 empleos directos.", "It identifies 222 entities developing digital games, 154 of them incorporated companies, and about 3,765 direct jobs."),
             ("Las empresas de servicios son el 24% de las entidades y concentran el 79% de los empleos.", "Service companies are 24% of the entities and hold 79% of the jobs."),
             ("Entre 2016 y 2025 cuenta 136 juegos mexicanos en Steam, con ingresos estimados de 3.95 millones de dólares.", "Between 2016 and 2025 it counts 136 Mexican games on Steam, with estimated revenue of 3.95 million dollars."),
             ("En la escena independiente, 75% se financia con recursos propios. Motores: Unity 40%, Unreal 27%, Godot 10%.", "In the independent scene, 75% is self-funded. Engines: Unity 40%, Unreal 27%, Godot 10%.")],
       ojo=("Las cantidades son aproximadas y lo dice la fuente. Solo 9 empresarios contestaron. Los ingresos de Steam son una estimación a partir de reseñas.", "The numbers are approximate and the source says so. Only 9 business owners answered. Steam revenue is an estimate based on review counts."),
       acceso=("Libre, en páginas web (sin PDF). Español.", "Free, as web pages (no PDF). Spanish."),
       url="https://www.motordejuegos.com/diagn%C3%B3stico-2024-2025", fuente="motordejuegos.com"),
  dict(id="the-ciu", alcance="mx", tema="jugar",
       titulo="Mercado de Videojuegos en 2026: Evolución, Retos Estructurales y Riesgos Fiscales",
       quien=("The Competitive Intelligence Unit (Alberto Piedras)", "The Competitive Intelligence Unit (Alberto Piedras)"),
       fecha=("7 de septiembre de 2026", "September 7, 2026"),
       mide=("Jugadores y gasto en videojuegos en México al cierre de 2025, con proyección a 2026.", "Players and spending on games in Mexico at the end of 2025, with a 2026 projection."),
       metodo=("Nota de análisis. No trae ficha técnica ni tamaño de muestra.", "Analysis note. It carries no methodology sheet or sample size."),
       dice=[("Al cierre de 2025 cuenta 73.8 millones de jugadores, 61.4% de la población de 6 años o más.", "At the end of 2025 it counts 73.8 million players, 61.4% of the population aged 6 and over."),
             ("Ingresos del mercado en 2025: 42,362 millones de pesos.", "Market revenue in 2025: 42,362 million pesos."),
             ("Para el cierre de 2026 proyecta 76.2 millones de jugadores y 43,590 millones de pesos.", "For the end of 2026 it projects 76.2 million players and 43,590 million pesos.")],
       ojo=("Mide lo que la gente gasta en jugar, no lo que facturan los estudios mexicanos. Las cifras de 2026 son proyección.", "It measures what people spend on playing, not what Mexican studios bill. The 2026 figures are a projection."),
       acceso=("Libre. Español.", "Free. Spanish."),
       url="https://www.theciu.com/publicaciones-2/2026/9/7/mercado-de-videojuegos-en-2026-evolucin-retos-estructurales-y-riesgos-fiscales", fuente="theciu.com"),
  dict(id="endeavor", lang="en", alcance="mx", tema="jugar",
       titulo="Gaming (Data Unit Report)",
       quien=("Endeavor México, con Santander", "Endeavor Mexico, with Santander"),
       fecha=("2 de abril de 2025", "April 2, 2025"),
       mide=("El mercado de videojuegos en México como oportunidad para emprender e invertir.", "Mexico's games market as an opportunity for founders and investors."),
       metodo=("La página no explica el método.", "The page does not explain the method."),
       dice=[("Habla de 2,300 millones de dólares en ingresos anuales y de más de 76 millones de jugadores activos en México.", "It cites 2,300 million dollars in annual revenue and more than 76 million active players in Mexico.")],
       ojo=("Solo leímos la página de Endeavor. El documento completo está en un visor aparte que no pudimos abrir, así que lo que diga de estudios y empleos no está revisado aquí.", "We only read Endeavor's page. The full document sits in a separate viewer we could not open, so whatever it says about studios and jobs is not checked here."),
       acceso=("Página libre. Español.", "Free page. Spanish."),
       url="https://mexico.endeavor.org/gaming/", fuente="mexico.endeavor.org"),
  dict(id="bid", alcance="latam", tema="hacer",
       titulo="Reconfiguración de las cadenas de valor: impactos, oportunidades, amenazas y estrategias para América Latina y el Caribe en el sector de videojuegos",
       quien=("Banco Interamericano de Desarrollo (Romina Gayá y Juliana Barrero Castellanos), nota técnica IDB-TN-3204", "Inter-American Development Bank (Romina Gayá and Juliana Barrero Castellanos), technical note IDB-TN-3204"),
       fecha=("Septiembre de 2025", "September 2025"),
       mide=("La cadena de valor de los videojuegos en la región, con énfasis en nueve países: Argentina, Brasil, Chile, Colombia, Costa Rica, México, Paraguay, Perú y Uruguay.", "The games value chain in the region, focused on nine countries: Argentina, Brazil, Chile, Colombia, Costa Rica, Mexico, Paraguay, Peru and Uruguay."),
       metodo=("Fuentes públicas, más de 60 entrevistas y una encuesta en línea con 28 respuestas completas.", "Public sources, more than 60 interviews and an online survey with 28 complete responses."),
       dice=[("América Latina y el Caribe tiene más del 10% de los jugadores del mundo y alrededor del 5% de los ingresos.", "Latin America and the Caribbean has more than 10% of the world's players and about 5% of the revenue."),
             ("Para México estima más de 220 estudios, contando unipersonales e informales.", "For Mexico it estimates more than 220 studios, counting one-person and informal ones."),
             ("Señala que la estadística oficial del sector es muy limitada en casi todos los países.", "It notes that official statistics on the sector are very limited in almost every country.")],
       ojo=("La propia nota avisa que su encuesta no es representativa. Sirve por el análisis país por país y las entrevistas.", "The note itself warns its survey is not representative. Its value is the country-by-country analysis and the interviews."),
       acceso=("Libre (CC BY 3.0 IGO). PDF en español.", "Free (CC BY 3.0 IGO). PDF in Spanish."),
       url="https://publications.iadb.org/publications/spanish/document/Reconfiguracion-de-las-cadenas-de-valor-impactos-oportunidades-amenazas-y-estrategias-para-America-Latina-y-el-Caribe-en-el-sector-de-videojuegos.pdf", fuente="publications.iadb.org"),
  dict(id="argentina", alcance="latam", tema="hacer",
       titulo="Informe 2025. Relevamiento sobre las actividades realizadas en 2024",
       quien=("Observatorio de la Industria Argentina de Videojuegos (UNRaf, con ADVA)", "Observatory of the Argentine Video Game Industry (UNRaf, with ADVA)"),
       fecha=("Septiembre de 2025", "September 2025"),
       mide=("Estudios de Argentina durante 2024: gente, género, financiamiento y obstáculos.", "Argentine studios during 2024: people, gender, funding and obstacles."),
       metodo=("Respuestas voluntarias de 76 estudios.", "Voluntary responses from 76 studios."),
       dice=[("Registra 1,432 personas trabajando en los estudios que contestaron.", "It records 1,432 people working at the studios that answered."),
             ("Estima el tamaño de la industria en 87.3 millones de dólares.", "It estimates the size of the industry at 87.3 million dollars."),
             ("18.85% de quienes participan son mujeres.", "18.85% of the people involved are women."),
             ("El obstáculo que más se menciona es el acceso al financiamiento.", "The most cited obstacle is access to funding.")],
       ojo=("Los 87.3 millones salen de multiplicar horas por un valor promedio por rol. No son facturación. Y 1,432 son las personas de la muestra, no un censo.", "The 87.3 million comes from multiplying hours by an average rate per role. It is not revenue. And 1,432 is the headcount in the sample, not a census."),
       acceso=("PDF libre en el sitio de la UNRaf. Español.", "Free PDF on the UNRaf site. Spanish."),
       url="https://www.unraf.edu.ar/images/INVESTIGACION/OBSERVATORIO_VideoJuegos/PDFinformes/INFORME2025.pdf", fuente="unraf.edu.ar"),
  dict(id="brasil", lang="pt", alcance="latam", tema="hacer",
       titulo="2023 Indústria Brasileira de Games",
       quien=("Abragames", "Abragames"),
       fecha=("Febrero de 2024", "February 2024"),
       mide=("Estudios, empleo y producción de juegos en Brasil durante 2022.", "Studios, jobs and game production in Brazil during 2022."),
       metodo=("Mapeo y cuestionario. Contestaron 309 estudios, 29.7% de las desarrolladoras activas que estima el informe.", "Mapping plus questionnaire. 309 studios answered, 29.7% of the active developers the report estimates."),
       dice=[("Estima 1,042 desarrolladoras en Brasil.", "It estimates 1,042 developers in Brazil."),
             ("Calcula 13,225 personas trabajando para desarrolladoras en 2022.", "It calculates 13,225 people working for developers in 2022."),
             ("93% de los estudios desarrolló propiedad intelectual propia.", "93% of studios developed their own intellectual property.")],
       ojo=("Es la última edición completa en el sitio de Abragames. La prensa brasileña reportó a fines de noviembre de 2026 un avance de la edición nueva; al 4 de diciembre no está publicada en la fuente, así que aquí no se citan sus cifras.", "It is the latest full edition on the Abragames site. Brazilian press reported a preview of the new edition in late November 2026; as of December 4 it is not published at the source, so its figures are not quoted here."),
       acceso=("PDF libre. Portugués, con versión en inglés.", "Free PDF. Portuguese, with an English version."),
       url="https://www.abragames.org/links-uteis.html", fuente="abragames.org"),
  dict(id="uruguay", lang="es", alcance="latam", tema="hacer",
       titulo="Business Case. Sector Videojuegos en Uruguay",
       quien=("Uruguay XXI (agencia de promoción de inversiones y exportaciones)", "Uruguay XXI (investment and export promotion agency)"),
       fecha=("Febrero de 2026", "February 2026"),
       mide=("El sector de videojuegos de Uruguay, visto para atraer inversión.", "Uruguay's games sector, framed to attract investment."),
       metodo=("Compila otras fuentes: Ministerio de Trabajo, la cámara CAVI y estudios de mercado.", "It compiles other sources: the Ministry of Labor, the CAVI chamber and market studies."),
       dice=[("Cuenta 56 estudios y 82 videojuegos de autoría nacional registrados.", "It counts 56 studios and 82 registered games made in the country."),
             ("Según el Ministerio de Trabajo, el sector emplea de forma directa a 200 profesionales.", "According to the Ministry of Labor, the sector directly employs 200 professionals."),
             ("Las empresas socias de CAVI exportaron 10 millones de dólares en 2023.", "CAVI member companies exported 10 million dollars in 2023.")],
       ojo=("Es un documento de promoción, no un censo. La propia agencia pide estudios más periódicos.", "It is a promotional document, not a census. The agency itself asks for more regular studies."),
       acceso=("PDF libre. Español e inglés.", "Free PDF. Spanish and English."),
       url="https://www.uruguayxxi.gub.uy/es/centro-informacion/articulo/business-case-videojuegos/", fuente="uruguayxxi.gub.uy"),
  dict(id="pgb", lang="pt", alcance="latam", tema="jugar",
       titulo="Pesquisa Game Brasil 2026",
       quien=("Go Gamers", "Go Gamers"),
       fecha=("2026 (edición 13)", "2026 (13th edition)"),
       mide=("Hábitos de consumo de juegos en Brasil, de 16 a 65 años.", "Game consumption habits in Brazil, ages 16 to 65."),
       metodo=("Encuesta a público general siguiendo la distribución del IBGE. La muestra no está en la parte abierta del sitio.", "General public survey following the IBGE distribution. The sample size is not in the open part of the site."),
       dice=[("75.3% de los brasileños tiene el hábito de consumir juegos digitales.", "75.3% of Brazilians have the habit of consuming digital games.")],
       ojo=("Habla de quién juega, no de quién hace juegos. El resumen gratis pide registro y el informe completo es de pago.", "It is about who plays, not who makes games. The free summary requires sign-up and the full report is paid."),
       acceso=("Resumen con registro; completo de pago. Portugués.", "Summary with sign-up; full version paid. Portuguese."),
       url="https://www.pesquisagamebrasil.com.br/", fuente="pesquisagamebrasil.com.br"),
  dict(id="espana", alcance="es", tema="hacer",
       titulo="Libro Blanco del Desarrollo Español de Videojuegos 2025",
       quien=("DEV (Desarrollo Español de Videojuegos), con apoyo de ICEX", "DEV (Spanish Video Game Development association), with ICEX support"),
       fecha=("6 de julio de 2026", "July 6, 2026"),
       mide=("Estudios, facturación y empleo en España. La facturación y el empleo son de 2024.", "Studios, revenue and jobs in Spain. Revenue and jobs are for 2024."),
       metodo=("Encuesta en línea a 283 estudios de un universo que DEV estima en 500 empresas. Error de ±3.84% con 95% de confianza.", "Online survey of 283 studios out of a universe DEV estimates at 500 companies. Error of ±3.84% at 95% confidence."),
       dice=[("820 estudios activos: 500 constituidos como empresa y 320 que todavía no.", "820 active studios: 500 incorporated as companies and 320 not yet."),
             ("Facturación de 1,464 millones de euros en 2024 y 10,508 empleos directos.", "Revenue of 1,464 million euros in 2024 and 10,508 direct jobs."),
             ("Los estudios que facturan menos de 200,000 euros al año son 56% de las empresas y apenas 1% de la facturación.", "Studios billing under 200,000 euros a year are 56% of companies and barely 1% of the revenue."),
             ("53% de los estudios dice usar herramientas de IA en el día a día.", "53% of studios say they use AI tools day to day.")],
       ojo=("Va aquí porque es el informe en español con el método mejor documentado, y sirve de vara para leer los de la región. No describe a Latinoamérica.", "It is here because it is the Spanish-language report with the best-documented method, and a useful yardstick for reading the regional ones. It does not describe Latin America."),
       acceso=("PDF libre, completo y resumen. Español; resumen en inglés.", "Free PDF, full and summary. Spanish; summary in English."),
       url="https://dev.org.es/libro-blanco-2025/", fuente="dev.org.es"),
  dict(id="gdc", lang="en", alcance="global", tema="trabajo",
       titulo="State of the Game Industry: November 2026",
       quien=("GDC Festival of Gaming, con Omdia", "GDC Festival of Gaming, with Omdia"),
       fecha=("Noviembre de 2026", "November 2026"),
       mide=("Despidos, IA generativa, motores, plataformas y de dónde sale el dinero de los juegos en desarrollo.", "Layoffs, generative AI, engines, platforms and where the money for games in development comes from."),
       metodo=("Encuesta a más de 2,600 profesionales de 69 países, con margen de error de ±3.", "Survey of more than 2,600 professionals from 69 countries, with a ±3 margin of error."),
       dice=[("34% fue despedido en algún momento de los últimos dos años.", "34% were laid off at some point in the past two years."),
             ("La mitad dice que la fuente principal de dinero de su juego es el financiamiento propio.", "Half say the main source of money for their game is self-funding."),
             ("81% desarrolla su próximo juego para PC.", "81% are developing their upcoming game for PC."),
             ("Unreal Engine 35% y Unity 28%; los dos bajaron frente al informe anterior.", "Unreal Engine 35% and Unity 28%; both down from the previous report.")],
       ojo=("63% de quienes contestaron vive en Estados Unidos. Centro y Sudamérica son 3% de las respuestas y no hay resultados separados para la región. Es el segundo informe de 2026: el de enero encuestó a más de 2,300 personas.", "63% of respondents live in the United States. Central and South America are 3% of responses and there are no separate results for the region. This is the second 2026 report: the January one surveyed more than 2,300 people."),
       acceso=("PDF con registro (correo). Inglés.", "PDF with sign-up (email). English."),
       url="https://reg.gdconf.com/soti-nov-2026", fuente="gdconf.com"),
  dict(id="unity", lang="en", alcance="global", tema="trabajo",
       titulo="2026 Unity Game Development Report",
       quien=("Unity Technologies", "Unity Technologies"),
       fecha=("9 de marzo de 2026", "March 9, 2026"),
       mide=("Cómo trabajan los estudios: tamaño de proyectos, IA, multijugador y mercados.", "How studios work: project size, AI, multiplayer and markets."),
       metodo=("Datos de uso de Unity y una encuesta telefónica a 300 desarrolladores (16 de septiembre a 3 de octubre de 2025). De Latinoamérica solo se encuestó Brasil.", "Unity usage data plus a phone survey of 300 developers (September 16 to October 3, 2025). From Latin America only Brazil was surveyed."),
       dice=[("52% dice que su equipo se está enfocando en proyectos más pequeños y manejables.", "52% say their team is focusing on smaller, more manageable projects."),
             ("51% nombra a Latinoamérica entre los mercados emergentes donde su estudio ha tenido más éxito.", "51% name Latin America among the emerging markets where their studio has had the most success.")],
       ojo=("Lo publica quien vende el motor. Latinoamérica aparece como mercado al que se le vende, no como lugar donde se hacen juegos.", "It is published by the engine vendor. Latin America shows up as a market to sell into, not as a place where games get made."),
       acceso=("Libre, se lee en la web. Inglés.", "Free, readable on the web. English."),
       url="https://unity.com/resources/gaming-report?isGated=false", fuente="unity.com"),
  dict(id="steam-anual", lang="en", alcance="global", tema="dinero",
       titulo="Steam Year In Review 2025",
       quien=("Valve", "Valve"),
       fecha=("6 de marzo de 2026", "March 6, 2026"),
       mide=("Lo que Valve cuenta de Steam en 2025: herramientas, ofertas, eventos y usuarios.", "What Valve reports about Steam in 2025: tools, deals, events and users."),
       metodo=("Datos internos de la plataforma, sin metodología.", "Internal platform data, with no methodology."),
       dice=[("Valve dice que en 2025 pagó a los juegos que no son suyos el 76% de los ingresos.", "Valve says that in 2025 it paid out 76% of revenue to games that are not its own."),
             ("Steam llegó a 42 millones de usuarios conectados al mismo tiempo.", "Steam reached 42 million concurrent users."),
             ("Los ingresos por Ofertas del Día subieron 274%.", "Daily Deal revenue rose 274%.")],
       ojo=("El 76% es el promedio de toda la tienda, con los tramos altos incluidos. No es lo que le toca a un juego chico. No publica ingresos totales ni medianas por juego.", "The 76% is the storewide average, higher tiers included. It is not what a small game gets. It publishes no total revenue or per-game medians."),
       acceso=("Libre. Inglés.", "Free. English."),
       url="https://steamcommunity.com/groups/steamworks/announcements/detail/528746884222682053", fuente="steamcommunity.com"),
  dict(id="steam-hardware", lang="en", alcance="global", tema="dinero",
       titulo="Steam Hardware & Software Survey",
       quien=("Valve", "Valve"),
       fecha=("Mensual. Leímos la de noviembre de 2026", "Monthly. We read November 2026"),
       mide=("Qué computadora tiene la gente que usa Steam.", "What computer Steam users actually have."),
       metodo=("Encuesta mensual, opcional y anónima. No publica tamaño de muestra.", "Monthly, optional and anonymous survey. It publishes no sample size."),
       dice=[("La resolución más común es 1920 × 1080 (49.92%).", "The most common resolution is 1920 × 1080 (49.92%)."),
             ("Lo más común: 16 GB de RAM (41.39%) y 8 GB de memoria de video (35.01%).", "Most common: 16 GB of RAM (41.39%) and 8 GB of video memory (35.01%)."),
             ("Windows 93.57%, Linux 4.18%.", "Windows 93.57%, Linux 4.18%.")],
       ojo=("No separa por país. El idioma «español de Latinoamérica» (0.86%) no mide a la región, porque mucha gente de aquí usa Steam en español de España o en inglés.", "It does not break out by country. The \"Spanish - Latin America\" language share (0.86%) does not measure the region, since many people here use Steam in Spain Spanish or English."),
       acceso=("Libre. La página existe en español.", "Free. The page is available in Spanish."),
       url="https://store.steampowered.com/hwsurvey/", fuente="store.steampowered.com"),
  dict(id="sensor-tower", lang="en", alcance="global", tema="dinero",
       titulo="State of Gaming 2026: Mobile, PC, & Console Trends",
       quien=("Sensor Tower (incluye Video Game Insights)", "Sensor Tower (includes Video Game Insights)"),
       fecha=("26 de febrero de 2026", "February 26, 2026"),
       mide=("Descargas e ingresos de juegos en móvil, Steam, PlayStation y Xbox durante 2025.", "Game downloads and revenue on mobile, Steam, PlayStation and Xbox during 2025."),
       metodo=("Estimaciones propias sobre más de 140,000 juegos. No son datos de las tiendas.", "Its own estimates across more than 140,000 games. Not data from the stores."),
       dice=[("Estima que los ingresos premium en Steam subieron 13% en 2025, con 6% más descargas y 8% más lanzamientos.", "It estimates premium revenue on Steam rose 13% in 2025, with 6% more downloads and 8% more releases.")],
       ojo=("Los ingresos de Steam que estima son solo ventas de juegos de pago, sin compras dentro del juego. Son brutos, antes de la parte de la tienda.", "Its Steam revenue estimate covers only paid game sales, with no in-game purchases. Figures are gross, before the store's share."),
       acceso=("PDF con registro (correo). Inglés.", "PDF with sign-up (email). English."),
       url="https://sensortower.com/report/state-of-gaming-2026", fuente="sensortower.com"),
  dict(id="power-of-play", alcance="global", tema="jugar",
       titulo="Power of Play: Informe Global de Videojuegos 2025",
       quien=("Entertainment Software Association y asociaciones de otros países, con AudienceNet", "Entertainment Software Association and partner associations, with AudienceNet"),
       fecha=("Octubre de 2025 (edición en español)", "October 2025 (Spanish edition)"),
       mide=("Por qué juega la gente y qué dice que le deja, en 21 países. De Latinoamérica entran México y Brasil.", "Why people play and what they say they get from it, across 21 countries. From Latin America, Mexico and Brazil are included."),
       metodo=("24,216 respuestas de jugadores activos de 16 años o más. México: 1,073. Brasil: 1,348.", "24,216 responses from active players aged 16 and over. Mexico: 1,073. Brazil: 1,348."),
       dice=[("En México, el dispositivo favorito es el móvil (61%), luego la consola (30%) y la PC (8%).", "In Mexico, the favorite device is mobile (61%), then console (30%) and PC (8%)."),
             ("La razón principal para jugar, en todo el mundo, es la diversión.", "The main reason to play, worldwide, is fun.")],
       ojo=("Lo publica el gremio de las grandes empresas. Mide percepciones de jugadores; no trae tamaño de mercado ni nada sobre quienes desarrollan.", "It is published by the big companies' trade body. It measures player perceptions; it has no market size and nothing about developers."),
       acceso=("PDF libre, en español.", "Free PDF, in Spanish."),
       url="https://www.theesa.com/resources/the-global-power-of-play-report/", fuente="theesa.com"),
  dict(id="bain", lang="en", alcance="global", tema="jugar",
       titulo="Gaming Report 2026",
       quien=("Bain & Company", "Bain & Company"),
       fecha=("Agosto de 2026", "August 2026"),
       mide=("Cómo gastan los jugadores y qué esperan de la IA en los juegos.", "How players spend and what they expect from AI in games."),
       metodo=("Encuesta global a 5,339 jugadores en junio de 2026 y análisis de 100 juegos lanzados desde 2023.", "Global survey of 5,339 players in June 2026 and analysis of 100 games released since 2023."),
       dice=[("86% de los jugadores adolescentes gasta dinero cada mes en videojuegos.", "86% of teen players spend money on games every month."),
             ("El 20% que más gasta concentra 73% del gasto total.", "The top-spending 20% account for 73% of total spend.")],
       ojo=("La nota de prensa en español lo presenta como «el futuro del gaming en Latinoamérica», pero el informe no trae ningún dato separado de la región. Las cifras son globales.", "The Spanish press release frames it as \"the future of gaming in Latin America\", but the report carries no data broken out for the region. The figures are global."),
       acceso=("PDF libre, en inglés. Nota de prensa en español.", "Free PDF, in English. Press release in Spanish."),
       url="https://www.bain.com/es/insights/topics/gaming-report/", fuente="bain.com"),
  dict(id="igda", lang="en", alcance="global", tema="trabajo",
       titulo="Developer Satisfaction Survey 2023. Summary Report",
       quien=("IGDA, con Western University", "IGDA, with Western University"),
       fecha=("2024, con encuesta levantada en 2023", "2024, with the survey run in 2023"),
       mide=("Condiciones de trabajo: horas, crunch, sueldos, trato y diversidad.", "Working conditions: hours, crunch, pay, treatment and diversity."),
       metodo=("777 personas contestaron al menos una sección. Se difunde de boca en boca y el informe avisa que no es representativa.", "777 people answered at least one section. It spreads by word of mouth and the report warns it is not representative."),
       dice=[("28% dijo que su trabajo incluye crunch y otro 25% tiene periodos de horas largas que no llama así.", "28% said their job involves crunch and another 25% have long-hours periods they do not call that.")],
       ojo=("Es la edición más reciente publicada. Casi la mitad de las respuestas viene de Estados Unidos y ningún país de Latinoamérica aparece por nombre. Sus sueldos, en dólares, no sirven de referencia para la región.", "It is the most recent edition published. Nearly half the responses come from the United States and no Latin American country is named. Its pay figures, in dollars, are not a reference for the region."),
       acceso=("PDF libre. Inglés.", "Free PDF. English."),
       url="https://igda.org/dss/", fuente="igda.org"),
  dict(id="skillsearch", lang="en", alcance="global", tema="trabajo",
       titulo="Games & Immersive Salary & Satisfaction Report 2026",
       quien=("Skillsearch (reclutadora del Reino Unido)", "Skillsearch (UK recruiter)"),
       fecha=("15 de abril de 2026", "April 15, 2026"),
       mide=("Sueldos por puesto y región, y cómo ve la gente su trabajo.", "Pay by role and region, and how people see their jobs."),
       metodo=("Encuesta anual propia. No publica el tamaño de la muestra.", "Its own annual survey. It does not publish the sample size."),
       dice=[("Trae tablas de sueldos para Reino Unido, Europa, Norteamérica, Medio Oriente y Asia-Pacífico.", "It has pay tables for the UK, Europe, North America, the Middle East and Asia-Pacific.")],
       ojo=("Sudamérica es 1% de quienes contestaron y no hay tabla para Latinoamérica. Hasta donde encontramos, ningún informe público con método abierto trae sueldos de gamedev para la región.", "South America is 1% of respondents and there is no table for Latin America. As far as we could find, no public report with an open method carries gamedev pay for the region."),
       acceso=("PDF libre. Inglés.", "Free PDF. English."),
       url="https://www.skillsearch.com/news/item/2026-games---immersive-salary-report--trends--ai--and-hiring-insights", fuente="skillsearch.com"),
  dict(id="aream", lang="en", alcance="global", tema="dinero",
       titulo="Video Game Market Update Q3 2026",
       quien=("Aream & Co., con datos de InvestGame", "Aream & Co., with InvestGame data"),
       fecha=("Octubre de 2026", "October 2026"),
       mide=("Inversión privada, compras de empresas y salidas a bolsa en videojuegos, tercer trimestre de 2026.", "Private investment, acquisitions and public offerings in games, third quarter of 2026."),
       metodo=("Base de operaciones de InvestGame.", "InvestGame's deal database."),
       dice=[("La inversión privada llegó a 2,800 millones de dólares en 137 operaciones.", "Private investment reached 2.8 billion dollars across 137 deals."),
             ("El capital semilla cayó a su punto más bajo en cinco años.", "Seed funding fell to a five-year low.")],
       ojo=("No trae desglose para Latinoamérica.", "It has no breakdown for Latin America."),
       acceso=("PDF libre. Inglés.", "Free PDF. English."),
       url="https://investgame.net/news/aream-co-releases-q3-2026-video-game-market-update/", fuente="investgame.net"),
  dict(id="ift", alcance="mx", tema="jugar",
       titulo="Reporte Especial: Estado del Gaming en México (segunda ola 2024)",
       quien=("Instituto Federal de Telecomunicaciones, Unidad de Medios y Contenidos Audiovisuales", "Federal Telecommunications Institute, Media and Audiovisual Content Unit"),
       fecha=("Segunda ola de 2024", "Second wave of 2024"),
       mide=("Quién juega en México y en qué dispositivos.", "Who plays in Mexico and on which devices."),
       metodo=("Se apoya en una encuesta de la consultora Omdia a personas de 18 a 64 años.", "It relies on a survey by the consultancy Omdia of people aged 18 to 64."),
       dice=[("Es la edición que todavía se puede leer. Aquí no citamos sus cifras: la de 2025 es más reciente y hoy no abre.", "It is the edition you can still read. We quote no figures from it here: the 2025 one is newer and does not open today.")],
       ojo=("Existe una edición del primer semestre de 2025, pero el sitio donde estaba (somosaudiencias.ift.org.mx) dejó de responder. La liga lleva a la edición anterior, en la copia de Internet Archive, porque el 31 de diciembre de 2026 el sitio de la unidad (umca.ift.org.mx) tampoco respondió.", "A first-half 2025 edition exists, but the site that hosted it (somosaudiencias.ift.org.mx) no longer responds. The link goes to the previous edition, in the Internet Archive copy, because on December 31, 2026 the unit's site (umca.ift.org.mx) did not respond either."),
       acceso=("PDF libre. Español.", "Free PDF. Spanish."),
       url="https://web.archive.org/web/20260121125933/https://umca.ift.org.mx/uploads/contenido_tema/264/ESTADODELGAMING_SEGUNDAOLA24.pdf", fuente="web.archive.org"),
]

# Existen, pero el 4-dic-2026 no se pudieron leer en la fuente. Van sin cifras.
NO_LEIDOS = [
    ("**Global Games Market Report 2026, de Newzoo.** Es el informe de tamaño de mercado que casi toda la prensa cita. Su sitio no nos dejó entrar hoy, así que no repetimos sus cifras de segunda mano. [Sitio de Newzoo](https://newzoo.com/).",
     "**Global Games Market Report 2026, by Newzoo.** It is the market-size report most of the press quotes. Its site did not let us in today, so we do not repeat its figures second-hand. [Newzoo site](https://newzoo.com/)."),
    ("**Informe de Latinoamérica de GamesBeat, patrocinado por Xsolla (abril de 2026).** Se descarga con un formulario que pide datos de empresa. No lo llenamos. [Anuncio de Xsolla](https://xsolla.com/blog/xsolla-and-games-beat-release-exclusive-industry-report-on-latin-america-s-gaming-market-ahead-of-gamescom-latam-2026).",
     "**GamesBeat's Latin America report, sponsored by Xsolla (April 2026).** The download sits behind a form asking for company details. We did not fill it in. [Xsolla announcement](https://xsolla.com/blog/xsolla-and-games-beat-release-exclusive-industry-report-on-latin-america-s-gaming-market-ahead-of-gamescom-latam-2026)."),
    ("**Libro blanco del desarrollo de videojuegos en México 1973-2023, de la Universidad de Colima (2025).** El catálogo de la universidad no abrió hoy. Queda pendiente.",
     "**White paper on game development in Mexico 1973-2023, from the University of Colima (2025).** The university catalog did not open today. Still pending."),
    ("**Chile, Colombia y Perú.** Buscamos un censo o informe del sector de desarrollo de 2024 a 2026 en sus asociaciones y ministerios y no encontramos ninguno publicado. Si existe y lo conoces, mándalo.",
     "**Chile, Colombia and Peru.** We looked for a 2024 to 2026 census or report on the development sector from their associations and ministries and found none published. If one exists and you know it, send it over."),
]

# Formato propio: cinco preguntas para leer cualquier informe, con ejemplos sacados de los de arriba.
COMO_LEER = [
    ("¿Cuenta jugadores o cuenta estudios?", "Does it count players or studios?",
     "La mayoría de las cifras grandes que ves en notas son de consumo: cuánta gente juega y cuánto gasta. Eso no dice cuánto facturan los estudios de tu país. En México, The CIU mide 42,362 millones de pesos de gasto en 2025; el diagnóstico de Motor de Juegos estima 3.95 millones de dólares de ingresos de juegos mexicanos en Steam en diez años. Son dos mundos.",
     "Most of the big numbers you see in the news are about consumption: how many people play and how much they spend. That says nothing about what studios in your country bill. In Mexico, The CIU measures 42,362 million pesos of spending in 2025; the Motor de Juegos assessment estimates 3.95 million dollars of revenue for Mexican games on Steam over ten years. Two different worlds."),
    ("¿Quién contestó y cuántos fueron?", "Who answered, and how many?",
     "Una encuesta de 76 estudios (Argentina) o de 292 personas (México) describe a quienes contestaron. Sirve para ver tendencias, no para decir «la industria tiene tantos empleos». El informe de GDC tiene más de 2,600 respuestas, pero 63% vive en Estados Unidos.",
     "A survey of 76 studios (Argentina) or 292 people (Mexico) describes those who answered. It is good for spotting trends, not for saying \"the industry has this many jobs\". The GDC report has more than 2,600 responses, but 63% live in the United States."),
    ("¿De qué año es el dato, no el informe?", "What year is the data, not the report?",
     "El informe de Brasil se publicó en 2024 y mide 2022. El de España salió en julio de 2026 con facturación de 2024. Antes de citar, busca el año medido.",
     "Brazil's report came out in 2024 and measures 2022. Spain's came out in July 2026 with 2024 revenue. Before quoting, look for the year measured."),
    ("¿Es medición, estimación o proyección?", "Is it a measurement, an estimate or a projection?",
     "Para México al cierre de 2025, The CIU dice 73.8 millones de jugadores; Endeavor hablaba en abril de 2025 de más de 76 millones. Para la región, el BID da 355 millones y el anuncio de Xsolla, más de 335. Ninguno miente: definen «jugador» distinto y parten de estimaciones. Si dos fuentes serias no coinciden, cita una con su fecha y no las promedies.",
     "For Mexico at the end of 2025, The CIU says 73.8 million players; Endeavor spoke in April 2025 of more than 76 million. For the region, the IDB gives 355 million and Xsolla's announcement, more than 335. Nobody is lying: they define \"player\" differently and start from estimates. If two serious sources disagree, quote one with its date and do not average them."),
    ("¿Quién lo paga?", "Who pays for it?",
     "Un informe del que vende el motor, del que procesa pagos o del gremio de las grandes empresas puede estar bien hecho y aun así elegir qué preguntar. Léelo sabiendo eso.",
     "A report from the engine vendor, the payments processor or the big companies' trade body can be well made and still choose what to ask. Read it knowing that."),
]

SIGUIENTE = (("Con el contexto claro, baja a tu juego: saca cuánto cuesta, busca dinero con fecha de cierre y revisa qué necesitas para publicarlo.",
              "With the context clear, get down to your game: work out what it costs, find money with a closing date and check what you need to publish it."),
             [("presupuesto.html", "Calcula cuánto cuesta tu juego", "Work out what your game costs"),
              ("convocatorias.html", "Fondos y convocatorias abiertas", "Open funds and calls"),
              ("guias/cuanto-cuesta-hacer-un-videojuego-indie.html", "Guía: cuánto cuesta hacer un juego indie", "Guide: what an indie game costs"),
              ("ecosistema.html", "Comunidades y eventos en México", "Communities and events in Mexico")])

def _nombre(lista, k):
    for a, es, en in lista:
        if a == k: return es, en
    raise KeyError(k)

def tarjeta(r):
    ae, an = _nombre(ALCANCES, r["alcance"]); te, tn = _nombre(TEMAS, r["tema"])
    o = [f'        <article class="cv-card rd-card" id="{r["id"]}" data-alcance="{r["alcance"]}" data-tema="{r["tema"]}">']
    o.append(f'          <p class="cv-card__top"><span class="ia-badge" data-es="{attr(ae)}" data-en="{attr(an)}">{ae}</span> {t("span", te, tn)}</p>')
    o.append(f'          <h3 lang="{r.get("lang", "es")}">{html.escape(r["titulo"])}</h3>')
    o.append(f'          <p class="cv-card__quien"><span data-es="{attr(r["quien"][0])}" data-en="{attr(r["quien"][1])}">{html.escape(r["quien"][0])}</span> · <span data-es="{attr(r["fecha"][0])}" data-en="{attr(r["fecha"][1])}">{html.escape(r["fecha"][0])}</span></p>')
    o.append('          <dl>')
    for (ke, kn), (ve, vn) in ((("Qué mide", "What it measures"), r["mide"]), (("Cómo se hizo", "How it was done"), r["metodo"])):
        o.append(f'            <div>{t("dt", ke, kn)}<dd data-es="{attr(ve)}" data-en="{attr(vn)}">{html.escape(ve)}</dd></div>')
    o.append(f'            <div>{t("dt", "Qué dice", "What it says")}<dd><ul class="rd-dice">')
    for de, dn in r["dice"]:
        o.append(f'              <li data-es="{attr(de)}" data-en="{attr(dn)}">{html.escape(de)}</li>')
    o.append('            </ul></dd></div>')
    o.append(f'            <div class="rd-ojo">{t("dt", "Ojo", "Watch out")}<dd data-es="{attr(r["ojo"][0])}" data-en="{attr(r["ojo"][1])}">{html.escape(r["ojo"][0])}</dd></div>')
    o.append('          </dl>')
    o.append(f'          <p class="cv-card__foot"><a class="btn btn--ghost btn--sm" href="{r["url"]}" target="_blank" rel="noopener"><span data-es="Leerlo en" data-en="Read it at">Leerlo en</span> {html.escape(r["fuente"])} ↗</a> <small data-es="{attr(r["acceso"][0])}" data-en="{attr(r["acceso"][1])}">{html.escape(r["acceso"][0])}</small></p>')
    o.append('        </article>')
    return "\n".join(o)

def chips(k, etiqueta, lista):
    o = [f'        <div class="cv-filters" role="group" aria-label="{etiqueta[0]}" data-rd-filter="{k}">',
         "          " + t("span", etiqueta[0], etiqueta[1], ' class="cv-filters__label"'),
         '          <button type="button" class="cv-chip" aria-pressed="true" data-v="" data-es="Todo" data-en="All">Todo</button>']
    for v, es, en in lista:
        n = sum(1 for r in INFORMES if r[k] == v)
        o.append(f'          <button type="button" class="cv-chip" aria-pressed="false" data-v="{v}" data-es="{attr(es)} ({n})" data-en="{attr(en)} ({n})">{es} ({n})</button>')
    o.append('        </div>')
    return "\n".join(o)

def cuerpo():
    fe, fn = fecha_larga(REVISADA)
    o = ['  <main id="main">', '    <header class="wrap inner-hero">\n      <div class="hero__content">',
         '        ' + t("span", "Radar", "Radar", ' class="hero__badge"'),
         '        ' + t("h1", H1[0], H1[1], ' class="hero__title"'),
         '        ' + t("p", SUB[0], SUB[1], ' class="hero__subtitle lead"'),
         f'        <p class="section__description"><span data-es="Por" data-en="By">Por</span> <a href="https://jorgesuarez.com.mx/">Jorge Suárez</a> · <span data-es="Fuentes revisadas el {fe}" data-en="Sources checked on {fn}">Fuentes revisadas el {fe}</span></p>',
         '      </div>\n    </header>\n',
         '    <section class="wrap inner-section">\n      <article class="guide-article guia">',
         '        <section id="respuesta">\n          ' + t("h2", "La respuesta corta", "The short answer")]
    for pe, pn in RESPUESTA:
        o.append("          " + bi("p", pe, pn))
    o += ['        </section>', '      </article>\n    </section>\n',
          '    <section class="wrap inner-section" id="informes" aria-labelledby="informes-title">',
          '      <div class="section__header">',
          '        ' + t("h2", f"Los {len(INFORMES)} informes", f"The {len(INFORMES)} reports", ' id="informes-title" class="section__title"'),
          '        ' + t("p", "Filtra por lugar o por lo que necesitas saber. Las cifras son de cada informe, con sus palabras y su fecha. No las mezcles entre sí.", "Filter by place or by what you need to know. Figures belong to each report, in its words and with its date. Do not mix them.", ' class="section__description"'),
          '      </div>', '      <div class="cv-tools">',
          chips("alcance", ("Lugar", "Place"), ALCANCES), chips("tema", ("Tema", "Topic"), TEMAS),
          '      </div>',
          '      <p class="cv-empty" data-rd-empty hidden data-es="No hay informes con esa combinación. Quita un filtro." data-en="No reports match that combination. Remove a filter.">No hay informes con esa combinación. Quita un filtro.</p>',
          '      <div class="cv-grid rd-grid">']
    o += [tarjeta(r) for r in INFORMES]
    o += ['      </div>', '    </section>\n',
          '    <section class="wrap inner-section">\n      <article class="guide-article guia">',
          '        <section id="como-leer">\n          ' + t("h2", "Cinco preguntas antes de citar una cifra", "Five questions before you quote a figure"),
          '          <ol class="guia-steps">']
    for n, (he, hn, pe, pn) in enumerate(COMO_LEER, 1):
        o.append(f'            <li id="pregunta-{n}">{t("h3", he, hn)}\n              {bi("p", pe, pn)}\n            </li>')
    o += ['          </ol>', '        </section>',
          '        <section id="no-leidos">\n          ' + t("h2", "Existen, pero hoy no los pudimos leer", "They exist, but we could not read them today"),
          "          " + bi("p", "Preferimos decirlo a citar de oídas. Cuando abran, entran a la lista con sus cifras.", "We would rather say so than quote hearsay. When they open, they join the list with their figures."),
          '          <ul class="guia-list" data-l="es">'] + [f"            <li>{md(e)}</li>" for e, _ in NO_LEIDOS] + ['          </ul>',
          '          <ul class="guia-list" data-l="en" lang="en">'] + [f"            <li>{md(n)}</li>" for _, n in NO_LEIDOS] + ['          </ul>', '        </section>',
          '        <section id="archivo">\n          ' + t("h2", "El corte 2024-2025 que estaba en esta página", "The 2024-2025 snapshot that used to live on this page"),
          "          " + bi("p", "Hasta el 4 de diciembre de 2026 esta página mostraba cuatro cifras del diagnóstico de Motor de Juegos como «Pulso MX». Se quedan en el [archivo 2024-2025](historico/2024-2025/), ya con la liga al informe original. El radar se revisa completo cada tres meses; la próxima revisión es en marzo de 2027.", "Until December 4, 2026 this page showed four figures from the Motor de Juegos assessment as the \"Mexico pulse\". They stay in the [2024-2025 archive](historico/2024-2025/), now with the link to the original report. The radar gets a full review every three months; the next one is in March 2027."),
          "          " + bi("p", "¿Falta un informe o leímos mal alguno? [Abre un aviso en GitHub](https://github.com/jorgefsb/game-industry-resources/issues) con la liga y lo corregimos. Todas las fuentes están también en [Fuentes y gracias](gracias.html).", "Is a report missing, or did we misread one? [Open an issue on GitHub](https://github.com/jorgefsb/game-industry-resources/issues) with the link and we will fix it. Every source is also listed in [Sources and thanks](gracias.html)."),
          '        </section>', '      </article>\n    </section>\n',
          '    <section class="wrap inner-section" id="siguiente">\n      <div class="section__header">',
          '        ' + t("h2", "Tu siguiente paso", "Your next step", ' class="section__title"'),
          '        ' + t("p", SIGUIENTE[0][0], SIGUIENTE[0][1], ' class="section__description"'),
          '      </div>\n      <div class="inner-actions">']
    for i, (u, le, ln) in enumerate(SIGUIENTE[1]):
        o.append(f'        <a href="{u}" class="btn btn--{"primary" if i == 0 else "ghost"}" data-es="{attr(le)}" data-en="{attr(ln)}">{html.escape(le)}</a>')
    o += ['      </div>\n    </section>\n', BOLETIN.replace("La próxima guía, en tu correo", "Lo nuevo del gamedev de Latinoamérica, en tu correo").replace("The next guide, in your inbox", "What is new in Latin American gamedev, in your inbox"), '  </main>\n']
    return "\n".join(o)

def ld():
    url = BASE + "/industria"
    g = [{"@type": "Article", "@id": url + "#articulo", "headline": H1[0], "description": DESC, "inLanguage": ["es-MX", "en"],
          "datePublished": PUBLICADA, "dateModified": REVISADA, "mainEntityOfPage": url,
          "author": {"@type": "Person", "@id": PERSON, "name": "Jorge Suárez", "url": "https://jorgesuarez.com.mx"},
          "publisher": {"@id": PERSON}, "image": BASE + "/assets/og/gamedev-home.jpg"},
         {"@type": "ItemList", "name": "Informes de la industria de videojuegos", "numberOfItems": len(INFORMES),
          "itemListElement": [{"@type": "ListItem", "position": i, "name": r["titulo"], "url": r["url"]} for i, r in enumerate(INFORMES, 1)]}]
    return '  <script type="application/ld+json">\n  ' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + '\n  </script>\n'
