"""Directorio de videojuegos en México (ecosistema.html). Reescritura del 1-ene-2027: antes eran listas armadas sobre la estructura de otra fuente.
Comunidades, eventos y escuelas, con filtro por ciudad y por tipo. build.py arma la página con cuerpo() y ld().
Regla: una ficha solo entra si su página oficial abrió el día de la revisión y dice lo que aquí se dice. Lo demás va en NO_ENTRARON.
Los estudios no van aquí: viven en database.html y mexico-indie.html."""
import json, html
from guias import md, bi, t, attr, fecha_larga, BOLETIN, BASE, PERSON

REVISADA = "2027-01-01"
PUBLICADA = "2027-01-01"
TITLE = "Videojuegos en México: comunidades, eventos y escuelas por ciudad | Jorge Suárez"
H1 = ("Videojuegos en México: comunidades, eventos y escuelas por ciudad", "Video games in Mexico: communities, events and schools by city")

CIUDADES = [("gdl", "Guadalajara y Zapopan", "Guadalajara and Zapopan"), ("cdmx", "Ciudad de México", "Mexico City"),
            ("mty", "Monterrey", "Monterrey"), ("tij", "Tijuana", "Tijuana"), ("mxl", "Mexicali", "Mexicali"),
            ("jrz", "Ciudad Juárez", "Ciudad Juárez"), ("slp", "San Luis Potosí", "San Luis Potosí"), ("pue", "Puebla", "Puebla"),
            ("sjl", "San Juan de los Lagos", "San Juan de los Lagos"), ("nay", "Nayarit", "Nayarit"),
            ("linea", "En línea o todo el país", "Online or nationwide")]
TIPOS = [("comunidad", "Comunidades y espacios", "Communities and spaces"), ("evento", "Eventos", "Events"), ("escuela", "Escuelas", "Schools")]
TIPO1 = {"comunidad": ("Comunidad", "Community"), "evento": ("Evento", "Event"), "escuela": ("Escuela", "School")}

def F(id, tipo, ciudades, lugar, nombre, que, como, url, fuente, ojo=None):
    return dict(id=id, tipo=tipo, ciudades=ciudades, lugar=lugar, nombre=nombre, que=que, como=como, url=url, fuente=fuente, ojo=ojo)

NACIONAL = ("Todo el país", "Nationwide"); LINEA = ("En línea", "Online"); GDL = ("Guadalajara", "Guadalajara"); CDMX = ("Ciudad de México", "Mexico City")

