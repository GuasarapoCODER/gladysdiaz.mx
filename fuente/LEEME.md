# Sitio web gladysdiaz.mx: código fuente

Sitio estático (HTML, CSS y JS sin dependencias) generado con Python a partir de `contenido.py`.

- `contenido.py`: todo el texto, las fichas de obra, las exposiciones y la lista de pendientes.
- `construir.py`: genera el sitio en `../publicado/`. `python3 construir.py` crea la vista previa; `python3 construir.py --produccion` crea la versión final (sin marcas de provisional, con CNAME y sitemap).
- `estilo.css`, `sitio.js`, `fuentes/`: diseño, comportamiento y tipografías Mona Sans y Geist Mono autoalojadas (licencia SIL OFL).
- `logo_gd.png`, `simbolo.png`: logo provisional sacado del catálogo (se reemplaza por el original en vector).
- `preparar.sh`: vuelve a extraer las imágenes del catálogo, el CV y los docx desde la carpeta de Dropbox.

Hosting previsto: GitHub Pages, con el dominio gladysdiaz.mx apuntado desde Wix (registros A y CNAME).

## v0.4 (26-11-2026)
- Prefijo `U:` = carpeta «USB 02/@GLADYSDIAZ.COM»; prefijo `W:` = `work/usb02` (recortes de los EMF de restauración; copia en `fuente/derivados/`).
- Las acuarelas se abren en el visor desde la página de categoría (`"visor": True` en CATEGORIAS); no tienen ficha propia.
- `--compacto`: una sola imagen de 1400 px por acuarela, para no pasar del tope de 512 archivos del artefacto de claude.ai. GitHub Pages lleva la versión completa.
- Giro de los escaneos: `"rot": -90` = sentido de las manecillas (PIL gira al revés).
