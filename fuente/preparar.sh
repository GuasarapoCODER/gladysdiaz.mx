#!/bin/bash
# Reconstruye las carpetas de imágenes de origen a partir de los archivos de Dropbox.
# Uso: bash preparar.sh  (desde sitio/fuente; requiere poppler-utils y Pillow)
set -e
AQUI="$(cd "$(dirname "$0")" && pwd)"
RAIZ="$(cd "$AQUI/../.." && pwd)"
B="/mnt/user-data/uploads/Mamá - Sitio Web/@GLADYSDIAZ.COM"
cd "$RAIZ"
mkdir -p catimg cvimg
pdfimages -all -p "$B/03.-ESCULTURA/Catalogo quic GLADYS DIAZ 2022.pdf" catimg/c
pdfimages -all -p "$B/02.-BIOGRAFIA/3- 2018.- CURRICULUM CON COMPROBACION.pdf" cvimg/v
python3 -I "$AQUI/componer_mascaras.py" catimg catc > /dev/null
python3 -I "$AQUI/componer_mascaras.py" cvimg cvc > /dev/null
mkdir -p docx_port docx_aves
(cd docx_port && unzip -q -o "$B/05.-EXPOSICIONES/0019- PORTAFOLIO TRAYECTORIA- GLADYS DIAZ.docx" 'word/media/*')
(cd docx_aves && unzip -q -o "$B/05.-EXPOSICIONES/INVITACION AVES.docx" 'word/media/*')
pdftoppm -r 110 -jpeg -f 1 -l 1 "$B/03.-ESCULTURA/Catalogo quic GLADYS DIAZ 2022.pdf" catalogo_portada
echo "Imágenes de origen listas en $RAIZ"
