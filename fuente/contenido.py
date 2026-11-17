# -*- coding: utf-8 -*-
"""Contenido del sitio gladysdiaz.mx.

Prefijos de imagen (rutas de origen):
  C: imágenes extraídas del Catálogo 2022 (alta resolución)
  V: imágenes extraídas del CV 2018
  P: imágenes del Portafolio de trayectoria (docx)
  A: imágenes de Invitación Aves (docx)
  D: archivos sueltos de la carpeta Dropbox (@GLADYSDIAZ.COM)
Cada imagen es una tupla (origen, texto alternativo) o un dict con opciones extra
(rot: grados, recorte: (x0,y0,x1,y1) en fracciones).
"""

SITIO = {
    "nombre": "Gladys Díaz",
    "subtitulo": "Escultora",
    "nombre_completo": "Gladys Ruby Díaz Negrón",
    "dominio": "https://gladysdiaz.mx",
    "correo": "diaznegron@gmail.com",
    "ciudad": "Mérida, Yucatán, México",
    "anio": 2026,
    "descripcion": "Gladys Díaz, escultora y artista plástica de Mérida, Yucatán. "
                   "Escultura en bronce, resina, piedra y terracota, acuarela, restauración y obra pública.",
    # Redes: dejar vacío hasta que existan. En modo previa se muestran como espacio reservado.
    "redes": {"instagram": "", "facebook": "", "youtube": ""},
}

# ---------------------------------------------------------------- MENÚ
MENU = [
    {"t": "Trayectoria", "sub": [
        ("Semblanza", "semblanza.html"),
        ("Exposiciones", "exposiciones.html"),
        ("Premios y reconocimientos", "premios.html"),
        ("Publicaciones", "publicaciones.html"),
    ]},
    {"t": "Obra", "grupos": [
        ("Escultura", [("Bronce", "escultura-bronce.html"), ("Resina", "escultura-resina.html"),
                       ("Piedra", "escultura-piedra.html"), ("Terracota", "escultura-terracota.html")]),
        ("Pintura", [("Acuarela", "pintura-acuarela.html"), ("Óleo", "pintura-oleo.html")]),
        ("Obra pública", [("Restauración y obra pública", "restauracion-obra-publica.html")]),
    ]},
    {"t": "Arquitectura y conservación", "href": "arquitectura-conservacion.html"},
    {"t": "Docencia", "href": "docencia.html"},
    {"t": "Prensa", "href": "prensa.html"},
    {"t": "Contacto", "href": "contacto.html"},
]

# ---------------------------------------------------------------- CATEGORÍAS DE OBRA
CATEGORIAS = {
    "bronce":    {"titulo": "Bronce", "familia": "Escultura", "archivo": "escultura-bronce.html",
                  "intro": "Piezas fundidas en bronce, muchas de pequeño formato, con pátinas que van del café natural a los verdes y azules."},
    "resina":    {"titulo": "Resina", "familia": "Escultura", "archivo": "escultura-resina.html",
                  "intro": "Figuras de gran formato en resina sintética y fibra de vidrio, con acabados que imitan el bronce y la piedra."},
    "piedra":    {"titulo": "Piedra", "familia": "Escultura", "archivo": "escultura-piedra.html",
                  "intro": "Talla directa sobre la piedra de Yucatán: el cincel y el martillo en contacto con el material."},
    "terracota": {"titulo": "Terracota", "familia": "Escultura", "archivo": "escultura-terracota.html",
                  "intro": "El primer paso de la creación es dialogar con el barro. Piezas modeladas y cocidas, algunas a alta temperatura."},
    "acuarela":  {"titulo": "Acuarela", "familia": "Pintura", "archivo": "pintura-acuarela.html",
                  "intro": "Aves de la península de Yucatán observadas y pintadas una a una, como símbolos de vida, memoria y equilibrio ecológico."},
    "oleo":      {"titulo": "Óleo", "familia": "Pintura", "archivo": "pintura-oleo.html",
                  "intro": "Pintura al óleo de formato mediano, con la naturaleza y las aves de la región como tema."},
}
FAMILIAS = {"Escultura": ["bronce", "resina", "piedra", "terracota"], "Pintura": ["acuarela", "oleo"]}

