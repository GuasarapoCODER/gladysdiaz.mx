# -*- coding: utf-8 -*-
"""Contenido del sitio gladysdiaz.mx (versión 0.4).

Prefijos de imagen (rutas de origen):
  C: imágenes extraídas del Catálogo 2022 (alta resolución)
  V: imágenes extraídas del CV 2018
  P: imágenes del Portafolio de trayectoria (docx)
  A: imágenes de Invitación Aves (docx)
  D: archivos sueltos de la carpeta Dropbox (@GLADYSDIAZ.COM, primer USB)
  U: carpeta «USB 02/@GLADYSDIAZ.COM»
  W: archivos derivados en el área de trabajo (recortes de EMF, etc.)
Cada imagen es una tupla (origen, texto alternativo) o un dict con opciones extra
(rot: grados, recorte: (x0,y0,x1,y1) en fracciones).
"""

SITIO = {
    "nombre": "Gladys Díaz",
    "subtitulo": "Escultora",
    "nombre_completo": "Gladys Ruby Díaz Negrón",
    "tratamiento": "Mtra. Gladys Díaz",
    "dominio": "https://gladysdiaz.mx",
    "correo": "diaznegron@gmail.com",
    "ciudad": "Mérida, Yucatán, México",
    "anio": 2026,
    "lema": "Honrando el pasado, creando el presente, imaginando el futuro.",
    "descripcion": "Gladys Díaz, escultora y artista plástica de Mérida, Yucatán. "
                   "Escultura en bronce, resina, piedra y terracota, acuarela, restauración del patrimonio y obra pública.",
    # Redes: solo se enlazan las que tienen dirección confirmada. Las demás se nombran en Contacto.
    "redes": [
        {"red": "instagram", "nombre": "@gladys.diaz_arte", "url": "https://www.instagram.com/gladys.diaz_arte/"},
        {"red": "instagram", "nombre": "@gladys.diaz_aves", "url": "https://www.instagram.com/gladys.diaz_aves/"},
        {"red": "facebook", "nombre": "Gladys Diaz Escultora", "url": ""},
    ],
}

# ---------------------------------------------------------------- MENÚ
MENU = [
    {"t": "Trayectoria", "sub": [
        ("Semblanza", "semblanza.html"),
        ("Exposiciones", "exposiciones.html"),
        ("Premios y reconocimientos", "premios.html"),
        ("Publicaciones", "publicaciones.html"),
        ("Promotora cultural", "promotora-cultural.html"),
    ]},
    {"t": "Obra", "grupos": [
        ("Escultura", [("Bronce", "escultura-bronce.html"), ("Resina", "escultura-resina.html"),
                       ("Piedra", "escultura-piedra.html"), ("Terracota", "escultura-terracota.html")]),
        ("Pintura", [("Acuarela", "pintura-acuarela.html"), ("Óleo", "pintura-oleo.html")]),
        ("Patrimonio", [("Restauración", "restauracion.html"), ("Obra pública y murales", "obra-publica.html")]),
    ]},
    {"t": "Arquitectura y conservación", "href": "arquitectura-conservacion.html"},
    {"t": "Docencia", "href": "docencia.html"},
    {"t": "Prensa", "href": "prensa.html"},
    {"t": "Contacto", "href": "contacto.html"},
]

# ---------------------------------------------------------------- CATEGORÍAS DE OBRA
CATEGORIAS = {
    "bronce":    {"titulo": "Bronce", "familia": "Escultura", "archivo": "escultura-bronce.html",
                  "intro": "Piezas fundidas en bronce, de pequeño y mediano formato, con pátinas que van del café natural a los verdes y azules."},
    "resina":    {"titulo": "Resina", "familia": "Escultura", "archivo": "escultura-resina.html",
                  "intro": "Figuras de gran formato en resina sintética y fibra de vidrio, con acabados que imitan el bronce y la piedra."},
    "piedra":    {"titulo": "Piedra", "familia": "Escultura", "archivo": "escultura-piedra.html",
                  "intro": "Talla directa sobre la piedra de Yucatán: el cincel y el martillo en contacto con el material."},
    "terracota": {"titulo": "Terracota", "familia": "Escultura", "archivo": "escultura-terracota.html",
                  "intro": "El primer paso de la creación es dialogar con el barro. Piezas modeladas y cocidas, algunas a alta temperatura."},
    "acuarela":  {"titulo": "Acuarela", "familia": "Pintura", "archivo": "pintura-acuarela.html", "visor": True,
                  "intro": "«Aves del cielo maya»: aves de la península de Yucatán observadas y pintadas una a una, como símbolos de vida, memoria y equilibrio ecológico."},
    "oleo":      {"titulo": "Óleo", "familia": "Pintura", "archivo": "pintura-oleo.html",
                  "intro": "Pintura al óleo de formato mediano: aves rapaces, la mujer yucateca y la arquitectura de Mérida."},
}
FAMILIAS = {"Escultura": ["bronce", "resina", "piedra", "terracota"], "Pintura": ["acuarela", "oleo"]}

U_ESC = "U:2.-ESCULTURA/"
U_FOT = "U:1.7.- FOTOS MIAS/"
U_EFFY = "U:04.-PINTURA/PINTURAS -ECANEO EFFY/"
U_FILEY = "U:04.-PINTURA/PAG-PINTURAS DE AVES/GLADIS DIAZ/"
U_REST = "U:R-RESTAURACIONES/"
U_PROM = "U:PROMOTORA CULTURAL/"
U_INV = "U:INVITACIONES/"
PP = "W:ppt_icomos/"   # imágenes extraídas de la presentación ICOMOS (R-RESTAURACIONES/ANEXOS DE IMAGENES)
from usb04_idx import K4   # archivos del USB 04
from usb03_idx import K   # archivos del USB 03, por número de hoja de contacto
N3 = "W:usb03/"       # derivados del USB 03 (imágenes de documentos, escaneos reducidos)
BM = "W:bienes/"   # fotos extraídas de los .ppt de R-RESTAURACIONES/4-REST- BIENES MUEBLES