FICHAS = [
  # Comunidades y espacios
  F("indi-es", "comunidad", "linea cdmx", ("En línea y Ciudad de México", "Online and Mexico City"), "INDI·ES",
    ("Comunidad en español de gente que desarrolla videojuegos. Platican cada semana de lo que están haciendo y también organizan cenas informales en la Ciudad de México.", "Spanish-speaking community of game developers. They talk every week about what they are making and also hold casual dinners in Mexico City."),
    ("Entra a su Discord desde el sitio. La reunión semanal es virtual.", "Join their Discord from the site. The weekly meetup is virtual."),
    "https://indi-es.com/", "indi-es.com"),
  F("devsvj", "comunidad", "linea", NACIONAL, "DevsVJ MX",
    ("Sitio oficial de la comunidad de desarrolladores de videojuegos de México. Publica a sus miembros, sus juegos y un observatorio del sector.", "Official site of Mexico's game developer community. It lists its members, their games and an industry observatory."),
    ("Escríbeles desde la sección de contacto para sumarte.", "Write to them from the contact section to join."),
    "https://www.devsvj.mx/", "devsvj.mx"),
  F("women-in-gamex", "comunidad", "linea", LINEA, "Women in Gamex",
    ("Comunidad para mujeres que trabajan o quieren trabajar en videojuegos en México y Latinoamérica. Tiene charlas (WiGx Talks) y participa en la Women Game Jam.", "Community for women who work or want to work in games in Mexico and Latin America. It runs talks (WiGx Talks) and takes part in Women Game Jam."),
    ("Entra a su Discord desde el sitio.", "Join their Discord from the site."),
    "https://womeningamex.com/", "womeningamex.com"),
  F("wlovegames", "comunidad", "linea", LINEA, "W Love Games LATAM",
    ("Rama latinoamericana de una organización finlandesa para mujeres en videojuegos. Tiene embajadora en México.", "Latin American branch of a Finnish organization for women in games. It has an ambassador in Mexico."),
    ("Entra a su Discord. Avisan cuando tienen entradas gratis a eventos.", "Join their Discord. They announce free event passes when they have them."),
    "https://www.wlovegames.org/wlg-latam", "wlovegames.org"),
  F("game-audio-latam", "comunidad", "linea", LINEA, "Game Audio Latam",
    ("Comunidad de música y sonido para videojuegos en Latinoamérica, con podcast, mentorías y representantes por país.", "Community for game music and sound in Latin America, with a podcast, mentoring and country representatives."),
    ("Entra a su Discord desde el sitio.", "Join their Discord from the site."),
    "https://www.gameaudiolatam.org/", "gameaudiolatam.org"),
  F("mermelada", "comunidad", "linea", NACIONAL, "Mermelada de Juegos",
    ("Comunidad de cultura lúdica: juegos digitales y de mesa. Organiza game jams, como la de Día de Muertos, y talleres como el de novela visual.", "Community around play: digital and tabletop games. It runs game jams, such as the Day of the Dead one, and workshops such as the visual novel one."),
    ("Revisa sus actividades en el sitio y síguelos en redes.", "Check their activities on the site and follow them on social media."),
    "https://mermeladadejuegos.org/ludica/", "mermeladadejuegos.org",
    ("El sitio no marca una ciudad fija. Pregunta dónde es cada actividad.", "The site does not name a home city. Ask where each activity takes place.")),
  F("digra", "comunidad", "linea", NACIONAL, "DiGRA MX",
    ("Capítulo mexicano de la asociación internacional de estudios de videojuegos. Aquí está la gente que investiga juegos desde las universidades.", "Mexican chapter of the international game studies association. This is where people who research games at universities meet."),
    ("Mira la comunidad y el directorio de investigación en su sitio.", "See the community and the research directory on their site."),
    "https://digramx.org/", "digramx.org"),
  F("igda-norte", "comunidad", "linea", ("Norte del país", "Northern Mexico"), "IGDA México Norte",
    ("Capítulo de la asociación internacional de desarrolladores (IGDA). Dice hacer talleres, networking y exhibiciones.", "Chapter of the International Game Developers Association (IGDA). It says it runs workshops, networking and exhibitions."),
    ("Usa el formulario de contacto de su página en IGDA.", "Use the contact form on their IGDA page."),
    "https://igda.org/chapters/mexico-northern-mexico/", "igda.org",
    ("Su página no muestra fechas ni actividades recientes. Escribe antes de contar con ellos.", "Their page shows no recent dates or activities. Write before you count on it.")),
  F("igda-sur", "comunidad", "linea", ("Sur del país", "Southern Mexico"), "IGDA México Sur",
    ("El otro capítulo mexicano de IGDA. Su página solo trae el contacto y el nombre de quien lo lidera.", "The other Mexican IGDA chapter. Its page only has the contact form and the name of its leader."),
    ("Usa el formulario de contacto de su página en IGDA.", "Use the contact form on their IGDA page."),
    "https://igda.org/chapters/mexico-sur/", "igda.org",
    ("No vimos actividades publicadas. Escribe antes de contar con ellos.", "We saw no published activities. Write before you count on it.")),
  F("sodvi", "comunidad", "cdmx", CDMX, "SODVI, Facultad de Ingeniería de la UNAM",
    ("Sociedad de estudiantes que hacen videojuegos, con cursos y proyectos en equipo. Recibe a alumnos de cualquier facultad o escuela de la UNAM.", "Student society that makes games, with courses and team projects. It welcomes students from any UNAM school."),
    ("Búscalos en la Facultad de Ingeniería.", "Look for them at the School of Engineering."),
    "https://unamglobal.unam.mx/global_revista/sodvi-videojuegos-unam-facultad-ingenieria/", "unamglobal.unam.mx",
    ("La liga es a la nota de la UNAM del 29 de junio de 2026. No encontramos un sitio propio que abriera.", "The link goes to UNAM's own article from June 29, 2026. We found no working site of their own.")),
  F("ingenia", "comunidad", "gdl", ("Zapopan", "Zapopan"), "InGenia, Centro Gamer y de Creación Digital",
    ("Espacio público y gratuito del gobierno de Zapopan, con computadoras, consolas y equipo de realidad virtual para hacer juegos, animación y streaming.", "Free public space run by the Zapopan city government, with computers, consoles and VR gear for making games, animation and streams."),
    ("Es para mayores de 18 años con inscripción. De 13 a 17 años, con autorización de una persona adulta.", "It is open to people over 18 who sign up. Ages 13 to 17 need an adult's authorization."),
    "https://www.zapopan.gob.mx/v3/noticias/zapopan-inaugura-ingenia-el-primer-centro-gamer-y-de-creacion-digital-abierto-todo-publico", "zapopan.gob.mx",
    ("Las reglas son las del anuncio de apertura, de junio de 2025. Confirma horarios antes de ir.", "These rules come from the opening notice, June 2025. Confirm opening hours before you go.")),
  F("ccd", "comunidad", "gdl", GDL, "Ciudad Creativa Digital",
    ("Distrito de industrias creativas en Guadalajara. Reúne empresas, gobierno y comunidad, y publica convocatorias.", "Creative industries district in Guadalajara. It brings together companies, government and community, and publishes open calls."),
    ("Revisa la sección de convocatorias y el directorio de su sitio.", "Check the open calls section and the directory on their site."),
    "https://ciudadcreativadigital.mx/", "ciudadcreativadigital.mx",
    ("No es solo de videojuegos: también hay cine, animación y otras industrias.", "It is not only about games: film, animation and other industries are there too.")),
  F("crea-cucei", "comunidad", "gdl", GDL, "Crea Videojuegos de CUCEI",
    ("Grupo de la Universidad de Guadalajara para estudiantes y entusiastas que quieren hacer juegos, con cualquier motor o lenguaje.", "University of Guadalajara group for students and enthusiasts who want to make games, with any engine or language."),
    ("Sus reuniones son en el campus del CUCEI y se publican en Eventbrite.", "Their meetups are on the CUCEI campus and get posted on Eventbrite."),
    "https://www.eventbrite.com/o/crea-videojuegos-de-cucei-udg-20221563979", "eventbrite.com",
    ("Al 1 de enero de 2027 no tenían reuniones programadas.", "As of January 1, 2027 they had no meetups scheduled.")),
  F("mimec", "comunidad", "mty", ("Monterrey", "Monterrey"), "MIMEC",
    ("Clúster de medios creativos e interactivos de Nuevo León. Sus miembros son empresas, gobierno y universidades.", "Creative and interactive media cluster of Nuevo León. Its members are companies, government and universities."),
    ("Escríbeles desde la página de contacto. Está pensado para empresas e instituciones.", "Write to them from the contact page. It is meant for companies and institutions."),
    "https://monterreyinteractive.org/", "monterreyinteractive.org",
    ("La portada se editó por última vez en 2022. Confirma que siga activo.", "The home page was last edited in 2022. Confirm it is still active.")),
  F("codevin", "comunidad", "nay", ("Nayarit", "Nayarit"), "Codevin",
    ("Comunidad de desarrolladores de videojuegos en Nayarit, abierta a cualquiera sin importar su experiencia.", "Game developer community in Nayarit, open to anyone regardless of experience."),
    ("Su página de itch.io lleva a su contacto en Facebook.", "Their itch.io page links to their Facebook contact."),
    "https://codevin.itch.io/", "codevin.itch.io"),
  # Eventos
  F("ggj-cenart", "evento", "cdmx", CDMX, "Global Game Jam 2027 en el Cenart",
    ("Haces un juego en equipo en 48 horas, digital o de mesa. Es presencial y gratis, para mayores de edad.", "You make a game with a team in 48 hours, digital or tabletop. In person and free, for adults."),
    ("Del 29 al 31 de enero de 2027. El registro cierra el 28 de enero.", "January 29 to 31, 2027. Registration closes on January 28."),
    "https://cenart.gob.mx/eventos/encuentro-global-game-jam-2027/", "cenart.gob.mx"),
  F("talent-land", "evento", "cdmx", CDMX, "Talent Land México 2027",
    ("Evento grande de talento y tecnología, con pláticas, talleres y hackathon.", "Large talent and technology event, with talks, workshops and a hackathon."),
    ("Del 27 al 29 de abril de 2027 en Expo Santa Fe. Las entradas se compran en su sitio.", "April 27 to 29, 2027 at Expo Santa Fe. Tickets are sold on their site."),
    "https://talent-land.mx/", "talent-land.mx",
    ("No es un evento de videojuegos. Revisa el programa antes de pagar.", "It is not a games event. Check the program before you pay.")),
  F("digra-2027", "evento", "gdl", ("Zapopan", "Zapopan"), "Quinta conferencia de DiGRA MX",
    ("Conferencia sobre industria y estrategia en la Universidad Panamericana. Después hay foro de desarrolladores, Women in Games, game jam y expo.", "Conference on industry and strategy at Universidad Panamericana. A developer forum, Women in Games, a game jam and an expo follow."),
    ("La conferencia es el 24 y 25 de agosto de 2027; lo demás, el 26 y 27. Puedes mandar propuesta desde su sitio.", "The conference is on August 24 and 25, 2027; the rest is on the 26 and 27. You can submit a proposal on their site."),
    "https://digramx.org/", "digramx.org"),
  F("gcmx", "evento", "gdl", GDL, "Game Conference MX (GCMX)",
    ("Conferencia con parte de negocio y parte para jugadores. Tiene zona de juegos independientes, premios y citas entre empresas.", "Conference with a business side and a side for players. It has an indie games area, awards and business matchmaking."),
    ("La última fue el 13 y 14 de noviembre de 2026. Para 2027 ya hay lista de aviso en su sitio.", "The last one was on November 13 and 14, 2026. The site already has a notice list for 2027."),
    "https://www.gameconferencemx.com/", "gameconferencemx.com",
    ("La fecha de 2027 no está publicada.", "The 2027 date has not been published.")),
  F("festival-pixelatl", "evento", "gdl", ("Guadalajara y Zapopan", "Guadalajara and Zapopan"), "Festival Pixelatl",
    ("Festival de animación, cómic y videojuegos, con conferencias, talleres, mentores y networking.", "Festival of animation, comics and video games, with talks, workshops, mentors and networking."),
    ("La edición 2026 fue en noviembre, unos días en Zapopan y del 10 al 14 en Guadalajara.", "The 2026 edition was in November, a few days in Zapopan and the 10th to 14th in Guadalajara."),
    "https://elfestival.mx/", "elfestival.mx",
    ("La fecha de 2027 no está publicada.", "The 2027 date has not been published.")),
  F("gamacon", "evento", "mxl", ("Mexicali", "Mexicali"), "GAMACON",
    ("Conferencia de negocio para desarrolladores, publishers e inversionistas, con pitch de juegos y citas uno a uno.", "Business conference for developers, publishers and investors, with game pitches and one-on-one meetings."),
    ("La última fue del 4 al 6 de noviembre de 2026. El pitch se solicita en su sitio.", "The last one ran November 4 to 6, 2026. You apply to pitch on their site."),
    "https://gamacon.mx/", "gamacon.mx",
    ("La fecha de 2027 no está publicada.", "The 2027 date has not been published.")),
  F("women-game-jam", "evento", "linea", ("Latinoamérica", "Latin America"), "Women Game Jam",
    ("Game jam para mujeres cis y trans y personas no binarias de Latinoamérica.", "Game jam for cis and trans women and non-binary people in Latin America."),
    ("La décima edición fue del 16 al 18 de octubre de 2026.", "The tenth edition ran October 16 to 18, 2026."),
    "https://www.womengamejam.org/", "womengamejam.org",
    ("La fecha de 2027 no está publicada.", "The 2027 date has not been published.")),
  # Escuelas
  F("uad", "escuela", "gdl linea", ("Guadalajara y en línea", "Guadalajara and online"), "Universidad de Artes Digitales (UAD)",
    ("Licenciatura en Diseño de Videojuegos, en el campus de Guadalajara, e Ingeniería en Desarrollo de Videojuegos, en línea con clases en vivo.", "Bachelor's in Game Design, on the Guadalajara campus, and Engineering in Game Development, online with live classes."),
    ("Las dos páginas dicen que el RVOE está vigente. El ingreso lleva una evaluación de habilidades.", "Both pages say the official recognition (RVOE) is current. Admission includes a skills assessment."),
    "https://uartesdigitales.edu.mx/licenciaturas/diseno-videojuegos", "uartesdigitales.edu.mx"),
  F("uniat", "escuela", "gdl tij slp linea", ("Guadalajara, Tijuana, San Luis Potosí y en línea", "Guadalajara, Tijuana, San Luis Potosí and online"), "UNIAT",
    ("Ingeniería en Programación de Videojuegos y licenciatura en Diseño y Arte para Videojuegos, ocho semestres cada una. También tiene maestría.", "Engineering in Game Programming and a bachelor's in Game Design and Art, eight semesters each. It also has a master's."),
    ("Los siguientes inicios que publica son el 1 de marzo y el 30 de agosto de 2027.", "The next start dates it lists are March 1 and August 30, 2027."),
    "https://uniat.edu.mx/programas-academicos/ingenieria-en-programacion-de-videojuegos/", "uniat.edu.mx"),
  F("uag", "escuela", "gdl", GDL, "Universidad Autónoma de Guadalajara (UAG)",
    ("Ingeniería en Creación de Videojuegos y Entornos Virtuales, presencial, ocho semestres.", "Engineering in Videogame Creation and Virtual Environments, in person, eight semesters."),
    ("La página publica el RVOE y el plan por semestre.", "The page lists the official recognition (RVOE) and the plan by semester."),
    "https://uag.mx/en/profesional/engineering-in-videogame-creation-and-virtual-environments", "uag.mx"),
  F("amerike", "escuela", "gdl cdmx pue", ("Guadalajara, Ciudad de México y Puebla, entre otros", "Guadalajara, Mexico City and Puebla, among others"), "Amerike",
    ("Ingeniería en Desarrollo de Software Interactivo y Videojuegos, y licenciatura en Creación Artística para Videojuegos.", "Engineering in Interactive Software and Game Development, and a bachelor's in Art Creation for Video Games."),
    ("El siguiente inicio de la ingeniería es en agosto de 2027.", "The engineering program next starts in August 2027."),
    "https://amerike.edu.mx/ingenieria-en-desarrollo-de-software-interactivo-y-videojuegos", "amerike.edu.mx",
    ("Tiene cinco campus y la página no deja claro en cuáles se abre cada carrera. Pregunta por el tuyo.", "It has five campuses and the page is not clear on which ones open each program. Ask about yours.")),
  F("sae", "escuela", "cdmx", CDMX, "SAE Institute México",
    ("Licenciaturas en Programación de Videojuegos, presencial, y en Diseño de Videojuegos, mixta. Tres años cada una, por trimestres.", "Bachelor's programs in Game Programming, in person, and Game Design, blended. Three years each, in trimesters."),
    ("Está en la colonia Condesa. Las dos páginas publican su acuerdo de RVOE de la SEP.", "It is in the Condesa neighborhood. Both pages list their SEP recognition (RVOE) number."),
    "https://sae.edu.mx/licenciatura/programacion-de-videojuegos/", "sae.edu.mx"),
  F("up", "escuela", "cdmx", CDMX, "Universidad Panamericana",
    ("Ingeniería en Animación y Videojuegos, en la sede Augusto Rodin.", "Engineering in Animation and Video Games, at the Augusto Rodin site."),
    ("La página publica el RVOE, el perfil de ingreso y testimonios de egresados.", "The page lists the official recognition (RVOE), the applicant profile and alumni testimonials."),
    "https://www.up.edu.mx/educacion-facultad-de-ingenieria-oferta-academica-licenciatura-ingenieria-en-animacion-y-videojuegos/", "up.edu.mx"),
  F("udg-lagos", "escuela", "sjl", ("San Juan de los Lagos, Jalisco", "San Juan de los Lagos, Jalisco"), "Universidad de Guadalajara, CULagos",
    ("Ingeniería en Videojuegos en universidad pública.", "Engineering in Video Games at a public university."),
    ("Abre una vez al año en la sede San Juan y empieza en agosto. El trámite es el de la UDG.", "It opens once a year at the San Juan site and starts in August. You apply through UDG."),
    "https://culagos.udg.mx/oferta/licenciaturas/ivde", "culagos.udg.mx"),
  F("uacj", "escuela", "jrz", ("Ciudad Juárez", "Ciudad Juárez"), "Universidad Autónoma de Ciudad Juárez (UACJ)",
    ("Licenciatura en Diseño Digital de Medios Interactivos en universidad pública, presencial, nueve semestres.", "Bachelor's in Digital Design of Interactive Media at a public university, in person, nine semesters."),
    ("La página publica el plan de estudios y los créditos.", "The page lists the study plan and credits."),
    "https://www.uacj.mx/oferta/IADA_LDDMI.html", "uacj.mx",
    ("Es de medios interactivos, no solo de videojuegos. Lee el plan antes de decidir.", "It covers interactive media, not only games. Read the plan before you decide.")),
  F("uaa", "escuela", "linea", LINEA, "Universidad Autónoma de Aguascalientes (UAA)",
    ("Licenciatura en Desarrollo de Videojuegos y Entornos Virtuales en universidad pública, en modalidad virtual.", "Bachelor's in Video Game and Virtual Environment Development at a public university, fully virtual."),
    ("El folleto trae el perfil de ingreso y las materias del plan 2025.", "The brochure has the applicant profile and the courses of the 2025 plan."),
    "https://uaa.mx/descubretucarrera/ccb/lic-en-desarrollo-de-videojuegos/folleto.pdf", "uaa.mx (PDF)",
    ("El portal de la universidad daba error el 1 de enero; el folleto sí abre.", "The university portal returned an error on January 1; the brochure does open.")),
]
_n = {k: sum(1 for f in FICHAS if f["tipo"] == k) for k in ("comunidad", "evento", "escuela")}
DESC = (f"Directorio de videojuegos en México con filtro por ciudad: {_n['comunidad']} comunidades y espacios, {_n['evento']} eventos y {_n['escuela']} escuelas, "
        "cada uno con su liga oficial. Revisado el 1 de enero de 2027.")