# ---------------------------------------------------------------- OBRAS
# pend: lista de claves de PENDIENTES que afectan a la obra
OBRAS = [
    # ---------------- RESINA
    {"slug": "timidez", "titulo": "Timidez", "cat": "resina", "tecnica": "Resina sintética",
     "medidas": "50 × 60 × 90 cm", "anio": "2009",
     "frase": "Romper la timidez ante las adversidades puede ser la puerta para alcanzar grandes fortalezas.",
     "nota": "Con esta obra obtuvo el primer lugar en escultura de la II Bienal Internacional de Arte Contemporáneo de Argentina (Centro Cultural Borges, Buenos Aires, 2014).",
     "imgs": [("C:c-006-004.jpg", "Timidez, escultura en resina de una niña sentada que abraza sus piernas"),
              ("C:c-040-066.jpg", "Timidez exhibida en el Centro Cultural Borges, Buenos Aires")],
     "pend": ["C2"]},
    {"slug": "nostalgia", "titulo": "Nostalgia", "cat": "resina", "tecnica": "Piedra y resina",
     "medidas": "1.20 × 0.50 × 0.50 m", "anio": "",
     "frase": "Nada causa más nostalgia que ver la piedra lista para trabajar y no contar con el tiempo suficiente para hacerlo.",
     "nota": "Presentada en la exposición colectiva «Homenaje a Enrique Herrera Marín», Teatro José Peón Contreras (2013).",
     "imgs": [("C:c-009-009.jpg", "Nostalgia, figura recostada sobre una esfera calada de piedra, en un jardín"),
              ("C:c-008-006.jpg", "Nostalgia en el jardín con una esfera de piedra"),
              ("D:03.-ESCULTURA/NOSTALGIA.jpg", "Nostalgia sobre el césped")]},
    {"slug": "la-diosa-de-la-tierra", "titulo": "La diosa de la tierra", "cat": "resina", "tecnica": "Resina sintética",
     "medidas": "0.60 × 0.50 × 1.20 m", "anio": "",
     "frase": "Con el mundo en sus manos.",
     "nota": "Vestida con hipil bordado y recostada como un chac mool, sostiene un mundo sobre el vientre. Es una de las piezas favoritas de la artista.",
     "imgs": [("C:c-010-010.jpg", "La diosa de la tierra, figura recostada que sostiene una esfera calada"),
              ("A:image8.jpeg", "La diosa de la tierra en el Gran Museo del Mundo Maya")]},
    {"slug": "enojo", "titulo": "Enojo", "cat": "resina", "tecnica": "Resina sintética",
     "medidas": "60 × 40 × 80 cm", "anio": "",
     "frase": "No estoy enojada ni contigo ni por ti; mi enojo es con aquellos que no comprenden el cariño y la protección que necesita un niño.",
     "nota": "Seleccionada para el Encuentro Internacional de Escultores de El Palmar, Uruguay.",
     "imgs": [("C:c-012-012.jpg", "Enojo, niña sentada con las manos en las mejillas")],
     "pend": ["C1"]},
    {"slug": "mirando-a-futuro", "titulo": "Mirando a futuro", "cat": "resina", "tecnica": "Fibra de vidrio y resina",
     "medidas": "50 × 60 × 100 cm", "anio": "",
     "frase": "Proyectando las metas que queremos alcanzar.",
     "imgs": [("C:c-015-018.jpg", "Mirando a futuro, joven sentada sobre un bloque blanco"),
              ("C:c-014-014.jpg", "Mirando a futuro en exterior")]},
    {"slug": "eva", "titulo": "Eva", "cat": "resina", "tecnica": "Resina sintética",
     "medidas": "0.80 × 0.35 × 1.80 m", "anio": "",
     "frase": "Soñar despierto.",
     "imgs": [("D:03.-ESCULTURA/2.-EVA.jpg", "Eva, figura femenina recostada boca abajo")]},

    # ---------------- BRONCE
    {"slug": "identidad-maya", "titulo": "Identidad maya", "cat": "bronce", "tecnica": "Bronce",
     "medidas": "15 × 30 × 15 cm", "anio": "2016",
     "frase": "Homenaje a Egipto, cuna de la civilización. De la mastaba egipcia surge el caracol, que para los mayas representa el número cero; de él surge el mestizaje, representado por una mujer que porta el hipil yucateco.",
     "nota": "Expuesta en el Museo Ahmed Shawky de Giza, Egipto, en la exposición internacional «Homenaje a Egipto y su cultura» (marzo de 2016).",
     "imgs": [("C:c-023-029.jpg", "Identidad maya, mujer con hipil que surge de un caracol sobre una base piramidal"),
              ("C:c-001-000.jpg", "Identidad maya, detalle"),
              ("C:c-047-074.jpg", "La artista durante el proceso de Identidad maya")],
     "pend": ["C4"]},
    {"slug": "lectura-ii", "titulo": "Lectura II", "cat": "bronce", "tecnica": "Bronce",
     "medidas": "15 × 30 × 15 cm", "anio": "",
     "frase": "Cuidando el mayor legado que podemos dejar a la niñez: el gusto por la lectura.",
     "imgs": [("C:c-018-024.jpg", "Lectura II, niña recostada que lee sobre una base de mármol negro")],
     "pend": ["C3", "C4"]},
    {"slug": "pensando-en-ti", "titulo": "Pensando en ti", "cat": "bronce", "tecnica": "Bronce",
     "medidas": "15 × 30 × 15 cm", "anio": "",
     "frase": "Los pensamientos más hermosos son los que se basan en el bien del prójimo.",
     "nota": "Donada a Impulso Universitario en 2013 dentro del programa «El arte por la educación».",
     "imgs": [("C:c-020-027.jpg", "Pensando en ti, figura recostada sobre una base de roca")],
     "pend": ["C4"]},
    {"slug": "timidez-bronce", "titulo": "Timidez (bronce)", "cat": "bronce", "tecnica": "Bronce",
     "medidas": "15 × 17 × 35 cm", "anio": "2022",
     "frase": "Romper la timidez ante las adversidades puede ser la puerta para alcanzar grandes fortalezas.",
     "imgs": [("C:c-026-033.jpg", "Timidez en bronce, figura encogida que abraza sus rodillas")]},
    {"slug": "dejame-que-te-cuente", "titulo": "Déjame que te cuente", "cat": "bronce", "tecnica": "Bronce, pequeño formato",
     "medidas": "10 × 11 × 10 cm y 10 × 8 × 10 cm", "anio": "",
     "frase": "Una niña lee y otra escucha: el par se presenta junto.",
     "imgs": [("D:03.-ESCULTURA/A-DEJAME QUE TE CUENTE.JPG", "Déjame que te cuente, par de niñas en bronce: una lee y otra escucha"),
              ("D:03.-ESCULTURA/AA -DEJAME QUE TE CUENTe 1.jpg", "Déjame que te cuente, niña que lee"),
              ("C:c-034-050.jpg", "Déjame que te cuente, niña con las manos en las mejillas"),
              ("D:03.-ESCULTURA/11.- DEJAME QUE TE CUENTE.jpg", "Déjame que te cuente, vista lateral")]},
    {"slug": "dejame-que-te-cuente-verde", "titulo": "Déjame que te cuente (pátina verde)", "cat": "bronce",
     "tecnica": "Bronce patinado en verdes, pequeño formato", "medidas": "10 × 11 × 10 cm", "anio": "",
     "imgs": [("D:03.-ESCULTURA/1.- DEJAME QUE TE CUENTE -CH-PATINA.jpg", "Déjame que te cuente con pátina verde"),
              ("C:c-037-060.jpg", "Déjame que te cuente con pátina verde, vista frontal"),
              ("D:03.-ESCULTURA/IMG_2828.JPG", "La pieza sobre la mano, para apreciar su escala")]},
    {"slug": "enojo-pequeno-formato", "titulo": "Enojo (pequeño formato)", "cat": "bronce",
     "tecnica": "Bronce patinado en verdes", "medidas": "10 × 8 × 10 cm", "anio": "",
     "imgs": [("C:c-036-058.jpg", "Enojo en bronce de pequeño formato, pátina verde"),
              ("D:03.-ESCULTURA/ENOJO PERFIL.jpg", "Enojo en bronce, perfil")],
     "pend": ["E5"]},
    {"slug": "memoria-de-mis-recuerdos", "titulo": "Memoria de mis recuerdos (Chiapas)", "cat": "bronce",
     "tecnica": "Bronce", "medidas": "10 × 20 × 10 cm", "anio": "",
     "frase": "Una figura femenina añora los recuerdos de su tierra.",
     "imgs": [("C:c-039-064.jpg", "Memoria de mis recuerdos, mujer chiapaneca sentada sobre piedra"),
              ("C:c-038-062.jpg", "Memoria de mis recuerdos, otra vista")]},

    # ---------------- PIEDRA
    {"slug": "purux", "titulo": "Purux", "cat": "piedra", "tecnica": "Piedra", "medidas": "60 cm de diámetro", "anio": "",
     "frase": "Palabra maya que significa «gordito», tomada de los regionalismos yucatecos.",
     "nota": "La artista se retrató sosteniendo esta pieza en su autorretrato escultórico «La puruxita».",
     "imgs": [("C:c-027-037.jpg", "Purux, figura redonda encogida sobre sí misma")]},
    {"slug": "sueno-de-volar", "titulo": "Sueño de volar", "cat": "piedra", "tecnica": "Piedra, talla directa",
     "medidas": "1.20 × 0.70 × 1.20 m", "anio": "1996",
     "frase": "Soñar con la libertad para emprender el vuelo.",
     "nota": "Donada al acervo del Museo de Arte Contemporáneo Ateneo de Yucatán (MACAY) en 1996.",
     "imgs": [("C:c-032-046.jpg", "Sueño de volar, figura alada tallada en piedra rosada en un jardín")],
     "pend": ["E1"]},
    {"slug": "tun-ha", "titulo": "Tun Ha (piedra de agua)", "cat": "piedra", "tecnica": "Piedra naranja, talla directa",
     "medidas": "60 cm de diámetro", "anio": "2013",
     "frase": "Combinación de piedra y agua: una mujer atrapa el agua entre sus manos para beber.",
     "nota": "Realizada en el II Simposio de Escultura en Yucatán y donada al Centro Estatal de las Artes (2013).",
     "imgs": [("C:c-033-048.jpg", "Tun Ha, escultura redonda de piedra naranja")],
     "pend": ["E2"]},

    # ---------------- TERRACOTA
    {"slug": "lectura-i", "titulo": "Lectura I", "cat": "terracota", "tecnica": "Terracota", "medidas": "15 × 30 × 15 cm", "anio": "",
     "frase": "Cuidando el mayor legado que podemos dejar a la niñez: el gusto por la lectura.",
     "imgs": [("D:03.-ESCULTURA/1,- LECTURA II.JPG", "Lectura I, niña de terracota recostada que lee, sobre base negra"),
              ("C:c-028-039.jpg", "Lectura I, vista posterior"),
              ("C:c-029-040.jpg", "Lectura I, vista lateral")],
     "pend": ["C3", "C4"]},
    {"slug": "tin-horoch", "titulo": "Tin horoch", "cat": "terracota", "tecnica": "Terracota", "medidas": "20 × 20 × 30 cm", "anio": "",
     "frase": "De nuestros juegos tradicionales, el tin horoch es de los más apreciados por la niñez: solo necesita un hilo y un botón o una corcholata.",
     "imgs": [("C:c-030-042.jpg", "Tin horoch, niño sentado que juega con un hilo")]},
    {"slug": "enigma", "titulo": "Enigma", "cat": "terracota", "tecnica": "Terracota de alta temperatura", "medidas": "15 × 40 × 30 cm", "anio": "",
     "frase": "Mujer, un enigma a descubrir.",
     "nota": "Donada a la Pinacoteca Juan Ramón Chan, Mérida (2012).",
     "imgs": [{"src": "C:c-031-044.jpg", "mask": "C:c-031-045.jpg", "alt": "Enigma, mujer sentada en terracota"}],
     "pend": ["E3"]},

    # ---------------- ACUARELA
    {"slug": "papamoscas", "titulo": "Papamoscas", "cat": "acuarela", "tecnica": "Acuarela", "medidas": "34 × 42 cm", "anio": "2020",
     "imgs": [("P:image1.jpeg", "Acuarela de un papamoscas rojo sobre una rama")], "pend": ["P1"]},
    {"slug": "tirano", "titulo": "Tirano", "cat": "acuarela", "tecnica": "Acuarela", "medidas": "34 × 42 cm", "anio": "2020",
     "imgs": [("P:image2.png", "Acuarela de un tirano de vientre amarillo sobre un tronco")], "pend": ["P1"]},
    {"slug": "matraca", "titulo": "Matraca", "cat": "acuarela", "tecnica": "Acuarela", "medidas": "34 × 42 cm", "anio": "2020",
     "imgs": [("P:image3.png", "Acuarela de una matraca sobre fondo verde")], "pend": ["P1"]},
    {"slug": "centzontle-tropical", "titulo": "Centzontle tropical", "cat": "acuarela", "tecnica": "Acuarela", "medidas": "34 × 42 cm", "anio": "2020",
     "imgs": [("P:image4.png", "Acuarela de un centzontle tropical con una semilla en el pico")], "pend": ["P1"]},
    {"slug": "pelicano-cafe", "titulo": "Pelícano café", "cat": "acuarela", "tecnica": "Acuarela", "medidas": "34 × 42 cm", "anio": "2020",
     "imgs": [("P:image5.png", "Acuarela de un pelícano café sobre el agua")], "pend": ["P1"]},
    {"slug": "tucancillo-collarejo", "titulo": "Tucancillo collarejo", "cat": "acuarela", "tecnica": "Acuarela", "medidas": "34 × 42 cm", "anio": "2020",
     "imgs": [("P:image6.png", "Acuarela de un tucancillo collarejo sobre una rama")], "pend": ["P1"]},

    # ---------------- ÓLEO
    {"slug": "a-la-sombra", "titulo": "A la sombra", "cat": "oleo", "tecnica": "Óleo", "medidas": "70 × 100 cm", "anio": "2025",
     "frase": "Especie: caracara (Caracara plancus).",
     "imgs": [("P:image8.jpeg", "Óleo de un caracara posado sobre una rama")], "pend": ["P2"]},
    {"slug": "ave-rapaz", "titulo": "Ave rapaz (título por confirmar)", "cat": "oleo", "tecnica": "Por confirmar", "medidas": "", "anio": "",
     "imgs": [("P:image7.jpeg", "Pintura de un ave rapaz oscura de pico curvo")], "pend": ["P4"]},
    {"slug": "y-te-encontre", "titulo": "Y te encontré", "cat": "oleo", "tecnica": "Óleo", "medidas": "100 × 70 cm", "anio": "",
     "frase": "Una mujer con un quetzal.",
     "imgs": [], "pend": ["P3"]},
]