# ---------------------------------------------------------------- OBRAS
# pend: lista de claves de PENDIENTES que afectan a la obra
OBRAS = [
    # ---------------- RESINA
    {"slug": "timidez", "titulo": "Timidez", "cat": "resina", "tecnica": "Resina sintética con pátina de bronce",
     "medidas": "50 × 60 × 90 cm", "anio": "2009",
     "frase": "Romper la timidez ante las adversidades puede ser la puerta para alcanzar grandes fortalezas.",
     "nota": "Con esta obra obtuvo el primer lugar en escultura de la II Bienal Internacional de Arte Contemporáneo de Argentina (Centro Cultural Borges, Buenos Aires, 2014). En 2018 se exhibió en la FILEY.",
     "imgs": [("C:c-006-004.jpg", "Timidez, escultura en resina de una niña sentada que abraza sus piernas"),
              (U_FOT + "40.- ESCULTURA( Timidez) PRIMER LUGAR - copia.JPG", "La artista con Timidez y el reconocimiento del primer lugar en el Centro Cultural Borges, Buenos Aires"),
              ("U:PREMIOS  ARGENTINA -URUGUAY/1ER LUGAR EN 2A BIENAL ARGENTINA/.- ESCULTURA TIMIDEZ- ARGENTINA EN  BORGES.jpg", "Timidez en la sala del Centro Cultural Borges"),
              ("U:05.-EXPOSICIONES/EXPOSICIONES -OLIMPO/12.-GLADYS DIAZ Y ESCULTURA TIMIDEZ.JPG", "La artista con Timidez en el Centro Cultural Olimpo, 2010")],
     "pend": ["C2"]},
    {"slug": "nostalgia", "titulo": "Nostalgia", "cat": "resina", "tecnica": "Resina sintética y piedra",
     "medidas": "1.20 × 0.50 × 0.50 m", "anio": "2016",
     "frase": "Nada causa más nostalgia que ver la piedra lista para trabajar y no contar con el tiempo suficiente para hacerlo.",
     "nota": "Presentada en la exposición colectiva «Homenaje a Enrique Herrera Marín», Teatro José Peón Contreras (2013). Se encuentra en el edificio Le Cordon Bleu de la Universidad Anáhuac Mayab.",
     "imgs": [(U_ESC + "ESC-NOSTALGIA/IMG_7732.JPG", "Nostalgia, figura recostada junto a una esfera calada de piedra, sobre el césped"),
              ("C:c-009-009.jpg", "Nostalgia en un jardín"),
              (U_ESC + "ESC-NOSTALGIA/2e43b979-e157-4e6e-8661-a3eaba2dda0e.jpg", "Nostalgia frente a la fachada del edificio"),
              ("C:c-008-006.jpg", "Nostalgia con la esfera de piedra")]},
    {"slug": "la-diosa-de-la-tierra", "titulo": "La diosa de la tierra", "cat": "resina", "tecnica": "Resina sintética",
     "medidas": "0.60 × 0.50 × 1.20 m", "anio": "2010",
     "frase": "Con el mundo en sus manos.",
     "nota": "Vestida con hipil bordado y recostada como un chac mool, sostiene un mundo sobre el vientre. Es una de las piezas favoritas de la artista.",
     "imgs": [("C:c-010-010.jpg", "La diosa de la tierra, figura recostada que sostiene una esfera calada"),
              ("A:image8.jpeg", "La diosa de la tierra en el Gran Museo del Mundo Maya")]},
    {"slug": "enojo", "titulo": "Enojo", "cat": "resina", "tecnica": "Resina sintética",
     "medidas": "60 × 40 × 80 cm", "anio": "",
     "frase": "No estoy enojada ni contigo ni por ti; mi enojo es con aquellos que no comprenden el cariño y la protección que necesita un niño.",
     "nota": "Participó en el 10.º Encuentro Internacional de Escultores de El Palmar, Uruguay (2015), y hoy pertenece a la colección de la familia Millet, en Mérida.",
     "imgs": [("C:c-012-012.jpg", "Enojo, niña sentada con las manos en las mejillas"),
              (U_ESC + "ESC- EN URUGUAY/CAM00796.jpg", "La artista con Enojo en El Palmar, Uruguay")]},
    {"slug": "pensando-a-futuro", "titulo": "Pensando a futuro", "cat": "resina", "tecnica": "Fibra de vidrio y resina",
     "medidas": "50 × 60 × 100 cm", "anio": "2009",
     "frase": "Proyectando las metas que queremos alcanzar.",
     "nota": "Colección de la familia Manzanero, Mérida.",
     "imgs": [("C:c-015-018.jpg", "Pensando a futuro, joven sentada sobre un bloque blanco"),
              ("C:c-014-014.jpg", "Pensando a futuro en exterior"),
              (U_ESC + "ESC- PENSANDO A FUTURO/ESCULTURA-GRDN-ARMANDO MANZANERO.jpg", "La artista y el maestro Armando Manzanero con la escultura")],
     "pend": ["C9"]},
    {"slug": "piedra-y-agua", "titulo": "Piedra y agua", "cat": "resina", "tecnica": "Resina y fibra de vidrio",
     "medidas": "60 × 90 × 70 cm", "anio": "",
     "frase": "Una niña, sentada en una esfera de piedra, apoya los pies en otra y mira cómo de ella brota el agua.",
     "nota": "Colección de la familia Manzanero, Mérida.",
     "imgs": [(U_ESC + "ESC-PIEDRA Y AGUA/0001.- FOTO TIERRA Y AGUA - CERTIFICACIÓN.jpg", "Piedra y agua, niña sobre una esfera"),
              (U_ESC + "ESC-PIEDRA Y AGUA/001.- FOTO PIEDRA Y AGUA -ARMANDO M..jpg", "La artista y Armando Manzanero con Piedra y agua"),
              (U_ESC + "ESC-PIEDRA Y AGUA/ESCULTURA GRDN ARMANDO M -TIERRA AGUA.jpg", "Piedra y agua en el jardín"),
              (K[183], "Piedra y agua, vista lateral"),
              (K[22], "La artista y el maestro Manuel Lizama con Piedra y agua en el Gran Museo del Mundo Maya")],
     "pend": ["E8"]},
    {"slug": "eva", "titulo": "Eva", "cat": "resina", "tecnica": "Resina sintética",
     "medidas": "0.80 × 0.35 × 1.80 m", "anio": "2018",
     "frase": "Soñar despierto.",
     "nota": "Colección de la familia Chapur, Mérida.",
     "imgs": [(U_ESC + "ESC-EVA RESINA 11/2.-EVA.jpg", "Eva, figura femenina recostada boca abajo"),
              (U_ESC + "ESC-EVA RESINA 11/.- IMAGEN.png", "La artista junto a Eva, en una nota de prensa")]},
    {"slug": "legado-de-vocacion-y-humanismo", "titulo": "Legado de vocación y humanismo: sombras que guían", "cat": "resina",
     "tecnica": "Resina y fibra de vidrio con pátinas en tonos bronce y blanco", "medidas": "15 × 10 × 30 cm", "anio": "2025",
     "frase": "Una enfermera avanza con la lámpara en la mano; detrás, como sombra, la figura que la guía.",
     "nota": "Pieza única modelada en barro y vaciada a molde perdido, entregada en junio de 2025 como reconocimiento para una escuela de enfermería. "
             "La figura femenina lleva pátina en tonos bronce que contrasta con el blanco de la indumentaria.",
     "imgs": [(U_ESC + "ENFERMERIA-LEGADO (20259/0001.- REC-FRENTE.A JPG.JPG", "Legado de vocación y humanismo, vista frontal: enfermera con lámpara y figura que la guía"),
              (U_ESC + "ENFERMERIA-LEGADO (20259/0002.-REC-ENFERM 3-4.JPG", "Vista de tres cuartos"),
              (U_ESC + "ENFERMERIA-LEGADO (20259/0005.- RECO-ENFER 05.JPG", "Detalle de la figura guía con la lámpara"),
              (U_ESC + "ENFERMERIA-LEGADO (20259/0008.- RECON-ENFER PERF DER.JPG", "Perfil derecho"),
              (U_ESC + "ENFERMERIA-LEGADO (20259/0005.- RECO-ENFER REVER.JPG", "Vista posterior"),
              (U_ESC + "ESC-ENFERMERIA/0003.-REC-3-4.JPG", "Vista de tres cuartos con la figura guía"),
              (U_ESC + "ESC-ENFERMERIA/00001.-.jpg", "La pieza recortada sobre fondo blanco")],
     "pend": ["E9"]},
    {"slug": "in-lakech-hala-ken", "titulo": "In Lak'ech – Hala Ken", "cat": "resina", "tecnica": "Estructura metálica y concreto",
     "medidas": "", "anio": "",
     "frase": "Yo soy tú, tú eres yo: dos mujeres, una yucateca y una oaxaqueña, unidas por el saludo maya.",
     "nota": "Colección de la familia Millet (por conducto del Arq. Ponce).",
     "imgs": [(K[7], "In Lak'ech – Hala Ken: las dos figuras de mujer, espalda con espalda, sobre su base"),
              (U_ESC + "esc- in la kech - a la kech/YUC-OAXACA.png", "La artista entre las dos figuras de mujer"),
              (K[237], "La figura oaxaqueña en el jardín"),
              (K[64], "La artista junto a la pieza")],
     "pend": ["E10"]},

    # ---------------- BRONCE
    {"slug": "identidad-maya", "titulo": "Identidad maya", "cat": "bronce", "tecnica": "Bronce",
     "medidas": "15 × 30 × 15 cm", "anio": "2016",
     "frase": "Homenaje a Egipto, cuna de la civilización. De la mastaba egipcia surge el caracol, que para los mayas representa el número cero; de él surge el mestizaje, representado por una mujer que porta el hipil yucateco.",
     "nota": "Expuesta en el Museo Ahmed Shawky de Giza, Egipto, en la exposición internacional «Homenaje a Egipto y su cultura» (marzo de 2016) y en la III Bienal Internacional de Arte Contemporáneo de Argentina. Una versión se encuentra en Morelia.",
     "imgs": [(U_ESC + "ESC IDENTIDAD MAYA BRONCE/PORTADA.png", "Identidad maya, mujer con hipil que surge de un caracol sobre una base piramidal"),
              ("C:c-023-029.jpg", "Identidad maya, vista frontal"),
              (U_ESC + "ESC IDENTIDAD MAYA BRONCE/IDENTIDAD MAYA/1.-BA-D- IZQ-DENTIDAD MAYA.JPG", "Identidad maya, vista lateral"),
              (U_ESC + "ESC IDENTIDAD MAYA BRONCE/IDENTIDAD MAYA/BIENAL ARGENTINA III.jpg", "Identidad maya en la Bienal de Argentina"),
              (U_FOT + "ESCULTURA GRDN-IDENTIDAD MAYA.jpg", "La artista con el modelo de Identidad maya"),
              ("C:c-047-074.jpg", "La artista durante el proceso de Identidad maya"),
              (K[68], "Boceto a lápiz de Identidad maya"),
              (K[23], "La artista retoca el modelo"),
              (K[31], "Identidad maya en la exposición Forma y volumen")],
     "pend": ["C4"]},
    {"slug": "identidad-maya-bronce-y-piedra", "titulo": "Identidad maya (bronce y piedra)", "cat": "bronce", "tecnica": "Bronce y piedra",
     "medidas": "30 cm de alto", "anio": "2017",
     "frase": "La misma mujer mestiza, ahora sobre un caracol tallado en piedra de Yucatán.",
     "imgs": [(U_ESC + "ESC IDENTIDAD MAYA BRONCE/V-1.-ESC IDENTIDAD MAYA-BRONCE-PIEDRA/A-ESC- IDENTIDAD M-BRONCE PIEDRA.jpg", "Identidad maya en bronce y piedra, vista frontal"),
              (U_ESC + "ESC IDENTIDAD MAYA BRONCE/V-1.-ESC IDENTIDAD MAYA-BRONCE-PIEDRA/A-ESCU-IDENTIDAD M BRONCE PIEDRA.jpg", "Vista lateral"),
              (U_ESC + "ESC IDENTIDAD MAYA BRONCE/V-1.-ESC IDENTIDAD MAYA-BRONCE-PIEDRA/A.ESC-IDENTIDAD M BRONCE PIEDRA..jpg", "Vista posterior")]},
    {"slug": "lectura-ii", "titulo": "Lectura II", "cat": "bronce", "tecnica": "Bronce",
     "medidas": "15 × 30 × 15 cm", "anio": "2017",
     "frase": "Cuidando el mayor legado que podemos dejar a la niñez: el gusto por la lectura.",
     "nota": "Colección particular.",
     "imgs": [(U_ESC + "ESC-LECTURA 1 BRONCE/0.- LECTURA 1 BRONCE.jpg", "Lectura II, niña recostada que lee, en bronce sobre base de mármol negro"),
              ("C:c-018-024.jpg", "Lectura II, otra vista"),
              (U_ESC + "ESC-LECTURA 1 BRONCE/IMG_8550_0101.jpg", "Lectura II con pátina clara")],
     "pend": ["C3", "C4"]},
    {"slug": "pensando-en-ti", "titulo": "Pensando en ti", "cat": "bronce", "tecnica": "Bronce",
     "medidas": "15 × 30 × 15 cm", "anio": "2010",
     "frase": "Los pensamientos más hermosos son los que se basan en el bien del prójimo.",
     "nota": "Donada a Impulso Universitario en 2013 dentro del programa «El arte por la educación». Una versión se encuentra en Corea del Sur.",
     "imgs": [("C:c-020-027.jpg", "Pensando en ti, figura recostada sobre una base de roca")],
     "pend": ["C4"]},
    {"slug": "timidez-bronce", "titulo": "Timidez (bronce)", "cat": "bronce", "tecnica": "Bronce",
     "medidas": "15 × 17 × 35 cm", "anio": "2022",
     "frase": "Romper la timidez ante las adversidades puede ser la puerta para alcanzar grandes fortalezas.",
     "nota": "Del modelo en yeso a la cera, la fundición y la pátina: las fotos muestran el proceso de la pieza en el taller y la fundición. Una versión se encuentra en Tuxtla Gutiérrez, Chiapas.",
     "imgs": [(U_ESC + "ESC- TIMIDEZ- BRONCE-PROCESO/XJGZ6087.JPG", "Timidez en bronce, con el vestido en pátina blanca"),
              ("C:c-026-033.jpg", "Timidez en bronce, figura encogida que abraza sus rodillas"),
              (U_ESC + "ESC- TIMIDEZ- BRONCE-PROCESO/XTSS8954.JPG", "Timidez en bronce, vista lateral"),
              (U_ESC + "ESC- TIMIDEZ- BRONCE-PROCESO/URJT8441.JPG", "Timidez en bronce sobre base de mármol"),
              (U_ESC + "ESC- TIMIDEZ- BRONCE-PROCESO/GGER4375.JPG", "Proceso: modelo en terracota en el taller"),
              (U_ESC + "ESC- TIMIDEZ- BRONCE-PROCESO/IMG_5475.JPG", "Proceso: modelo en yeso"),
              (U_ESC + "ESC- TIMIDEZ- BRONCE-PROCESO/SUWR2654.JPG", "Proceso: modelo en terracota en la fundición"),
              (U_ESC + "ESC- TIMIDEZ- BRONCE-PROCESO/PZCZ1315.JPG", "Proceso: bronce recién fundido, antes de la pátina")]},
    {"slug": "dejame-que-te-cuente", "titulo": "Déjame que te cuente", "cat": "bronce", "tecnica": "Bronce con pátina azul, dos piezas",
     "medidas": "10 × 11 × 10 cm y 10 × 8 × 10 cm", "anio": "",
     "frase": "Una niña lee y otra escucha: el par se presenta junto.",
     "nota": "Existe también una versión en resina de dos piezas (60 × 65 × 50 cm) en la colección de la familia Millet, y una en bronce en Morelia.",
     "imgs": [(U_ESC + "ESC-DEJAME QUE TE CUNTE/IMG_8482_0033.jpg", "Déjame que te cuente, par de niñas en bronce con pátina azul: una lee y otra escucha"),
              (U_ESC + "ESC-DEJAME QUE TE CUNTE/1.-MEMORIA DE MIS 2.JPG", "Déjame que te cuente, vista frontal"),
              (U_ESC + "ESC-DEJAME QUE TE CUNTE/3.-MEMORIA DE MIS 2.JPG", "Déjame que te cuente, otra vista"),
              (U_ESC + "ESC-DEJAME QUE TE CUNTE/IMG_2864.JPG", "El par sobre fondo blanco"),
              (U_ESC + "DEJAMEQUE...LAS 2/IMG_20220704_152945.jpg", "La niña que lee"),
              (U_ESC + "DEJAMEQUE...LAS 2/4.jpg", "La niña que escucha, vista posterior"),
              (U_ESC + "A-DEJAME QUE TE CUENTE.JPG", "Déjame que te cuente, versión con vestidos claros"),
              (U_ESC + "ESC-DEJAME QUE TE CUNTE/DEJAME QUE TE CUENTE. Jose Marti.jpg", "La pieza en el Centro Cultural José Martí"),
              (K4[76], "Las dos piezas de Déjame que te cuente sobre su base"),
              (K4[102], "La niña que lee")]},
    {"slug": "dejame-que-te-cuente-verde", "titulo": "Déjame que te cuente (pátina verde)", "cat": "bronce",
     "tecnica": "Bronce patinado en verdes, pequeño formato", "medidas": "10 × 11 × 10 cm", "anio": "",
     "imgs": [(U_ESC + "ESC-OAXAQUEÑITA/11.- DEJAME QUE TE CUENTE.jpg", "Niña que lee, bronce con pátina verde"),
              (U_ESC + "ESC-OAXAQUEÑITA/1.- DEJAME QUE TE CUENTE -CH-PATINA.jpg", "Vista frontal"),
              (U_ESC + "ESC-OAXAQUEÑITA/IMG_2828.JPG", "La pieza sobre la mano, para apreciar su escala")],
     "pend": ["C10"]},
    {"slug": "enojo-pequeno-formato", "titulo": "Enojo (pequeño formato)", "cat": "bronce",
     "tecnica": "Bronce patinado en verdes", "medidas": "10 × 8 × 10 cm", "anio": "",
     "nota": "Una versión se encuentra en Morelia.",
     "imgs": [(U_ESC + "ESC-ENOJO/1 ENOJO VERDE.jpg", "Enojo en bronce de pequeño formato, pátina verde"),
              (U_ESC + "ESC-ENOJO/ENOJO PERFIL.jpg", "Enojo en bronce, perfil"),
              (U_ESC + "ESC-ENOJO/IMG_2870.JPG", "Enojo, detalle del rostro")]},
    {"slug": "memoria-de-mis-recuerdos", "titulo": "Memoria de mis recuerdos", "cat": "bronce",
     "tecnica": "Bronce con pátina verde", "medidas": "", "anio": "",
     "frase": "Una mujer añora los recuerdos de su tierra.",
     "nota": "Presentada en gran formato en la exposición del Centro Cultural Olimpo (2010). La versión en bronce de tamaño natural se encuentra en Tuxtla Gutiérrez, Chiapas.",
     "imgs": [(U_ESC + "ESC- MEMORIA DE MIS REC/IMG_20220707_161350.jpg", "Memoria de mis recuerdos, mujer con hipil sentada sobre un bloque de piedra"),
              (U_ESC + "ESC- MEMORIA DE MIS REC/IMG_20220707_161424.jpg", "Vista lateral"),
              (U_ESC + "ESC- MEMORIA DE MIS REC/IMG_20220707_161403.jpg", "Vista posterior"),
              (U_ESC + "ESC- MEMORIA DE MIS REC/MEMORIA DE MIS RECUERDOS (4).JPG", "La versión de gran formato en el Centro Cultural Olimpo, 2010"),
              (U_ESC + "ESC-MEMORIA DE MIS REC-CHIAPAS/IMG_7577.JPG", "La versión en bronce de tamaño natural"),
              (U_ESC + "ESC-MEMORIA DE MIS REC-CHIAPAS/GZKC6061.JPG", "La artista junto a la pieza de tamaño natural"),
              (U_FOT + "UDAX8856.JPG", "La artista con la pieza en un jardín"),
              (U_ESC + "ESC-MEMORIA DE MIS REC-CHIAPAS/AART4362.JPG", "La artista aplica la pátina a la pieza de tamaño natural"),
              (U_ESC + "ESC-MEMORIA DE MIS REC-CHIAPAS/EING4193.JPG", "Proceso de pátina")]},
    {"slug": "memoria-de-mis-recuerdos-chiapas", "titulo": "Memoria de mis recuerdos (Chiapas)", "cat": "bronce",
     "tecnica": "Bronce", "medidas": "10 × 20 × 10 cm", "anio": "",
     "frase": "Una figura femenina chiapaneca añora los recuerdos de su tierra.",
     "imgs": [("C:c-039-064.jpg", "Memoria de mis recuerdos, mujer chiapaneca sentada sobre piedra"),
              ("C:c-038-062.jpg", "Memoria de mis recuerdos, otra vista")]},
    {"slug": "puruxita", "titulo": "Puruxita", "cat": "bronce", "tecnica": "Bronce y plata, pequeño formato",
     "medidas": "", "anio": "",
     "frase": "La versión de bolsillo de Purux: una esfera que se abraza a sí misma.",
     "imgs": [(U_ESC + "ESC-PURUXITA BRONCE  YPLATA/ESC-PURUX/Purux.png", "Puruxita en bronce, figura redonda encogida"),
              (U_ESC + "ESC-PURUXITA BRONCE  YPLATA/ESC-PURUX/PURUX 2.png", "Puruxita, otra vista"),
              (U_ESC + "ESC-PURUXITA BRONCE  YPLATA/3 PURUX - JORGE.jpg", "Tres Puruxitas: bronce, plata y bronce dorado"),
              (U_ESC + "ESC-PURUXITA BRONCE  YPLATA/PURUX PLATA.jpg", "Puruxita en plata")],
     "pend": ["E11"]},
    {"slug": "la-puruxita-autorretrato", "titulo": "La puruxita (autorretrato)", "cat": "bronce", "tecnica": "Bronce",
     "medidas": "", "anio": "2010",
     "frase": "Un autorretrato de medio cuerpo en el que la artista sostiene su Purux y luce un dije en forma de estrella.",
     "nota": "Realizado para la exposición colectiva «Autorretrato» de la Galería José Peón Contreras (2010).",
     "imgs": [(K[245], "La artista junto a La puruxita, su autorretrato en bronce"),
              (U_ESC + "ESC- AUTORRETRATO/Imagen34.jpg", "La puruxita, busto de la artista que sostiene una esfera"),
              (U_ESC + "ESC- AUTORRETRATO/Imagen33.jpg", "La puruxita, otra vista")],
     "pend": ["E12"]},
    {"slug": "mayab", "titulo": "Mayab", "cat": "bronce", "tecnica": "Bronce",
     "medidas": "", "anio": "2016",
     "frase": "Una mujer levanta sobre su cabeza el mundo maya.",
     "nota": "Realizada en el 11.º Encuentro Internacional de Escultores de El Palmar, Uruguay (2016).",
     "imgs": [(U_ESC + "ESC- EN URUGUAY/MAYAB.jpg", "Mayab, figura femenina de pie sobre una esfera que sostiene algo sobre la cabeza"),
              {"src": K[225], "recorte": (0.2, 0.0, 0.8, 1.0), "alt": "Mayab sobre su base de piedra"},
              (K[217], "Serie de piezas de Mayab"),
              (K[13], "La artista con la serie terminada")],
     "pend": ["E12"]},
    {"slug": "hastio", "titulo": "Hastío", "cat": "bronce", "tecnica": "Bronce",
     "medidas": "", "anio": "",
     "frase": "Sentada, con los brazos sobre las rodillas y la mirada baja.",
     "imgs": [(U_ESC + "ESC- HASTIO/P6290194.JPG", "Hastío, figura sentada con los brazos sobre las rodillas")],
     "pend": ["E12"]},

    # ---------------- PIEDRA
    {"slug": "purux", "titulo": "Purux", "cat": "piedra", "tecnica": "Piedra", "medidas": "60 cm de diámetro", "anio": "2009",
     "frase": "Palabra maya que significa «gordito», tomada de los regionalismos yucatecos.",
     "nota": "La artista se retrató sosteniendo esta pieza en su autorretrato escultórico «La puruxita». En 2018 realizó una versión en alambre y concreto para El Palmar, Uruguay.",
     "imgs": [("C:c-027-037.jpg", "Purux, figura redonda encogida sobre sí misma"),
              (U_FOT + "URUGUAY-PURUX.jpg", "La artista con el Purux de concreto en El Palmar, Uruguay, 2018"),
              (K[46], "La artista con el Purux recién terminado en El Palmar, abril de 2018"),
              (K[43], "El Purux de concreto con su cédula"),
              (K[45], "Vista superior del Purux de El Palmar"),
              (K[186], "Entrega del diploma del 13.º Encuentro Internacional de Escultores, 2018")]},
    {"slug": "purux-gran-formato", "titulo": "Purux (gran formato)", "cat": "piedra", "tecnica": "Piedra y mosaico, gran formato",
     "medidas": "", "anio": "",
     "frase": "El Purux crece: la figura encogida viste ahora un hipil de mosaico con grecas mayas.",
     "nota": "La pieza se presentó junto al maestro Manuel Lizama.",
     "imgs": [(U_ESC + "ESCUL-PURUX MEGA/AVVD3713.JPG", "Purux de gran formato con hipil de mosaico, sobre grava negra"),
              (U_ESC + "ESCUL-PURUX MEGA/IFES7793.JPG", "Vista lateral"),
              (U_ESC + "ESCUL-PURUX MEGA/KKIO3712.JPG", "Detalle de las grecas del hipil"),
              (U_ESC + "ESCUL-PURUX MEGA/QWON9807.JPG", "Detalle de la espalda"),
              (U_ESC + "ESCUL-PURUX MEGA/KJRU6911.JPG", "La artista y el maestro Manuel Lizama con la pieza"),
              (U_ESC + "ESCUL-PURUX MEGA/GBZL5054.JPG", "La artista junto al Purux")],
     "pend": ["E13"]},
    {"slug": "sueno-de-volar", "titulo": "Sueño de volar", "cat": "piedra", "tecnica": "Piedra, talla directa",
     "medidas": "1.20 × 0.70 × 1.20 m", "anio": "1996",
     "frase": "Soñar con la libertad para emprender el vuelo.",
     "nota": "Donada al acervo del Museo de Arte Contemporáneo Ateneo de Yucatán (MACAY) en 1996.",
     "imgs": [("C:c-032-046.jpg", "Sueño de volar, figura alada tallada en piedra rosada en un jardín")],
     "pend": ["E1"]},
    {"slug": "tun-ha", "titulo": "Tun Ha (piedra de agua)", "cat": "piedra", "tecnica": "Piedra naranja, talla directa",
     "medidas": "60 cm de diámetro", "anio": "2013",
     "frase": "Combinación de piedra y agua: una mujer atrapa el agua entre sus manos para beber.",
     "nota": "Realizada en el II Simposio de Escultura en Piedra Tuunich Ka (Mérida, 2013) y donada a la Secretaría de la Cultura y las Artes de Yucatán.",
     "imgs": [("C:c-033-048.jpg", "Tun Ha, escultura redonda de piedra naranja"),
              (U_ESC + "ESC-TUN HA/TUN HA I.jpg", "Tun Ha, vista frontal"),
              (U_ESC + "ESC-TUN HA/TUN HA II.jpg", "Tun Ha en el patio del simposio"),
              (U_ESC + "ESC-TUN HA/TUN HA PROS.jpg", "La artista durante la talla en el simposio"),
              (U_ESC + "ESC-TUN HA/TUN HA PROSES.jpg", "Proceso de talla")],
     "pend": ["E2"]},

    # ---------------- TERRACOTA
    {"slug": "lectura-i", "titulo": "Lectura I", "cat": "terracota", "tecnica": "Terracota", "medidas": "15 × 30 × 15 cm", "anio": "2010",
     "frase": "Cuidando el mayor legado que podemos dejar a la niñez: el gusto por la lectura.",
     "nota": "Colección particular, Mérida.",
     "imgs": [(U_ESC + "ESC-LECTURA 2 CERAMICA/1,- LECTURA II.JPG", "Lectura I, niña de terracota recostada que lee, sobre base negra"),
              ("C:c-028-039.jpg", "Lectura I, vista posterior"),
              ("C:c-029-040.jpg", "Lectura I, vista lateral")],
     "pend": ["C3", "C4"]},
    {"slug": "tin-horoch", "titulo": "Tin horoch", "cat": "terracota", "tecnica": "Terracota", "medidas": "20 × 20 × 30 cm", "anio": "",
     "frase": "De nuestros juegos tradicionales, el tin horoch es de los más apreciados por la niñez: solo necesita un hilo y un botón o una corcholata.",
     "nota": "Se encuentra en Guadalajara.",
     "imgs": [(U_ESC + "ESC TIN HOROCH/TIN HOROCH.png", "Tin horoch, niño sentado que juega con un hilo"),
              ("C:c-030-042.jpg", "Tin horoch, otra vista")]},
    {"slug": "enigma", "titulo": "Enigma", "cat": "terracota", "tecnica": "Terracota de alta temperatura", "medidas": "15 × 40 × 30 cm", "anio": "",
     "frase": "Mujer, un enigma a descubrir.",
     "nota": "Donada a la Pinacoteca Juan Ramón Chan, Mérida (2012). Viajó a El Palmar, Uruguay, en 2017.",
     "imgs": [{"src": "C:c-031-044.jpg", "mask": "C:c-031-045.jpg", "alt": "Enigma, mujer sentada en terracota"}],
     "pend": ["E3"]},

    # ---------------- ÓLEO
    {"slug": "y-te-encontre", "titulo": "Y te encontré", "cat": "oleo", "tecnica": "Óleo sobre tela", "medidas": "100 × 70 cm", "anio": "2025",
     "frase": "Una mujer recostada, con hipil, sostiene un quetzal.",
     "imgs": [(K[111], "Y te encontré, óleo de una mujer recostada con un quetzal"),
              ("U:05.-EXPOSICIONES/EXPOSICION 2025/Y TE ENCONTRE.png", "La artista frente a Y te encontré en la exposición"),
              (K[113], "La artista con la obra en la exposición Manuel Lizama, legado vivo, 2025"),
              (K4[54], "La artista con Y te encontré en la exposición")]},
    {"slug": "a-la-sombra", "titulo": "A la sombra", "cat": "oleo", "tecnica": "Óleo sobre tela", "medidas": "70 × 100 cm", "anio": "2025",
     "frase": "Especie: caracara (Caracara plancus).",
     "imgs": [("U:04.-PINTURA/PINT- CARA CARA/CARA CARA.jpeg", "Óleo de un caracara posado sobre una rama")], "pend": ["P2"]},
    {"slug": "halcon-caracolero", "titulo": "Gavilán caracolero", "cat": "oleo", "tecnica": "Óleo sobre tela", "medidas": "", "anio": "2026",
     "frase": "Especie: gavilán caracolero (Rostrhamus sociabilis), el ave rapaz de pico curvo que se alimenta de caracoles.",
     "imgs": [("U:04.-PINTURA/PINT- ALCON CARACOLERO (2026)/ALCON CARACOLERO_d85ca4eb.jpg", "Óleo de la cabeza de un gavilán caracolero")],
     "pend": ["P4"]},
    {"slug": "uady-1930", "titulo": "1930 · Memoria de un origen", "cat": "oleo", "tecnica": "Óleo sobre lienzo", "medidas": "100 × 110 cm", "anio": "2025",
     "frase": "El antiguo Instituto Literario del Estado en 1930: banderas en los balcones y estudiantes asomados a las ventanas.",
     "nota": "El edificio albergó al Instituto Literario del Estado, fundado en 1867, y desde 1922 fue la preparatoria de la Universidad Nacional del Sureste. "
             "La pintura recrea la sobriedad del inmueble antes de su reconstrucción: largos muros, vanos sencillos y una escala todavía cercana a su pasado decimonónico. "
             "Forma pareja con «2026 · Permanencia y transformación» y se presentó en «Arquitectura en la memoria: recuerdos en pinceladas» (Centro Cultural José Martí, 2026).",
     "imgs": [(K4[145], "Óleo del antiguo Instituto Literario de Yucatán en 1930, vista frontal"),
              {"src": K[188], "recorte": (0.075, 0.0, 0.985, 0.985), "alt": "Óleo del antiguo Instituto Literario de Yucatán en 1930, con banderas en los balcones"},
              (K[196], "La artista con la pintura"),
              (K[193], "La pintura en la sala, junto a la fotografía histórica del edificio"),
              (K[192], "Con integrantes del colectivo en la inauguración"),
              (K4[146], "La artista con el óleo terminado")]},
    {"slug": "uady-2026", "titulo": "2026 · Permanencia y transformación", "cat": "oleo", "tecnica": "Óleo sobre lienzo", "medidas": "100 × 110 cm", "anio": "2026",
     "frase": "El Edificio Central de la Universidad Autónoma de Yucatán, sin tránsito, para devolver el protagonismo a su arquitectura.",
     "nota": "Entre 1938 y 1941 el edificio fue reconstruido y ampliado bajo la dirección del arquitecto Carlos Castillo Montes de Oca; de esa intervención vienen "
             "su coronación, la portada de piedra y su presencia actual. Del antiguo Instituto Literario al Edificio Central de la UADY, el inmueble permanece "
             "como puente entre generaciones: cambia la arquitectura, cambia la ciudad, pero permanece la memoria.",
     "imgs": [(N3 + "image2.jpeg", "Óleo del Edificio Central de la UADY en 2026, visto desde la esquina")],
     "pend": ["P7"]},
    {"slug": "nina-con-colibri", "titulo": "Niña con colibrí", "cat": "oleo", "tecnica": "Óleo sobre tela", "medidas": "", "anio": "2025",
     "imgs": [(K4[65], "Óleo de una niña con vestido blanco que corre tras un colibrí"),
              ("U:04.-PINTURA/PINTURA -/Imagen de WhatsApp 2025-10-10 a las 09.21.02_26c8a7c7.jpg", "Óleo de una niña con vestido blanco que corre tras un colibrí"),
              (K4[45], "El óleo enmarcado"),
              (K4[91], "La artista junto a la obra")],
     "pend": ["P8"]},
    {"slug": "garza-en-yute", "titulo": "Garza (serie Nido y vuelo)", "cat": "oleo", "tecnica": "Pintura sobre yute", "medidas": "", "anio": "2025",
     "frase": "Una garza con las alas abiertas protege su nido.",
     "nota": "Imagen de la exposición «Nido y vuelo: la maternidad de las aves desde la perspectiva femenina» (2025).",
     "imgs": [("U:04.-PINTURA/PINTURA-NIDO Y VUELO/c3b31720-4700-491a-a092-e3f19987d8f6.jpg", "Garza con las alas abiertas pintada sobre yute")],
     "pend": ["P8"]},
    {"slug": "caracara", "titulo": "Caracara (título por confirmar)", "cat": "oleo", "tecnica": "Óleo sobre tela", "medidas": "", "anio": "",
     "frase": "Un caracara posado en una rama: las rapaces como guardianas del cielo.",
     "nota": "Obra presentada en la exposición colectiva «Guardianes del cielo: Aves rapaces», con trece creadores y texto de sala de la artista.",
     "imgs": [(K4[47], "Óleo de un caracara de cresta negra posado en una rama"),
              (K4[55], "La obra junto al texto de sala de Guardianes del cielo: Aves rapaces")],
     "pend": ["P11"]},
    {"slug": "pintoescultura-alas-de-libertad", "titulo": "Pintoescultura de «Alas de libertad»", "cat": "oleo", "tecnica": "Pintoescultura: relieve policromado", "medidas": "", "anio": "2024",
     "frase": "Dos manos abrazan el mundo y de la tierra brota un árbol lleno de aves: las aves deben ser libres siempre.",
     "nota": "Obra con la que la artista participó en la exposición «Alas de libertad» (Centro Cultural José Martí, mayo de 2024).",
     "imgs": [(K[244], "Pintoescultura: manos que abrazan el globo terráqueo bajo un árbol con aves"),
              (K[246], "La artista con la obra"),
              (K4[68], "Vista lateral: las aves en relieve sobre el árbol")],
     "pend": ["P5"]},
]
OBRAS.insert([o["slug"] for o in OBRAS].index("in-lakech-hala-ken") + 1,
    {"slug": "tocando-suenos", "titulo": "Tocando sueños", "cat": "resina", "tecnica": "Técnica por confirmar", "medidas": "", "anio": "2016",
     "frase": "Una niña sentada sobre una esfera.",
     "nota": "En el 11.º Encuentro Internacional de Escultores de El Palmar, Uruguay (2016), la artista realizó una versión de 49 × 110 × 70 cm con armazón de acero y concreto.",
     "imgs": [(K[265], "La artista con Tocando sueños, niña sentada sobre una esfera blanca")],
     "pend": ["E14"]})

