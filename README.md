# gladysdiaz.mx

Sitio web de la escultora Gladys Díaz (Gladys Ruby Díaz Negrón), Mérida, Yucatán.

- `fuente/`: generador del sitio (Python). El contenido se edita en `fuente/contenido.py`.
- `docs/`: sitio generado, listo para GitHub Pages (rama `main`, carpeta `/docs`).

## Versiones
- **v0.3** (17-11-2026): mismo color y tramas, construcción más actual. Tipografía Mona Sans en altas y bajas con rótulos en Geist Mono, portada en dos columnas con nombre y carrusel, paneles redondeados con filete fino, botones compactos y menú con botón de contacto.
- **v0.2** (17-11-2026): identidad visual del Catálogo 2022. Logo vectorial, trama de hipil en crema y carmín, greca de rombos, portada a sangre con ficha, tarjetas blancas y pie carmín. Nueva sección de trayectoria en el inicio.
- **v0.1** (16-11-2026): maqueta inicial con vista previa. Imágenes provisionales y espacios para archivos pendientes (ver `docs/pendientes.html`).

## Regenerar
```
bash fuente/preparar.sh          # extrae imágenes de origen desde la carpeta de Dropbox
python3 fuente/construir.py      # vista previa → ../publicado
python3 fuente/construir.py --produccion
```