# ---------------------------------------------------------------- INICIO
CARRUSEL = [
    {"obra": "la-diosa-de-la-tierra", "img": "C:c-010-010.jpg", "ajuste": "cover"},
    {"obra": "nostalgia", "img": "C:c-008-008.jpg", "ajuste": "cover"},
    {"obra": "lectura-ii", "img": "C:c-018-024.jpg", "ajuste": "contain"},
    {"obra": "eva", "img": "D:03.-ESCULTURA/2.-EVA.jpg", "ajuste": "cover"},
    {"obra": "pensando-en-ti", "img": "C:c-020-027.jpg", "ajuste": "contain"},
    {"obra": "enojo", "img": "C:c-012-012.jpg", "ajuste": "contain"},
    {"pend": "I1"},
]
CITA = ("La escultura es una combinación de imaginación sin límites, con un toque de sentimiento "
        "que necesitamos realizar y compartir.")

# ---------------------------------------------------------------- SEMBLANZA
SEMBLANZA = {
    "banner": "C:c-045-072.jpg",
    "retrato": "C:c-047-074.jpg",
    "parrafos": [
        "Gladys Ruby Díaz Negrón es artista visual con más de 40 años de trayectoria en las artes plásticas. "
        "Se ha desarrollado principalmente en la escultura, la pintura y la acuarela, y su obra se caracteriza por una profunda "
        "relación con la naturaleza, la identidad cultural y el territorio, con especial énfasis en la fauna de la península de Yucatán.",
        "En su quehacer escultórico ha encontrado en su gente la inspiración: busca exaltar las vivencias de la vida diaria, "
        "las costumbres populares y la indumentaria, y plasma el orgullo por el traje típico del mestizaje yucateco. "
        "Sus padres le inculcaron desde niña el amor por la cultura maya y por su tierra, y esos recuerdos de infancia "
        "toman forma en piedra, bronce, terracota y resina.",
        "Estudió dibujo, pintura, escultura, talla en piedra, grabado e historia del arte en la Escuela de Bellas Artes de Yucatán, "
        "además de solfeo y ballet clásico. Es arquitecta, licenciada en Matemáticas y maestra en Conservación Arquitectónica, "
        "con estudios de doctorado en Análisis Estratégico y Desarrollo Sustentable, y se especializó en la restauración "
        "y conservación de materiales pétreos.",
        "Ha participado en más de 100 exposiciones colectivas y ha presentado exposiciones individuales en el Gran Museo del Mundo Maya, "
        "el Centro Cultural Olimpo, el Museo de Arte Contemporáneo Ateneo de Yucatán, la Biblioteca José Martí y la galería del "
        "Teatro José Peón Contreras. En 2014 obtuvo el primer lugar en escultura en la II Bienal Internacional de Arte Contemporáneo "
        "de Argentina, y su obra ha viajado a Uruguay y a Egipto.",
        "En los últimos años su producción pictórica se ha concentrado en la acuarela, con la representación de aves como símbolos de memoria, "
        "equilibrio ecológico y vida. A través de un trabajo minucioso de observación, estudio de especies y dominio técnico, "
        "su obra integra una dimensión artística y educativa que acerca al público a la biodiversidad local.",
        "Paralelamente ha desarrollado una importante labor formativa como docente y tallerista, impartiendo cursos y charlas de "
        "pintura y acuarela. Reside y trabaja en Mérida, Yucatán, donde continúa produciendo obra y desarrollando proyectos que "
        "dialogan con el entorno natural y la identidad cultural de la región.",
    ],
    "formacion_arte": [
        ("Modelado en barro", "1968–1972", "Mtro. Manuel Cachón Ortegón"),
        ("Dibujo", "1969–1972", "Prof. Ernesto Celis"),
        ("Pintura", "1972–1978", "Mtro. Manuel Lizama"),
        ("Historia del arte", "1972–1978", "Mtro. Emilio Vera Granados"),
        ("Anatomía artística", "1972–1978", "Mtro. Arturo Acosta"),
        ("Grabado", "1973–1977", "Mtro. Emilio Vera Granados"),
        ("Talla en piedra", "1973–1980", "Mtro. Manuel Cachón Ortegón"),
        ("Escultura", "1977–1980", "Mtro. Manuel Cachón Ortegón"),
    ],
    "formacion_academica": [
        "Arquitectura",
        "Licenciatura en Matemáticas",
        "Maestría en Conservación Arquitectónica",
        "Doctorado en Análisis Estratégico y Desarrollo Sustentable",
    ],
    "texto_peraza": ("Gladys Díaz es también orgánica, sensible, escultora por exigencia existencial; como nuestros ancestros mayas, "
                     "talladora de piedra sobre esa rica variedad de cantera fósil que emergió del mar, con historia y raíces."),
}