# ---------------- ACUARELAS «Aves del cielo maya»
# (archivo, título, giro en grados; -90 = sentido de las manecillas). * en el título = por confirmar.
_AC = [
    ("AVE_000 MONJITA.jpg", "Monjita (candelero americano)", -90),
    ("AVE_001.jpg", "Gallareta frente roja", -90),
    ("AVE_002.jpg", "Carrao", -90),
    ("AVE_003.jpg", "Cuitlacoche", -90),
    ("AVE_004 PALOMA DOMESTICA.jpg", "Paloma doméstica", 0),
    ("AVE_005 ZOPILOTE.jpg", "Zopilote aura", -90),
    ("AVE_006 MOMOTO.jpg", "Pájaro toh", 0),
    ("AVE_007 MOMOTO.jpg", "Pájaro toh", 0),
    ("AVE_008.jpg", "Loro de frente blanca", -90),
    ("AVE_009.jpg", "Loro yucateco", 0),
    ("AVE_010.jpg", "Cabezón degollado*", 0),
    ("AVE_011.jpg", "Papamoscas", -90),
    ("AVE_012.jpg", "Semillero collarejo", 0),
    ("AVE_013 COLOBRI.jpg", "Colibrí", 0),
    ("AVE_014 COLORIN.jpg", "Colorín sietecolores", -90),
    ("AVE_015.jpg", "Azulillo", -90),
    ("AVE_016.jpg", "Cardenal de cresta roja", 0),
    ("AVE_017.jpg", "Eufonias", 0),
    ("AVE_018.jpg", "Calandria de dorso negro", -90),
    ("AVE_019.jpg", "Jilguerito dominico", -90),
    ("AVE_020.jpg", "Chipe amarillo", -90),
    ("AVE_021.jpg", "Chipe de manglar", -90),
    ("AVE_022.jpg", "Saltapared", -90),
    ("AVE_023.jpg", "Perlita*", -90),
    ("AVE_024 MAULLADOR.jpg", "Maullador gris", -90),
    ("AVE_025.jpg", "Gallo", 0),
    ("AVE_026.jpg", "Mosquero mínimo*", -90),
    ("AVE_027 ZOPILOTE COMUN.jpg", "Zopilote común en vuelo", 0),
    ("AVE_028 M PESCADOR.jpg", "Martín pescador verde", -90),
    ("AVE_029 PAPAMOSCAS CARDENALITO.jpg", "Papamoscas cardenalito", 0),
    ("AVE_030.jpg", "Mosquero amarillo*", -90),
    ("AVE_031 PAPAMOSCAS CARDENALITO.jpg", "Papamoscas cardenalito", -90),
    ("AVE_032.jpg", "Matraca yucateca", 0),
    ("AVE_033.jpg", "Saltapared", -90),
    ("AVE_034 PERLITA.jpg", "Perlita", -90),
    ("AVE_035 ESPATULA.jpg", "Espátula rosada", -90),
    ("AVE_036.jpg", "Bolsero", -90),
    ("AVE_037.jpg", "Tángara yucateca*", -90),
    ("AVE_038.jpg", "Zanate", -90),
    ("AVE_039 C9OLORIN.jpg", "Colorín sietecolores", -90),
    ("AVE_040.jpg", "Azulillo", -90),
    ("AVE_041 CARDENAL.jpg", "Cardenal (hembra)", -90),
    ("AVE_042.jpg", "Piranga*", -90),
    ("AVE_043 CARDENAL.jpg", "Cardenales (pareja)", -90),
    ("AVE_044.jpg", "Piranga*", -90),
    ("AVE_045.jpg", "Piranga de capucha roja*", -90),
    ("AVE_046.jpg", "Piranga roja", 0),
    ("AVE_047.jpg", "Zacatonero*", 0),
    ("AVE_048.jpg", "Bolsero castaño*", -90),
    ("AVE_049.jpg", "Mascarita común", -90),
    ("AVE_050.jpg", "Chipe trepador*", -90),
    ("AVE_051 PELICANO.jpg", "Pelícano café", -90),
    ("AVE_052.jpg", "Charrán", -90),
    ("AVE_053.jpg", "Charrán*", -90),
    ("AVE_054 CHORLO.jpg", "Chorlo níveo", -90),
    ("AVE_055 GARZA.jpg", "Garza blanca", 0),
    ("AVE_056.jpg", "Gaviota en vuelo", 0),
    ("AVE_057 ESPATULA.jpg", "Espátula rosada", 0),
    ("AVE_058.jpg", "Garceta*", -90),
    ("AVE_059 GARCITA VERDE.jpg", "Garcita verde", -90),
    ("AVE_060 TECOLOTE BAJEÑO.jpg", "Tecolote bajeño", 0),
    ("AVE_061.jpg", "Tordo*", -90),
    ("AVE_062.jpg", "Golondrina*", -90),
    ("AVE_063.jpg", "Colibrí", 0),
    ("AVE_064 CHARA VERDE.jpg", "Chara verde", -90),
    ("AVE_065.jpg", "Carpintero real", -90),
    ("AVE_068 CHARA YUCATECA.jpg", "Chara yucateca", 0),
    ("AVE_COQUITA67.jpg", "Coquita", -90),
]
_AC_EXTRA = [("W:aves/AVE_066_tapacaminos.jpg", "Tapacaminos*", 0)]
_AC_FILEY = [
    ("4.jpg", "Chipe suelero", -90),
    ("9.jpg", "Chipe suelero", 0),
    ("18.jpg", "Jilguerito dominico", -90),
    ("20.jpg", "Chipe suelero*", -90),
    ("30.jpg", "Pájaro toh en el cable", 0),
]
_AC_VIEJAS = [
    ("P:image2.png", "Tirano"), ("P:image4.png", "Centzontle tropical"), ("P:image6.png", "Tucancillo collarejo"),
]


def _slug(s):
    import unicodedata, re
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def _acuarelas():
    vistos = {}
    out = []
    romanos = ["", " II", " III", " IV"]
    fuentes = [(U_EFFY + f, t, r, False) for f, t, r in _AC] + [(f, t, r, False) for f, t, r in _AC_EXTRA] + [(U_FILEY + f, t, r, True) for f, t, r in _AC_FILEY] + \
              [(f, t, 0, True) for f, t in _AC_VIEJAS]
    for src, titulo, rot, baja in fuentes:
        confirmar = titulo.endswith("*")
        base = titulo.rstrip("*")
        n = vistos.get(base, 0)
        vistos[base] = n + 1
        nombre = base + romanos[n]
        slug = _slug("acuarela-" + nombre)
        alt = f"Acuarela: {base.lower()}"
        spec = {"src": src, "alt": alt}
        if rot:
            spec["rot"] = rot
        o = {"slug": slug, "titulo": nombre + (" (título por confirmar)" if confirmar else ""), "cat": "acuarela",
             "tecnica": "Acuarela sobre papel", "medidas": "34 × 42 cm", "anio": "2020–2021",
             "nota": "Serie «Aves del cielo maya».", "imgs": [spec], "pend": []}
        if confirmar:
            o["pend"].append("P6")
        if baja:
            o["pend"].append("P1")
        out.append(o)
    return out


OBRAS += _acuarelas()
# Serie pequeña de 2026 (USB 04): cada foto trae su ficha impresa
for _k, _t, _ave, _sci in [
        (29, "Compañía", "cardenal norteño", "Cardinalis cardinalis"),
        (31, "Equilibrio", "momoto cejiazul o pájaro reloj", "Eumomota superciliosa"),
        (33, "Presencia", "mosquero cardenal", "Pyrocephalus rubinus"),
        (35, "Silencio verde", "momoto cejiazul", "Eumomota superciliosa"),
        (30, "Fragilidad", "perlita azulgris", "Polioptila caerulea"),
        (32, "Color del Mayab", "colorín sietecolores", "Passerina ciris"),
        (34, "Suspensión", "colibrí garganta amatista", "Lampornis amethystinus"),
        (36, "Guardián del tronco", "carpintero lineado", "Dryocopus lineatus")]:
    OBRAS.append({"slug": _slug("acuarela-2026-" + _t), "titulo": _t, "cat": "acuarela",
                  "tecnica": "Acuarela sobre papel", "medidas": "15.2 × 10.2 cm", "anio": "2026",
                  "nota": _ave.capitalize() + " (" + _sci + ").",
                  "imgs": [{"src": K4[_k], "recorte": (0.0, 0.0, 1.0, 0.735), "alt": "Acuarela enmarcada: " + _ave}], "pend": ["P12"]})
# Acuarelas nuevas del USB 03 (fotos de celular; faltan título, año y escaneo)
for _k, _t in [(165, "Ave de pecho naranja"), (166, "Garza juvenil"), (167, "Ave gris de collar negro"),
               (168, "Saltarín de cabeza roja"), (169, "Saltarín de collar blanco"), (222, "Flamenco")]:
    OBRAS.append({"slug": _slug("acuarela-" + _t), "titulo": _t + " (título por confirmar)", "cat": "acuarela",
                  "tecnica": "Acuarela sobre papel", "medidas": "", "anio": "",
                  "imgs": [{"src": K[_k], "alt": "Acuarela: " + _t.lower()}], "pend": ["P9"]})

# ---------------------------------------------------------------- INICIO
CARRUSEL = [
    {"obra": "la-diosa-de-la-tierra", "img": "C:c-010-010.jpg", "ajuste": "cover"},
    {"obra": "nostalgia", "img": U_ESC + "ESC-NOSTALGIA/IMG_7732.JPG", "ajuste": "cover"},
    {"obra": "acuarela-chara-yucateca", "img": U_EFFY + "AVE_068 CHARA YUCATECA.jpg", "ajuste": "contain"},
    {"obra": "memoria-de-mis-recuerdos", "img": U_ESC + "ESC- MEMORIA DE MIS REC/IMG_20220707_161350.jpg", "ajuste": "contain"},
    {"obra": "y-te-encontre", "img": K[111], "ajuste": "cover"},
    {"obra": "purux-gran-formato", "img": U_ESC + "ESCUL-PURUX MEGA/AVVD3713.JPG", "ajuste": "cover"},
    {"obra": "eva", "img": U_ESC + "ESC-EVA RESINA 11/2.-EVA.jpg", "ajuste": "cover"},
]
CITA = SITIO["lema"]
CITA_ESCULTURA = ("La escultura es una combinación de imaginación sin límites, con un toque de sentimiento "
                  "que necesitamos realizar y compartir.")
FOTO_INICIO = (U_FOT + "MAMI-MIRANDA.jpg", "Gladys Díaz junto a una de sus pinturas")

# ---------------------------------------------------------------- SEMBLANZA
SEMBLANZA = {
    "banner": {"src": U_FOT + "CAM00944.jpg", "alt": "Gladys Díaz entre dos de sus esculturas en bronce", "recorte": (0, 0.0, 1, 0.72)},
    "retrato": (U_FOT + "gladys Diaz.jpeg", "Retrato de la Mtra. Gladys Díaz"),
    "parrafos": [
        "La Mtra. Gladys Ruby Díaz Negrón nació en Mérida, Yucatán. Es artista visual con más de 40 años de trayectoria en las artes plásticas: "
        "escultora, pintora y restauradora, y su obra se caracteriza por una profunda relación con la naturaleza, la identidad cultural "
        "y el territorio, con especial énfasis en la fauna de la península de Yucatán.",
        "En su quehacer escultórico ha encontrado en su gente la inspiración: busca exaltar las vivencias de la vida diaria, "
        "las costumbres populares y la indumentaria, y plasma el orgullo por el traje típico del mestizaje yucateco. "
        "Sus padres le inculcaron desde niña el amor por la cultura maya y por su tierra, y esos recuerdos de infancia "
        "toman forma en piedra, bronce, terracota y resina.",
        "Estudió dibujo, pintura, escultura, talla en piedra, grabado e historia del arte en la Escuela de Bellas Artes de Yucatán, "
        "además de solfeo y ballet clásico. Es arquitecta por la Universidad Autónoma de Yucatán, licenciada en Matemáticas y maestra en "
        "Conservación Arquitectónica, con estudios de doctorado en Análisis Estratégico y Desarrollo Sustentable, y se especializó "
        "en la restauración y conservación de materiales pétreos.",
        "Ha participado en más de 100 exposiciones colectivas y ha presentado exposiciones individuales en el Gran Museo del Mundo Maya, "
        "el Centro Cultural Olimpo, el Museo de Arte Contemporáneo Ateneo de Yucatán, la Biblioteca José Martí y la galería del "
        "Teatro José Peón Contreras. En 2014 obtuvo el primer lugar en escultura en la II Bienal Internacional de Arte Contemporáneo "
        "de Argentina, y su obra ha viajado a Uruguay, Egipto y Corea del Sur.",
        "Como restauradora ha intervenido piezas emblemáticas del patrimonio de Yucatán: el Monumento a la Patria, los monumentos a "
        "Justo Sierra y Felipe Carrillo Puerto, las esculturas del Tribunal Superior de Justicia, los exconventos de Conkal, Maní y Mama, "
        "cerámica prehispánica para el INAH y la museografía del Museo Conmemorativo de la Inmigración Coreana.",
        "En los últimos años su producción pictórica se ha concentrado en la acuarela, con la representación de aves como símbolos de memoria, "
        "equilibrio ecológico y vida. A través de un trabajo minucioso de observación, estudio de especies y dominio técnico, "
        "su obra integra una dimensión artística y educativa que acerca al público a la biodiversidad local.",
        "Paralelamente ha desarrollado una labor constante como docente, tallerista y promotora cultural: organiza exposiciones "
        "colectivas, coordina el colectivo Los Pinceles de la García Ginerés e imparte cursos y charlas de pintura y acuarela. "
        "Reside y trabaja en Mérida, Yucatán, donde continúa produciendo obra y desarrollando proyectos que dialogan con el "
        "entorno natural y la identidad cultural de la región.",
    ],
    "formacion_arte": [
        ("Modelado en barro", "1968–1972", "Mtro. Manuel Cachón Ortegón"),
        ("Ballet clásico", "1967–1973", "Mtro. Víctor Salas"),
        ("Dibujo", "1969–1972", "Prof. Ernesto Celis"),
        ("Pintura", "1972–1978", "Mtro. Manuel Lizama"),
        ("Historia del arte", "1972–1978", "Mtro. Emilio Vera Granados"),
        ("Anatomía artística", "1972–1978", "Mtro. Arturo Acosta"),
        ("Grabado", "1973–1977", "Mtro. Emilio Vera Granados"),
        ("Talla en piedra", "1973–1980", "Mtro. Manuel Cachón Ortegón"),
        ("Escultura", "1977–1980", "Mtro. Manuel Cachón Ortegón"),
    ],
    "formacion_academica": [
        ("Arquitectura", "1980–1985", "Universidad Autónoma de Yucatán"),
        ("Licenciatura en Matemáticas", "1982–1985", "Escuela Normal Superior de Yucatán"),
        ("Maestría en Conservación Arquitectónica", "1985–1987", "Universidad Autónoma de Yucatán"),
        ("Doctorado en Análisis Estratégico y Desarrollo Sustentable", "2011–2015", "Universidad Anáhuac Mayab. Pre-examen presentado; tesis sobre Izamal."),
        ("Introducción a la Historia del Arte", "2026", "Universidad de los Mayores, UADY"),
    ],
    "membresias": [
        ("ICOMOS México", "Comité Estatal de Yucatán (2015–2017), Comité Científico de Materiales Pétreos (2015–2017) y Comité de Ciudades y Pueblos Históricos (2016–2025)."),
        ("Ayerac", "Asociación de arquitectos restauradores (2014–2016)."),
        ("Asociación Yucateca de Tiro Deportivo", "Primera presidenta de la asociación."),
        ("Club Rotario", "Socia activa."),
    ],
    "texto_peraza": ("Gladys Díaz es también orgánica, sensible, escultora por exigencia existencial; como nuestros ancestros mayas, "
                     "talladora de piedra sobre esa rica variedad de cantera fósil que emergió del mar, con historia y raíces."),
    "galeria": [
        (U_FOT + "IMG_3420.PNG", "Gladys de niña"),
        ("U:0-MIS INICIOS EN ESCULTURA/IMG_E9680.JPG", "Sus inicios en la escultura, en la Escuela de Bellas Artes"),
        (U_FOT + "TYJX5715.JPG", "En el taller, aplicando pátina a una pieza de tamaño natural"),
        (U_FOT + "OAET2209.JPG", "Con una escultura en proceso"),
        (U_FOT + "ESCULTURA GRDN-IDENTIDAD MAYA.jpg", "Con el modelo de Identidad maya"),
        (K[12], "Retrato de juventud"),
        (K[57], "Trabajando un modelo en yeso"),
        (K[51], "Modelando una pieza en barro"),
        (K[150], "Impresión de un grabado en linóleo"),
        (K[131], "Fotografiando aves en campo"),
        (K4[72], "En campo, con la cámara"),
        (K4[132], "Retrato reciente"),
    ],
}

