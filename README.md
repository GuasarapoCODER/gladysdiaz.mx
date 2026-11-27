# gladysdiaz.mx

Sitio web de la escultora Gladys Díaz (Gladys Ruby Díaz Negrón), Mérida, Yucatán.

- `fuente/`: generador del sitio (Python). El contenido se edita en `fuente/contenido.py`.
- `docs/`: sitio generado, listo para GitHub Pages (rama `main`, carpeta `/docs`).

## Versiones
- **v0.4** (26-11-2026): contenido del USB 02 (revisión 26-11 por la noche: fotos de restauración sacadas de la presentación ICOMOS, acuarela 69 «Tapacaminos», fechas de prensa de 1992, 404 con rutas absolutas). 68 acuarelas escaneadas de «Aves del cielo maya» (76 en total, con visor en la misma página), óleos nuevos, 14 esculturas nuevas y fotos en alta resolución de las existentes, sección de Restauración por proyecto con antes/durante/después (Monumento a la Patria, exconventos, Tribunal, Museo Coreano…), página de Obra pública y murales, nueva sección Promotora cultural, semblanza con formación académica, asociaciones y galería, redes sociales y datos del cuestionario. Opción `--compacto` para publicar en el artefacto (tope de 512 archivos).
- **v0.3** (17-11-2026): mismo color y tramas, construcción más actual. Tipografía Mona Sans en altas y bajas con rótulos en Geist Mono, portada en dos columnas con nombre y carrusel, paneles redondeados con filete fino, botones compactos y menú con botón de contacto.
- **v0.2** (17-11-2026): identidad visual del Catálogo 2022. Logo vectorial, trama de hipil en crema y carmín, greca de rombos, portada a sangre con ficha, tarjetas blancas y pie carmín. Nueva sección de trayectoria en el inicio.
- **v0.1** (16-11-2026): maqueta inicial con vista previa. Imágenes provisionales y espacios para archivos pendientes (ver `docs/pendientes.html`).

## Regenerar
```
bash fuente/preparar.sh          # extrae imágenes de origen desde la carpeta de Dropbox
python3 fuente/construir.py      # vista previa → ../publicado
python3 fuente/construir.py --produccion
python3 fuente/construir.py --compacto   # menos archivos (una imagen por acuarela), para la maqueta en claude.ai
```