# ---------------------------------------------------------------- EXPOSICIONES
# tipo: ind (individual), cur (organizada o coordinada por ella), col (colectiva)
# intl: True si fue fuera de México
EXPOSICIONES = [
    ("2025", "ind", "Aves del cielo maya", "Exposición de acuarelas dedicada a las aves cantoras. FILEY – UADY, Centro de Convenciones Yucatán Siglo XXI, Mérida. 22 al 30 de marzo.", False),
    ("2025", "cur", "Guardianes del cielo: aves rapaces", "Exposición colectiva coordinada por la artista. Centro Cultural Casamata, Mérida. Inauguración: 19 de septiembre.", False),
    ("2025", "cur", "Nido y vuelo: la maternidad de las aves desde la perspectiva femenina", "Con Amazilias, Red de Observadoras de Aves en México. Centro Cultural José Martí, Mérida. Inauguración: 9 de mayo.", False),
    ("2025", "cur", "Cultura y naturaleza del Mayab", "Exposición organizada por la artista. Centro Cultural José Martí, Mérida. Del 24 de octubre al 20 de noviembre.", False),
    ("2024", "col", "Reinterpretaciones pictóricas: un juego de luz y sombra", "La Noche Blanca 18. Fototeca Pedro Guerra y colectiva coordinada por el Mtro. Manuel May Tilán. Museo de la Ciudad, Mérida. 30 de noviembre.", False),
    ("2024", "cur", "Alas de libertad", "Serie de pinturas y bajorrelieves sobre la importancia de conservar a las aves en libertad. Organizada por la artista. Centro Cultural José Martí, Mérida. 17 de mayo al 3 de junio.", False),
    ("2016", "col", "Homenaje a Egipto y su cultura", "Exposición internacional con la escultura «Identidad maya». Museo Ahmed Shawky, Giza, Egipto. 17 al 31 de marzo.", True),
    ("2016", "col", "11.º Encuentro Internacional de Escultores", "Realización de la escultura «Tocando sueños». El Palmar, Uruguay. Abril.", True),
    ("2016", "col", "III Bienal Internacional de Arte Contemporáneo de Argentina", "Seleccionada. Centro Cultural Borges, Buenos Aires.", True),
    ("2016", "col", "Los amigos de Art Ho", "Valladolid, Yucatán. Octubre.", False),
    ("2015", "col", "10.º Encuentro Internacional de Escultores", "Con la escultura «Enojo». El Palmar, Uruguay. Abril.", True),
    ("2015", "col", "Aniversario de Mérida", "Galería Picheta, Mérida.", False),
    ("1990–2015", "col", "Exposiciones de Semana Santa", "Participación anual.", False),
    ("2014", "col", "II Bienal Internacional de Arte Contemporáneo de Argentina", "Primer lugar en escultura con «Timidez». Centro Cultural Borges, Buenos Aires.", True),
    ("2014", "col", "Impulso Universitario", "Con la escultura «El abrazo», talla directa en piedra.", False),
    ("2013–2014", "ind", "Escultura urbana", "Gran Museo del Mundo Maya, Mérida. Proyecto seleccionado de FICMAYA.", False),
    ("2013", "ind", "Expositor de obra", "Semana de la Arquitectura, Escuela de Arquitectura de la UADY. Septiembre.", False),
    ("2013", "col", "Homenaje a Enrique Herrera Marín", "Con la escultura «Nostalgia». Galería Callejón del Congreso, Teatro José Peón Contreras. Septiembre.", False),
    ("2013", "col", "Cielo y Tierra", "Con la escultura en cerámica de alta temperatura «Tú mi cielo, yo tu tierra». Galería principal del Teatro José Peón Contreras. Agosto.", False),
    ("2013", "col", "Impulso Universitario", "Con la escultura en bronce «Pensando en ti».", False),
    ("2011–2012", "col", "Exposiciones en la Universidad Anáhuac Mayab", "Mérida.", False),
    ("2010", "ind", "Escultura", "20 obras, 10 de gran formato, en piedra, bronce, terracota y resina. Salas 1 y 2 del Centro Cultural Olimpo, Mérida.", False),
    ("2010", "col", "Autorretrato", "Galería José Peón Contreras, Mérida.", False),
    ("2010", "col", "Protección del medio ambiente", "Centro Cultural Olimpo, Mérida.", False),
    ("2007", "ind", "Exposición individual", "Museo de Arte Contemporáneo, Mérida.", False),
    ("2004", "ind", "Recuerdos", "Galería de la Biblioteca José Martí, Mérida.", False),
    ("2003", "col", "Grandes obras en pequeño formato", "Estudio 59, Mérida. 13 de diciembre.", False),
    ("2003", "col", "Huellas de vida o muerte", "Estudio 59, Mérida. 1 de noviembre.", False),
    ("1998", "col", "El salón de la mujer", "Galería José Peón Contreras, Mérida. 19 de octubre al 30 de noviembre.", False),
    ("1995", "ind", "Retrospectiva", "Galería de Bellas Artes del Teatro José Peón Contreras, Mérida. 16 de marzo.", False),
    ("1995", "col", "Colectiva 95", "Galería Art'Hó, Mérida. 15 al 30 de diciembre.", False),
    ("1995", "col", "Visión plástica 95", "Galería Art'Hó, Mérida. 6 de enero.", False),
    ("1994", "col", "Treinta años / cien obras: los egresados de la FAUADY", "Mérida. 17 de noviembre.", False),
    ("1994", "col", "¿Y la escultura qué?", "Galería José Peón Contreras, Mérida. Noviembre.", False),
    ("1994", "col", "Artistas de Mérida", "Museo de Arte Contemporáneo, Mérida.", False),
    ("1991", "col", "La mujer y el arte", "Galería Casa de España, Mérida. 14 de febrero.", False),
    ("1989", "col", "Obras de la III Bienal de Artes Visuales", "Galería Guadalupe Posada, Ciudad de México.", False),
    ("1987", "col", "Obras de la II Bienal de Artes Visuales", "Galería Guadalupe Posada, Ciudad de México.", False),
]
CARTELES = [
    ("A:image1.png", "Cartel de la exposición Alas de libertad, 2024"),
    ("P:image9.jpeg", "Cartel de Nido y vuelo, 2025"),
    ("P:image15.jpeg", "Cartel de Guardianes del cielo: aves rapaces, 2025"),
    ("P:image13.jpeg", "Cartel de Aves del cielo maya, FILEY 2025"),
    ("A:image3.png", "Cartel de La Noche Blanca 18, 2024"),
    ("A:image2.png", "Cartel de Cultura y naturaleza del Mayab"),
]
FOTOS_EXPO = [
    ("V:v-083-343.jpg", "Exposición Escultura en el Centro Cultural Olimpo, 2010"),
    ("V:v-073-294.jpg", "La artista con una de sus esculturas en el Gran Museo del Mundo Maya"),
    ("A:image10.jpeg", "Sala de la II Bienal Internacional de Arte Contemporáneo en el Centro Cultural Borges, Buenos Aires"),
    ("P:image10.jpeg", "La artista junto a sus acuarelas"),
    ("A:image9.jpeg", "Encuentro Internacional de Escultores en El Palmar, Uruguay"),
    ("P:image19.jpeg", "Inauguración de una exposición en el Centro Cultural José Martí"),
]

