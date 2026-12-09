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
- Prefijo `Z` = carpeta «USB 05» (v0.7): archivo de prensa fotografiado (`@MAS-GLADYS DIAZ/IMG_25xx`), proceso del mural y de los animales, fotos de estudio de 2022. El bloque «USB 05» al final de `contenido.py` agrega ese material.
- Desde la v0.7 `construir.py` reconstruye el sitio aunque falten los originales de los USB anteriores: si no encuentra el archivo de origen reutiliza la imagen ya procesada de `publicado/assets/img` (copiar antes `docs/assets/img` ahí). Los derivados (`W:`) se leen de `fuente/derivados` mediante la carpeta `usb02` (enlaces `ppt_icomos`, `emf`, `aves`, `bienes`, `usb03`).
- Claves nuevas de imagen: `recorte` (fracciones x0, y0, x1, y1), `foco` (punto focal en los marcos que recortan), `bloque` / `bloque_pub` (quita franjas blancas de imágenes sacadas de presentaciones).
