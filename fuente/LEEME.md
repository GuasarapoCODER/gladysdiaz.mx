# Sitio web gladysdiaz.mx: código fuente

Sitio estático (HTML, CSS y JS sin dependencias) generado con Python a partir de `contenido.py`.

- `contenido.py`: todo el texto, las fichas de obra, las exposiciones y la lista de pendientes.
- `construir.py`: genera el sitio en `../publicado/`. `python3 construir.py` crea la vista previa; `python3 construir.py --produccion` crea la versión final (sin marcas de provisional, con CNAME y sitemap).
- `estilo.css`, `sitio.js`, `fuentes/`: diseño, comportamiento y tipografías Mona Sans y Geist Mono autoalojadas (licencia SIL OFL).
- `logo_gd.png`, `simbolo.png`: logo provisional sacado del catálogo (se reemplaza por el original en vector).
- `preparar.sh`: vuelve a extraer las imágenes del catálogo, el CV y los docx desde la carpeta de Dropbox.

Hosting previsto: GitHub Pages, con el dominio gladysdiaz.mx apuntado desde Wix (registros A y CNAME).
- Prefijo `PP` = `W:ppt_icomos/`: imágenes extraídas de «R-RESTAURACIONES/ANEXOS DE IMAGENES/ICOMOS 1945 AÑO DE CAMBIOS- COREA.pptx» (copia en `derivados/`). `derivados/aves/AVE_066_tapacaminos.jpg` sale de la página 67 de «Archivo Aves.pdf».
- `BM` = `W:bienes/`: fotos extraídas de los tres .ppt de «4-REST- BIENES MUEBLES» (copia en `derivados/bienes/`).
