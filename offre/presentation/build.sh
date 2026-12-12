#!/bin/zsh
# Rend les trois versions en PDF (A4) avec Chrome sans interface.
#   ./build.sh
set -e
cd "$(dirname "$0")"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
mkdir -p pdf
for pair in "v1-signature:Bralina_Presentation_V1_Signature" "v2-editorial:Bralina_Presentation_V2_Editorial" "v3-atelier:Bralina_Presentation_V3_Atelier"; do
  src="${pair%%:*}.html"; out="pdf/${pair##*:}.pdf"
  "$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=4000 \
    --print-to-pdf="$out" "file://$PWD/$src" >/dev/null 2>&1
  echo "OK -> $out"
done
