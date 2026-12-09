# -*- coding: utf-8 -*-
"""Genera el sitio estático de gladysdiaz.mx a partir de contenido.py.

Uso:  python3 construir.py            -> vista previa (marca provisionales y pendientes)
      python3 construir.py --produccion -> versión para publicar (oculta lo pendiente)
"""
import os, re, sys, html, shutil, json, unicodedata
from PIL import Image, ImageOps, ImageChops
import pillow_heif
pillow_heif.register_heif_opener()   # fotos HEIC de iPhone (USB 03)

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import contenido as C

PREVIA = "--produccion" not in sys.argv
COMPACTO = "--compacto" in sys.argv   # menos archivos (tope de 512 del artefacto): una sola imagen por acuarela
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
SALIDA = os.path.join(RAIZ, "sitio", "publicado")
DROP = "/mnt/user-data/uploads/Mamá - Sitio Web/@GLADYSDIAZ.COM"
USB02 = "/mnt/user-data/uploads/Mamá - Sitio Web/USB 02/@GLADYSDIAZ.COM"
ORIGEN = {"C": os.path.join(RAIZ, "catc"), "V": os.path.join(RAIZ, "cvc"),
          "P": os.path.join(RAIZ, "docx_port/word/media"), "A": os.path.join(RAIZ, "docx_aves/word/media"),
          "D": DROP, "U": USB02, "T": os.path.join(os.path.dirname(USB02), "..", "USB 03"), "Q": os.path.join(os.path.dirname(USB02), "..", "USB 04"), "W": os.path.join(RAIZ, "usb02"), "X": RAIZ,
          "Z": "/mnt/user-data/uploads/Mamá - Sitio Web/USB 05"}
Image.MAX_IMAGE_PIXELS = None
UMBRAL_HD = 1400          # lado mayor mínimo para no marcar como provisional
TAMANOS = {"portada": 2000, "banner": 2400, "grande": 2000, "media": 1100, "mini": 720, "pequena": 480, "unica": 1400}

e = lambda s: html.escape(str(s), quote=True)
PEND_USO = {}             # código -> set de páginas donde aparece


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ------------------------------------------------------------------ imágenes
_cache = {}


def _abrir(spec):
    if isinstance(spec, (tuple, list)):
        spec = {"src": spec[0], "alt": spec[1]}
    elif isinstance(spec, str):
        spec = {"src": spec, "alt": ""}
    pref, ruta = spec["src"].split(":", 1)
    return spec, os.path.join(ORIGEN[pref], ruta)