SUB = ("Encuentra con quién hacer juegos, a qué evento ir y dónde estudiar. Filtra por tu ciudad. Cada ficha lleva a su página oficial, abierta el día de la revisión.",
       "Find people to make games with, events to attend and places to study. Filter by your city. Every card links to its official page, opened on the day of the review.")
RESPUESTA = [
  ("Si vas empezando y no conoces a nadie, entra primero a una comunidad en línea: [INDI·ES](https://indi-es.com/) se reúne cada semana y recibe a cualquiera. Luego ve a una game jam. De este directorio, la que tiene registro abierto hoy es la [Global Game Jam del Cenart](https://cenart.gob.mx/eventos/encuentro-global-game-jam-2027/), gratis, del 29 al 31 de enero en la Ciudad de México.",
   "If you are starting out and know nobody, join an online community first: [INDI·ES](https://indi-es.com/) meets every week and welcomes anyone. Then go to a game jam. From this directory, the one with registration open today is the [Global Game Jam at Cenart](https://cenart.gob.mx/eventos/encuentro-global-game-jam-2027/), free, January 29 to 31 in Mexico City."),
  (f"Abajo hay {len(FICHAS)} fichas. Guadalajara con Zapopan y la Ciudad de México son las ciudades con más; si vives en otro lado, empieza por lo que es en línea. ¿Buscas estudios? Están en el [directorio de estudios](database.html) y en la lista de [estudios independientes de México](mexico-indie.html).",
   f"There are {len(FICHAS)} cards below. Guadalajara with Zapopan and Mexico City have the most of any city; if you live elsewhere, start with what is online. Looking for studios? They are in the [studio directory](database.html) and in the list of [indie studios in Mexico](mexico-indie.html)."),
]
ESCUELA = [
  ("Busca el número de RVOE en la página de la carrera y confírmalo con la SEP o con la autoridad de tu estado, según quién lo haya dado.",
   "Find the RVOE number (official recognition) on the program page and confirm it with the SEP or your state authority, depending on who granted it."),
  ("Pregunta en qué campus se abre la carrera y cuándo. Varias escuelas anuncian todos sus campus en la misma página.",
   "Ask which campus opens the program and when. Several schools list all their campuses on the same page."),
  ("Pide ver juegos hechos por alumnos y juégalos. Revisa cuántas materias son de hacer juegos en equipo.",
   "Ask to see games made by students and play them. Check how many courses are about making games in a team."),
  ("Pide por escrito el costo total. Aquí no publicamos colegiaturas porque no las encontramos completas y con fecha en las páginas de las escuelas.",
   "Ask for the total cost in writing. We do not publish tuition here because we did not find it complete and dated on the schools' pages."),
]
NO_ENTRARON = [
  ("**AJIC** (ajic.org.mx): el dominio responde, pero la página está vacía.", "**AJIC** (ajic.org.mx): the domain answers, but the page is blank."),
  ("**Super Indie Games**: la prensa reportó la edición del 3 y 4 de octubre de 2026 en la Ciudad de México. No encontramos su sitio oficial.", "**Super Indie Games**: the press reported an edition on October 3 and 4, 2026 in Mexico City. We did not find its official site."),
  ("**Electronic Game Show**: el dominio que usaba (electronicgameshow.com) hoy es un blog de otra cosa.", "**Electronic Game Show**: the domain it used (electronicgameshow.com) is now an unrelated blog."),
  ("**UVM**: publica un plan de Ingeniería en Desarrollo de Videojuegos en PDF, pero no dice en qué campus se abre.", "**UVM**: it publishes a PDF plan for Engineering in Game Development, but does not say which campus opens it."),
  ("**UNIR México**: su sitio bloquea la consulta automática y no pudimos revisar la carrera.", "**UNIR México**: its site blocks automated visits and we could not review the program."),
  ("**ADD México**: estaba en esta página por error. Es una asociación de agencias de publicidad, no de videojuegos.", "**ADD México**: it was on this page by mistake. It is an association of advertising agencies, not games."),
]
SIGUIENTE = (("Ya sabes a dónde ir. Lleva algo que enseñar y revisa qué fondos y eventos tienen fecha de cierre esta semana.", "You know where to go. Bring something to show and check which funds and events close this week."),
  [("convocatorias.html", "Fondos y eventos con fecha", "Funds and events with dates"), ("guias/primer-trabajo-en-videojuegos-latinoamerica.html", "Guía: tu primer trabajo", "Guide: your first job"), ("entrar.html", "Cómo entrar a la industria", "How to get into the industry")])