# ---------------------------------------------------------------- EXPOSICIONES
# tipo: ind (individual), cur (organizada o coordinada por ella), col (colectiva)
# intl: True si fue fuera de México
EXPOSICIONES = [
    ("2026", "cur", "Arquitectura en la memoria: recuerdos en pinceladas", "Exposición colectiva del colectivo Los Pinceles de la García Ginerés, coordinado por la artista, sobre los edificios emblemáticos de Mérida y Yucatán. Centro Cultural José Martí, Mérida.", False),
    ("2025", "cur", "Los Pinceles de la García Ginerés: memorias en pinceladas", "Exposición colectiva coordinada por la artista. Centro Cultural José Martí, Mérida. Inauguración: 17 de octubre; octubre y noviembre.", False),
    ("2025", "cur", "Guardianes del cielo: aves rapaces", "Exposición colectiva coordinada por la artista. Centro Cultural Casamata, Mérida. Inauguración: 19 de septiembre.", False),
    ("2025", "col", "Manuel Lizama, legado vivo", "Exposición colectiva en homenaje al maestro. Galería Manuel Lizama Salazar, Secretaría de la Cultura y las Artes, Mérida. 25 de julio.", False),
    ("2025", "cur", "Nido y vuelo: la maternidad de las aves desde la perspectiva femenina", "Con Amazilias, Red de Observadoras de Aves en México. Centro Cultural José Martí, Mérida. Inauguración: 9 de mayo.", False),
    ("2025", "cur", "Portadas de libros al lienzo: historias de colores", "Exposición de la Selección de Pintura de la Preparatoria Dos de la UADY en la FILEY, organizada por la artista. Instituto Confucio de la UADY, Mérida. Del 18 al 30 de marzo.", False),
    ("2025", "ind", "Aves del cielo maya", "Exposición de acuarelas dedicada a las aves cantoras. FILEY – UADY, Centro de Convenciones Yucatán Siglo XXI, Mérida. 22 al 30 de marzo.", False),
    ("2024", "cur", "Cultura y naturaleza del Mayab", "Exposición colectiva organizada por la artista en homenaje al maestro Manuel Lizama. Centro Cultural José Martí, Mérida. Del 24 de octubre al 20 de noviembre.", False),
    ("2024", "col", "Reinterpretaciones pictóricas: un juego de luz y sombra", "La Noche Blanca 18. Fototeca Pedro Guerra y colectiva coordinada por el Mtro. Manuel May Tilán. Museo de la Ciudad, Mérida. 30 de noviembre.", False),
    ("2024", "cur", "Alas de libertad", "Serie de pinturas y bajorrelieves sobre la importancia de conservar a las aves en libertad. Organizada por la artista. Centro Cultural José Martí, Mérida. 17 de mayo al 3 de junio.", False),
    ("2024", "cur", "Entre páginas y pinceles: visiones artísticas de portadas de libros", "Exposición de la Selección de Pintura de la Preparatoria Dos de la UADY, coordinada por la artista: 27 estudiantes pintan a partir de sus libros favoritos. Centro Cultural José Martí, Mérida. Del 19 de abril al 15 de mayo.", False),
    ("2023", "cur", "Homenaje luctuoso a Manuel Lizama", "Pinturas, dibujos, grabados y esculturas del maestro, a dos años de su fallecimiento. Organizada por la artista. Centro Cultural José Martí, Mérida. Inauguración: 23 de junio.", False),
    ("2022", "cur", "Los libros nos proyectan", "Exposición de 23 obras de alumnos de la Preparatoria Dos de la UADY por el Día Mundial del Libro, a cargo de la artista. Centro Cultural José Martí, Mérida. Del 22 de abril al 20 de mayo.", False),
    ("2018", "col", "Feria Internacional de la Lectura Yucatán (FILEY)", "Exhibición de «Timidez» en escala 1:1. Centro de Convenciones Yucatán Siglo XXI, Mérida.", False),
    ("2018", "col", "Encuentro Internacional de Escultores", "Realización de «Purux» en alambre y concreto (60 cm), que quedó en El Palmar, y exhibición de «Melancolía». El Palmar, Uruguay.", True),
    ("2017", "col", "Encuentro Internacional de Escultores", "Con las esculturas «Enigma» y «Raíces». El Palmar, Uruguay.", True),
    ("2016", "col", "Homenaje a Egipto y su cultura", "Exposición internacional con la escultura «Identidad maya». Museo Ahmed Shawky, Giza, Egipto. 17 al 31 de marzo.", True),
    ("2016", "col", "11.º Encuentro Internacional de Escultores", "Realización de las esculturas «Tocando sueños» (49 × 110 × 70 cm, acero y concreto) y «Mayab». El Palmar, Uruguay. Abril.", True),
    ("2016", "col", "III Bienal Internacional de Arte Contemporáneo de Argentina", "Seleccionada. Centro Cultural Borges, Buenos Aires.", True),
    ("2016", "col", "Los amigos de Art Ho", "Valladolid, Yucatán. Octubre.", False),
    ("2015", "col", "10.º Encuentro Internacional de Escultores", "Con la escultura «Enojo» y la conferencia sobre conservación de la piedra. El Palmar, Uruguay. Abril.", True),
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
    ("2010", "col", "Autorretrato", "Con el busto «La puruxita». Galería José Peón Contreras, Mérida.", False),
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
    (U_INV + "EXPO GLADYS DIAZ AVES.png", "Cartel de Aves del cielo maya, FILEY 2025"),
    (U_INV + "PHOTO-2026-01-22-18-22-07.jpg", "Cartel de Nido y vuelo, 2025"),
    (U_INV + "PHOTO-2026-01-22-18-42-32.jpg", "Cartel de Guardianes del cielo: aves rapaces, 2025"),
    (U_INV + "INVITACION-LOS PINCELES.png", "Cartel de Los Pinceles de la García Ginerés: memorias en pinceladas, 2025"),
    (U_INV + "PHOTO-2026-01-22-18-36-25.jpg", "Cartel de Manuel Lizama, legado vivo, 2025"),
    (U_INV + "PHOTO-2026-01-22-18-06-37.jpg", "Cartel de Alas de libertad, 2024"),
    ("A:image3.png", "Cartel de La Noche Blanca 18, 2024"),
    (K[171], "Cartel de Cultura y naturaleza del Mayab, 2024"),
    (K[215], "Cartel de Entre páginas y pinceles, 2024"),
    (K4[66], "Cartel de Aves del cielo maya en la Noche Blanca, Plaza Vía Central"),
    (K4[113], "Cartel de Portadas de libros al lienzo: historias de colores, FILEY 2025"),
    (K4[117], "Anuncio de la inauguración del 5 de abril de 2019 en el Centro Cultural José Martí"),
    (K4[114], "Cartel de la charla Expresión del empoderamiento femenino en la escultura, Facultad de Arquitectura de la UADY"),
]
FOTOS_EXPO = [
    (U_PROM + "PHOTO-2026-01-22-18-26-14.jpg", "La artista con sus acuarelas en Nido y vuelo, 2025"),
    (U_PROM + "PHOTO-2026-01-22-18-31-29.jpg", "Público en la inauguración de Nido y vuelo, Centro Cultural José Martí"),
    ("U:05.-EXPOSICIONES/EXPOSICIONES -OLIMPO/EXPOSICION OLIMPO (1).JPG", "Sala de la exposición Escultura en el Centro Cultural Olimpo, 2010"),
    ("V:v-073-294.jpg", "La artista con una de sus esculturas en el Gran Museo del Mundo Maya"),
    ("U:PREMIOS  ARGENTINA -URUGUAY/1ER LUGAR EN 2A BIENAL ARGENTINA/IMG_4278.JPG", "Entrega del primer lugar en el Centro Cultural Borges, Buenos Aires, 2014"),
    (U_ESC + "ESC- EN URUGUAY/URUGUAY.jpg", "La artista con la bandera de México en El Palmar, Uruguay"),
    (U_PROM + "PHOTO-2026-01-22-18-45-20 (2).jpg", "Inauguración de Alas de libertad, 2024"),
    (U_PROM + "PHOTO-2026-01-22-18-05-10.jpg", "Con el colectivo en la exposición de Los Pinceles de la García Ginerés"),
    (K[192], "Inauguración de Arquitectura en la memoria, Centro Cultural José Martí, 2026"),
    (K[189], "Con artistas participantes en Cultura y naturaleza del Mayab, 2024"),
    (K[272], "Nostalgia en la inauguración de una exposición"),
]

# ---------------------------------------------------------------- PREMIOS
PREMIOS = [
    ("2014", "Primer lugar en escultura", "II Bienal Internacional de Arte Contemporáneo de Argentina, Centro Cultural Borges, Buenos Aires, con la obra «Timidez»."),
    ("", "Premio Destaque Victoria al Arte y Quehacer Social", "Uruguay. Trofeo y diploma otorgados por su participación en los encuentros internacionales de escultores de El Palmar."),
    ("2019", "Pergamino de Oro", "Reconocimiento entregado en 2019 en el Congreso de la Unión."),
    ("2013", "Proyecto seleccionado «Esculturas urbanas»", "Festival Internacional de la Cultura Maya (FICMAYA), Gran Museo del Mundo Maya, Mérida."),
    ("2013", "Seleccionada para el II Simposio de Escultura en Yucatán", "Instituto de Cultura de Yucatán."),
    ("2013", "Reconocimiento «Expositor de obra»", "Semana de la Arquitectura, Escuela de Arquitectura de la UADY."),
    ("2013", "Propuesta «Educarte»", "Constancia de participación en el Concurso IDEA (Innovación, Desarrollo y Educación) de la Universidad Anáhuac Mayab. La artista obtuvo además el tercer lugar en ese concurso."),
    ("2012", "Seleccionada por el Ayuntamiento de Mérida", "Para la divulgación de obras artísticas en Plataforma Cero Uno."),
    ("2016", "Seleccionada para exponer en el Museo Ahmed Shawky", "Giza, Egipto."),
    ("2016", "Seleccionada para la III Bienal Internacional de Arte Contemporáneo de Argentina", "Centro Cultural Borges, Buenos Aires."),
    ("2015–2018", "Seleccionada para el Encuentro Internacional de Escultores", "El Palmar, Uruguay, en cuatro ediciones consecutivas."),
    ("2014", "Reconocimiento por el taller «Esculturas urbanas»", "XII Semana de la Arquitectura, Universidad Modelo."),
    ("1991", "Ganadora del concurso de logotipo de la IV Bienal de Artes Visuales", "Su diseño quedó como imagen de la bienal. Instituto de Cultura de Yucatán."),
    ("1990", "Diploma de participación", "Concurso de la Sociedad Mexicana de Zoología, A. C."),
    ("1989", "Seleccionada en la III Bienal de Artes Visuales", "Con la escultura en barro «Mujer con niño hetz-mek». Instituto de Cultura de Yucatán."),
    ("1987", "Seleccionada en la II Bienal de Artes Visuales", "Con la escultura en piedra «La derrota». Instituto de Cultura de Yucatán."),
    ("2026", "Constancia de la UADY", "Por el taller «Introducción a la Historia del Arte I» del programa Universidad de los Mayores."),
    ("2025", "Constancias de la FILEY", "Como expositora de «Aves del cielo maya» y como ponente de la lotería de aves."),
    ("2025", "Constancias de la UADY", "Por el taller «Aprendiendo a pintar» y la exposición «Libros en lienzo: pinturas que cuentan»."),
    ("2023", "Reconocimiento por el curso básico de fotografía de naturaleza para la conservación", "Reserva Natural Komchén de los Pájaros, 21 al 23 de abril de 2023."),
    ("2023", "Constancia del 5.º Concurso de Fotonarrativa «Gran Península Sostenible»", "Por la postulación «Patrimonio natural y cultural», 7.ª Expo Foro Ambiental, junio de 2023."),
]
PREMIOS.sort(key=lambda p: p[0][:4] or "2014", reverse=True)
PREMIO_FOTOS = [
    ("U:PREMIOS  ARGENTINA -URUGUAY/1ER LUGAR EN 2A BIENAL ARGENTINA/02.- ESCULTURA( Timidez) PRIMER LUGAR.JPG", "La artista con el reconocimiento del primer lugar junto a Timidez, Centro Cultural Borges, 2014"),
    ("U:PREMIOS  ARGENTINA -URUGUAY/1ER LUGAR EN 2A BIENAL ARGENTINA/IMG_4278.JPG", "Entrega del primer lugar en escultura, Buenos Aires, 2014"),
    ("U:PREMIOS  ARGENTINA -URUGUAY/1ER LUGAR EN 2A BIENAL ARGENTINA/IMG_9672.PNG", "Con el diploma junto a Timidez"),
    ("U:PREMIOS  ARGENTINA -URUGUAY/PREMIO EN URUGUAY/PREMIO VICTORIA GLADYS DIAZ.png", "Trofeo y diploma del Premio Destaque Victoria al Arte y Quehacer Social, Uruguay"),
    ("U:PREMIOS  ARGENTINA -URUGUAY/PERGAMINO DE ORO DIPUTADOS/PERGAMINO.jpg", "Placa del Pergamino de Oro"),
    ("U:PREMIOS  ARGENTINA -URUGUAY/PERGAMINO DE ORO DIPUTADOS/PERGAMINO DE ORO.jpg", "Entrega del Pergamino de Oro"),
    (K4[121], "La artista con su Pergamino de Oro, 2019"),
    ("V:v-016-058.jpg", "Diploma del primer premio en escultura, II Bienal Internacional de Arte Contemporáneo de Argentina"),
    ("V:v-097-445.jpg", "Reconocimiento por la exposición Homenaje a Egipto y su cultura, Giza, 2016"),
    ("U:Gladys_Ruby_Diaz_Negron_a07b290f-83e8-49b9-b591-c492c2050bff.png", "Constancia de la UADY por el taller Introducción a la Historia del Arte, 2026"),
]
DONACIONES = [
    ("1996", "«Sueño de volar»", "Talla directa en piedra. Museo de Arte Contemporáneo Ateneo de Yucatán (MACAY)."),
    ("2012", "«Enigma»", "Terracota de alta temperatura. Pinacoteca Juan Ramón Chan, Mérida."),
    ("2013", "«Pensando en ti»", "Bronce. Programa «El arte por la educación» de Impulso Universitario."),
    ("2013", "«El abrazo»", "Piedra roja. Programa «El arte por la educación» de Impulso Universitario."),
    ("2013", "«Tun Ha»", "Piedra naranja, talla directa. Secretaría de la Cultura y las Artes de Yucatán."),
    ("2013", "Escultura para recaudar fondos", "Cáritas de Yucatán."),
    ("2013", "Modelado en cerámica", "Consulado de los Estados Unidos en Mérida."),
    ("2014", "«Así es mi Yucatán»", "Pala intervenida para el evento «Una pala de ayuda» de la Cámara Mexicana de la Industria de la Construcción."),
    ("2016", "«Abandono»", "Resina con pátina de bronce. Programa «El arte por la educación» de Impulso Universitario."),
    ("2018", "«Purux»", "Alambre y concreto, 60 cm. Quedó en El Palmar, Uruguay."),
    ("2025", "Busto de «El Charras»", "Encargo del Centro de Estudios e Investigaciones Sociales y Culturales Efraín Calderón. Parque de Santiago, Mérida."),
]

# ---------------------------------------------------------------- PUBLICACIONES
LIBRO = {
    "titulo": "De México para el mundo: Manuel Lizama",
    "anio": "2014",
    "texto": "Libro de su autoría sobre la vida y obra del pintor yucateco Manuel Lizama, su maestro de pintura en la "
             "Escuela de Bellas Artes. Se presentó en la Feria Internacional de la Lectura Yucatán (FILEY), en el Salón Ek Balam "
             "del Centro de Convenciones Siglo XXI, con comentarios del propio Manuel Lizama y de Luis Alvarado Alonzo. "
             "Edición de CONACULTA y SEDECULTA.",
    "portada": {"src": U_REST + "LIBRO LIZAMA/LIBRO DE ARTE-portada_lizama.jpg", "recorte": (0.52, 0.0, 1.0, 1.0), "alt": "Portada del libro De México para el mundo: Manuel Lizama"},
    "portada_completa": (U_REST + "LIBRO LIZAMA/LIBRO DE ARTE-portada_lizama.jpg", "Portada y contraportada del libro"),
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
    ("", "Artículo sobre las piedras de la Catedral de Mérida", "Publicación sobre los materiales pétreos de la Catedral, derivada de su investigación de maestría."),
]