def _recortar_blanco(im):
    """Quita márgenes casi blancos y deja un respiro uniforme."""
    gris = im.convert("L")
    fondo = Image.new("L", im.size, 255)
    dif = ImageChops.difference(gris, fondo).point(lambda v: 255 if v > 14 else 0)
    caja = dif.getbbox()
    if not caja:
        return im
    # solo si el borde original es blanco (foto de estudio con fondo limpio)
    w, h = im.size
    borde = [gris.getpixel((x, y)) for x in (0, w - 1) for y in range(0, h, max(1, h // 20))]
    borde += [gris.getpixel((x, y)) for y in (0, h - 1) for x in range(0, w, max(1, w // 20))]
    if sum(borde) / len(borde) < 238:
        return im
    im = im.crop(caja)
    lado = int(max(im.size) * 1.10)
    lienzo = Image.new("RGB", (lado, lado), "white")
    lienzo.paste(im, ((lado - im.width) // 2, (lado - im.height) // 2))
    return lienzo


def _bloque_mayor(im):
    """Las imágenes sacadas de presentaciones traen franjas blancas y trozos de otras fotos: se queda con el bloque más grande."""
    import numpy as np
    a = np.asarray(im.convert("L"))
    def tramo(v):
        ok = v < 236; mejor = (0, len(v)); ini = None; largo = 0
        for k, x in enumerate(list(ok) + [False]):
            if x and ini is None:
                ini = k
            elif not x and ini is not None:
                if k - ini > largo:
                    largo = k - ini; mejor = (ini, k)
                ini = None
        return mejor
    y0, y1 = tramo(np.percentile(a, 20, axis=1))
    x0, x1 = tramo(np.percentile(a[y0:y1], 20, axis=0))
    if (y1 - y0) < 40 or (x1 - x0) < 40:
        return im
    return im.crop((x0, y0, x1, y1))


def _foco(spec, w, h):
    """Punto focal para los marcos que recortan (object-fit: cover). Las fotos verticales se anclan arriba."""
    if spec.get("foco"):
        return spec["foco"]
    return "50% 28%" if h > w * 1.12 else ""


_PUBLICADAS = None      # nombre-variante -> {tamaño: (archivo, w, h)} de las imágenes ya procesadas
_PROV_PREVIAS = set()   # urls que la versión publicada marcaba como provisionales
FALTAN_FUENTE = []


def _indice_publicadas():
    """Permite reconstruir el sitio sin tener a la mano los originales de los USB anteriores:
    si falta el archivo de origen se reutiliza la imagen ya procesada en assets/img."""
    global _PUBLICADAS
    _PUBLICADAS = {}
    carpeta = os.path.join(SALIDA, "assets", "img")
    for n in os.listdir(carpeta) if os.path.isdir(carpeta) else []:
        m = re.match(r"(.+)-(\d+)\.webp$", n)
        if m:
            _PUBLICADAS.setdefault(m.group(1), {})[int(m.group(2))] = n
    docs = os.path.join(AQUI, "..", "docs")
    for r, _, fs in os.walk(docs) if os.path.isdir(docs) else []:
        for f in fs:
            if f.endswith(".html"):
                t = open(os.path.join(r, f), encoding="utf-8").read()
                for m in re.finditer(r'class="[^"]*provisional[^"]*"[^>]*>\s*<img src="(?:\.\./)?(assets/img/[^"]+)"', t):
                    _PROV_PREVIAS.add(m.group(1))


def _de_publicada(spec, uso, recortar, nombre, pre):
    if _PUBLICADAS is None:
        _indice_publicadas()
    tam = _PUBLICADAS.get(f"{nombre}-{pre}", {})
    if spec.get("bloque_pub") and _PUBLICADAS.get(f"{nombre}-{pre}-b"):
        # la versión sin franjas ya existe (la original se borró al limpiar imágenes sin usar)
        tam = _PUBLICADAS[f"{nombre}-{pre}-b"]
        spec = dict(spec, bloque_pub=False)
    tope = TAMANOS[uso]
    ok = [t for t in tam if t <= tope]
    if not ok:
        FALTAN_FUENTE.append((spec["src"], uso, sorted(tam)))
        if not tam:
            raise FileNotFoundError(f"Falta el original y no hay copia procesada: {spec['src']} ({uso})")
        ok = [min(tam)]
    t = max(ok)
    if t < tope and t < max(tam):
        pass
    elif t < tope and t in TAMANOS.values() and t == max(tam):
        FALTAN_FUENTE.append((spec["src"], uso, sorted(tam)))   # puede existir un original más grande
    rel = f"assets/img/{tam[t]}"
    if spec.get("bloque_pub"):
        rel2 = rel.replace(".webp", "-b.webp").replace(f"-{t}-b.webp", f"-b-{t}.webp")
        if not os.path.exists(os.path.join(SALIDA, rel2)):
            _bloque_mayor(Image.open(os.path.join(SALIDA, rel)).convert("RGB")).save(os.path.join(SALIDA, rel2), "WEBP", quality=86, method=5)
        rel = rel2
    with Image.open(os.path.join(SALIDA, rel)) as im:
        w, h = im.size
    return {"url": rel, "w": w, "h": h, "prov": rel in _PROV_PREVIAS}


def img(spec, uso="media", recortar=False):
    spec, ruta = _abrir(spec)
    clave = (spec["src"], uso, recortar, spec.get("rot"), spec.get("recorte"), spec.get("bloque"), spec.get("bloque_pub"))
    if clave in _cache:
        r = dict(_cache[clave]); r["alt"] = spec.get("alt", ""); r["foco"] = _foco(spec, r["w"], r["h"])
        return r
    nombre = slug(os.path.splitext(os.path.basename(spec["src"].split(":", 1)[1]))[0])
    pre = slug(f"{spec['src'][0]}{'-r' if recortar else ''}{'-g' + str(spec.get('rot')) if spec.get('rot') else ''}{'-c' if spec.get('recorte') else ''}{'-b' if spec.get('bloque') else ''}")
    if not os.path.exists(ruta):
        r = _de_publicada(spec, uso, recortar, nombre, pre)
        _cache[clave] = r
        r = dict(r); r["alt"] = spec.get("alt", ""); r["foco"] = _foco(spec, r["w"], r["h"])
        return r
    im = Image.open(ruta)
    im = ImageOps.exif_transpose(im)
    if spec.get("mask"):
        m = Image.open(_abrir(spec["mask"])[1]).convert("L").resize(im.size)
        fondo = Image.new("RGB", im.size, "white"); fondo.paste(im.convert("RGB"), (0, 0), m); im = fondo
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); fondo = Image.new("RGB", im.size, "white"); fondo.paste(im, (0, 0), im); im = fondo
    im = im.convert("RGB")
    if spec.get("rot"):
        im = im.rotate(spec["rot"], expand=True, resample=Image.BICUBIC, fillcolor="white")
    if spec.get("recorte"):
        x0, y0, x1, y1 = spec["recorte"]; w, h = im.size
        im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
    if spec.get("bloque"):
        im = _bloque_mayor(im)
    if spec.get("realce"):
        im = ImageOps.autocontrast(im, cutoff=0.5)
    original = max(im.size)
    if recortar:
        im = _recortar_blanco(im)
    tope = TAMANOS[uso]
    if max(im.size) > tope:
        im.thumbnail((tope, tope), Image.LANCZOS)
    sufijo = f"{pre}-{max(im.size)}"
    rel = f"assets/img/{nombre}-{sufijo}.webp"
    destino = os.path.join(SALIDA, rel)
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    if not os.path.exists(destino):
        im.save(destino, "WEBP", quality=80 if uso not in ("mini", "pequena") else 78, method=5)
    r = {"url": rel, "w": im.width, "h": im.height, "prov": original < UMBRAL_HD and spec["src"][0] != "X"}
    _cache[clave] = r
    r = dict(r); r["alt"] = spec.get("alt", ""); r["foco"] = _foco(spec, r["w"], r["h"])
    return r


# ------------------------------------------------------------------ piezas de HTML
ICONOS = {
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "cerrar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg>',
    "chevron": '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg>',
    "flecha": '<svg class="flecha" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4"/></svg>',
    "izq": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M15 4l-8 8 8 8"/></svg>',
    "der": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="M9 4l8 8-8 8"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8v2.4H8v3h2.6V21h2.9z"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2C2 8.8 2 12 2 12s0 3.2.4 4.8a2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8c.4-1.6.4-4.8.4-4.8s0-3.2-.4-4.8zM10 15V9l5.2 3L10 15z"/></svg>',
}
SIMBOLO = '<img class="simbolo" src="{base}assets/marca/simbolo.svg" alt="" width="75" height="72">'


def marcar_pend(codigos, pagina):
    for c in codigos:
        PEND_USO.setdefault(c, set()).add(pagina)


def pendiente(codigo, titulo, forma="", pagina=""):
    """Espacio reservado para una imagen que falta (solo en vista previa)."""
    if not PREVIA:
        return ""
    marcar_pend([codigo], pagina)
    desc = C.PENDIENTES.get(codigo, ("", ""))[1]
    return (f'<div class="pendiente {forma}" role="img" aria-label="Imagen pendiente: {e(titulo)}"><div>'
            f'<div class="icono"></div><strong>{e(titulo)}</strong>'
            f'<span>{e(desc[:140] + ("…" if len(desc) > 140 else ""))}</span><br>'
            f'<span class="codigo">{e(codigo)}</span></div></div>')


def etiqueta_img(i, base, clase="", carga="lazy", tamanos=None):
    extra = f' sizes="{tamanos}"' if tamanos else ""
    if i.get("foco"):
        extra += f' style="object-position:{i["foco"]}"'
    return (f'<img src="{base}{i["url"]}" width="{i["w"]}" height="{i["h"]}" alt="{e(i["alt"])}" '
            f'loading="{carga}" decoding="async"{extra}{(" class=" + chr(34) + clase + chr(34)) if clase else ""}>')


def foto(spec, base, grupo, uso="media", grande=None, pie=True, extra_clase=""):
    i = img(spec, uso)
    g = img(spec, grande) if grande else i
    prov = " provisional" if i["prov"] else ""
    cap = f'<figcaption>{e(i["alt"])}</figcaption>' if pie and i["alt"] else ""
    return (f'<figure class="foto {extra_clase}"><button type="button" class="{prov.strip()}" data-visor="{grupo}" '
            f'data-grande="{base}{g["url"]}" data-alt="{e(i["alt"])}" aria-label="Ampliar: {e(i["alt"])}">'
            f'{etiqueta_img(i, base)}</button>{cap}</figure>')


def menu_escritorio(base, actual):
    items = []
    for m in C.MENU:
        if "href" in m:
            cl = " ".join(x for x in ["activo" if m["href"] == actual else "", "cta" if m["href"] == "contacto.html" else ""] if x)
            act = f' class="{cl}"' if cl else ""
            cur = ' aria-current="page"' if m["href"] == actual else ""
            items.append(f'<li{act}><a href="{base}{m["href"]}"{cur}>{e(m["t"])}</a></li>')
        elif "sub" in m:
            hrefs = [h for _, h in m["sub"]]
            act = ' class="activo"' if actual in hrefs else ""
            links = "".join(f'<a href="{base}{h}"{" aria-current=page" if h == actual else ""}>{e(t)}</a>' for t, h in m["sub"])
            items.append(f'<li{act}><button type="button" aria-expanded="false" aria-haspopup="true">{e(m["t"])}{ICONOS["chevron"]}</button>'
                         f'<div class="desplegable">{links}</div></li>')
        else:
            hrefs = [h for _, ls in m["grupos"] for _, h in ls]
            act = ' class="activo"' if actual in hrefs or actual.startswith("obra/") else ""
            grupos = "".join(
                f'<div class="grupo"><div class="grupo-titulo">{e(g)}</div>'
                + "".join(f'<a href="{base}{h}"{" aria-current=page" if h == actual else ""}>{e(t)}</a>' for t, h in ls)
                + "</div>" for g, ls in m["grupos"])
            items.append(f'<li{act}><button type="button" aria-expanded="false" aria-haspopup="true">{e(m["t"])}{ICONOS["chevron"]}</button>'
                         f'<div class="desplegable grupos">{grupos}</div></li>')
    return '<ul class="menu">' + "".join(items) + "</ul>"


def menu_movil(base, actual):
    items = []
    for m in C.MENU:
        if "href" in m:
            cur = ' aria-current="page"' if m["href"] == actual else ""
            items.append(f'<li><a href="{base}{m["href"]}"{cur}>{e(m["t"])}</a></li>')
        else:
            if "sub" in m:
                sub = "".join(f'<li><a href="{base}{h}"{" aria-current=page" if h == actual else ""}>{e(t)}</a></li>' for t, h in m["sub"])
                hrefs = [h for _, h in m["sub"]]
            else:
                sub = "".join(f'<li class="grupo-titulo">{e(g)}</li>' + "".join(
                    f'<li><a href="{base}{h}"{" aria-current=page" if h == actual else ""}>{e(t)}</a></li>' for t, h in ls)
                    for g, ls in m["grupos"])
                hrefs = [h for _, ls in m["grupos"] for _, h in ls]
            ab = actual in hrefs
            items.append(f'<li><button type="button" aria-expanded="{"true" if ab else "false"}">{e(m["t"])}{ICONOS["chevron"]}</button>'
                         f'<ul class="cajon-sub{" abierto" if ab else ""}">{sub}</ul></li>')
    return ('<div class="cajon" id="cajon" aria-label="Menú"><div class="cajon-fondo"></div><div class="cajon-panel" role="dialog" aria-modal="true" aria-label="Menú">'
            f'<button type="button" class="cajon-cerrar" aria-label="Cerrar menú">{ICONOS["cerrar"]}</button>'
            f'<ul class="cajon-lista">{"".join(items)}</ul></div></div>')


def redes_html(con_nombre=False):
    out = []
    for r in C.SITIO["redes"]:
        nombre = {"instagram": "Instagram", "facebook": "Facebook", "youtube": "YouTube"}[r["red"]]
        texto = f'<span class="red-nombre">{e(r["nombre"])}</span>' if con_nombre else ""
        if r["url"]:
            out.append(f'<a href="{e(r["url"])}" aria-label="{nombre}: {e(r["nombre"])}" rel="noopener" target="_blank">{ICONOS[r["red"]]}{texto}</a>')
        elif PREVIA or con_nombre:
            out.append(f'<span class="reservado" title="{nombre} «{e(r["nombre"])}»: falta la dirección exacta (S1)">{ICONOS[r["red"]]}{texto}</span>')
    return '<div class="redes' + (" con-nombre" if con_nombre else "") + '">' + "".join(out) + "</div>"


def pagina(archivo, titulo, cuerpo, descripcion=None, og=None, clase="", sin_titulo_sitio=False):
    base = "../" * archivo.count("/")
    desc = descripcion or C.SITIO["descripcion"]
    t = titulo if sin_titulo_sitio else f"{titulo} | {C.SITIO['nombre']}"
    canon = C.SITIO["dominio"] + "/" + ("" if archivo == "index.html" else archivo.replace(".html", ""))
    og_img = C.SITIO["dominio"] + "/" + og if og else ""
    aviso = ""
    if PREVIA:
        aviso = (f'<div class="aviso-previa">Vista previa, versión 0.7. Las etiquetas oscuras marcan imágenes provisionales y los recuadros punteados, archivos pendientes. '
                 f'<a href="{base}pendientes.html">Ver lista de pendientes</a></div>')
    clases = " ".join(x for x in [clase, "previa" if PREVIA else ""] if x)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if PREVIA else f'<link rel="canonical" href="{canon}">'}
<meta property="og:type" content="website">
<meta property="og:locale" content="es_MX">
<meta property="og:title" content="{e(t)}">
<meta property="og:description" content="{e(desc)}">
{f'<meta property="og:image" content="{og_img}">' if og_img else ''}
<link rel="icon" href="{base}assets/marca/simbolo.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/fuentes/mona-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/estilo.css">
</head>
<body class="{clases}">
<a class="saltar" href="#contenido">Saltar al contenido</a>
{aviso}
<header class="cabecera">
  <div class="envoltura">
    <a class="logo" href="{base}index.html" aria-label="Gladys Díaz, Escultora. Inicio"><img src="{base}assets/marca/logo.svg" alt="Gladys Díaz, Escultora" width="308" height="68"></a>
    <nav aria-label="Principal">{menu_escritorio(base, archivo)}</nav>
    <button type="button" class="boton-menu" aria-label="Abrir menú" aria-expanded="false" aria-controls="cajon">{ICONOS["menu"]}</button>
  </div>
</header>
{menu_movil(base, archivo)}
<main id="contenido">
{cuerpo}
</main>
<div class="greca" aria-hidden="true"></div>
<footer class="pie banda-carmin">
  <div class="envoltura">
    <a class="pie-logo" href="{base}index.html" aria-label="Inicio"><img src="{base}assets/marca/logo-blanco.svg" alt="Gladys Díaz, Escultora" width="308" height="68"></a>
    <ul class="pie-nav">
      <li><a href="{base}semblanza.html">Semblanza</a></li>
      <li><a href="{base}escultura-bronce.html">Escultura</a></li>
      <li><a href="{base}pintura-acuarela.html">Pintura</a></li>
      <li><a href="{base}restauracion.html">Restauración</a></li>
      <li><a href="{base}exposiciones.html">Exposiciones</a></li>
      <li><a href="{base}promotora-cultural.html">Promotora cultural</a></li>
      <li><a href="{base}contacto.html">Contacto</a></li>
    </ul>
    {redes_html()}
    <p class="copy">© {C.SITIO["anio"]} Gladys Díaz, escultora. {e(C.SITIO["ciudad"])}.</p>
  </div>
</footer>
<div class="visor" role="dialog" aria-modal="true" aria-label="Imagen ampliada">
  <button type="button" class="visor-cerrar" aria-label="Cerrar">{ICONOS["cerrar"]}</button>
  <button type="button" class="visor-ant" aria-label="Imagen anterior">{ICONOS["izq"]}</button>
  <img src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" alt="">
  <button type="button" class="visor-sig" aria-label="Imagen siguiente">{ICONOS["der"]}</button>
  <p class="visor-pie"></p>
</div>
<script src="{base}assets/sitio.js"></script>
</body>
</html>
"""


def escribir(archivo, contenido):
    ruta = os.path.join(SALIDA, archivo)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido)


def titulo_pagina(h1, bajada="", intro="", extra=""):
    return (f'<div class="banda-crema cab-pagina"><header class="titulo-pagina envoltura">{SIMBOLO.format(base="")}<h1>{e(h1)}</h1>'
            + (f'<p class="bajada">{e(bajada)}</p>' if bajada else "")
            + (f'<p class="intro">{e(intro)}</p>' if intro else "")
            + extra + "</header></div>")


# ------------------------------------------------------------------ obra
OBRAS = [o for o in C.OBRAS if PREVIA or o["imgs"]]
POR_CAT = {}
for o in OBRAS:
    POR_CAT.setdefault(o["cat"], []).append(o)


def subnav_familia(familia, actual, base):
    cats = C.FAMILIAS[familia]
    return '<ul class="subnav">' + "".join(
        f'<li><a href="{base}{C.CATEGORIAS[c]["archivo"]}"{" aria-current=page" if C.CATEGORIAS[c]["archivo"] == actual else ""}>{e(C.CATEGORIAS[c]["titulo"])}</a></li>'
        for c in cats) + "</ul>"


def meta_obra(o):
    return " · ".join(x for x in [o.get("anio"), o.get("tecnica")] if x and x != "Por confirmar")


def pagina_categoria(cat):
    info = C.CATEGORIAS[cat]
    archivo = info["archivo"]
    base = ""
    tarjetas = []
    visor = info.get("visor")
    for o in POR_CAT.get(cat, []):
        if o["imgs"]:
            if visor and COMPACTO:
                i = img(o["imgs"][0], "unica"); g = i
            elif visor:
                i = img(o["imgs"][0], "mini", recortar=True); g = img(o["imgs"][0], "grande")
            else:
                i = img(o["imgs"][0], "mini", recortar=True)
            marco = f'<div class="marco{" provisional" if i["prov"] else ""}">{etiqueta_img(i, base)}</div>'
        else:
            marco = '<div class="marco">' + pendiente(o["pend"][0], o["titulo"], "lleno", f"{info['familia']} · {info['titulo']}") + "</div>"
        marcar_pend(o.get("pend", []), f"Ficha: {o['titulo']}")
        if visor and o["imgs"]:
            pie = " · ".join(x for x in [o["titulo"], o.get("tecnica"), o.get("medidas"), o.get("anio")] if x)
            tarjetas.append(f'<button type="button" class="pieza" data-visor="{cat}" data-grande="{base}{g["url"]}" data-alt="{e(pie)}" '
                            f'aria-label="Ampliar: {e(o["titulo"])}">{marco}<h2>{e(o["titulo"])}</h2><p class="meta">{e(meta_obra(o))}</p></button>')
        else:
            tarjetas.append(f'<a class="pieza" href="obra/{o["slug"]}.html">{marco}<h2>{e(o["titulo"])}</h2>'
                            f'<p class="meta">{e(meta_obra(o))}</p></a>')
    n = len(POR_CAT.get(cat, []))
    cab = titulo_pagina(info["familia"], f"{info['titulo']} · {n} obras", info["intro"], subnav_familia(info["familia"], archivo, base))
    cuerpo = cab + f'<section class="banda-crema"><div class="envoltura"><h2 class="oculto">Obras</h2><div class="rejilla">{"".join(tarjetas)}</div></div></section>'
    og = img(POR_CAT[cat][0]["imgs"][0], "grande")["url"] if POR_CAT.get(cat) and POR_CAT[cat][0]["imgs"] else None
    escribir(archivo, pagina(archivo, f"{info['familia']} en {info['titulo'].lower()}", cuerpo,
                             f"{info['familia']} en {info['titulo'].lower()} de Gladys Díaz. {info['intro']}", og))


def pagina_obra(o):
    archivo = f"obra/{o['slug']}.html"
    base = "../"
    info = C.CATEGORIAS[o["cat"]]
    lista = POR_CAT[o["cat"]]
    k = lista.index(o)
    ant = lista[k - 1] if k > 0 else None
    sig = lista[k + 1] if k < len(lista) - 1 else None
    if o["imgs"]:
        gr = [img(s, "grande") for s in o["imgs"]]
        p = gr[0]
        principal = (f'<button type="button" class="ficha-principal{" provisional" if p["prov"] else ""}" data-visor="obra" data-indice="0" '
                     f'data-grande="{base}{p["url"]}" data-alt="{e(p["alt"])}" aria-label="Ampliar imagen">{etiqueta_img(p, base, carga="eager")}</button>')
        minis = ""
        if len(gr) > 1:
            minis = '<ul class="miniaturas">' + "".join(
                f'<li><button type="button" data-grande="{base}{g["url"]}" data-alt="{e(g["alt"])}"{" data-prov" if g["prov"] else ""}'
                f'{" aria-current=true" if n == 0 else ""} aria-label="Ver imagen {n + 1}">{etiqueta_img(img(s, "mini", recortar=True), base)}</button></li>'
                for n, (s, g) in enumerate(zip(o["imgs"], gr))) + "</ul>"
        figura = f'<figure class="ficha-imagen">{principal}{minis}</figure>'
    else:
        figura = '<figure class="ficha-imagen">' + pendiente(o["pend"][0], o["titulo"], "", f"Ficha: {o['titulo']}") + "</figure>"
    marcar_pend(o.get("pend", []), f"Ficha: {o['titulo']}")
    datos = "".join(f"<li>{e(x)}</li>" for x in [o.get("anio"), o.get("tecnica"), o.get("medidas")] if x)
    frase = f'<blockquote class="frase">{e(o["frase"])}</blockquote>' if o.get("frase") else ""
    nota = f'<p class="nota">{e(o["nota"])}</p>' if o.get("nota") else ""
    nav = ('<nav class="ficha-nav" aria-label="Obras de la misma técnica">'
           + (f'<a href="{ant["slug"]}.html" rel="prev">Anterior</a>' if ant else '<span class="vacio">Anterior</span>')
           + (f'<a href="{sig["slug"]}.html" rel="next">Siguiente</a>' if sig else '<span class="vacio">Siguiente</span>')
           + "</nav>")
    cuerpo = (f'<div class="banda-crema"><div class="envoltura"><article class="ficha">{figura}<div class="ficha-datos">'
              f'<a class="boton" href="{base}{info["archivo"]}">Volver</a>'
              f'<p class="familia">{e(info["familia"])} · {e(info["titulo"])}</p>'
              f'<h1>{e(o["titulo"])}</h1><ul class="ficha-lista">{datos}</ul>{frase}{nota}{nav}</div></article></div></div>')
    og = img(o["imgs"][0], "grande")["url"] if o["imgs"] else None
    desc = f"{o['titulo']}, {o.get('tecnica', '').lower()}{', ' + o['medidas'] if o.get('medidas') else ''}. Obra de Gladys Díaz."
    escribir(archivo, pagina(archivo, o["titulo"], cuerpo, desc, og))


# ------------------------------------------------------------------ inicio
def pagina_inicio():
    base = ""
    diapos, puntos = [], []
    obras = {o["slug"]: o for o in C.OBRAS}
    n = 0
    for d in C.CARRUSEL:
        if "pend" in d:
            if not PREVIA:
                continue
            ley = ('<span class="hero-titulo">Espacio para una pintura</span>'
                   '<span class="hero-tecnica">Falta una foto horizontal en alta resolución (I1)</span>')
            contenido = pendiente(d["pend"], "Pintura para la portada", "lleno", "Inicio · portada")
            diapos.append(f'<figure class="diapositiva{" activa" if n == 0 else ""}" data-leyenda="{e(ley)}">{contenido}</figure>')
        else:
            o = obras[d["obra"]]
            i = img({"src": d["img"], "alt": o["imgs"][0][1] if isinstance(o["imgs"][0], tuple) else o["titulo"]}, "portada")
            ley = (f'<a class="hero-titulo" href="obra/{o["slug"]}.html">{e(o["titulo"])}</a>'
                   f'<span class="hero-tecnica">{e(" · ".join(x for x in [o["tecnica"], o.get("medidas", "")] if x))}</span>'
                   f'<a class="hero-ver" href="obra/{o["slug"]}.html">Ver esta pieza</a>')
            clase = "diapositiva" + (" activa" if n == 0 else "") + (" cubrir" if d["ajuste"] == "cover" else "")
            diapos.append(f'<figure class="{clase}" data-leyenda="{e(ley)}">{etiqueta_img(i, base, carga="eager" if n == 0 else "lazy")}</figure>')
        puntos.append(f'<button type="button" aria-label="Ver imagen {n + 1}"{" aria-current=true" if n == 0 else ""}></button>')
        n += 1
    primera = re.search(r'data-leyenda="([^"]*)"', diapos[0]).group(1)
    carrusel = (f'<section class="hero banda-crema"><div class="envoltura hero-rejilla">'
                f'<div class="hero-texto"><p class="antetitulo">Escultora</p><h1>Gladys Díaz</h1>'
                f'<p class="hero-bajada">Escultora y artista plástica yucateca con más de 40 años de trayectoria. Su obra en piedra, bronce, '
                f'terracota y resina rinde homenaje a la mujer, la infancia y el mestizaje de Yucatán; su acuarela, a las aves de la península.</p>'
                f'<div class="botones"><a class="boton primario" href="escultura-bronce.html">Ver la obra</a><a class="boton" href="semblanza.html">Leer la semblanza</a></div></div>'
                f'<div class="carrusel" role="group" aria-roledescription="carrusel" aria-label="Obra destacada">'
                f'<div class="carrusel-marco">{"".join(diapos)}</div>'
                f'<div class="hero-ficha"><div class="carrusel-leyenda" aria-live="polite">{html.unescape(primera)}</div>'
                f'<div class="carrusel-controles"><div class="carrusel-puntos">{"".join(puntos)}</div>'
                f'<button type="button" class="carrusel-flecha ant" aria-label="Anterior">{ICONOS["izq"]}</button>'
                f'<button type="button" class="carrusel-flecha sig" aria-label="Siguiente">{ICONOS["der"]}</button></div></div></div></div></section>')
    retrato = img(C.FOTO_INICIO, "media")
    intro = (f'<section class="banda-carmin marco"><div class="envoltura"><div class="tarjeta intro-inicio">'
             f'<figure class="{"provisional" if retrato["prov"] else ""}">{etiqueta_img(retrato, base)}</figure>'
             f'<div class="intro-texto">{SIMBOLO.format(base=base)}<blockquote class="cita">{e(C.CITA)}</blockquote><p class="cita-autor">Mtra. Gladys Díaz</p>'
             f'<p class="texto">{e(C.CITA_ESCULTURA)}</p>'
             f'<div class="botones"><a class="boton primario" href="semblanza.html">Leer la semblanza</a><a class="boton" href="exposiciones.html">Ver exposiciones</a></div></div></div></div></section>')
    accesos_def = [
        ("Escultura", "Bronce, resina, piedra y terracota", "escultura-bronce.html", (C.U_ESC + "ESC IDENTIDAD MAYA BRONCE/PORTADA.png", "Identidad maya, escultura en bronce"), False),
        ("Pintura", "Acuarela y óleo", "pintura-acuarela.html", {"src": C.U_EFFY + "AVE_064 CHARA VERDE.jpg", "rot": -90, "alt": "Acuarela de una chara verde"}, True),
        ("Restauración", "Monumentos, esculturas, exconventos y museografía", "restauracion.html", (C.U_REST + "4-REST -ESC-CRECENCIO/FOTOS PERSONALES/IMGP4078.JPG", "Restauración de la escultura de Crescencio Rejón"), True),
        ("Obra pública y murales", "Relieves, escultura urbana y maquetas", "obra-publica.html", ("U:04.-PINTURA/PINT - MURAL ANAHUACMAYAB/IMG_7711.JPG", "Mural Hacienda Mayab"), True),
    ]
    acc = []
    for t, sub, h, spec, cubrir in accesos_def:
        i = img(spec, "media", recortar=not cubrir)
        acc.append(f'<a class="acceso{" cubrir" if cubrir else ""}" href="{h}"><div class="marco{" provisional" if i["prov"] else ""}">{etiqueta_img(i, base)}</div>'
                   f'<h2>{e(t)}{ICONOS["flecha"]}</h2><p>{e(sub)}</p></a>')
    accesos = (f'<section class="banda-crema" aria-label="Obra"><div class="envoltura"><div class="seccion-titulo"><h2>Obra</h2>'
               f'<p>Más de cuatro décadas entre el taller de escultura, el caballete y la restauración del patrimonio.</p></div>'
               f'<div class="accesos">{"".join(acc)}</div></div></section>')
    hitos_def = [
        ("2014", "Primer lugar en escultura en la Bienal de Argentina", "II Bienal Internacional de Arte Contemporáneo, Centro Cultural Borges de Buenos Aires, con la obra «Timidez».", "premios.html"),
        ("2016", "Exposición en el Museo Ahmed Shawky de Egipto", "Su bronce «Identidad maya» viajó a Giza para la muestra internacional «Homenaje a Egipto y su cultura».", "obra/identidad-maya.html"),
        ("1992–1993", "Restauración del Monumento a la Patria", "Responsable de la intervención de la obra de Rómulo Rozo en el Paseo de Montejo, dentro del programa «Adopte una Obra de Arte».", "restauracion.html"),
        ("2024–2026", "Promotora cultural", "Coordina exposiciones colectivas de pintura y aves en Mérida y encabeza el colectivo Los Pinceles de la García Ginerés.", "promotora-cultural.html"),
    ]
    hitos = (f'<section class="envoltura"><div class="seccion-titulo"><h2>Trayectoria</h2><p>{e(C.SITIO["lema"])}</p></div><div class="hitos">'
             + "".join(f'<a class="hito" href="{h}"><span class="anio">{e(a)}</span><h3>{e(t)}</h3><p>{e(d)}</p><span class="hito-ver">Ver más{ICONOS["flecha"]}</span></a>' for a, t, d, h in hitos_def)
             + "</div></section>")
    og = img(C.CARRUSEL[0]["img"], "grande")["url"]
    jsonld = {"@context": "https://schema.org", "@type": "Person", "name": C.SITIO["nombre_completo"],
              "alternateName": "Gladys Díaz", "jobTitle": "Escultora", "email": "mailto:" + C.SITIO["correo"], "sameAs": [r["url"] for r in C.SITIO["redes"] if r["url"]],
              "address": {"@type": "PostalAddress", "addressLocality": "Mérida", "addressRegion": "Yucatán", "addressCountry": "MX"},
              "url": C.SITIO["dominio"]}
    cuerpo = carrusel + intro + accesos + hitos + f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>'
    escribir("index.html", pagina("index.html", "Gladys Díaz | Escultora", cuerpo, None, og, "inicio", sin_titulo_sitio=True))


# ------------------------------------------------------------------ trayectoria
def pagina_semblanza():
    base = ""
    S = C.SEMBLANZA
    b = img(S["banner"], "banner")
    banner = (f'<section class="banner{" provisional" if b["prov"] else ""}">{etiqueta_img(b, base, carga="eager")}'
              f'<div class="banner-texto"><div class="envoltura"><h1>Mtra. Gladys Díaz</h1><p>Semblanza</p></div></div></section><div class="greca" aria-hidden="true"></div>')
    if PREVIA:
        marcar_pend(["I1"], "Semblanza · encabezado")
    r = img(S["retrato"], "media")
    parrafos = "".join(f"<p>{e(p)}</p>" for p in S["parrafos"])
    sem = (f'<section class="envoltura semblanza"><figure class="enmarcada {"provisional" if r["prov"] else ""}">{etiqueta_img(r, base)}'
           f'<figcaption>{e(C.SITIO["nombre_completo"])}</figcaption></figure>'
           f'<div class="texto"><h2 class="oculto">Semblanza</h2>{parrafos}</div></section>')
    filas = "".join(f'<tr><th scope="row">{e(d)}</th><td class="anios">{e(a)}</td><td>{e(m)}</td></tr>' for d, a, m in S["formacion_arte"])
    acad = "".join(f'<tr><th scope="row">{e(d)}</th><td class="anios">{e(a)}</td><td>{e(m)}</td></tr>' for d, a, m in S["formacion_academica"])
    memb = "".join(f'<li><strong>{e(t)}</strong><span>{e(d)}</span></li>' for t, d in S["membresias"])
    formacion = (f'<section class="banda-crema"><div class="envoltura bloque"><h2>Formación</h2><div class="dos-col">'
                 f'<div><h3 class="oculto">Escuela de Bellas Artes de Yucatán</h3><p class="rotulo">Escuela de Bellas Artes de Yucatán</p>'
                 f'<table class="tabla-formacion"><caption class="oculto">Disciplinas, años y maestros</caption><tbody>{filas}</tbody></table>'
                 f'<p class="nota-menor">También estudió solfeo y ballet clásico (1967–1973, con el Mtro. Víctor Salas).</p></div>'
                 f'<div><p class="rotulo">Formación académica</p><table class="tabla-formacion"><caption class="oculto">Estudios, años e instituciones</caption><tbody>{acad}</tbody></table>'
                 f'<p class="rotulo" style="margin-top:28px">Asociaciones</p><ul class="lista-simple membresias">{memb}</ul></div></div></div></section>')
    galeria = "".join(foto(s_, base, "semblanza", "media") for s_ in S["galeria"])
    galeria = f'<section class="envoltura bloque"><h2>En el taller y en la vida</h2><div class="galeria">{galeria}</div></section>'
    peraza = (f'<section class="banda-carmin marco"><div class="envoltura"><h2 class="oculto">Sobre su obra</h2><blockquote class="testimonio">{e(S["texto_peraza"])}'
              f'<footer class="testimonio-autor">Escultor Jesús Peraza, presentación del Catálogo 2022</footer></blockquote></div></section>')
    cuerpo = banner + sem + formacion + galeria + peraza
    escribir("semblanza.html", pagina("semblanza.html", "Semblanza", cuerpo,
                                      "Semblanza de Gladys Ruby Díaz Negrón, escultora y artista plástica de Mérida, Yucatán, con más de 40 años de trayectoria.",
                                      img(S["retrato"], "grande")["url"]))


def pagina_exposiciones():
    base = ""
    etiquetas = {"ind": "Individual", "cur": "Organizada por la artista", "col": "Colectiva"}
    items = []
    for anio, tipo, titulo, det, intl in C.EXPOSICIONES:
        tipos = tipo + (" intl" if intl else "")
        tags = f'<span class="etiqueta">{etiquetas[tipo]}</span>' + ('<span class="etiqueta intl">Internacional</span>' if intl else "")
        items.append(f'<li data-tipos="{tipos}" data-anio="{e(anio)}"><div class="anio">{e(anio)}</div>'
                     f'<div><h3>{e(titulo)}</h3><p>{e(det)}</p><div class="etiquetas">{tags}</div></div></li>')
    filtros = ('<div class="filtros" role="group" aria-label="Filtrar exposiciones">'
               + "".join(f'<button type="button" data-filtro="{k}" aria-pressed="{"true" if k == "todas" else "false"}">{t}</button>'
                         for k, t in [("todas", "Todas"), ("ind", "Individuales"), ("cur", "Organizadas por ella"), ("col", "Colectivas"), ("intl", "Internacionales")])
               + "</div>")
    cab = titulo_pagina("Exposiciones", "Más de 100 exposiciones desde 1987, en México, Argentina, Uruguay y Egipto",
                        "Exposiciones individuales y colectivas en Mérida, la Ciudad de México, Argentina, Uruguay y Egipto, y muestras recientes de acuarela organizadas por la artista.",
                        filtros)
    lista = f'<section class="envoltura"><h2 class="oculto">Cronología</h2><ol class="cronologia">{"".join(items)}</ol></section>'
    carteles = "".join(foto(s, base, "carteles", "media") for s in C.CARTELES)
    fotos = "".join(foto(s, base, "fotos-expo", "media") for s in C.FOTOS_EXPO)
    galerias = (f'<section class="banda-crema"><div class="envoltura bloque"><h2>Carteles e invitaciones</h2><div class="galeria carteles">{carteles}</div></div></section>'
                f'<section class="envoltura bloque"><h2>En sala</h2><div class="galeria">{fotos}</div></section>')
    escribir("exposiciones.html", pagina("exposiciones.html", "Exposiciones", cab + lista + galerias,
                                         "Exposiciones individuales y colectivas de Gladys Díaz en México, Argentina, Uruguay y Egipto."))


def pagina_premios():
    base = ""
    items = "".join(f'<li data-tipos="p"><div class="anio">{e(a)}</div><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for a, t, d in C.PREMIOS)
    don = "".join(f'<li data-tipos="d"><div class="anio">{e(a)}</div><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for a, t, d in C.DONACIONES)
    fotos = "".join(foto(s, base, "premios", "media") for s in C.PREMIO_FOTOS)
    if PREVIA:
        marcar_pend(["B2"], "Premios y reconocimientos")
    cuerpo = (titulo_pagina("Premios y reconocimientos", "Distinciones, selecciones y obra en acervos")
              + f'<section class="envoltura"><h2 class="oculto">Premios y distinciones</h2><ol class="cronologia">{items}</ol></section>'
              + f'<section class="banda-crema"><div class="envoltura bloque"><h2>Galería</h2><div class="galeria">{fotos}</div></div></section>'
              + f'<section class="envoltura bloque"><h2>Obra donada y en acervos</h2><ol class="cronologia">{don}</ol></section>')
    escribir("premios.html", pagina("premios.html", "Premios y reconocimientos", cuerpo,
                                    "Premios de Gladys Díaz, entre ellos el primer lugar en escultura de la II Bienal Internacional de Arte Contemporáneo de Argentina (2014)."))


def pagina_publicaciones():
    base = ""
    L = C.LIBRO
    p = img(L["portada"], "media")
    libro = (f'<section class="envoltura bloque sin-linea"><div class="libro"><figure class="portada {"provisional" if p["prov"] else ""}">{etiqueta_img(p, base)}</figure>'
             f'<div><p class="bajada" style="font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--piedra);margin:0">Libro</p>'
             f'<h2>{e(L["titulo"])}</h2><p class="anio-p">{e(L["anio"])} · Autora: {e(C.SITIO["nombre_completo"])}</p><p>{e(L["texto"])}</p>'
             f'<div class="galeria" style="max-width:640px;margin-top:24px">{foto(L["portada_completa"], base, "libro", "media")}{foto(L["foto"], base, "libro", "media")}</div></div></div></section>')
    cp = img(("X:catalogo_portada-01.jpg", "Portada del Catálogo 2022 de Gladys Díaz"), "media")
    boton = ('<span class="boton desactivado" title="El PDF ligero se agrega al publicar el sitio">Descargar catálogo (PDF)</span>'
             if PREVIA else '<a class="boton" href="assets/docs/catalogo-gladys-diaz-2022.pdf">Descargar catálogo (PDF)</a>')
    catalogo = (f'<section class="envoltura bloque"><div class="libro"><figure class="portada">{etiqueta_img(cp, base)}</figure>'
                f'<div><p class="bajada" style="font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--piedra);margin:0">Catálogo</p>'
                f'<h2>{e(C.CATALOGO_PROPIO["titulo"])}</h2><p>{e(C.CATALOGO_PROPIO["texto"])}</p><div class="botones">{boton}</div></div></div></section>')
    cats = "".join(f'<li data-tipos="c"><div class="anio">{e(a)}</div><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for a, t, d in C.CATALOGOS)
    otros = f'<section class="envoltura bloque"><h2>Obra publicada en catálogos</h2><ol class="cronologia">{cats}</ol></section>'
    cuerpo = titulo_pagina("Publicaciones", "Libro y catálogos") + libro + catalogo + otros
    escribir("publicaciones.html", pagina("publicaciones.html", "Publicaciones", cuerpo,
                                          "Libro «De México para el mundo: Manuel Lizama» y catálogos con obra de Gladys Díaz."))


# ------------------------------------------------------------------ otras secciones
def pagina_obra_publica():
    base = ""
    filas = []
    for k, p in enumerate(C.OBRA_PUBLICA):
        if p["imgs"]:
            fotos = "".join(foto(s, base, f"op{k}", "media") for s in p["imgs"])
        else:
            fotos = pendiente(p["pend"][0], p["titulo"], "ancho", "Obra pública y murales")
        marcar_pend(p.get("pend", []), "Obra pública y murales")
        filas.append(f'<article class="proyecto"><div class="proyecto-fotos">{fotos}</div><div>'
                     f'<p class="tipo">{e(p["tipo"])}</p><h2>{e(p["titulo"])}</h2>'
                     + (f'<p class="anio-p">{e(p["anio"])}</p>' if p["anio"] else "")
                     + f'<p class="desc">{e(p["texto"])}</p></div>'
                     + (f'<div class="fases"><div class="fase proceso solo">' + bloque_fotos(p["proceso"], base, f"op{k}", "Proceso") + '</div></div>' if p.get("proceso") else "")
                     + '</article>')
    cuerpo = (titulo_pagina("Obra pública y murales", "Patrimonio",
                            "Relieves, escultura urbana, réplicas arqueológicas y maquetas para espacios públicos e instituciones.",
                            subnav_patrimonio("obra-publica.html"))
              + f'<section class="envoltura">{"".join(filas)}</section>')
    escribir("obra-publica.html", pagina("obra-publica.html", "Obra pública y murales", cuerpo,
                                         "Murales en relieve, escultura urbana, réplicas y maquetas de Gladys Díaz en Mérida, Yucatán."))
    escribir("restauracion-obra-publica.html", '<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url=restauracion.html">'
             '<link rel="canonical" href="' + C.SITIO["dominio"] + '/restauracion"><title>Restauración</title></head><body><a href="restauracion.html">Restauración</a></body></html>')


def subnav_patrimonio(actual):
    return ('<ul class="subnav"><li><a href="escultura-bronce.html">Escultura</a></li><li><a href="pintura-acuarela.html">Pintura</a></li>'
            + "".join(f'<li><a href="{h}"{" aria-current=page" if h == actual else ""}>{t}</a></li>' for t, h in [("Restauración", "restauracion.html"), ("Obra pública y murales", "obra-publica.html")])
            + '</ul>')


def bloque_fotos(lista, base, grupo, rotulo):
    if not lista:
        return ""
    limpia = []
    for sp in lista:
        sp, _ = _abrir(sp)
        if sp["src"].startswith(("W:ppt_icomos/", "W:emf/")):
            sp = dict(sp, bloque=True)
        limpia.append(sp)
    lista = limpia
    return (f'<div class="fase-col"><p class="tipo">{rotulo}</p><div class="fase-fotos">'
            + "".join(foto(s, base, grupo, "media") for s in lista) + "</div></div>")


def pagina_restauracion():
    base = ""
    filas = []
    for k, p in enumerate(C.RESTAURACION):
        gr = f"rs{k}"
        if p.get("imgs"):
            fotos = "".join(foto(s, base, gr, "media") for s in p["imgs"])
        elif p.get("antes") or p.get("despues"):
            fotos = ""
        else:
            fotos = pendiente(p["pend"][0], p["titulo"], "ancho", "Restauración")
        marcar_pend(p.get("pend", []), f"Restauración: {p['titulo']}")
        fases = (bloque_fotos(p.get("antes"), base, gr, "Antes") + bloque_fotos(p.get("durante"), base, gr, "Durante")
                 + bloque_fotos(p.get("despues"), base, gr, "Después"))
        if fases:
            fases = f'<div class="fase proceso">{fases}</div>'
        pares = ""
        if p.get("pares"):
            pares = ('<div class="fase"><p class="tipo">Antes y después</p><div class="fase-fotos pares">'
                     + "".join(foto(s, base, gr, "media") for s in p["pares"]) + "</div></div>")
        prensa = ""
        if p.get("prensa"):
            prensa = ('<div class="fase"><p class="tipo">En la prensa</p><div class="fase-fotos carteles">'
                      + "".join(foto(s, base, gr, "media") for s in p["prensa"]) + "</div></div>")
        extra = fases + pares + prensa
        filas.append(f'<article class="proyecto{" solo-texto" if not fotos else ""}" id="{p["slug"]}">'
                     + (f'<div class="proyecto-fotos">{fotos}</div>' if fotos else "")
                     + f'<div><p class="tipo">{e(p["tipo"])}</p><h2>{e(p["titulo"])}</h2>'
                     + f'<p class="anio-p">{e(" · ".join(x for x in [p.get("anio"), p.get("lugar")] if x))}</p>'
                     + f'<p class="desc">{e(p["texto"])}</p></div>'
                     + (f'<div class="fases">{extra}</div>' if extra else "")
                     + '</article>')
    indice = '<ul class="subnav indice">' + "".join(f'<li><a href="#{p["slug"]}">{e(p["titulo"])}</a></li>' for p in C.RESTAURACION) + "</ul>"
    cuerpo = (titulo_pagina("Restauración", "Patrimonio",
                            "Treinta años de intervenciones en el patrimonio de Yucatán: monumentos, esculturas, exconventos, vitrales, imaginería, piezas arqueológicas y museografía.",
                            subnav_patrimonio("restauracion.html"))
              + f'<div class="envoltura indice-caja">{indice}</div><section class="envoltura">{"".join(filas)}</section>')
    escribir("restauracion.html", pagina("restauracion.html", "Restauración", cuerpo,
                                         "Restauración del patrimonio de Yucatán por Gladys Díaz: Monumento a la Patria, exconventos, esculturas del Tribunal, vitrales y museografía."))


def pagina_promotora():
    base = ""
    P = C.PROMOTORA
    filas = []
    for k, p in enumerate(P["proyectos"]):
        fotos = "".join(foto(s, base, f"pc{k}", "media") for s in p["imgs"])
        filas.append(f'<article class="proyecto"><div class="proyecto-fotos carteles">{fotos}</div><div>'
                     f'<p class="tipo">{e(p["tipo"])}</p><h2>{e(p["titulo"])}</h2><p class="anio-p">{e(p["anio"])}</p>'
                     f'<p class="desc">{e(p["texto"])}</p></div></article>')
    cuerpo = (titulo_pagina("Promotora cultural", "Exposiciones colectivas y colectivos", P["intro"])
              + f'<section class="envoltura">{"".join(filas)}</section>')
    escribir("promotora-cultural.html", pagina("promotora-cultural.html", "Promotora cultural", cuerpo,
                                               "Exposiciones colectivas coordinadas por Gladys Díaz en Mérida: Los Pinceles de la García Ginerés, Nido y vuelo, Alas de libertad y Aves rapaces."))


def pagina_arquitectura():
    base = ""
    A = C.ARQUITECTURA
    intro = "".join(f"<p>{e(p)}</p>" for p in A["intro"])
    marcar_pend(["A2"], "Arquitectura y conservación")
    conf = "".join(f'<li data-tipos="a"><div class="anio">{e(a)}</div><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for a, t, d in A["conferencias"])
    cur = "".join(f'<li data-tipos="a"><div class="anio">{e(a)}</div><div><h3>{e(t)}</h3>{f"<p>{e(d)}</p>" if d else ""}</div></li>' for a, t, d in A["cursos"])
    fotos = "".join(foto(s, base, "arq", "media") for s in A["imgs"])
    tsj = "".join(foto(s, base, "tsj", "media") for s in A["tsj"])
    proy = "".join(f'<li data-tipos="a"><div class="anio">{e(a)}</div><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for a, t, d in A["proyectos"])
    cuerpo = (titulo_pagina("Arquitectura y conservación", "La piedra de Yucatán, entre la arquitectura y la escultura")
              + f'<section class="envoltura semblanza"><div class="galeria-vertical">{tsj}</div><div class="texto">{intro}'
              + f'<p><a href="restauracion.html">Ver trabajos de restauración</a> · <a href="obra-publica.html">Ver obra pública y murales</a></p></div></section>'
              + f'<section class="envoltura bloque"><h2>Proyectos arquitectónicos</h2><ol class="cronologia">{proy}</ol></section>'
              + f'<section class="envoltura bloque"><h2>Conferencias y talleres</h2><ol class="cronologia">{conf}</ol></section>'
              + f'<section class="envoltura bloque"><h2>Cursos de especialización</h2><ol class="cronologia">{cur}</ol></section>'
              + f'<section class="banda-crema"><div class="envoltura bloque"><h2>Galería</h2><div class="galeria">{fotos}</div></div></section>')
    escribir("arquitectura-conservacion.html", pagina("arquitectura-conservacion.html", "Arquitectura y conservación", cuerpo,
                                                      "Gladys Díaz, arquitecta y maestra en Conservación Arquitectónica: estudio de la piedra de Yucatán, conferencias y restauración."))


def pagina_docencia():
    base = ""
    D = C.DOCENCIA
    filas = []
    for k, (t, txt, imgs) in enumerate(D["lineas"]):
        fotos = "".join(foto(s, base, f"doc{k}", "media") for s in imgs)
        filas.append(f'<article class="proyecto"><div class="proyecto-fotos">{fotos}</div><div><h2>{e(t)}</h2><p class="desc">{e(txt)}</p></div></article>')
    marcar_pend(["D1"], "Docencia y talleres")
    cuerpo = (titulo_pagina("Docencia y talleres", "Catedrática, tallerista y formadora de públicos", D["intro"])
              + f'<section class="envoltura">{"".join(filas)}</section>')
    escribir("docencia.html", pagina("docencia.html", "Docencia y talleres", cuerpo,
                                     "Talleres de acuarela, dibujo y pintura de Gladys Díaz para niños, jóvenes y adultos en Mérida."))


def pagina_prensa():
    base = ""
    def tarjeta(n):
        if n["img"]:
            spec = dict(n["img"]) if isinstance(n["img"], dict) else {"src": n["img"]}
            spec["alt"] = f'{n["titulo"]} ({n["medio"]})'
            i0 = img(spec, "media")
            spec.setdefault("foco", "50% 0" if i0["h"] > i0["w"] * 0.8 else "50% 50%")
            f = foto(spec, base, "prensa", "media", grande="grande", pie=False, extra_clase="alto" if i0["h"] > i0["w"] * 0.8 else "")
        else:
            f = pendiente("PR1", "Recorte o enlace", "", "Prensa")
        return (f'<article class="nota-prensa">{f}<p class="medio">{e(n["medio"])}{(" · " + e(n["fecha"])) if n["fecha"] else ""}</p>'
                f'<h3>{e(n["titulo"])}</h3><p>{e(n["resumen"])}</p></article>')
    bloques, indice = [], []
    for titulo, ancla, cond in C.PRENSA_GRUPOS:
        notas = [n for n in C.PRENSA if cond(n.get("anio", 0))]
        if not notas:
            continue
        indice.append(f'<li><a href="#{ancla}">{e(titulo)}</a></li>')
        bloques.append(f'<section class="grupo-prensa" id="{ancla}"><div class="seccion-titulo"><h2>{e(titulo)}</h2>'
                       f'<p>{len(notas)} {"nota" if len(notas) == 1 else "notas"}</p></div><div class="prensa">{"".join(tarjeta(n) for n in notas)}</div></section>')
    marcar_pend(["PR1"], "Prensa")
    video = pendiente("PR1", "Videos y entrevistas", "ancho", "Prensa · multimedia")
    cuerpo = (titulo_pagina("Prensa", f"{len(C.PRENSA)} notas, de 1991 a la fecha",
                            "Más de tres décadas de cobertura en la prensa de Yucatán: la restauración del Monumento a la Patria, las exposiciones, los premios internacionales y la labor como promotora cultural.",
                            f'<ul class="subnav">{"".join(indice)}</ul>')
              + f'<div class="banda-crema"><div class="envoltura">{"".join(bloques)}</div></div>'
              + (f'<section class="envoltura bloque"><h2>Multimedia</h2><div style="max-width:880px">{video}</div></section>' if PREVIA else ""))
    escribir("prensa.html", pagina("prensa.html", "Prensa", cuerpo, "Notas de prensa sobre la obra, las restauraciones y las exposiciones de Gladys Díaz, de 1991 a la fecha."))


def pagina_contacto():
    co = C.SITIO["correo"]
    marcar_pend(["S1"], "Contacto y pie de página")
    cuerpo = (titulo_pagina("Contacto", "", "Para información sobre su obra, exposiciones, talleres o trabajos de restauración, escribe a:")
              + f'<section class="banda-carmin marco"><div class="envoltura"><div class="tarjeta contacto">{SIMBOLO.format(base="")}<a class="correo" href="mailto:{co}">{co}</a>'
              + f'<div class="botones" style="justify-content:center"><button type="button" class="boton primario" data-copiar="{co}">Copiar correo</button></div>'
              + '<span class="aviso-copia" aria-live="polite"></span>'
              + f'<p class="ciudad">{e(C.SITIO["ciudad"])}</p>{redes_html(con_nombre=True)}</div></div></section>')
    escribir("contacto.html", pagina("contacto.html", "Contacto", cuerpo, "Contacto de Gladys Díaz, escultora en Mérida, Yucatán."))


def pagina_404():
    cuerpo = (titulo_pagina("Página no encontrada", "", "La dirección no existe o cambió. Puedes volver al inicio o recorrer la obra desde el menú.")
              + '<div class="envoltura botones" style="justify-content:center;padding-bottom:120px"><a class="boton primario" href="/">Ir al inicio</a></div>')
    # GitHub Pages sirve 404.html para cualquier ruta: los enlaces relativos fallan en subcarpetas, así que se usa una base absoluta.
    raiz = "/gladysdiaz.mx/" if PREVIA else "/"
    h = pagina("404.html", "Página no encontrada", cuerpo)
    h = h.replace('href="assets/', f'href="{raiz}assets/').replace('src="assets/', f'src="{raiz}assets/').replace('href="/"', f'href="{raiz}"')
    h = re.sub(r'href="(?!https?:|mailto:|#|/)', f'href="{raiz}', h)
    escribir("404.html", h)


def pagina_pendientes():
    if not PREVIA:
        return
    por_carpeta = {}
    for cod, (carpeta, desc) in C.PENDIENTES.items():
        por_carpeta.setdefault(carpeta, []).append((cod, desc))
    bloques = []
    for carpeta in sorted(por_carpeta):
        filas = "".join(f'<tr><td class="codigo">{cod}</td><td>{e(desc)}</td><td>{e(", ".join(sorted(PEND_USO.get(cod, []))) or "General")}</td></tr>'
                        for cod, desc in por_carpeta[carpeta])
        bloques.append(f'<h2 class="bloque-titulo" style="font-size:15px;letter-spacing:.06em;margin:40px 0 12px">{e(carpeta)}</h2>'
                       f'<table class="tabla-pend"><thead><tr><th>Código</th><th>Qué falta</th><th>Dónde aparece</th></tr></thead><tbody>{filas}</tbody></table>')
    conf = "".join(f'<tr><td class="codigo">{c}</td><td>{e(t)}</td></tr>' for c, t in C.POR_CONFIRMAR.items())
    cuerpo = (titulo_pagina("Pendientes", "Solo en la vista previa",
                            "Archivos que faltan y datos por confirmar. Sube cada archivo a la carpeta indicada dentro de «Mamá - Sitio Web/@GLADYSDIAZ.COM» en Dropbox.")
              + f'<section class="envoltura" style="max-width:1100px;padding-bottom:80px">{"".join(bloques)}'
              + f'<h2 class="bloque-titulo" style="font-size:15px;letter-spacing:.06em;margin:56px 0 12px">Datos por confirmar</h2>'
              + f'<table class="tabla-pend"><tbody>{conf}</tbody></table></section>')
    escribir("pendientes.html", pagina("pendientes.html", "Pendientes", cuerpo))


def extras():
    os.makedirs(os.path.join(SALIDA, "assets", "marca"), exist_ok=True)
    shutil.copy(os.path.join(AQUI, "estilo.css"), os.path.join(SALIDA, "assets", "estilo.css"))
    shutil.copy(os.path.join(AQUI, "sitio.js"), os.path.join(SALIDA, "assets", "sitio.js"))
    shutil.copytree(os.path.join(AQUI, "fuentes"), os.path.join(SALIDA, "assets", "fuentes"), dirs_exist_ok=True)
    shutil.copytree(os.path.join(AQUI, "marca"), os.path.join(SALIDA, "assets", "marca"), dirs_exist_ok=True)
    paginas = ["", "semblanza", "exposiciones", "premios", "publicaciones", "promotora-cultural", "restauracion", "obra-publica",
               "arquitectura-conservacion", "docencia", "prensa", "contacto"] + \
              [C.CATEGORIAS[c]["archivo"].replace(".html", "") for c in C.CATEGORIAS] + [f"obra/{o['slug']}" for o in OBRAS if o["imgs"] and not C.CATEGORIAS[o["cat"]].get("visor")]
    url = "\n".join(f"  <url><loc>{C.SITIO['dominio']}/{p}</loc></url>" for p in paginas)
    escribir("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{url}\n</urlset>\n')
    escribir("robots.txt", ("User-agent: *\nDisallow: /\n" if PREVIA else f"User-agent: *\nAllow: /\n\nSitemap: {C.SITIO['dominio']}/sitemap.xml\n"))
    if not PREVIA:
        escribir("CNAME", "gladysdiaz.mx\n")


if __name__ == "__main__":
    if os.path.exists(SALIDA):
        for n in os.listdir(SALIDA):
            if n == "assets":
                continue  # conserva imágenes ya procesadas
            p = os.path.join(SALIDA, n)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(SALIDA, exist_ok=True)
    extras()
    pagina_inicio()
    for cat in C.CATEGORIAS:
        pagina_categoria(cat)
    for o in OBRAS:
        if not C.CATEGORIAS[o["cat"]].get("visor"):
            pagina_obra(o)
    pagina_semblanza(); pagina_exposiciones(); pagina_premios(); pagina_publicaciones()
    pagina_obra_publica(); pagina_restauracion(); pagina_promotora(); pagina_arquitectura(); pagina_docencia(); pagina_prensa(); pagina_contacto(); pagina_404()
    pagina_pendientes()
    total = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(SALIDA) for f in fs)
    nfiles = sum(len(fs) for _, _, fs in os.walk(SALIDA))
    usadas = set()
    for r, _, fs in os.walk(SALIDA):
        for f in fs:
            if f.endswith(".html"):
                usadas.update(re.findall(r"assets/img/([^\"'\s)]+\.webp)", open(os.path.join(r, f), encoding="utf-8").read()))
    for f in os.listdir(os.path.join(SALIDA, "assets", "img")):
        if f not in usadas:
            os.remove(os.path.join(SALIDA, "assets", "img", f))   # imágenes que ya no usa ninguna página
    if FALTAN_FUENTE:
        print("Sin original a la mano (revisar):", sorted(set((a, b) for a, b, _ in FALTAN_FUENTE)))
    print(f"Listo ({'vista previa' if PREVIA else 'producción'}): {nfiles} archivos, {total / 1e6:.1f} MB")
