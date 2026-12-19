#!/usr/bin/env bash
set -eu
raiz=$(cd "$(dirname "$0")/.." && pwd)
base=$(mktemp -d)
mkdir "$base/origem" "$base/copia"
cp "$raiz/rascunho.py" "$base/origem/"
cd "$base/origem"
python3 -I -S rascunho.py Lia 'Vou conferir o prazo.' inicial.eml
cp rascunho.py ../copia/
cd ../copia
sed -i 's/Olá, /Bom dia, /' rascunho.py
python3 -I -S rascunho.py Lia 'Vou conferir o prazo.' meu.eml
python3 -I -S - <<'PY'
from email import policy
from email.parser import BytesParser
from pathlib import Path
for arquivo, inicio in [('../origem/inicial.eml', 'Olá, Lia!'), ('meu.eml', 'Bom dia, Lia!')]:
    m = BytesParser(policy=policy.default).parsebytes(Path(arquivo).read_bytes())
    assert m['X-Unsent'] == '1' and not m['To']
    assert m.get_content().splitlines() == [inicio, '', 'Vou conferir o prazo.']
    print(arquivo, m['Subject'], m.get_content().strip(), sep='\n')
PY
if python3 -I -S rascunho.py Lia 'Outro texto' meu.eml 2>/dev/null; then exit 1; fi
echo "Arquivo existente preservado."