# ---------------------------------------------------------------- PREMIOS
PREMIOS = [
    ("2014", "Primer lugar en escultura", "II Bienal Internacional de Arte Contemporáneo de Argentina, Centro Cultural Borges, Buenos Aires, con la obra «Timidez»."),
    ("2013", "Proyecto seleccionado «Esculturas urbanas»", "Festival Internacional de la Cultura Maya (FICMAYA), Gran Museo del Mundo Maya, Mérida."),
    ("2013", "Seleccionada para el II Simposio de Escultura en Yucatán", "Instituto de Cultura de Yucatán."),
    ("2013", "Reconocimiento «Expositor de obra»", "Semana de la Arquitectura, Escuela de Arquitectura de la UADY."),
    ("2013", "Propuesta «Educarte»", "Constancia de participación en el Concurso IDEA (Innovación, Desarrollo y Educación) de la Universidad Anáhuac Mayab. La artista obtuvo además el tercer lugar en ese concurso."),
    ("2012", "Seleccionada por el Ayuntamiento de Mérida", "Para la divulgación de obras artísticas en Plataforma Cero Uno."),
    ("2016", "Seleccionada para exponer en el Museo Ahmed Shawky", "Giza, Egipto."),
    ("2016", "Seleccionada para la III Bienal Internacional de Arte Contemporáneo de Argentina", "Centro Cultural Borges, Buenos Aires."),
    ("2015 y 2016", "Seleccionada para el Encuentro Internacional de Escultores", "El Palmar, Uruguay."),
    ("2014", "Reconocimiento por el taller «Esculturas urbanas»", "XII Semana de la Arquitectura, Universidad Modelo."),
    ("1991", "Ganadora del concurso de logotipo de la IV Bienal de Artes Visuales", "Su diseño quedó como imagen de la bienal. Instituto de Cultura de Yucatán."),
    ("1990", "Diploma de participación", "Concurso de la Sociedad Mexicana de Zoología, A. C."),
    ("1989", "Seleccionada en la III Bienal de Artes Visuales", "Con la escultura en barro «Mujer con niño hetz-mek». Instituto de Cultura de Yucatán."),
    ("1987", "Seleccionada en la II Bienal de Artes Visuales", "Con la escultura en piedra «La derrota». Instituto de Cultura de Yucatán."),
    ("2025", "Constancias de la FILEY", "Como expositora de «Aves del cielo maya» y como ponente de la lotería de aves."),
    ("2025", "Constancias de la UADY", "Por el taller «Aprendiendo a pintar» y la exposición «Libros en lienzo: pinturas que cuentan»."),
    ("2023", "Reconocimiento por el curso básico de fotografía de naturaleza para la conservación", "Foto Expediciones Yucatán, Reserva Natural Komchén de los Pájaros."),
]
PREMIOS.sort(key=lambda p: p[0][:4], reverse=True)
PREMIO_FOTOS = [
    ("C:c-042-068.jpg", "La artista con el reconocimiento del primer lugar en la Bienal de Argentina, 2014"),
    ("V:v-016-058.jpg", "Diploma del primer premio en escultura, II Bienal Internacional de Arte Contemporáneo de Argentina"),
    ("V:v-097-445.jpg", "Reconocimiento por la exposición Homenaje a Egipto y su cultura, Giza, 2016"),
]
DONACIONES = [
    ("1996", "«Sueño de volar»", "Talla directa en piedra. Museo de Arte Contemporáneo Ateneo de Yucatán (MACAY)."),
    ("2012", "«Enigma»", "Terracota de alta temperatura. Pinacoteca Juan Ramón Chan, Mérida."),
    ("2013", "«Pensando en ti»", "Bronce. Programa «El arte por la educación» de Impulso Universitario."),
    ("2013", "«El abrazo»", "Piedra roja. Programa «El arte por la educación» de Impulso Universitario."),
    ("2013", "«Tun Ha»", "Piedra naranja, talla directa. Centro Estatal de las Artes, Mérida."),
    ("2013", "Escultura para recaudar fondos", "Cáritas de Yucatán."),
    ("2013", "Modelado en cerámica", "Consulado de los Estados Unidos en Mérida."),
    ("2014", "«Así es mi Yucatán»", "Pala intervenida para el evento «Una pala de ayuda» de la Cámara Mexicana de la Industria de la Construcción."),
    ("2016", "«Abandono»", "Resina con pátina de bronce. Programa «El arte por la educación» de Impulso Universitario."),
]

