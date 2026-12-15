#!/bin/bash
# Rend la proposition Bralina en PDF (Chrome headless), puis aperçus PNG de contrôle.
cd "$(dirname "$0")"
python3 build.py || exit 1
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
  --virtual-time-budget=8000 --print-to-pdf="$PWD/Proposition_Bralina_Apercu.pdf" "file://$PWD/index.html" 2>/dev/null
pdfinfo Proposition_Bralina_Apercu.pdf | grep -E "Pages|Page size"
