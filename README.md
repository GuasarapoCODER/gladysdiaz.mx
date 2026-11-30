# gladysdiaz.mx

Sitio web de la escultora Gladys Díaz (Gladys Ruby Díaz Negrón), Mérida, Yucatán.

- `fuente/`: generador del sitio (Python). El contenido se edita en `fuente/contenido.py`.
- `docs/`: sitio generado, listo para GitHub Pages (rama `main`, carpeta `/docs`).

## Versiones
- **v0.6** (29-11-2026): contenido del USB 04 (164 imágenes nuevas). Busto de «El Charras» en bronce ya colocado; serie de ocho acuarelas de 2026 con ficha; óleo del caracara; mejores fotos de «1930 · Memoria de un origen», «Niña con colibrí», «Déjame que te cuente» y la pintoescultura; cuatro carteles, tres recortes de prensa, lotería «La chara yucateca», Pergamino de Oro (2019). Los archivos del USB 04 se citan con `K4[n]` de `fuente/usb04_idx.py` (prefijo `Q:`).
- **v0.5** (28-11-2026): contenido del USB 03 (286 archivos, fotos HEIC incluidas). Óleos de la UADY («1930 · Memoria de un origen» en alta resolución y «2026 · Permanencia y transformación»), «Y te encontré» en alta resolución, «Tocando sueños», pintoescultura de «Alas de libertad», seis acuarelas nuevas, proceso del busto de «El Charras», fotos nuevas de Purux en Uruguay, In Lak'ech, La puruxita, Mayab, Piedra y agua e Identidad maya; prensa nueva (1992, 1997, 2022, 2023, 2024), tres exposiciones más, carteles y fotos de sala; correcciones del cuestionario. Los archivos del USB 03 se citan por número con `fuente/usb03_idx.py`.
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