# ---------------------------------------------------------------- PUBLICACIONES
LIBRO = {
    "titulo": "De México para el mundo: Manuel Lizama",
    "anio": "2014",
    "texto": "Libro de su autoría sobre la vida y obra del pintor yucateco Manuel Lizama, su maestro de pintura en la "
             "Escuela de Bellas Artes. Se presentó en la Feria Internacional de la Lectura Yucatán (FILEY), en el Salón Ek Balam "
             "del Centro de Convenciones Siglo XXI, con comentarios del propio Manuel Lizama y de Luis Alvarado Alonzo. "
             "Edición de CONACULTA y SEDECULTA.",
    "portada": {"src": "V:v-012-024.jpg", "recorte": (0.5, 0.0, 1.0, 1.0), "alt": "Portada del libro De México para el mundo: Manuel Lizama"},
    "foto": ("V:v-010-018.jpg", "Nota de prensa sobre la presentación del libro en la FILEY"),
}
CATALOGO_PROPIO = {
    "titulo": "Gladys Díaz – Escultora. Catálogo 2022",
    "texto": "Catálogo bilingüe (español e inglés) con la presentación del escultor Jesús Peraza, el currículum de la artista, "
             "las fichas de sus esculturas en resina, terracota, piedra y bronce, y fotografías de sus procesos y técnicas.",
}
CATALOGOS = [
    ("2016", "Catálogo «Homenaje a Egipto»", "Giza, Egipto. Con la escultura «Identidad maya»."),
    ("2016", "Impulso Universitario", "Con la escultura «Abandono»."),
    ("2015", "Impulso Universitario", "Con la escultura «El abrazo»."),
    ("2014", "Catálogo de la Bienal Internacional de Arte Contemporáneo de Argentina", "Con la escultura «Timidez»."),
    ("2013", "Catálogo del II Simposio de Escultura en Yucatán", "Gobierno del Estado de Yucatán, Secretaría de la Cultura y las Artes. Con la escultura «Tun Ha»."),
    ("2013", "Impulso Universitario", "Con la escultura «Pensando en ti»."),
    ("2009", "Catálogo del Museo de la Ciudad", "Ayuntamiento de Mérida. Con las esculturas «Naturaleza» y «Mar y tierra»."),
    ("2007", "Catálogo «Féminas»", "Museo de la Ciudad, Ayuntamiento de Mérida. Con la escultura «Pensando en ti»."),
]

# ---------------------------------------------------------------- RESTAURACIÓN Y OBRA PÚBLICA
OBRA_PUBLICA = [
    {"titulo": "Águilas del Pasaje de la Revolución", "anio": "2005", "tipo": "Restauración",
     "texto": "Restauración de las dos águilas del Pasaje de la Revolución, en el Centro Histórico de Mérida, para el Ayuntamiento de Mérida.",
     "imgs": [("V:v-008-011.jpg", "La artista trabaja en la restauración de una de las águilas"),
              ("V:v-008-009.jpg", "La artista durante los trabajos de restauración")], "pend": ["R1"]},
    {"titulo": "Claves del arco del Pasaje de la Revolución", "anio": "2005", "tipo": "Realización escultórica",
     "texto": "Realización de las dos claves del arco del Pasaje de la Revolución, Centro Histórico de Mérida, para el Ayuntamiento de Mérida.",
     "imgs": [], "pend": ["R2"]},
    {"titulo": "Réplicas de los incensarios de Balankanché", "anio": "", "tipo": "Modelado escultórico",
     "texto": "Réplicas de los incensarios de la gruta de Balankanché, en Chichén Itzá, elaboradas con autorización del Instituto Nacional de Antropología e Historia.",
     "imgs": [("V:v-009-016.jpg", "Dos réplicas de incensarios mayas de Balankanché")], "pend": ["R3"]},
    {"titulo": "Mural «Hacienda Mayab»", "anio": "2013", "tipo": "Relieve escultórico, 2.30 × 7.00 m",
     "texto": "Mural con relieves escultóricos sobre la vida en una hacienda yucateca, expuesto de forma permanente en la Universidad Anáhuac Mayab.",
     "imgs": [("V:v-088-416.jpg", "Mural en relieve Hacienda Mayab con figuras de campesinos y henequén"),
              ("V:v-087-411.jpg", "Proceso de elaboración del mural")], "pend": ["R4"]},
    {"titulo": "Escultura urbana en el Gran Museo del Mundo Maya", "anio": "2013–2014", "tipo": "Exposición de escultura urbana",
     "texto": "Proyecto seleccionado en el Festival Internacional de la Cultura Maya: esculturas de gran formato instaladas en los espacios abiertos del Gran Museo del Mundo Maya de Mérida.",
     "imgs": [("A:image13.jpeg", "Escultura de una niña sobre esferas en el Gran Museo del Mundo Maya"),
              ("V:v-073-297.jpg", "Esculturas en el patio del Gran Museo del Mundo Maya")], "pend": ["R5"]},
    {"titulo": "Animales a tamaño natural", "anio": "2012", "tipo": "Fibra de vidrio y resina policromada",
     "texto": "Animales a tamaño natural con policromía realista, hechos en fibra de vidrio y resina para resistir la intemperie.",
     "imgs": [{"src": "V:v-089-419.jpg", "rot": -90, "alt": "La artista trabaja en una de las figuras de animales"}], "pend": ["R6"]},
    {"titulo": "Mural cerámico para el Consulado de los Estados Unidos", "anio": "2012–2013", "tipo": "Modelado en cerámica",
     "texto": "Apoyo en la realización del mural de la representación diplomática de los Estados Unidos en Mérida (2012) y donación de un modelado en cerámica al Consulado (2013).",
     "imgs": [("V:v-043-143.jpg", "Mural de mosaico cerámico en proceso")], "pend": ["R7"]},
]