# ---------------------------------------------------------------- RESTAURACIÓN
# antes / durante / despues: listas de imágenes; imgs: fotos generales
RESTAURACION = [
    {"slug": "monumento-a-la-patria", "titulo": "Monumento a la Patria", "anio": "1992", "tipo": "Restauración de escultura monumental",
     "lugar": "Paseo de Montejo, Mérida",
     "texto": "Restauración integral de la obra de Rómulo Rozo, dentro del programa «Adopte una Obra de Arte» con el Instituto de Cultura de Yucatán "
              "y el INBA. Gladys Díaz fue la responsable de la intervención, con la asesoría de un restaurador del INBA. Tras la investigación histórica, "
              "el mapeo de deterioros y las pruebas de laboratorio, los relieves de piedra se limpiaron, se eliminaron los hongos, se resanaron las oquedades "
              "y se reintegró la monocromía con encáustica, como la había aplicado Rozo en 1945. Soldados del Ejército apoyaron en las labores de limpieza.",
     "imgs": [(U_REST + "1-REST-MONUM A LA PATRIA/Imagen1.png", "El Monumento a la Patria"),
              (U_REST + "1-REST-MONUM A LA PATRIA/Imagen10.png", "La artista entre los relieves del monumento"),
              (U_REST + "1-REST-MONUM A LA PATRIA/Imagen12.png", "Andamios y trabajos de limpieza en los relieves"),
              (U_REST + "1-REST-MONUM A LA PATRIA/Imagen11.png", "La artista sobre el andamio, trabajando en los relieves"),
              (U_REST + "1-REST-MONUM A LA PATRIA/Imagen4.png", "La artista frente a los relieves restaurados"),
              (U_REST + "1-REST-MONUM A LA PATRIA/Imagen5.png", "Levantamiento gráfico del monumento")],
     "antes": [(PP + "s05_image20.png", "Antes: perforaciones en la piedra"), (PP + "s06_image24.png", "Antes: placa con escurrimientos"),
               (PP + "s05_image22.png", "Antes: relieve con costra negra"), ("W:emf/Imagen7.png", "Antes: pérdida de material")],
     "durante": [(PP + "s07_image26.png", "Durante: limpieza sobre andamios"), (PP + "s08_image28.png", "Durante: limpieza de la explanada"),
                 (PP + "s10_image32.png", "Durante: la artista reintegra la encáustica"), (PP + "s11_image34.png", "Durante: trabajo en la parte alta")],
     "despues": [(PP + "s13_image38.png", "Antes, durante y después de un relieve"), (PP + "s15_image41.png", "Después: relieve limpio y consolidado"),
                 (PP + "s15_image42.png", "Después: detalle de la serpiente"), ("W:emf/Imagen8.png", "Después: superficies resanadas")],
     "prensa": [(PP + "s16_image43.png", "Diario de Yucatán, 29 de diciembre de 1992: «La nueva faz del Monumento a la Patria»"),
                (PP + "s04_image16.png", "Diario de Yucatán, 16 de diciembre de 1992: «El Monumento a la Patria»"),
                (PP + "s17_image45.png", "Diario de Yucatán: «La profanación del Monumento a la Patria»"),
                (PP + "s04_image19.png", "Entrevista a la artista sobre la restauración"),
                (U_REST + "1-REST-MONUM A LA PATRIA/Imagen6.png", "Nota de prensa sobre el programa Adopte una Obra de Arte"),
                (U_REST + "1-REST-MONUM A LA PATRIA/Imagen9.png", "Nota de prensa con la artista en los relieves"),
                (K[10], "«Ofrecen mayor atención y mantenimiento continuo para el Monumento a la Patria»: rueda de prensa del Instituto de Cultura de Yucatán con la artista, encargada de las obras")],
     "pend": ["C11"]},
    {"slug": "monumento-a-justo-sierra", "titulo": "Monumento a Justo Sierra", "anio": "1991", "tipo": "Restauración de monumento",
     "lugar": "Paseo de Montejo, Mérida",
     "texto": "Restauración del monumento a Justo Sierra O'Reilly, con limpieza, consolidación y resane de la piedra, dentro del mismo programa "
              "de rescate de los monumentos del Paseo de Montejo.",
     "imgs": [(U_REST + "1-REST MONUM-JUSTO SIERRA/Imagen17.png", "Andamios en el monumento a Justo Sierra durante la restauración"),
              (U_REST + "1-REST MONUM-JUSTO SIERRA/Imagen18.png", "El monumento restaurado"),
              (U_REST + "1-REST MONUM-JUSTO SIERRA/Imagen16.png", "El monumento a Justo Sierra"),
              (PP + "s18_image46.png", "El monumento con la escultura de Justo Sierra O'Reilly")],
     "prensa": [(PP + "s18_image47.png", "Nota de prensa sobre la restauración del monumento")],
     "pend": ["R8"]},
    {"slug": "monumento-a-felipe-carrillo-puerto", "titulo": "Monumento a Felipe Carrillo Puerto", "anio": "1991", "tipo": "Restauración de monumento",
     "lugar": "Paseo de Montejo, Mérida",
     "texto": "Restauración del monumento a Felipe Carrillo Puerto, también dentro del programa de rescate de los monumentos de Mérida.",
     "imgs": [(PP + "s19_image48.png", "Andamios en el monumento a Felipe Carrillo Puerto durante la restauración")], "pend": ["R9"]},
    {"slug": "exconventos", "titulo": "Exconventos de Conkal, Maní y Mama", "anio": "1997", "tipo": "Proyecto y restauración arquitectónica",
     "lugar": "Yucatán",
     "texto": "Proyectos de restauración de los exconventos franciscanos de Conkal, Maní y Mama, para la Secretaría de Obras Públicas del Estado. "
              "En Conkal se intervino el convento (no la iglesia): se liberaron espacios, se consolidaron muros y bóvedas y se recuperaron "
              "claustro, corredores y pinturas murales. Las maquetas y los planos muestran el estado anterior y la propuesta.",
     "imgs": [(U_REST + "2-PROY.REST CONKAL/MAQ2.JPG", "Maqueta del exconvento de Conkal"),
              (U_REST + "2-PROY.REST CONKAL/PLANTA_SXVI_PROPUESTA.JPG", "Planta del edificio del siglo XVI: propuesta de restauración"),
              (U_REST + "2-PROY.REST CONKAL/PROPUESTA2.JPG", "Cortes y fachadas de la propuesta"),
              (U_REST + "2-PROY.REST CONKAL/PLANTA_ANTES.JPG", "Planta arquitectónica antes de la reconstrucción"),
              (U_REST + "2-PROY.REST CONKAL/ANTES.JPG", "Cortes del estado anterior a la restauración")],
     "pares": [(U_REST + "2-PROY.REST CONKAL/1ad.JPG", "Conkal: patio, antes y después"),
               (U_REST + "2-PROY.REST CONKAL/2ad.JPG", "Conkal: sala, antes y después"),
               (U_REST + "2-PROY.REST CONKAL/3ad.JPG", "Conkal: vano, antes y después"),
               (U_REST + "2-PROY.REST CONKAL/4ad.JPG", "Conkal: corredor, antes y después"),
               (U_REST + "2-PROY.REST CONKAL/5ad.JPG", "Conkal: escalera, antes y después"),
               (U_REST + "2-PROY.REST CONKAL/6ad.JPG", "Conkal: arcada, antes y después"),
               (U_REST + "2-PROY.REST CONKAL/7ab.JPG", "Conkal: corredor del claustro, antes y después"),
               (U_REST + "2-PROY.REST CONKAL/8ad.JPG", "Conkal: claustro, antes y después"),
               (U_REST + "2-PROY.REST CONKAL/9ad.JPG", "Conkal: pintura mural y vano, antes y después")],
     "prensa": [(U_REST + "2-PROY REST MANI/Imagen31.png", "Nota de prensa: presentación de la maqueta del proyecto de restauración del exconvento de Maní"),
                (K[8], "«En plena marcha el proyecto para restaurar el convento de Maní»: la arquitecta, encargada del proyecto ejecutivo, con el secretario de Obras Públicas")]},
    {"slug": "esculturas-tribunal", "titulo": "Esculturas del Tribunal Superior de Justicia", "anio": "2008", "tipo": "Restauración de escultura en bronce y resina",
     "lugar": "Tribunal Superior de Justicia de Yucatán, Mérida",
     "texto": "Restauración total de las esculturas de Salvador Alvarado y Benito Juárez (bronce, en las glorietas del edificio) y de Manuel Crescencio Rejón "
              "(resina, en el vestíbulo): limpieza químico-mecánica, retiro de concreciones y repintes, decapado de la pátina inducida, inhibición de la corrosión "
              "y capa de protección, además del resane de grietas y la nueva pátina. La estatua sedente de Crescencio Rejón se trabajó sobre andamios.",
     "imgs": [(U_REST + "4-REST -ESC-CRECENCIO/FOTOS PERSONALES/IMGP4078.JPG", "La artista aplica la pátina a la escultura de Manuel Crescencio Rejón"),
              (U_REST + "4-REST -ESC-CRECENCIO/ESCULTURA RESTAURADA/IMGP4080.JPG", "La escultura de Crescencio Rejón restaurada, en el vestíbulo"),
              (U_REST + "4-REST -ESC-CRECENCIO/FOTOS PERSONALES/IMGP4079.JPG", "Trabajo de pátina en el rostro")],
     "antes": [(U_REST + "4-REST -ESC-CRECENCIO/ANTES DE LA REST/IMGP4028.JPG", "Antes: escultura de Crescencio Rejón con manchas y desgaste"),
               (U_REST + "4-REST -ESC-CRECENCIO/ANTES DE LA REST/IMGP4033.JPG", "Antes: pérdida de la capa superficial"),
               ("W:emf/Imagen29a.png", "Antes: busto de Salvador Alvarado")],
     "durante": [(U_REST + "4-REST -ESC-CRECENCIO/DURANTE LA REST/IMGP4066.JPG", "Durante: aplicación de la pátina"),
                 (U_REST + "4-REST -ESC-CRECENCIO/DURANTE LA REST/IMGP4074.JPG", "Durante: resane de grietas")],
     "despues": [(U_REST + "4-REST -ESC-CRECENCIO/ESCULTURA RESTAURADA/IMGP4088.JPG", "Después: rostro de Crescencio Rejón"),
                 (U_REST + "4-REST -ESC-CRECENCIO/ESCULTURA RESTAURADA/IMGP4089.JPG", "Después: la escultura con su nueva pátina"),
                 ("W:emf/Imagen29b.png", "Después: busto de Salvador Alvarado")],
     "pares": [(PP + "s26_image63.png", "Salvador Alvarado: antes y después de la restauración"),
               (PP + "s27_image65.png", "Salvador Alvarado, manos: antes, durante y después"),
               (PP + "s27_image66.png", "Salvador Alvarado, cabeza: antes y después"),
               (PP + "s28_image68.png", "Benito Juárez: antes y después"),
               (PP + "s28_image67.png", "Benito Juárez, espalda: antes y después")],
     "pend": ["C12"]},
    {"slug": "aguilas-pasaje-revolucion", "titulo": "Águilas del Pasaje de la Revolución", "anio": "2005", "tipo": "Restauración de escultura",
     "lugar": "Centro Histórico de Mérida",
     "texto": "Restauración de las dos águilas del Pasaje de la Revolución y realización de las dos claves del arco, para el Ayuntamiento de Mérida.",
     "imgs": [(PP + "s24_image60.png", "La artista trabaja una de las águilas"),
              (U_REST + "3-REST AGUILAS PASAJE A LA REV/Imagen26.png", "La artista modela una de las águilas"),
              (U_REST + "3-REST AGUILAS PASAJE A LA REV/Imagen28.png", "Trabajo en el taller sobre el águila"),
              (U_REST + "3-REST AGUILAS PASAJE A LA REV/Imagen27.png", "El Pasaje de la Revolución")],
     "pend": ["R1"]},
    {"slug": "minervas-ateneo", "titulo": "Minervas del Ateneo Peninsular", "anio": "1993", "tipo": "Restauración de escultura",
     "lugar": "Ateneo Peninsular (MACAY), Mérida",
     "texto": "Restauración de las esculturas de Minerva que coronan el edificio del Ateneo Peninsular, hoy Museo de Arte Contemporáneo Ateneo de Yucatán.",
     "imgs": [(U_REST + "6-REST-MINERVAS MACAY/Imagen22.png", "La artista trabaja en una Minerva sobre la azotea del Ateneo"),
              (U_REST + "6-REST-MINERVAS MACAY/Imagen23.png", "Detalle de la restauración de una Minerva"),
              (U_REST + "6-REST-MINERVAS MACAY/Imagen4.png", "La artista talla la piedra"),
              (PP + "s22_image54.png", "La artista trabaja en una Minerva"),
              (PP + "s22_image55.png", "Las Minervas en la fachada del Ateneo")],
     "prensa": [(PP + "s22_image53.png", "Nota de prensa sobre la restauración de las Minervas")],
     "pend": ["R10"]},
    {"slug": "vitrales", "titulo": "Vitrales de la iglesia de Jesús y de San Sebastián", "anio": "2004", "tipo": "Restauración de vitrales",
     "lugar": "Mérida",
     "texto": "Restauración de los vitrales de la iglesia de Jesús (Tercera Orden) y de la iglesia de San Sebastián (La Asunción): reposición de vidrios, "
              "reintegración de emplomados y limpieza.",
     "imgs": [],
     "antes": [(PP + "s23_image58.png", "Antes: vano con el vitral perdido"), ("W:emf/1-ANTES.png", "Antes: vano sin vitral"), ("W:emf/2-ANTES.png", "Antes: vitral con faltantes")],
     "despues": [(PP + "s23_image59.png", "Después: vitral restaurado"), (PP + "s23_image56.png", "Después: vitral en su vano"),
                 ("W:emf/Imagen25.png", "Después: vitral restaurado"), (U_REST + "5-REST VITRALES-SAN SEBAS-3A ORDEN/1 DESPUES.png", "Después: vitral de San Sebastián")],
     "pend": ["R11"]},
    {"slug": "bienes-muebles", "titulo": "Bienes muebles: imaginería religiosa", "anio": "1994–2008", "tipo": "Restauración de escultura policromada",
     "lugar": "Peba, Acanceh y Tecantó, Yucatán",
     "texto": "Restauración de esculturas policromadas de las iglesias de Peba, Acanceh y Tecantó para el Centro INAH Yucatán (1994–2002). "
              "En 2008 restauró tres piezas más, con registro completo del estado de conservación y del proceso: "
              "la Virgen «La Dolorosa» de Peba (57 cm, con peana de 36 × 25 × 11 cm), que tenía tres capas de policromía de intervenciones anteriores, "
              "el antebrazo original perdido y manos de plástico; un Niño Dios de 25 cm con cinco capas de policromía, fisuras y fracturas resanadas antes "
              "con materiales ajenos y dedos faltantes, en el que se retiró el esmalte que cubría la encarnación original y se rescató el sello de fabricación; "
              "y un Santiago con su caballo y el moro, con repintes, craquelado, falanges, patas y una oreja faltantes.",
     "imgs": [(BM + "PEBA-VIRG-DOLOROSA_s10_image20.jpeg", "La Virgen Dolorosa de Peba restaurada y vestida"),
              (BM + "NINO_DIOS_s01_image3.jpeg", "El Niño Dios antes de la restauración"),
              (BM + "MORO-CABALLO_s08_image24.jpeg", "Caballo: patas reintegradas"),
              (BM + "MORO-CABALLO_s02_image5.jpeg", "El moro antes de la restauración")],
     "antes": [(BM + "PEBA-VIRG-DOLOROSA_s05_image10.jpeg", "Virgen Dolorosa: antebrazo original perdido y manos añadidas"),
               (BM + "PEBA-VIRG-DOLOROSA_s12_image24.jpeg", "Peana con repintes y separada en dos cuerpos"),
               (BM + "NINO_DIOS_s02_image4.jpeg", "Niño Dios: policromía escamada en el rostro"),
               (BM + "NINO_DIOS_s07_image21.jpeg", "Niño Dios: pie con dedos faltantes"),
               (BM + "MORO-CABALLO_s07_image20.jpeg", "Caballo: patas desprendidas")],
     "durante": [(BM + "PEBA-VIRG-DOLOROSA_s08_image15.jpeg", "Virgen Dolorosa: reintegración de brazos"),
                 (BM + "NINO_DIOS_s08_image22.jpeg", "Niño Dios: retiro del esmalte que cubría la encarnación"),
                 (BM + "NINO_DIOS_s09_image27.jpeg", "Niño Dios: rescate del sello de fabricación")],
     "despues": [(BM + "PEBA-VIRG-DOLOROSA_s11_image23.jpeg", "Virgen Dolorosa restaurada"),
                 (BM + "PEBA-VIRG-DOLOROSA_s12_image25.jpeg", "Peana restaurada"),
                 (BM + "NINO_DIOS_s02_image5.jpeg", "Niño Dios: rostro con la encarnación recuperada"),
                 (BM + "MORO-CABALLO_s05_image15.jpeg", "Caballo restaurado")],
     "pend": ["R12"]},
    {"slug": "prehispanico", "titulo": "Cerámica y máscara prehispánicas", "anio": "1994–2002", "tipo": "Restauración arqueológica",
     "lugar": "Centro INAH Yucatán",
     "texto": "Restauración de cerámica prehispánica de Dzibilchaltún y de otros sitios para el INAH (1994–2002), y restauración y propuesta de "
              "reintegración de la máscara de jade de Calakmul, Campeche (1997).",
     "imgs": [(PP + "s20_image50.png", "Restauración de la máscara de jade de Calakmul (1997) y de esculturas policromadas de Peba, Acanceh y Tecantó"),
              ("W:emf/Imagen19a.png", "La artista con la máscara de jade")],
     "pend": ["R13"]},
    {"slug": "oleos-peon-contreras", "titulo": "Óleos del Teatro José Peón Contreras", "anio": "1990–1994", "tipo": "Restauración de pintura de caballete",
     "lugar": "Teatro José Peón Contreras, Mérida",
     "texto": "Limpieza y restauración de pinturas al óleo del acervo del teatro.",
     "imgs": [(PP + "s21_image51.png", "La artista restaura un retrato al óleo"), ("W:emf/Imagen2.png", "Trabajo de restauración sobre el lienzo"),
              (U_REST + "REST-CUADRO OLEO/Imagen3.png", "La artista con el retrato restaurado")],
     "pend": ["R14"]},
    {"slug": "museo-coreano", "titulo": "Museografía del Museo Conmemorativo de la Inmigración Coreana", "anio": "2019", "tipo": "Proyecto museográfico y restauración",
     "lugar": "Centro Histórico de Mérida",
     "texto": "Anteproyecto, diseño museográfico y dirección de los trabajos de renovación de las salas del museo: nuevos muros y mamparas, "
              "casetones, iluminación, vitrinas y montaje de la colección fotográfica y de los hanbok, con los colores de la bandera coreana.",
     "imgs": [(U_REST + "RESTURACION MUSEO COREANO/20190513_131837.jpg", "Sala renovada con los muros blancos y rojos"),
              (U_REST + "RESTURACION MUSEO COREANO/20190702_113751 (1).jpg", "Hanbok rojo y amarillo en exhibición"),
              (U_REST + "RESTURACION MUSEO COREANO/20190702_114741 (1).jpg", "Sala con fotografías y trajes tradicionales"),
              (U_REST + "RESTURACION MUSEO COREANO/MUSEO COREANO ANTES DE REST/fachada museo coreano.jpg", "Fachada del museo"),
              (U_REST + "RESTURACION MUSEO COREANO/ANTEPROYECTO MUSEO COREAN.jpg", "Anteproyecto museográfico")],
     "antes": [(U_REST + "RESTURACION MUSEO COREANO/MUSEO COREANO ANTES DE REST/1-MUSEO COREANO ANTES.jpg", "Antes: sala con mamparas naranjas"),
               (U_REST + "RESTURACION MUSEO COREANO/MUSEO COREANO ANTES DE REST/3- MUSEO COREANO ANTES.jpg", "Antes: montaje anterior")],
     "durante": [(U_REST + "RESTURACION MUSEO COREANO/MUSEO COREANO DURANTE Y REST/20190424_124735.jpg", "Durante: construcción de los nuevos muros"),
                 (U_REST + "RESTURACION MUSEO COREANO/MUSEO COREANO DURANTE Y REST/CUADROS 1.jpg", "Durante: montaje de las fotografías"),
                 (U_REST + "RESTURACION MUSEO COREANO/MUSEO COREANO DURANTE Y REST/PINTO.jpg", "Durante: pintura de la sala")],
     "despues": [(U_REST + "RESTURACION MUSEO COREANO/MUSEO COREANO ANTES DE REST/5- MUSEO.jpg", "Después: sala con la bandera coreana"),
                 (U_REST + "RESTURACION MUSEO COREANO/DSCN3666.JPG", "Después: visitantes en la sala renovada")],
     "pend": ["R15"]},
]

# ---------------------------------------------------------------- OBRA PÚBLICA Y MURALES
OBRA_PUBLICA = [
    {"titulo": "Mural «Hacienda Mayab»", "anio": "2013", "tipo": "Relieve escultórico, 2.30 × 7.00 m",
     "texto": "Mural con relieves escultóricos sobre la vida en una hacienda henequenera, expuesto de forma permanente en la Universidad Anáhuac Mayab. "
              "En 2025 la artista dirigió su limpieza y repinte.",
     "imgs": [("U:04.-PINTURA/PINT - MURAL ANAHUACMAYAB/IMG_7711.JPG", "Mural en relieve Hacienda Mayab: campesinos, henequén y la casa principal"),
              ("U:04.-PINTURA/PINT - MURAL ANAHUACMAYAB/IMG_7710.JPG", "Detalle: mujer con hipil"),
              ("U:04.-PINTURA/PINT - MURAL ANAHUACMAYAB/1475ccd1-21d3-4796-ae35-72a4f7a3b6d1.jpg", "Detalle: madre con niño"),
              ("U:04.-PINTURA/PINT - MURAL ANAHUACMAYAB/b6baa61b-f78e-4071-aef1-bbe1789d884a.jpg", "La artista durante la limpieza del mural, 2025"),
              ("V:v-087-411.jpg", "Proceso de elaboración del mural, 2013"),
              (K[179], "La artista frente al mural terminado"),
              (K[209], "Trabajo sobre el relieve del henequén"),
              (K[94], "La artista traza el boceto de uno de los personajes")]},
    {"titulo": "Busto de «El Charras»", "anio": "2025", "tipo": "Escultura conmemorativa",
     "texto": "Busto encargado por el Centro de Estudios e Investigaciones Sociales y Culturales Efraín Calderón (arqueólogo Alfredo Barrera) y colocado el 13 de "
              "septiembre de 2025 en el parque de Santiago, Mérida. Efraín Calderón Lara, «El Charras», fue un joven que entregó su vida a la lucha sindical "
              "y a la defensa de los derechos de los trabajadores. La artista propuso el busto, el pedestal y la ubicación, y lo modeló con la camisa que él solía vestir: "
              "«busqué transmitir dignidad, fuerza y serenidad; mi intención fue que el busto evoque respeto y, al mismo tiempo, inspire esperanza».",
     "imgs": [(K4[124], "El busto en bronce ya colocado en el parque de Santiago, con la placa del Ayuntamiento de Mérida"),
              (K4[123], "Busto, placa y pedestal"),
              (K[230], "Busto de El Charras modelado en barro, en el taller"),
              (K4[150], "La artista con el modelo en barro"),
              (K[241], "Vista frontal del busto"),
              (K[232], "La artista con el busto en el taller"),
              (K[238], "Perfil del busto en barro"),
              (K[236], "Modelado del rostro"),
              (K[229], "Inicio del modelado en barro"),
              (K[198], "Maqueta de la propuesta: busto, pedestal y jardinera"),
              (K[199], "Busto de la maqueta")], "pend": ["R16"]},
    {"titulo": "Claves del arco del Pasaje de la Revolución", "anio": "2005", "tipo": "Realización escultórica",
     "texto": "Realización de las dos claves del arco del Pasaje de la Revolución, Centro Histórico de Mérida, para el Ayuntamiento de Mérida.",
     "imgs": [], "pend": ["R2"]},
    {"titulo": "Réplicas de los incensarios de Balankanché", "anio": "", "tipo": "Modelado escultórico",
     "texto": "Réplicas de los incensarios de la gruta de Balankanché, en Chichén Itzá, elaboradas con autorización del Instituto Nacional de Antropología e Historia.",
     "imgs": [("V:v-009-016.jpg", "Dos réplicas de incensarios mayas de Balankanché")], "pend": ["R3"]},
    {"titulo": "Escultura urbana en el Gran Museo del Mundo Maya", "anio": "2013–2014", "tipo": "Exposición de escultura urbana",
     "texto": "Proyecto seleccionado en el Festival Internacional de la Cultura Maya: esculturas de gran formato instaladas en los espacios abiertos del Gran Museo del Mundo Maya de Mérida.",
     "imgs": [("A:image13.jpeg", "Escultura de una niña sobre esferas en el Gran Museo del Mundo Maya"),
              ("V:v-073-297.jpg", "Esculturas en el patio del Gran Museo del Mundo Maya"),
              (N3 + "img027_3200.jpg", "Nota de prensa «Invitación irresistible»: la artista con una de sus esculturas en el Gran Museo del Mundo Maya"),
              (K[20], "La artista y el maestro Manuel Lizama con Pensando a futuro en el museo")], "pend": ["R5"]},
    {"titulo": "Animales a tamaño natural", "anio": "2012", "tipo": "Fibra de vidrio y resina policromada",
     "texto": "Animales a tamaño natural con policromía realista, hechos en fibra de vidrio y resina para resistir la intemperie. El encargo fue para Cozumel.",
     "imgs": [(K[93], "La artista modela una iguana a tamaño natural"), {"src": "V:v-089-419.jpg", "rot": -90, "alt": "La artista trabaja en una de las figuras de animales"}], "pend": ["R6"]},
    {"titulo": "Mural cerámico para el Consulado de los Estados Unidos", "anio": "2012–2013", "tipo": "Modelado en cerámica",
     "texto": "Apoyo en la realización del mural de la representación diplomática de los Estados Unidos en Mérida (2012) y donación de un modelado en cerámica al Consulado (2013).",
     "imgs": [("V:v-043-143.jpg", "Mural de mosaico cerámico en proceso")], "pend": ["R7"]},
    {"titulo": "Maquetas de exconventos y edificios públicos", "anio": "1998", "tipo": "Maquetas arquitectónicas",
     "texto": "Nueve maquetas de exconventos de Yucatán, entre ellas la de Izamal, y maquetas del Tribunal Superior de Justicia, del Hospital y de la Procuraduría General de Justicia.",
     "imgs": [("U:MAQUETAS/MAQUETA IZAMAL.jpg", "Maqueta del exconvento de Izamal"),
              (U_REST + "2-PROY.REST CONKAL/MAQ4.JPG", "Maqueta del exconvento de Conkal")], "pend": ["R17"]},
]