def par(tag, p, extra=""):
    return f'<{tag}{extra} data-es="{attr(p[0])}" data-en="{attr(p[1])}">{html.escape(p[0])}</{tag}>'

def tarjeta(f):
    o = [f'        <article class="cv-card rd-card" id="{f["id"]}" data-ciudad="{f["ciudades"]}" data-tipo="{f["tipo"]}">',
         f'          <p class="cv-card__top">{par("span", TIPO1[f["tipo"]], " class=" + chr(34) + "ia-badge" + chr(34))} {par("span", f["lugar"])}</p>',
         f'          <h3>{html.escape(f["nombre"])}</h3>', '          <dl>']
    etiqueta = {"comunidad": ("Cómo entrar", "How to join"), "evento": ("Cuándo", "When"), "escuela": ("Para decidir", "To decide")}[f["tipo"]]
    o.append(f'            <div>{t("dt", "Qué es", "What it is")}{par("dd", f["que"])}</div>')
    o.append(f'            <div>{t("dt", *etiqueta)}{par("dd", f["como"])}</div>')
    if f["ojo"]: o.append(f'            <div class="rd-ojo">{t("dt", "Ojo", "Watch out")}{par("dd", f["ojo"])}</div>')
    o += ['          </dl>',
          f'          <p class="cv-card__foot"><a class="btn btn--ghost btn--sm" href="{f["url"]}" target="_blank" rel="noopener">{f["fuente"]} ↗</a></p>', '        </article>']
    return "\n".join(o)