# ---------------------------------------------------------------- ARQUITECTURA Y CONSERVACIÓN
ARQUITECTURA = {
    "intro": [
        "Además de escultora, Gladys Díaz es arquitecta, licenciada en Matemáticas y maestra en Conservación Arquitectónica. "
        "Para su tesis de maestría estudió la piedra de Yucatán con análisis físicos y químicos: qué tipos existen en la región, "
        "cuáles resisten la intemperie y cuáles se deterioran con rapidez por la acción del agua sobre el carbonato de calcio.",
        "Ese conocimiento une sus dos oficios. Le permite elegir la piedra adecuada para cada escultura, restaurar piezas del patrimonio "
        "de Mérida y enseñar a estudiantes de arquitectura qué materiales conviene usar en cada construcción.",
        "Ha sido catedrática de la Escuela de Arquitectura de la Universidad Anáhuac Mayab y es autora del diseño arquitectónico "
        "del Palacio de Justicia de Mérida.",
    ],
    "conferencias": [
        ("2015", "«Deterioro y conservación de la piedra en construcciones religiosas de Yucatán»", "10.ª Bienal de Arte en Piedra, El Palmar, Uruguay."),
        ("2014", "Taller «Esculturas urbanas»", "XII Semana de la Arquitectura, Universidad Modelo, Mérida."),
        ("2013", "«Deterioro y conservación de la piedra de Yucatán»", "II Simposio de Escultura en Piedra Tuunich Ka, Secretaría de la Cultura y las Artes de Yucatán."),
        ("2013", "«Muros vivos verticales»", "Colegio de Arquitectos de Yucatán."),
    ],
    "cursos": [
        ("1992", "Seminario sobre conservación de piedra", "Instituto Goethe y Centro Nacional de Conservación y Registro del Patrimonio Artístico Mueble, INAH. Ciudad de México."),
        ("", "Curso de museografía", ""),
    ],
    "imgs": [("V:v-026-086.jpg", "Nota sobre las conferencias de la artista en el simposio Tuunich Ka"),
             ("V:v-029-094.jpg", "Nota de la Universidad Anáhuac Mayab sobre su participación en Uruguay"),
             ("C:c-044-071.jpg", "La artista trabaja el rostro de una escultura")],
}

# ---------------------------------------------------------------- DOCENCIA
DOCENCIA = {
    "intro": "Paralelamente a su producción artística, Gladys Díaz ha desarrollado una labor formativa constante como docente y tallerista. "
             "Imparte cursos y charlas de dibujo, pintura y acuarela para niños, jóvenes y adultos, y vincula el arte con la "
             "conservación de la naturaleza y el reciclaje.",
    "lineas": [
        ("Talleres de acuarela", "Talleres y charlas de acuarela para distintos públicos, como el taller y la lotería de aves «Aves del cielo maya» en la FILEY 2025.",
         [("P:image28.jpeg", "Cartel del taller Aves del cielo maya en la FILEY 2025")]),
        ("Dibujo y pintura para jóvenes", "Cursos para jóvenes con gusto por el dibujo y la pintura, a quienes anima a desarrollar mejores técnicas y a mostrar sus avances en exposiciones públicas. "
         "Con alumnos de preparatoria de la UADY organizó la exposición «Libros en lienzo: pinturas que cuentan» (2025) y, en 2021, la muestra «Patriotismo, nacionalidad e identidad».",
         [("P:image19.jpeg", "La artista con sus alumnos en la galería del Centro Cultural José Martí"),
          ("P:image18.jpeg", "Nota de prensa sobre la exposición de alumnos de preparatoria")]),
        ("Trabajo colectivo con niños y jóvenes", "Proyectos en equipo, como murales colectivos, para desarrollar las habilidades artísticas de niños y jóvenes.",
         [("P:image21.jpeg", "Alumnos pintan un mural colectivo"), ("P:image20.jpeg", "Alumnos con sus trabajos de pintura y dibujo")]),
        ("Talleres para adultos", "Talleres de trabajo bidimensional y tridimensional para que las personas adultas desarrollen su creatividad y tomen conciencia del reciclaje.",
         [("P:image22.jpeg", "Mural hecho con tapas de plástico recicladas"), ("P:image23.jpeg", "Taller de modelado con adultos")]),
    ],
}

# ---------------------------------------------------------------- PRENSA
PRENSA = [
    {"medio": "Universidad Anáhuac Mayab", "fecha": "Marzo de 2016", "titulo": "Exhibe escultura en Egipto",
     "resumen": "La institución destaca que su docente fue la única escultora yucateca en «Homenaje a Egipto y su cultura», con la pieza en bronce «Identidad maya».",
     "img": "V:v-099-449.jpg"},
    {"medio": "Yucatán Informa", "fecha": "7 de febrero de 2016", "titulo": "Escultora yucateca lleva muestra a exposición en Egipto",
     "resumen": "Anuncia su participación en el Museo Ahmed Shawky de Giza, con una obra en la que una mujer mestiza surge de un caracol.",
     "img": ""},
    {"medio": "Enclave, Universidad Anáhuac Mayab", "fecha": "25 de mayo de 2015", "titulo": "Talento UAM en Uruguay",
     "resumen": "Reseña su participación en el 10.º Encuentro Internacional de Escultores de El Palmar y su conferencia sobre la conservación de la piedra.",
     "img": "V:v-029-094.jpg"},
    {"medio": "Universidad Anáhuac Mayab", "fecha": "Octubre de 2014", "titulo": "Arquitecta gana el primer lugar en la Bienal Internacional de Arte en Argentina",
     "resumen": "Nota sobre el primer premio en escultura obtenido en el Centro Cultural Borges de Buenos Aires.",
     "img": "V:v-015-044.jpg"},
    {"medio": "Prensa de Mérida", "fecha": "Marzo de 2014", "titulo": "Presentan hoy el libro «De México para el mundo, Manuel Lizama»",
     "resumen": "Cobertura de la presentación de su libro sobre el pintor Manuel Lizama en la FILEY.",
     "img": "V:v-010-018.jpg"},
    {"medio": "Punto Medio", "fecha": "7 de agosto de 2013", "titulo": "El origen de la piedra y su evolución en el II Simposio Tuunich Ka",
     "resumen": "Entrevista sobre sus conferencias acerca de los tipos de piedra de Yucatán y su estudio de maestría en conservación arquitectónica.",
     "img": "V:v-026-086.jpg"},
    {"medio": "Diario de Yucatán", "fecha": "30 de junio de 2010", "titulo": "Gladys Díaz esculpe los recuerdos de la infancia",
     "resumen": "Reseña de su exposición en el Centro Cultural Olimpo: 20 obras en piedra, bronce, terracota y resina inspiradas en sus recuerdos de niña.",
     "img": "V:v-083-343.jpg"},
    {"medio": "Prensa de Mérida", "fecha": "", "titulo": "Tributo a los pájaros",
     "resumen": "Nota sobre la exposición «Alas de libertad» en el Centro Cultural José Martí, con pinturas y esculturas de aves.",
     "img": "P:image12.jpeg"},
    {"medio": "Agenda Alternativa", "fecha": "2025", "titulo": "Guardianes del cielo: aves rapaces",
     "resumen": "Difusión de la exposición colectiva coordinada por la artista en el Centro Cultural Casamata.",
     "img": "P:image16.jpeg"},
]