# ---------------------------------------------------------------- PROMOTORA CULTURAL
PROMOTORA = {
    "intro": "Además de producir obra, Gladys Díaz organiza y coordina exposiciones colectivas que reúnen a pintores, escultores y observadoras de aves "
             "de Yucatán. Desde 2024 ha coordinado una muestra tras otra en el Centro Cultural José Martí y en otros espacios del Ayuntamiento de Mérida, "
             "y encabeza el colectivo Los Pinceles de la García Ginerés.",
    "proyectos": [
        {"titulo": "Los Pinceles de la García Ginerés", "anio": "2025–2026", "tipo": "Colectivo de pintores",
         "texto": "Colectivo de artistas del barrio de García Ginerés coordinado por la artista. Su primera muestra, «Memorias en pinceladas» (octubre–noviembre de 2025), "
                  "reunió a Carmen Roca, Adolfo Rodríguez, Teresita Benítez, José Flores, Cristina Gaona, Habsi Simón, Efraín Novelo, Manuel Lizama, Lupita Pérez, "
                  "Liliana Sánchez, Landy Torres, Pedro Medina y Rosita Rosado. En 2026 presentó «Arquitectura en la memoria: recuerdos en pinceladas», sobre los "
                  "edificios emblemáticos de Mérida y Yucatán.",
         "imgs": [(U_INV + "Imagen de WhatsApp 2025-10-03 a las 20.51.11_c6140246.jpg", "Invitación a la inauguración de Memorias en pinceladas, 17 de octubre de 2025"),
                  (U_INV + "INVITACION-LOS PINCELES.png", "Cartel de Memorias en pinceladas"),
                  (U_PROM + "PHOTO-2026-01-22-18-05-10.jpg", "El colectivo en la sala"),
                  ("U:05.-EXPOSICIONES/EXPOSICION 2026/Imagen32.png", "Texto de sala de Arquitectura en la memoria, 2026"),
                  (K[190], "Inauguración de Arquitectura en la memoria, 2026"),
                  (K[194], "Sala de Arquitectura en la memoria")]},
        {"titulo": "Guardianes del cielo: aves rapaces", "anio": "2025", "tipo": "Exposición colectiva",
         "texto": "Exposición colectiva coordinada por la artista en el Centro Cultural Casamata, dedicada a las aves rapaces de la península. Inauguración: 19 de septiembre de 2025.",
         "imgs": [(U_INV + "PHOTO-2026-01-22-18-42-32.jpg", "Cartel de Guardianes del cielo: aves rapaces")]},
        {"titulo": "Manuel Lizama, legado vivo", "anio": "2025", "tipo": "Exposición colectiva",
         "texto": "Homenaje al maestro Manuel Lizama en la galería que lleva su nombre, de la Secretaría de la Cultura y las Artes de Yucatán, con la participación de "
                  "Gladys Díaz, Sandra Nicolay, Habsi Simón, Alfredo Lugo, Landy Torres, Carmen Roca y Ma. Isabel López. 25 de julio de 2025.",
         "imgs": [(U_INV + "PHOTO-2026-01-22-18-36-25.jpg", "Cartel de Manuel Lizama, legado vivo"),
                  (U_INV + "PHOTO-2026-01-22-18-36-37.jpg", "Participantes de la exposición"),
                  (K[112], "Agenda Alternativa anuncia la inauguración")]},
        {"titulo": "Nido y vuelo: la maternidad de las aves desde la perspectiva femenina", "anio": "2025", "tipo": "Exposición colectiva",
         "texto": "Organizada con Amazilias, Red de Observadoras de Aves en México, en el Centro Cultural José Martí. Se inauguró el 9 de mayo de 2025 y se complementó "
                  "con una visita guiada y una jornada de observación de aves en el Parque de las Américas el 31 de mayo.",
         "imgs": [(U_PROM + "PHOTO-2026-01-22-18-25-25.jpg", "Las integrantes de Amazilias en la inauguración"),
                  (U_PROM + "PHOTO-2026-01-22-18-25-39.jpg", "Texto de sala de Nido y vuelo"),
                  (U_PROM + "PHOTO-2026-01-22-18-28-23.jpg", "La artista con una de las participantes"),
                  (U_INV + "NIDO Y VUELO FLYER.jpg", "Cartel de la observación de aves y la visita guiada"),
                  (U_PROM + "PHOTO-2026-01-22-18-25-51.jpg", "Grupo de observadoras en la galería"),
                  (K[117], "Texto de sala: 29 obras de integrantes de Amazilias"),
                  (K[210], "Recorrido por la sala el día de la inauguración"),
                  (K[201], "Las integrantes de Amazilias, sede Yucatán")]},
        {"titulo": "Aves del cielo maya en la FILEY", "anio": "2025", "tipo": "Exposición y taller",
         "texto": "Exposición de acuarelas en el pasillo sur del Centro de Convenciones Yucatán Siglo XXI durante la Feria Internacional de la Lectura Yucatán, "
                  "del 22 al 30 de marzo de 2025, acompañada del taller y la lotería de aves «La chara yucateca» impartidos con Tania Campos.",
         "imgs": [(U_INV + "001.- PLATICA FILEY-AVES.jpg", "Cartel del taller Aves del cielo maya y la lotería La chara yucateca"),
                  (U_INV + "EXPO GLADYS DIAZ AVES.png", "Programa de la FILEY con la exposición"),
                  (U_PROM + "PHOTO-2026-01-22-18-29-25.jpg", "Taller en la FILEY"),
                  (U_INV + "PLATICA LA LAS AVES.png", "Programa Tiempo de leer de la FILEY con la lotería La chara yucateca"),
                  (K4[2], "Tablero de la lotería La chara yucateca, con las acuarelas de la serie"),
                  (K4[3], "Cartas de la lotería")]},
        {"titulo": "Alas de libertad", "anio": "2024", "tipo": "Exposición colectiva",
         "texto": "Muestra de pinturas y bajorrelieves sobre la importancia de conservar a las aves en libertad, organizada por la artista en el Centro Cultural "
                  "José Martí (17 de mayo al 3 de junio de 2024). La prensa la reseñó como un «tributo a los pájaros».",
         "imgs": [(U_PROM + "PHOTO-2026-01-22-18-06-37.jpg", "Cartel de Alas de libertad"),
                  (U_PROM + "PHOTO-2026-01-22-18-07-16.jpg", "Nota de prensa: Tributo a los pájaros"),
                  (U_PROM + "PHOTO-2026-01-22-18-45-20 (2).jpg", "Inauguración de Alas de libertad"),
                  (U_PROM + "PHOTO-2026-01-22-18-24-22.jpg", "La artista en la sala"),
                  (U_PROM + "PHOTO-2026-01-22-18-07-45.jpg", "Participantes en la inauguración"),
                  (U_PROM + "PHOTO-2026-01-22-18-23-49.jpg", "Invitación de Alas de libertad con la pintura de la madre tierra")]},
        {"titulo": "Cultura y naturaleza del Mayab", "anio": "2024", "tipo": "Exposición colectiva",
         "texto": "Exposición colectiva en homenaje al maestro Manuel Lizama, organizada por la artista en el Centro Cultural José Martí, del 24 de octubre al 20 de noviembre de 2024.",
         "imgs": [(K[171], "Cartel de Cultura y naturaleza del Mayab"),
                  (K[176], "La artista, organizadora de la exposición, con una de sus piezas"),
                  (K[189], "Con artistas participantes"),
                  (K[122], "El colectivo en la sala")]},
        {"titulo": "Guardianes del cielo: Aves rapaces", "anio": "", "tipo": "Exposición colectiva",
         "texto": "Trece creadores —fotógrafos, ilustradores y pintores— rinden homenaje a las aves rapaces, símbolos de fuerza, libertad y equilibrio. "
                  "La artista firmó el texto de sala y participó con un óleo de caracara.",
         "imgs": [(K4[55], "Texto de sala y óleo de caracara en Guardianes del cielo: Aves rapaces")]},
        {"titulo": "Aves del cielo maya en la Noche Blanca", "anio": "", "tipo": "Exposición individual",
         "texto": "Colección de acuarelas y óleos inspirados en las aves de la península de Yucatán, presentada el 22 y 23 de mayo en Plaza Vía Central (calle 47 × 54 y 56, Centro, Mérida).",
         "imgs": [(K4[66], "Cartel de Aves del cielo maya en la Noche Blanca"),
                  (K4[59], "Acuarela enmarcada de la muestra"),
                  (K4[56], "Acuarela enmarcada de la muestra"),
                  (K4[58], "Acuarela enmarcada de la muestra")]},
        {"titulo": "Homenaje luctuoso a Manuel Lizama", "anio": "2023", "tipo": "Exposición de homenaje",
         "texto": "A dos años de la muerte del maestro, la artista organizó en el Centro Cultural José Martí una muestra de sus pinturas al óleo y acrílico, "
                  "grabados, acuarelas, dibujos, esculturas y pintoesculturas, e invitó a sus exalumnos como una forma de honrarlo. Se inauguró el 23 de junio de 2023.",
         "imgs": [(K[56], "Diario de Yucatán, 23 de junio de 2023: «Homenaje luctuoso», con Edith Magaña Alpuche, viuda del maestro, y la artista")]},
    ],
}