def chips(k, etiqueta, lista, cuenta):
    o = [f'        <div class="cv-filters" role="group" aria-label="{etiqueta[0]}" data-eco-filter="{k}">',
         "          " + t("span", etiqueta[0], etiqueta[1], ' class="cv-filters__label"'),
         '          <button type="button" class="cv-chip" aria-pressed="true" data-v="" data-es="Todo" data-en="All">Todo</button>']
    for v, es, en in lista:
        n = cuenta(v)
        o.append(f'          <button type="button" class="cv-chip" aria-pressed="false" data-v="{v}" data-es="{attr(es)} ({n})" data-en="{attr(en)} ({n})">{es} ({n})</button>')
    return "\n".join(o + ['        </div>'])

def lista(pares, tag="ul", cls="guia-list"):
    return [f'          <{tag} class="{cls}" data-l="es">'] + [f"            <li>{md(e)}</li>" for e, _ in pares] + [f'          </{tag}>',
            f'          <{tag} class="{cls}" data-l="en" lang="en">'] + [f"            <li>{md(n)}</li>" for _, n in pares] + [f'          </{tag}>']

def cuerpo():
    assert all(c in {x[0] for x in CIUDADES} for f in FICHAS for c in f["ciudades"].split())
    fe, fn = fecha_larga(REVISADA)
    o = ['  <main id="main">', '    <header class="wrap inner-hero">\n      <div class="hero__content">',
         '        ' + t("span", "Ecosistema MX", "Mexico Ecosystem", ' class="hero__badge"'),
         '        ' + t("h1", H1[0], H1[1], ' class="hero__title"'),
         '        ' + t("p", SUB[0], SUB[1], ' class="hero__subtitle lead"'),
         f'        <p class="section__description"><span data-es="Por" data-en="By">Por</span> <a href="https://jorgesuarez.com.mx/">Jorge Suárez</a> · <span data-es="Ligas revisadas el {fe}" data-en="Links checked on {fn}">Ligas revisadas el {fe}</span></p>',
         '      </div>\n    </header>\n',
         '    <section class="wrap inner-section">\n      <article class="guide-article guia">',
         '        <section id="respuesta">\n          ' + t("h2", "Por dónde empezar", "Where to start")]
    o += ["          " + bi("p", e, n) for e, n in RESPUESTA]
    o += ['        </section>', '      </article>\n    </section>\n',
          '    <section class="wrap inner-section" id="directorio" aria-labelledby="directorio-title">', '      <div class="section__header">',
          '        ' + t("h2", "El directorio", "The directory", ' id="directorio-title" class="section__title"'),
          '        ' + t("p", "Elige tu ciudad, luego qué buscas. Una ficha puede aparecer en varias ciudades.", "Pick your city, then what you need. A card can show up under several cities.", ' class="section__description"'),
          '      </div>', '      <div class="cv-tools">',
          chips("ciudad", ("Ciudad", "City"), CIUDADES, lambda v: sum(1 for f in FICHAS if v in f["ciudades"].split())),
          chips("tipo", ("Tipo", "Type"), TIPOS, lambda v: _n[v]), '      </div>',
          '      <p class="cv-empty" role="status" data-eco-empty hidden data-es="Todavía no hay fichas con esa combinación. Prueba con «En línea o todo el país»." data-en="No cards match that combination yet. Try “Online or nationwide”.">Todavía no hay fichas con esa combinación. Prueba con «En línea o todo el país».</p>',
          '      <div class="cv-grid rd-grid">']
    o += [tarjeta(f) for f in FICHAS]
    o += ['      </div>', '    </section>\n', '    <section class="wrap inner-section">\n      <article class="guide-article guia">',
          '        <section id="escuela">\n          ' + t("h2", "Antes de pagar una escuela", "Before you pay for a school")] + lista(ESCUELA)
    o += ['        </section>', '        <section id="no-entraron">\n          ' + t("h2", "Lo que no entró y por qué", "What did not make it, and why")] + lista(NO_ENTRARON)
    o += ["          " + bi("p", "¿Falta tu comunidad, tu evento o tu escuela? [Abre un aviso en GitHub](https://github.com/jorgefsb/game-industry-resources/issues) con la liga oficial y la ciudad. Las fuentes del sitio están en [Fuentes y gracias](gracias.html).", "Is your community, event or school missing? [Open an issue on GitHub](https://github.com/jorgefsb/game-industry-resources/issues) with the official link and the city. The site's sources are in [Sources and thanks](gracias.html)."),
          '        </section>', '      </article>\n    </section>\n', '    <section class="wrap inner-section" id="siguiente">\n      <div class="section__header">',
          '        ' + t("h2", "Tu siguiente paso", "Your next step", ' class="section__title"'),
          '        ' + t("p", SIGUIENTE[0][0], SIGUIENTE[0][1], ' class="section__description"'), '      </div>\n      <div class="inner-actions">']
    for i, (u, le, ln) in enumerate(SIGUIENTE[1]):
        o.append(f'        <a href="{u}" class="btn btn--{"primary" if i == 0 else "ghost"}" data-es="{attr(le)}" data-en="{attr(ln)}">{html.escape(le)}</a>')
    o += ['      </div>\n    </section>\n', BOLETIN.replace("La próxima guía, en tu correo", "Lo nuevo del gamedev de Latinoamérica, en tu correo").replace("The next guide, in your inbox", "What is new in Latin American gamedev, in your inbox"), '  </main>\n']
    return "\n".join(o)

def ld():
    url = BASE + "/ecosistema"
    g = [{"@type": "Article", "@id": url + "#articulo", "headline": H1[0], "description": DESC, "inLanguage": ["es-MX", "en"],
          "datePublished": PUBLICADA, "dateModified": REVISADA, "mainEntityOfPage": url,
          "author": {"@type": "Person", "@id": PERSON, "name": "Jorge Suárez", "url": "https://jorgesuarez.com.mx"},
          "publisher": {"@id": PERSON}, "image": BASE + "/assets/og/gamedev-home.jpg"},
         {"@type": "ItemList", "name": "Comunidades, eventos y escuelas de videojuegos en México", "numberOfItems": len(FICHAS),
          "itemListElement": [{"@type": "ListItem", "position": i, "name": f["nombre"], "url": f["url"]} for i, f in enumerate(FICHAS, 1)]}]
    return '  <script type="application/ld+json">\n  ' + json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False) + '\n  </script>\n'