# ---------------------------------------------------------------- PENDIENTES
# carpeta: dónde subirlo en Dropbox (dentro de @GLADYSDIAZ.COM)
PENDIENTES = {
    "L1": ("10.- APOYO LOGO-IMAGEN", "Logo original en vector (AI, SVG o PDF), en versión completa y solo el símbolo del rombo. Por ahora uso una copia sacada del catálogo."),
    "I1": ("01.-INICIO", "2 o 3 fotos horizontales en alta resolución (2400 px de ancho o más) de pinturas o acuarelas para el carrusel de inicio."),
    "I2": ("01.-INICIO", "Foto horizontal en alta resolución de la artista en su taller, para el encabezado de Semblanza."),
    "E1": ("03.-ESCULTURA", "«Sueño de volar»: foto en alta resolución (la actual mide 559 px)."),
    "E2": ("03.-ESCULTURA", "«Tun Ha»: foto en alta resolución (la actual mide 799 px)."),
    "E3": ("03.-ESCULTURA", "«Enigma»: foto en alta resolución (la actual mide 1102 px)."),
    "E5": ("03.-ESCULTURA", "«ENOJO VERDE 1 Recortado.png» ya está en la carpeta; no hay que subir nada, solo la vuelvo a copiar (pesa 64 MB)."),
    "E6": ("03.-ESCULTURA", "Títulos y fichas de obras que aparecen en fotos sin nombre: la niña arrodillada que lee (catálogo, pág. 24), la figura encogida con mosaico blanco y la niña de pie sobre esferas del Gran Museo del Mundo Maya."),
    "E7": ("03.-ESCULTURA", "Fotos y fichas de obras citadas en el CV que no tienen imagen: «Tú mi cielo, yo tu tierra», «La derrota», «Mujer con niño hetz-mek», «El abrazo», «Abandono», «Tocando sueños», «La puruxita», «Torso», «Naturaleza», «Mar y tierra»."),
    "P1": ("04.-PINTURA", "Acuarelas en alta resolución (escaneo o foto de 3000 px o más): Papamoscas, Tirano, Matraca, Centzontle tropical, Pelícano café y Tucancillo collarejo. Las actuales miden unos 560 px."),
    "P2": ("04.-PINTURA", "Óleo «A la sombra» en alta resolución."),
    "P3": ("04.-PINTURA", "Óleo «Y te encontré» (mujer con quetzal, 100 × 70 cm): foto y año."),
    "P4": ("04.-PINTURA", "Pintura del ave rapaz oscura (portafolio, imagen 7): título, técnica, medidas y año."),
    "P5": ("04.-PINTURA", "Fotos y fichas de las series «Nido y vuelo» y «Alas de libertad» (pinturas y bajorrelieves)."),
    "R1": ("07.-RESTAURACION Y OBRA PUBLICA", "Águilas del Pasaje de la Revolución: fotos en alta resolución, idealmente antes y después."),
    "R2": ("07.-RESTAURACION Y OBRA PUBLICA", "Claves del arco del Pasaje de la Revolución: foto."),
    "R3": ("07.-RESTAURACION Y OBRA PUBLICA", "Réplicas de incensarios de Balankanché: foto en alta resolución y año."),
    "R4": ("07.-RESTAURACION Y OBRA PUBLICA", "Mural «Hacienda Mayab»: foto frontal completa en alta resolución."),
    "R5": ("07.-RESTAURACION Y OBRA PUBLICA", "Escultura urbana en el Gran Museo del Mundo Maya: fotos en alta resolución y títulos de las piezas."),
    "R6": ("07.-RESTAURACION Y OBRA PUBLICA", "Animales a tamaño natural (2012): foto de las piezas terminadas y dónde están."),
    "R7": ("07.-RESTAURACION Y OBRA PUBLICA", "Mural cerámico del Consulado de EUA: foto terminada."),
    "A1": ("08.-ARQUITECTURA Y CONSERVACION", "Palacio de Justicia: confirmar el nombre exacto del edificio y el año, y una foto."),
    "A2": ("08.-ARQUITECTURA Y CONSERVACION", "Fotos de conferencias, simposios o clases de arquitectura en alta resolución."),
    "D1": ("09.-DOCENCIA Y TALLERES", "Fotos de talleres y clases en alta resolución (las actuales vienen del portafolio y son pequeñas)."),
    "PR1": ("11.-PRENSA", "Recortes de prensa escaneados en alta resolución, links a notas en línea y videos o entrevistas (YouTube u otros)."),
    "B1": ("02.-BIOGRAFIA", "Portada del libro sobre Manuel Lizama en alta resolución."),
    "B2": ("02.-BIOGRAFIA", "Foto del reconocimiento del primer lugar en Argentina (diploma o trofeo) en alta resolución."),
    "S1": ("06.-CONTACTO", "Links de Instagram, Facebook o YouTube cuando se creen."),
}
POR_CONFIRMAR = {
    "C1": "El Palmar, Uruguay, con «Enojo»: el CV dice 1986 en una página y 2015 en otra. Puse 2015.",
    "C2": "Medidas de «Timidez» en resina: el catálogo dice 50 × 60 × 90 cm y el CV dice 1.20 × 0.50 × 1.20 m. Usé las del catálogo.",
    "C3": "El archivo «1,- LECTURA II.JPG» muestra la pieza de terracota, pero el catálogo llama a esa pieza «Lectura I» y a la de bronce «Lectura II». Seguí el catálogo.",
    "C4": "El catálogo da 15 × 30 × 15 cm a «Lectura I», «Lectura II», «Pensando en ti» e «Identidad maya». Parece copiado; confirmar las medidas reales.",
    "C5": "Año de «Cultura y naturaleza del Mayab» (24 de octubre al 20 de noviembre). Puse 2025 porque el 24 de octubre cayó en viernes ese año.",
    "C6": "Año del tercer lugar en el Concurso IDEA de la Anáhuac Mayab (en el CV aparece cortado).",
    "C7": "Años de las esculturas que no tienen fecha en el catálogo.",
    "C8": "Diseño arquitectónico del Palacio de Justicia de Mérida: lo tomé de una nota de Yucatán Informa (2016). Confirmar.",
}
