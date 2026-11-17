# gladysdiaz.mx

Sitio web de la escultora Gladys Díaz (Gladys Ruby Díaz Negrón), Mérida, Yucatán.

- `fuente/`: generador del sitio (Python). El contenido se edita en `fuente/contenido.py`.
- `docs/`: sitio generado, listo para GitHub Pages (rama `main`, carpeta `/docs`).

## Versiones
- **v0.1** (16-11-2026): maqueta inicial con vista previa. Imágenes provisionales y espacios para archivos pendientes (ver `docs/pendientes.html`).

## Regenerar
```
bash fuente/preparar.sh          # extrae imágenes de origen desde la carpeta de Dropbox
python3 fuente/construir.py      # vista previa → ../publicado
python3 fuente/construir.py --produccion
```