# ---------------------------------------------------------------- ARQUITECTURA Y CONSERVACIÓN
ARQUITECTURA = {
    "intro": [
        "Además de escultora, Gladys Díaz es arquitecta por la Universidad Autónoma de Yucatán, licenciada en Matemáticas y maestra en Conservación "
        "Arquitectónica. Para su tesis de maestría estudió la piedra de Yucatán con análisis físicos y químicos: qué tipos existen en la región, "
        "cuáles resisten la intemperie y cuáles se deterioran con rapidez por la acción del agua sobre el carbonato de calcio.",
        "Ese conocimiento une sus dos oficios. Le permite elegir la piedra adecuada para cada escultura, restaurar piezas del patrimonio "
        "de Mérida y enseñar a estudiantes de arquitectura qué materiales conviene usar en cada construcción.",
        "Es autora del proyecto arquitectónico del Tribunal Superior de Justicia de Yucatán (1999, con la colaboración del Arq. Alejandro Medina) "
        "y del de la Procuraduría General de Justicia (2000), y entre 2005 y 2008 participó en los catálogos de monumentos históricos del INAH "
        "de Motul, Tecoh, Hunucmá, Progreso, Izamal, Tekax, Yaxcabá, Conkal, Caucel, Ucú, Tetiz, Kinchil y Umán.",
    ],
    "proyectos": [
        ("1999", "Tribunal Superior de Justicia de Yucatán", "Proyecto arquitectónico para la Secretaría de Desarrollo Urbano, Obras Públicas y Vivienda. Titular: Arq. Gladys Díaz; colaboración del Arq. Alejandro Medina."),
        ("2000", "Procuraduría General de Justicia del Estado", "Proyecto arquitectónico."),
        ("1997", "Exconventos de Conkal, Maní y Mama", "Proyectos de restauración para la Secretaría de Obras Públicas."),
        ("2005–2008", "Catálogos de monumentos históricos del INAH", "Levantamiento y catalogación de inmuebles en trece municipios de Yucatán."),
        ("1998", "Maquetas", "Nueve maquetas de exconventos de Yucatán y de los edificios del Tribunal, el Hospital y la Procuraduría."),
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
    "tsj": [("U:PROYECTOS/TRIBUNAL SUPERIOR DE JUSTICIA.jpg", "La artista frente al Tribunal Superior de Justicia de Yucatán"),
            ("U:PROYECTOS/PROY TSJ.png", "Perspectiva del proyecto del Tribunal Superior de Justicia"),
            ("U:PROYECTOS/TSJ .png", "Fachada principal del Tribunal")],
    "imgs": [("V:v-026-086.jpg", "Nota sobre las conferencias de la artista en el simposio Tuunich Ka"),
             ("V:v-029-094.jpg", "Nota de la Universidad Anáhuac Mayab sobre su participación en Uruguay"),
             (U_REST + "1-REST-MONUM A LA PATRIA/Imagen3.png", "Nota de prensa sobre predios de valor histórico"),
             ("C:c-044-071.jpg", "La artista trabaja el rostro de una escultura")],
}

# ---------------------------------------------------------------- DOCENCIA
DOCENCIA = {
    "intro": "Paralelamente a su producción artística, Gladys Díaz ha desarrollado una labor formativa constante como docente y tallerista. "
             "Fue catedrática de la Escuela de Arquitectura de la Universidad Anáhuac Mayab de 2006 a 2016 (matemáticas, historia de la arquitectura, "
             "proyectos, pintura y cerámica) e imparte cursos y charlas de dibujo, pintura y acuarela para niños, jóvenes y adultos, "
             "vinculando el arte con la conservación de la naturaleza y el reciclaje.",
    "lineas": [
        ("Talleres de acuarela", "Talleres y charlas de acuarela para distintos públicos, como el taller y la lotería de aves «Aves del cielo maya» en la FILEY 2025 y el taller «Aprendiendo a pintar» de la UADY.",
         [(U_INV + "001.- PLATICA FILEY-AVES.jpg", "Cartel del taller Aves del cielo maya en la FILEY 2025"),
          (U_PROM + "PHOTO-2026-01-22-18-29-25.jpg", "Taller en la FILEY"),
          (U_PROM + "PHOTO-2026-01-22-18-03-49.jpg", "Con alumnas frente a sus acuarelas de aves"),
          (K[204], "Taller con estudiantes en la FILEY")]),
        ("Dibujo y pintura para jóvenes", "Cursos para jóvenes con gusto por el dibujo y la pintura, a quienes anima a desarrollar mejores técnicas y a mostrar sus avances en exposiciones públicas. "
         "Es maestra de los talleres de pintura y dibujo de la Preparatoria Dos de la UADY y coordina su Selección de Pintura, con la que ha presentado en el Centro Cultural José Martí "
         "«Patriotismo, nacionalidad e identidad» (2021), «Los libros nos proyectan» (2022), «Entre páginas y pinceles» (2024) y «Libros en lienzo: pinturas que cuentan» (2025).",
         [(K[243], "Diario de Yucatán, 2024: «Comparten avances escolares», con las alumnas Evelin Flores, Priscila Mukul, Mariana Romero y Lilith Hernández"),
          (K[215], "Cartel de Entre páginas y pinceles, 2024"),
          (K[249], "Obras de los alumnos en Entre páginas y pinceles"),
          (K[95], "Diario de Yucatán, 22 de abril de 2022: «Exposición de arte de alumnos de preparatoria»"),
          (K[157], "Alumnos con sus obras"),
          ("U:05.- FOTOGRAFIA/0.jpg", "Entrega de constancias a los alumnos"),
          ("P:image19.jpeg", "La artista con sus alumnos en la galería del Centro Cultural José Martí")]),
        ("Trabajo colectivo con niños y jóvenes", "Proyectos en equipo, como murales colectivos, para desarrollar las habilidades artísticas de niños y jóvenes.",
         [(U_PROM + "PHOTO-2026-01-22-18-12-15.jpg", "Alumnos pintan un mural colectivo"),
          (U_PROM + "PHOTO-2026-01-22-18-45-21.jpg", "Pintura de un mural en el aula"),
          ("P:image20.jpeg", "Alumnos con sus trabajos de pintura y dibujo")]),
        ("Talleres para adultos", "Talleres de trabajo bidimensional y tridimensional para que las personas adultas desarrollen su creatividad y tomen conciencia del reciclaje.",
         [(U_PROM + "PHOTO-2026-01-22-18-45-20 (4).jpg", "Mural hecho con tapas de plástico recicladas"),
          (U_PROM + "PHOTO-2026-01-22-18-11-08.jpg", "Taller de modelado en cerámica"),
          (U_PROM + "PHOTO-2026-01-22-18-12-36.jpg", "Piezas de cerámica modeladas por los participantes")]),
    ],
}

# ---------------------------------------------------------------- PRENSA
PRENSA = [
    {"medio": "Prensa de Mérida", "fecha": "Mayo de 2024", "titulo": "Tributo a los pájaros",
     "resumen": "Nota sobre la exposición «Alas de libertad» en el Centro Cultural José Martí: 22 artistas y casi 30 obras; la maestra participa con una pintoescultura.",
     "img": K[247]},
    {"medio": "Prensa de Mérida", "fecha": "Abril de 2024", "titulo": "Comparten avances escolares",
     "resumen": "Veintisiete alumnos de la Preparatoria Dos de la UADY exponen «Entre páginas y pinceles» en el Centro Cultural José Martí, bajo la guía de la maestra Gladys Díaz.",
     "img": K[243]},
    {"medio": "Prensa de Mérida", "fecha": "Fecha por confirmar", "titulo": "Pintores dicen: «De aquí soy»",
     "resumen": "«Los pinceles de la García Ginerés. De aquí soy»: diecisiete creadores exponen en el Centro Cultural José Martí; Gladys Díaz recuerda que la muestra se hace desde hace 16 años por iniciativa del maestro Manuel Lizama.",
     "img": K4[112]},
    {"medio": "Diario de Yucatán", "fecha": "23 de junio de 2023", "titulo": "Homenaje luctuoso",
     "resumen": "Se exhiben obras de Manuel Lizama en el Centro Cultural José Martí, en una muestra organizada por Gladys Díaz a dos años del fallecimiento del maestro.",
     "img": K[56]},
    {"medio": "Diario de Yucatán", "fecha": "22 de abril de 2022", "titulo": "Exposición de arte de alumnos de preparatoria",
     "resumen": "«Los libros nos proyectan»: 23 obras de alumnos de la Preparatoria Dos de la UADY por el Día Mundial del Libro, con la maestra Gladys Ruby Díaz Negrón.",
     "img": K[95]},
    {"medio": "Prensa de Mérida", "fecha": "2019", "titulo": "Impulso Universitario realizará la subasta El Arte por la Educación",
     "resumen": "La asociación civil prepara, por su vigésimo aniversario, una nueva edición de la subasta de arte a beneficio de sus becarios; la artista aparece en la foto con una de las piezas.",
     "img": K4[118]},
    {"medio": "Prensa de Mérida", "fecha": "Fecha por confirmar", "titulo": "Exposición entre amigos",
     "resumen": "Homenaje a los maestros de Bellas Artes Emilio Vera Granados y Pedro Pablo Parra con once exalumnos: treinta obras reunidas por Gladys Ruby Díaz Negrón, organizadora de la muestra.",
     "img": K4[119]},
    {"medio": "Prensa de Mérida", "fecha": "2013–2014", "titulo": "Invitación irresistible",
     "resumen": "Las esculturas femeninas de Gladys Díaz atrapan las miradas de los visitantes del Gran Museo del Mundo Maya.",
     "img": N3 + "img027_3200.jpg"},
    {"medio": "Agenda Alternativa", "fecha": "2025", "titulo": "Guardianes del cielo: aves rapaces",
     "resumen": "Difusión de la exposición colectiva coordinada por la artista en el Centro Cultural Casamata.",
     "img": "P:image16.jpeg"},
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
    {"medio": "Diario de Yucatán", "fecha": "", "titulo": "Eva, en resina",
     "resumen": "La artista junto a su escultura «Eva» en una nota de la sección de cultura.",
     "img": U_ESC + "ESC-EVA RESINA 11/.- IMAGEN.png"},
    {"medio": "Prensa de Mérida", "fecha": "1993", "titulo": "Restauración de las Minervas del Ateneo",
     "resumen": "Nota sobre la restauración de las esculturas que coronan el Ateneo Peninsular.",
     "img": PP + "s22_image53.png"},
    {"medio": "Diario de Yucatán", "fecha": "29 de diciembre de 1992", "titulo": "La nueva faz del Monumento a la Patria",
     "resumen": "Reportaje de la sección Imagen sobre la restauración del Monumento a la Patria, con Gladys Díaz como responsable de los trabajos.",
     "img": PP + "s16_image43.png"},
    {"medio": "Diario de Yucatán", "fecha": "16 de diciembre de 1992", "titulo": "El Monumento a la Patria",
     "resumen": "Nota sobre los trabajos de restauración de la obra de Rómulo Rozo.",
     "img": PP + "s04_image16.png"},
    {"medio": "Diario de Yucatán", "fecha": "1992", "titulo": "La profanación del Monumento a la Patria",
     "resumen": "Cobertura del estado del monumento antes de la intervención.",
     "img": PP + "s17_image45.png"},
    {"medio": "Prensa de Mérida", "fecha": "1992", "titulo": "Ofrecen mayor atención y mantenimiento continuo para el Monumento a la Patria",
     "resumen": "Rueda de prensa del Instituto de Cultura de Yucatán para dar a conocer la evaluación oficial de la restauración, con la arquitecta Gladys Díaz Negrón como encargada de las obras.",
     "img": K[10]},
    {"medio": "Prensa de Mérida", "fecha": "1997", "titulo": "En plena marcha el proyecto para restaurar el convento de Maní",
     "resumen": "La arquitecta Gladys Díaz Negrón, encargada del proyecto ejecutivo, da a conocer los detalles de la obra junto al secretario de Obras Públicas.",
     "img": K[8]},
    {"medio": "Prensa de Mérida", "fecha": "1997", "titulo": "Maqueta del proyecto de restauración del exconvento de Maní",
     "resumen": "El secretario de Obras Públicas presenta la maqueta del proyecto de restauración del exconvento de San Miguel Arcángel, en Maní.",
     "img": U_REST + "2-PROY REST MANI/Imagen31.png"},
]

# ---------------------------------------------------------------- PENDIENTES
# carpeta: dónde subirlo en Dropbox (dentro de @GLADYSDIAZ.COM)
PENDIENTES = {
    "E1": ("2.-ESCULTURA", "«Sueño de volar»: foto en alta resolución (la actual mide 559 px)."),
    "E2": ("2.-ESCULTURA", "«Tun Ha»: foto en alta resolución (las actuales miden menos de 800 px)."),
    "E3": ("2.-ESCULTURA", "«Enigma»: foto en alta resolución (la actual mide 1102 px)."),
    "E6": ("2.-ESCULTURA", "Título y ficha de la figura de «YUCATAN EN.png» (la niña sobre esferas ya quedó identificada como «Piedra y agua»)."),
    "E7": ("2.-ESCULTURA", "Fotos y fichas de obras citadas en el CV que no tienen imagen: «Tú mi cielo, yo tu tierra», «La derrota», «Mujer con niño hetz-mek», «El abrazo», «Abandono», «Naturaleza», «Mar y tierra», «Raíces», «Melancolía». De «Torso» llegó una foto de 211 px, demasiado pequeña para publicarla."),
    "E8": ("2.-ESCULTURA", "«Piedra y agua»: año y técnica exacta. ¿Es la misma pieza que en otros documentos aparece como «Mar y tierra» o «Tierra y agua»?"),
    "E9": ("2.-ESCULTURA", "«Legado de vocación y humanismo»: el cuestionario dice bronce de 30 cm para la «escuela de humanidades»; la carpeta del USB 02 decía resina para una escuela de enfermería. ¿Cuál es el material de la pieza final y el nombre exacto de la escuela?"),
    "E10": ("2.-ESCULTURA", "«In Lak'ech – Hala Ken»: medidas, año de entrega y una foto de frente de las dos figuras."),
    "E11": ("2.-ESCULTURA", "«Puruxita»: medidas, año y foto en alta resolución de la versión en plata."),
    "E12": ("2.-ESCULTURA", "«La puruxita», «Mayab» y «Hastío»: medidas y años. De «Mayab»: ¿para qué fue la serie de piezas iguales que aparece en las fotos (¿reconocimientos o trofeos?, ¿de qué evento y año?)?"),
    "E13": ("2.-ESCULTURA", "«Purux» de gran formato: técnica exacta, medidas, año y dónde se encuentra."),
    "P1": ("04.-PINTURA", "Acuarelas que aún no tienen escaneo en alta resolución: Tirano, Centzontle tropical, Tucancillo collarejo y las cinco del PDF de la FILEY (Chipe suelero ×2, Jilguerito dominico, Chipe y Pájaro toh en el cable)."),
    "P2": ("04.-PINTURA", "Óleo «A la sombra»: foto frontal en alta resolución, sin reflejos."),
    "P4": ("04.-PINTURA", "Óleo del gavilán caracolero: confirmar título, medidas y foto en alta resolución."),
    "P6": ("04.-PINTURA", "Acuarelas con título por confirmar (marcadas con «título por confirmar» en su ficha): identifiqué la especie por la imagen; confirmar con la lista de la artista. El tapacaminos solo existe en el PDF «Archivo Aves» (página 67), no como JPG."),
    "P7": ("04.-PINTURA", "Óleo «2026 · Permanencia y transformación» (Edificio Central de la UADY): foto en alta resolución; la actual mide 561 px y viene del documento de Word."),
    "P8": ("04.-PINTURA", "«Niña con colibrí» y la garza sobre yute: título, técnica, medidas y año."),
    "P5": ("04.-PINTURA", "Fotos y fichas del resto de las series «Nido y vuelo» y «Alas de libertad». Título, medidas y técnica de la pintoescultura de «Alas de libertad» (las manos que abrazan el mundo)."),
    "R1": ("R-RESTAURACIONES", "Águilas del Pasaje de la Revolución: fotos en alta resolución, idealmente antes y después (las actuales son de 700 px)."),
    "R2": ("R-RESTAURACIONES", "Claves del arco del Pasaje de la Revolución: foto."),
    "R3": ("R-RESTAURACIONES", "Réplicas de incensarios de Balankanché: foto en alta resolución y año."),
    "R5": ("R-RESTAURACIONES", "Escultura urbana en el Gran Museo del Mundo Maya: lista de las piezas exhibidas, y medio y fecha de la nota «Invitación irresistible»."),
    "R6": ("R-RESTAURACIONES", "Animales a tamaño natural (2012): foto de las piezas terminadas, qué animales fueron y en qué lugar de Cozumel están."),
    "R7": ("R-RESTAURACIONES", "Mural cerámico del Consulado de EUA: foto terminada."),
    "R8": ("R-RESTAURACIONES", "Monumento a Justo Sierra: fotos en alta resolución (las actuales vienen de un documento y miden menos de 600 px)."),
    "R9": ("R-RESTAURACIONES", "Monumento a Felipe Carrillo Puerto: la carpeta «1- REST CARRILLO PUERTO» tiene un nombre con «~» que no se puede leer; renombrarla y subir las fotos."),
    "R10": ("R-RESTAURACIONES", "Minervas del Ateneo: fotos en alta resolución."),
    "R11": ("R-RESTAURACIONES", "Vitrales: fotos en alta resolución del antes y el después, y confirmar el año (2004)."),
    "R12": ("R-RESTAURACIONES", "Bienes muebles: ¿a quién pertenecen la Virgen Dolorosa, el Niño Dios y el Santiago con caballo y moro restaurados en 2008? Fotos de las esculturas de Acanceh y Tecantó (1994–2002)."),
    "R13": ("R-RESTAURACIONES", "Máscara de jade de Calakmul y cerámica de Dzibilchaltún: fotos en alta resolución."),
    "R14": ("R-RESTAURACIONES", "Óleos del Teatro Peón Contreras: fotos en alta resolución y títulos de las obras restauradas."),
    "R15": ("R-RESTAURACIONES", "Museo Coreano: confirmar el alcance exacto del trabajo (museografía, restauración, dirección de obra) y quién lo encargó."),
    "R16": ("R-RESTAURACIONES", "Busto de «El Charras»: medidas del busto y del pedestal (la foto del bronce colocado ya llegó)."),
    "R17": ("R-RESTAURACIONES", "Maquetas: fotos en alta resolución de las nueve maquetas de exconventos y de los edificios públicos."),
    "A2": ("08.-ARQUITECTURA Y CONSERVACION", "Fotos de conferencias, simposios o clases de arquitectura en alta resolución, y del Tribunal Superior de Justicia terminado."),
    "D1": ("09.-DOCENCIA Y TALLERES", "Fotos de talleres y clases en alta resolución (varias de las actuales miden menos de 1300 px)."),
    "PR1": ("11.-PRENSA", "Recortes de prensa escaneados en alta resolución, con fecha y medio, links a notas en línea y videos o entrevistas (YouTube u otros)."),
    "E14": ("2.-ESCULTURA", "«Tocando sueños»: técnica, medidas, año y dónde está la pieza de la foto (niña sentada sobre una esfera blanca). ¿La escultura gris de mujer sentada que modela en las fotos de Uruguay es la versión de 2016?"),
    "E15": ("2.-ESCULTURA", "Esculturas del USB 03 sin identificar (no las publiqué): mujer arrodillada con las manos al pecho (IMG_6288, IMG_6289 y su versión en bronce IMG_5890); mujer recostada en barro rojo (IMG_6614); figura dorada recostada con encaje, en Uruguay (IMG_8553, IMG_8567, IMG_8580); manos entrelazadas en bronce (IMG_0839); mano que sostiene una vasija (4B049911…) y vasijas con rostro (IMG_8580, IMG_8583, IMG_8584 de «Nueva carpeta (7)»). De cada una: título, técnica, medidas y año."),
    "P9": ("04.-PINTURA", "Seis acuarelas nuevas (fotos de celular IMG_5906, 5907, 5957, 5958, 5959 y el flamenco): nombre del ave, medidas, año y escaneo en alta resolución."),
    "P10": ("04.-PINTURA", "Grabado en linóleo (mujer con aves y búho; IMG_3814, 4307, 4690): título, año y medidas, para abrir una sección de grabado."),
    "F1": ("05.- FOTOGRAFIA", "Fotografías de aves del USB 03 (pelícano, lechuza, bobos de patas azules, flamenco, carpintero, tucancillo, «CONCURSO 1999 CENZONTLE», etc.): ¿todas son de su autoría? Si quiere una sección de fotografía de naturaleza, indicar cuáles publicar, con especie, lugar y año."),
    "P11": ("04.-PINTURA", "Óleo del caracara: título, medidas y año. Exposición «Guardianes del cielo: Aves rapaces»: año, sede y fechas."),
    "P12": ("04.-PINTURA", "Serie de ocho acuarelas de 2026 (Compañía, Equilibrio, Presencia…): foto o escaneo de cada acuarela sin marco, y nombre de la serie si lo tiene."),
    "P13": ("04.-PINTURA", "Piezas del USB 04 sin ficha: cardenal al óleo (IMG_2690), niña con colibrí en acuarela (IMG_2205), ave en azul (IMG_7193). Título, técnica, medidas y año."),
    "E16": ("2.-ESCULTURA", "Piezas de barro del USB 04: ocarinas y flautas con forma de ave (IMG_3072 a IMG_3144), calavera (IMG_3154), máscara verde de mosaico (IMG_2105), piecitos (IMG_1748, IMG_8463) y la escultura esférica (IMG_6858). ¿Son obra suya, piezas de taller o réplicas? Título, técnica y año."),
    "E17": ("2.-ESCULTURA", "Busto de mujer con las manos al pecho (IMG_1406, IMG_1407 del USB 04): ¿es la misma pieza que la mujer arrodillada del USB 03? Título, técnica, medidas y año."),
    "S1": ("06.-CONTACTO", "Dirección exacta de la página de Facebook «Gladys Diaz Escultora» y confirmar que las cuentas de Instagram @gladys.diaz_arte y @gladys.diaz_aves son correctas."),
    "I1": ("01.-INICIO", "Foto horizontal en alta resolución de la artista en su taller, para el encabezado de Semblanza (la actual es de 2010)."),
}
POR_CONFIRMAR = {
    "C2": "Medidas de «Timidez» en resina: el catálogo dice 50 × 60 × 90 cm y el CV dice 1.20 × 0.50 × 1.20 m. Usé las del catálogo.",
    "C3": "El archivo «1,- LECTURA II.JPG» muestra la pieza de terracota, pero el catálogo llama a esa pieza «Lectura I» y a la de bronce «Lectura II». Seguí el catálogo; el cuestionario da 2017 al bronce y 2010 a la terracota.",
    "C4": "El catálogo da 15 × 30 × 15 cm a «Lectura I», «Lectura II», «Pensando en ti» e «Identidad maya». Parece copiado; confirmar las medidas reales.",
    "C6": "Año del tercer lugar en el Concurso IDEA de la Anáhuac Mayab (en el CV aparece cortado).",
    "C7": "Años de las esculturas que no tienen fecha.",
    "C9": "El catálogo llama «Mirando a futuro» a la pieza que el cuestionario llama «Pensando a futuro» (2009). Usé el nombre del cuestionario.",
    "C10": "La carpeta de la niña que lee con pátina verde se llama «ESC-OAXAQUEÑITA», pero los archivos se llaman «Déjame que te cuente». ¿Cuál es el título?",
    "C11": "Monumento a la Patria: el cuestionario dice 1990 en una respuesta y 1991 en otra, y el CV dice 1993, pero los recortes de prensa de la restauración son de diciembre de 1992. Puse 1992. Con el año correcto se ajustan también Justo Sierra y Carrillo Puerto (hoy 1991).",
    "C12": "Esculturas del Tribunal Superior de Justicia: el cuestionario dice 2008 y el CV dice 1994. Puse 2008.",
    "C13": "Premio Destaque Victoria (Uruguay): año y quién lo entregó. Pergamino de Oro: motivo del reconocimiento (ver C25).",
    "C14": "Encuentros de El Palmar: el cuestionario dice que «Enigma» y «Raíces» fueron en 2017 y «Purux» y «Melancolía» en 2018; el CV de 2018 no los menciona. Lo puse según el cuestionario.",
    "C15": "«Alas de libertad» (2024) y «Cultura y naturaleza del Mayab» (2024): confirmar fechas y lugar.",
    "C16": "Carta de la Intendencia de Soriano (enero de 2019) invitándola como panelista al 12.º Encuentro Internacional de Escultores de El Palmar (3–5 de mayo de 2019): ¿asistió? Si sí, se agrega a Exposiciones.",
    "C18": "Mural del Consulado: en el cuestionario anotó «en Relaciones Exteriores (calle 60)». ¿El mural está en la oficina de Relaciones Exteriores y no en el Consulado? Confirmar lugar y nombre correcto.",
    "C19": "«Nido y vuelo»: en el cuestionario escribió 2024, pero el texto de sala, el cartel y la prensa dicen 9 de mayo de 2025. Dejé 2025.",
    "C20": "«Eva»: la tabla del cuestionario dice que pertenece a la familia Chapur, pero en otra respuesta aparece entre las obras que compró Armando Manzanero. Dejé Chapur.",
    "C21": "Exposición «Forma y volumen», donde se exhibió «Identidad maya» en bronce: año y sede.",
    "C22": "En las fichas se nombran las familias que tienen obra (Millet, Chapur, Manzanero). ¿Tiene su autorización para publicarlo o se cambia por «colección particular»?",
    "C23": "Redes: el cuestionario agrega la cuenta de Instagram «Ku_nidodeartistas». ¿Es una cuenta suya que deba aparecer en Contacto o es de un colectivo?",
    "C24": "«Aves del cielo maya» en la Noche Blanca (22 y 23 de mayo, Plaza Vía Central): ¿de qué año?",
    "C25": "Pergamino de Oro: una publicación suya dice «2019, Senado de la República» y la carpeta del USB 02 decía «Diputados». Puse 2019 y «Congreso de la Unión»; confirmar la sede y quién lo otorga.",
    "C26": "Recortes «Pintores dicen: De aquí soy» y «Exposición entre amigos»: periódico y fecha. Charla «Expresión del empoderamiento femenino en la escultura» (10 de marzo): año.",
    "C27": "El anuncio del Ayuntamiento 2018-2021 dice «viernes 5 de abril, Centro Cultural José Martí»; por el día de la semana lo feché en 2019. ¿Qué exposición fue?",
    "C17": "Las carpetas «USB 01» y «USB 02» ya están en Dropbox. Hay tres copias de un recorte de prensa llamado «Capture+_2019-04-03-23-40-17~2.png» (en la raíz, en EXPOSICION 2019 y en 1- REST CARRILLO PUERTO) que no puedo leer por el signo «~» del nombre; basta con renombrarlo.",
}


# ================================================================ USB 05 (versión 0.7)
# Material de la carpeta «USB 05»: archivo de prensa fotografiado, proceso de obra y fotos de estudio de 2022.
Z5 = "Z:@MAS-GLADYS DIAZ/"
Z_ESC = "Z:5.-@GLADYSDIAZ.COM/2.-ESCULTURAS/"
Z_MUR = "Z:5.-@GLADYSDIAZ.COM/04.-PINTURA/PINT - MURAL ANAHUACMAYAB/"
Z_ANI = "Z:5.-@GLADYSDIAZ.COM/ESC - ANIMALITOS/"

# Recorte de cada fotografía de recorte de prensa (fracciones x0, y0, x1, y1), para quitar la mesa del fondo.
_REC = {2549: (0, .139, 1, .783), 2551: (0, .158, 1, .69), 2559: (.244, 0, .67, 1), 2552: (0, .189, 1, .66),
        2557: (.004, .174, 1, .62), 2558: (0, .178, 1, .63), 2584: (.02, .103, 1, 1), 2550: (0, .232, 1, .61),
        2538: (.114, 0, 1, .99), 2536: (.218, 0, .777, 1), 2547: (.124, 0, 1, 1), 2561: (.36, 0, .97, 1),
        2545: (0, .26, 1, .71), 2565: (.079, 0, .884, 1)}


def _z(n, alt=""):
    d = {"src": f"{Z5}IMG_{n}.JPEG", "alt": alt}
    if n in _REC:
        d["recorte"] = _REC[n]
    return d


def _nota(anio, medio, fecha, titulo, resumen, n):
    return {"anio": anio, "medio": medio, "fecha": fecha, "titulo": titulo, "resumen": resumen, "img": _z(n)}


_PRENSA_05 = [
    _nota(2018, "Diario de Yucatán", "14 de marzo de 2018", "Organizan el homenaje que Jorge Cherriz merece",
          "El Museo de la Ciudad dedica su Pieza del Mes al escultor Jorge Cherriz, en una exposición promovida por el grupo Art'hó, que encabezan el pintor Manuel Lizama y la arquitecta Gladys Díaz Negrón.", 2557),
    _nota(2015, "Prensa de Mérida", "2015", "Lleva su «Enojo» hasta tierras sudamericanas",
          "Tras la bienal de Argentina, presenta «Enojo» en el Décimo Encuentro Internacional de Escultores de El Palmar, Uruguay, donde también imparte una ponencia sobre el deterioro y la conservación de la piedra en las construcciones religiosas de Yucatán.", 2566),
    _nota(2014, "Diario de Yucatán", "8 de octubre de 2014", "Brilla la escultura local en Bienal de Argentina",
          "La yucateca participa con «Timidez» en la Segunda Bienal Internacional de Arte Contemporáneo de Argentina, en el Centro Cultural Borges de Buenos Aires.", 2565),
    _nota(2014, "Prensa de Mérida", "Octubre de 2014", "Yucateca gana bienal internacional",
          "Con la obra «Timidez», la arquitecta Gladys Díaz Negrón recibe en Buenos Aires el primer lugar en la categoría de escultura.", 2576),
    _nota(2014, "La Verdad Yucatán", "Octubre de 2014", "Arquitecta meridana brilla en Argentina",
          "El primer lugar en escultura, en la portada del diario.", 2550),
    _nota(2014, "Prensa universitaria", "2014", "«Timidez», primer lugar en Bienal Internacional de Arte",
          "Reseña del premio obtenido en Buenos Aires, con la artista junto a la escultura y el reconocimiento.", 2561),
    _nota(2014, "Diario de Yucatán", "Marzo de 2014", "Una deuda ya saldada",
          "Cobertura de la FILEY 2014: como alumna del maestro Manuel Lizama, la artista publica el libro «De México para el mundo. Manuel Lizama» en homenaje al pintor.", 2573),
    _nota(2014, "Por Esto!", "12 de marzo de 2014", "«De México para el mundo» rinde homenaje al pintor Manuel Lizama",
          "Presentación del libro en el Centro de Convenciones Yucatán Siglo XXI, con la autora, el maestro Manuel Lizama, Luis Alvarado Alonso y Jorge Cortés Ancona.", 2580),
    _nota(2013, "Prensa de Mérida", "Agosto de 2013", "Continúa simposio «Tuunich ka'»",
          "Escultores de Colombia, España, Canadá y México tallan en piedra en el II Simposio de Escultura en Piedra, en el Centro de Artes Visuales; Gladys Ruby Díaz Negrón figura entre los artistas radicados en Yucatán.", 2552),
    _nota(2013, "Prensa de Mérida", "Fecha por confirmar", "Muestra colectiva «Entre Cielo y Tierra»",
          "Foto de grupo de los artistas de la exposición colectiva coordinada por Malena Peón, con montaje del Instituto de Cultura de Yucatán.", 2599),
    _nota(2007, "Diario de Yucatán", "31 de octubre de 2007", "El arte da forma a las «Mujeres» de Gladys Díaz",
          "La artista rinde un homenaje al espíritu de la figura femenina en la sala 2 del Museo de Arte Contemporáneo Ateneo de Yucatán (MACAY), con piezas en piedra, bronce, plata y cerámica.", 2584),
    _nota(2004, "Prensa de Mérida", "1 de mayo de 2004", "Cerámica cómplice de remembranzas",
          "La muestra «Recuerdos», en el Centro Cultural José Martí, reúne ocho piezas de terracota inspiradas en los juegos tradicionales y el vestuario típico de la región.", 2559),
    _nota(2003, "Diario de Yucatán", "1 de noviembre de 2003", "«Huellas de vida o muerte»",
          "Exhibición colectiva de artes visuales en la galería de David Sierra, en el barrio de Mejorada: 37 pinturas, siete fotografías, seis esculturas y una pieza de arte objeto.", 2581),
    _nota(0, "Prensa de Mérida", "Fecha por confirmar", "Arquitecta y escultora enseña a hacer figuras en barro",
          "Entrevista en la Expo Inclusión, donde ofrece a personas con discapacidad visual la oportunidad de modelar figuras en barro.", 2558),
    _nota(1998, "Novedades", "Septiembre de 1998", "Avanza el rescate de imagen urbana",
          "La Secretaría de Obras Públicas da a conocer la maqueta del proyecto de rescate del convento franciscano de Maní, que está a cargo de la arquitecta Gladys Díaz Negrón.", 2551),
    _nota(1998, "Por Esto!", "5 de septiembre de 1998", "Restauran 847 predios de valor histórico",
          "Rueda de prensa del titular de Obras Públicas sobre el rescate de fachadas y templos en 25 municipios, con la maqueta del convento de Maní al frente.", 2545),
    _nota(1996, "Diario de Yucatán", "6 de enero de 1996", "Treinta artistas de «Art'hó» presentan hoy colorida ofrenda en homenaje a esta ciudad",
          "Exposición de pintura y escultura por el 454.º aniversario de la fundación de Mérida en la galería Art'hó; la nota menciona su escultura «Hedzmek», modelada en yeso.", 2577),
    _nota(1993, "Novedades Yucatán", "22 de enero de 1993", "Califican de «excelentes» las obras de restauración del Monumento a la Patria",
          "El director del Centro de Conservación del INBA califica de «espléndida y absolutamente profesional» la restauración; en la rueda de prensa participa la arquitecta Gladys Díaz.", 2533),
    _nota(1992, "Prensa de Mérida", "Fecha por confirmar", "Harán decálogo para conservar monumento",
          "A punto de concluir los trabajos, el Instituto de Cultura de Yucatán anuncia un decálogo de recomendaciones para conservar el Monumento a la Patria.", 2549),
    _nota(1992, "Prensa de Mérida", "Fecha por confirmar", "¡Casi lista! La restauración del Monumento a la Patria",
          "Crónica de la intervención: aportación del patronato «Adopte una obra de arte» y un centenar de personas entre restauradores, operarios, estudiantes, bomberos y voluntarios.", 2532),
    _nota(1992, "Por Esto!", "28 de septiembre de 1992", "La arquitecta explica a la gobernadora el estudio de daños",
          "Fotonota del arranque de la obra: la arquitecta Díaz Negrón detalla a la gobernadora y a los asistentes cómo se hizo el estudio de los daños en el monumento.", 2536),
    _nota(1992, "Diario de Yucatán", "28 de septiembre de 1992", "Cepillos en mano, inicia la restauración",
          "Fotonota: autoridades y representantes del sector privado ponen en marcha los trabajos de restauración del Monumento a la Patria.", 2538),
    _nota(1992, "Por Esto!", "24 de septiembre de 1992", "Lucirá como el primer día…",
          "Segunda parte de la entrevista: la arquitecta y escultora describe cada fase del proyecto, de la limpieza con jabón vegetal a la consolidación de la piedra y el resane con piedra de Ticul.", 2541),
    _nota(1992, "Por Esto!", "23 de septiembre de 1992", "Será restaurado Monumento a la Patria",
          "Anuncia el inicio de las obras para el domingo siguiente y presenta el proyecto de Gladys Rubí Díaz Negrón, seleccionado entre tres propuestas dentro del programa «Adopte una Obra de Arte».", 2542),
    _nota(1991, "Novedades", "15 de enero de 1991", "«La mujer en el arte»",
          "El gobernador inaugura en la Casa de España la muestra colectiva por los 75 años del Primer Congreso Feminista; entre las obras, una escultura de Gladys Díaz.", 2547),
]

_ANIO_PRENSA = {"Tributo a los pájaros": 2024, "Comparten avances escolares": 2024, "Pintores dicen: «De aquí soy»": 0, "Homenaje luctuoso": 2023,
                "Exposición de arte de alumnos de preparatoria": 2022, "Impulso Universitario realizará la subasta El Arte por la Educación": 2019,
                "Exposición entre amigos": 0, "Invitación irresistible": 2013, "Guardianes del cielo: aves rapaces": 2025, "Exhibe escultura en Egipto": 2016,
                "Escultora yucateca lleva muestra a exposición en Egipto": 2016, "Talento UAM en Uruguay": 2015,
                "Arquitecta gana el primer lugar en la Bienal Internacional de Arte en Argentina": 2014,
                "Presentan hoy el libro «De México para el mundo, Manuel Lizama»": 2014,
                "El origen de la piedra y su evolución en el II Simposio Tuunich Ka": 2013, "Gladys Díaz esculpe los recuerdos de la infancia": 2010,
                "Eva, en resina": 0, "Restauración de las Minervas del Ateneo": 1993, "La nueva faz del Monumento a la Patria": 1992,
                "El Monumento a la Patria": 1992, "La profanación del Monumento a la Patria": 1993,
                "Ofrecen mayor atención y mantenimiento continuo para el Monumento a la Patria": 1993,
                "En plena marcha el proyecto para restaurar el convento de Maní": 1998, "Maqueta del proyecto de restauración del exconvento de Maní": 1998}
for _n in PRENSA:
    _n["anio"] = _ANIO_PRENSA[_n["titulo"]]
    if _n["titulo"] == "Guardianes del cielo: aves rapaces":
        _n["img"] = {"src": _n["img"], "foco": "50% 36%"}   # captura de celular: se encuadra la nota, no la barra del teléfono
    if _n["titulo"] == "Gladys Díaz esculpe los recuerdos de la infancia":
        _n["img"] = _z(2592)            # recorte completo y legible; sustituye a la imagen pequeña del CV
    if _n["titulo"] == "La profanación del Monumento a la Patria":
        _n["fecha"] = "Fecha por confirmar"
        _n["resumen"] = "Tras unas pintas con aerosol en el monumento, la arquitecta Gladys Díaz Negrón, responsable de la restauración, es entrevistada mientras limpia los muros de la escultura."
    if _n["titulo"] == "Ofrecen mayor atención y mantenimiento continuo para el Monumento a la Patria":
        _n["fecha"] = "Enero de 1993"
    if _n["titulo"].endswith("convento de Maní") or _n["titulo"].endswith("exconvento de Maní"):
        _n["fecha"] = "1998"
PRENSA = sorted(PRENSA + _PRENSA_05, key=lambda n: -n["anio"] if n["anio"] else 1)
PRENSA_GRUPOS = [("2020 a la fecha", "p2020", lambda a: a >= 2020), ("2010–2019", "p2010", lambda a: 2010 <= a < 2020),
                 ("2000–2009", "p2000", lambda a: 2000 <= a < 2010), ("1990–1999", "p1990", lambda a: 0 < a < 2000),
                 ("Sin fecha confirmada", "psf", lambda a: a == 0)]

_O = {o["slug"]: o for o in OBRAS}

_o = _O["tun-ha"]
_o["tecnica"] = "Piedra de Ticul, talla directa"
_o["nota"] = ("Realizada en el II Simposio de Escultura en Piedra Tuunich Ka' (Centro de Artes Visuales, Mérida, agosto de 2013) y donada a la Secretaría "
              "de la Cultura y las Artes de Yucatán. Aparece en el catálogo del simposio, «Piezas de origen 3».")
_o["imgs"] = [(Z_ESC + "ESC-TUN HA/CAM00214.jpg", "Tun Ha, escultura redonda en piedra de Ticul: una mujer recoge agua entre las manos"),
              (Z_ESC + "ESC-TUN HA/1.- TUN-HA.JPG", "Tun Ha terminada, en el patio del simposio"),
              (Z_ESC + "ESC-TUN HA/CAM00160.jpg", "Tun Ha, vista posterior"),
              ("C:c-033-048.jpg", "Tun Ha en el catálogo de la artista"),
              {"src": Z_ESC + "ESC-TUN HA/1.- SIMPOSIO GRDN.JPG", "alt": "La artista inicia la talla en el II Simposio Tuunich Ka', 2013", "foco": "55% 60%"},
              (Z_ESC + "ESC-TUN HA/3.- SIMPOSIO GRDN.JPG", "Desbaste de la piedra con esmeril"),
              (Z_ESC + "ESC-TUN HA/5.- SIMPOSIO GRDN.JPG", "Trabajo de detalle sobre la pieza"),
              (Z_ESC + "ESC-TUN HA/CAM00099.jpg", "La pieza a medio proceso"),
              (Z_ESC + "ESC-TUN HA/6.- SIMPOSIO GRDN.JPG", "La artista con sus ayudantes durante el simposio")]
_o["pend"] = [p for p in _o.get("pend", []) if p != "E2"]

_o = _O["memoria-de-mis-recuerdos"]
_o["imgs"][5:5] = [(Z_ESC + "ESC-MEMORIA DE MIS REC-CHIAPAS/IMG_20220418_151051.jpg", "La versión de tamaño natural terminada, en el taller, 2022"),
                   (Z_ESC + "ESC-MEMORIA DE MIS REC-CHIAPAS/IMG_20220418_151113.jpg", "Detalle del rostro y las trenzas"),
                   (Z_ESC + "ESC-MEMORIA DE MIS REC-CHIAPAS/IMG_20220402_131956_TIMEBURST1 - Copia.jpg", "La artista da los últimos retoques a la pátina, 2022"),
                   (Z_ESC + "ESC-MEMORIA DE MIS REC-CHIAPAS/IMG_20220402_133951.jpg", "Trabajo de pátina en el taller")]

_o = _O["puruxita"]
_o["imgs"][0:0] = [(Z_ESC + "ESC-PURUXITA BRONCE  YPLATA/IMG_20220418_145502.jpg", "Puruxita, figura redonda que se abraza las piernas"),
                   (Z_ESC + "ESC-PURUXITA BRONCE  YPLATA/IMG_20220418_145723.jpg", "Puruxita, vista frontal"),
                   (Z_ESC + "ESC-PURUXITA BRONCE  YPLATA/IMG_20220418_145540.jpg", "Puruxita, vista de tres cuartos"),
                   (Z_ESC + "ESC-PURUXITA BRONCE  YPLATA/IMG_20220418_145520.jpg", "Puruxita, vista posterior con la trenza")]

_O["enojo"]["imgs"].insert(1, (Z_ESC + "ESC-ENOJO/IMG_20220704_153507.jpg", "Enojo, versión con pátina verde, 2022"))
_O["piedra-y-agua"]["imgs"].insert(1, (Z_ESC + "ESC-PIEDRA Y AGUA/15.- MAR Y TIERRA.jpg", "La pieza en la explanada del Gran Museo del Mundo Maya"))

for _p in OBRA_PUBLICA:
    if _p["titulo"].startswith("Mural «Hacienda Mayab»"):
        _p["imgs"].insert(1, (Z_MUR + "CAM00406.jpg", "Detalle: los cortadores de henequén"))
        _p["proceso"] = [(Z_MUR + "CAM00114.jpg", "Bocetos de los personajes a tamaño real"),
                         (Z_MUR + "CAM00097.jpg", "Trazo de uno de los personajes"),
                         (Z_MUR + "CAM00183.jpg", "Las figuras recortadas se acomodan sobre el tablero"),
                         (Z_MUR + "CAM00220.jpg", "La artista pinta el fondo del mural"),
                         (Z_MUR + "CAM00339.jpg", "La casa principal de la hacienda, en relieve"),
                         (Z_MUR + "CAM00357.jpg", "El fondo terminado, con los huecos de las figuras"),
                         (Z_MUR + "CAM00377.jpg", "Uno de los personajes ya policromado"),
                         (Z_MUR + "CAM00395.jpg", "Montaje de las piezas en el sitio")]
    if _p["titulo"] == "Animales a tamaño natural":
        _p["anio"] = "2011–2012"
        _p["texto"] = ("Serie de animales de la fauna peninsular a tamaño natural, con policromía realista, modelados en barro y vaciados en fibra de vidrio "
                       "y resina para resistir la intemperie: cocodrilos, iguanas, tortugas, mapaches, garzas, armadillos, un pecarí, una lechuza, "
                       "un águila y una boa. El encargo fue para Cozumel.")
        _p["imgs"] = [(Z_ANI + "ANIMALITOS VARIOS/IMG_0714.JPG", "Parte de la serie terminada: cocodrilo, iguanas, mapaches y pecarí"),
                      (Z_ANI + "ANIMALITOS VARIOS/IMG_0724.JPG", "Iguana y cocodrilo terminados"),
                      (Z_ANI + "ANIMALITOS VARIOS/IMG_0723.JPG", "Familia de mapaches"),
                      {"src": Z_ANI + "9.-LECHUSA/IMG_0494.JPG", "alt": "Lechuza", "foco": "50% 35%"},
                      {"src": Z_ANI + "7.-GARZA/IMG_0713.JPG", "alt": "Garzas", "foco": "50% 30%"}] + _p["imgs"]
        _p["proceso"] = [(Z_ANI + "ANIMALITOS COZUMEL-1er envio/1- cocodrilo.JPG", "Modelado del cocodrilo en barro"),
                         {"src": Z_ANI + "11-A-ARMADILLO PAPA/IMG_0420.JPG", "alt": "La artista modela el armadillo", "foco": "50% 30%"},
                         (Z_ANI + "2-A-COCODRILO BEBE/IMG_0186.JPG", "Molde de una de las crías de cocodrilo"),
                         (Z_ANI + "ANIMALITOS VARIOS/IMG_0434.JPG", "Vaciados en resina antes de la policromía")]

_r = RESTAURACION[0]
_r["anio"] = "1992–1993"
_r["imgs"] = [({"src": s[0], "alt": s[1], "bloque_pub": True} if "Imagen1" in s[0] and s[0].endswith(("Imagen11.png", "Imagen12.png")) else s) for s in _r["imgs"]] + [_z(2585, "El monumento con andamios durante la restauración")]
_r["texto"] = _r["texto"] + (" Los trabajos comenzaron el 27 de septiembre de 1992 y, en enero de 1993, el Centro de Conservación del INBA calificó "
                             "la restauración de «espléndida y absolutamente profesional».")
_r["durante"] = list(_r.get("durante", [])) + [_z(2588, "Durante: la artista retoca los relieves desde el andamio"),
                                               _z(2586, "Durante: la artista junto a una de las volutas del monumento"),
                                               _z(2589, "Durante: trabajo de detalle en los relieves")]
_r["prensa"] = [(_z(2542, "Por Esto!, 23 de septiembre de 1992: «Será restaurado Monumento a la Patria»")),
                (_z(2533, "Novedades, 22 de enero de 1993: «Califican de “excelentes” las obras de restauración del Monumento a la Patria»"))] + list(_r["prensa"])

CARTELES += [_z(2597, "Invitación a la exposición Recuerdos, Centro Cultural José Martí, 2004"),
             _z(2582, "Folleto de la exposición Mujeres, MACAY, octubre a diciembre de 2007")]

EXPOSICIONES += [("2018", "cur", "Homenaje a Jorge Cherriz", "Pieza del Mes del Museo de la Ciudad dedicada al escultor Jorge Cherriz, promovida por el grupo Art'hó. Mérida.", False),
                 ("1996", "col", "454.º aniversario de la fundación de Mérida", "Exposición de pintura y escultura de treinta artistas en la galería Art'hó. Mérida.", False)]
EXPOSICIONES.sort(key=lambda x: -int(x[0][:4]))

# Pendientes que se resolvieron o cambiaron con el USB 05
PENDIENTES.pop("E2", None)
PENDIENTES["E11"] = ("2.-ESCULTURA", "«Puruxita»: medidas y año (las fotos en alta resolución ya llegaron). ¿Las cuatro fotos de estudio de 2022 son de la versión en bronce o de la de plata?")
PENDIENTES["R6"] = ("R-RESTAURACIONES", "Animales a tamaño natural: en qué lugar de Cozumel están, quién los encargó y cuántas piezas fueron en total. Si existe, una foto de las piezas ya colocadas.")
PENDIENTES["PR1"] = ("11.-PRENSA", "Periódico y fecha de los recortes marcados con «Fecha por confirmar» o «Prensa de Mérida», links a notas en línea y videos o entrevistas (YouTube u otros).")
POR_CONFIRMAR["C11"] = ("Monumento a la Patria: los recortes del USB 05 fechan el inicio el 27 de septiembre de 1992 y la evaluación del INBA el 22 de enero de 1993. "
                        "Puse 1992–1993. Justo Sierra y Carrillo Puerto siguen en 1991; confirmar esos dos años.")
POR_CONFIRMAR["C28"] = "Mural «Hacienda Mayab»: las fotos del proceso son de julio y agosto de 2012, pero la ficha dice 2013. ¿En qué año se terminó y se inauguró?"
POR_CONFIRMAR["C29"] = "Convento de Maní: el CV dice 1997, pero los recortes de la maqueta y de la rueda de prensa son de septiembre de 1998. Puse 1998 en Prensa."
POR_CONFIRMAR["C30"] = "«Memoria de mis recuerdos»: las fotos de estudio de 2022 muestran la pieza de tamaño natural con blusa blanca. ¿Es la misma que está en Tuxtla Gutiérrez?"
