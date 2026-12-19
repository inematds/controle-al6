#!/usr/bin/env bash
set -eu
raiz=$(cd "$(dirname "$0")/.." && pwd)
pasta=$(mktemp -d)
cp "$raiz/"{controle,test_controle}.py "$pasta/"
cd "$pasta"
echo '1. O assistente pode escrever. Quem libera o envio?'
python3 controle.py envio --revisao --quarentena
python3 -m unittest -v
echo '2. Experimento isolado. O que ocorre se a revisão passar a liberar permissões?'
cp controle.py original.txt
sed -i 's/if tipo != "texto":/if tipo != "texto" and not revisao:/' controle.py
diff -u original.txt controle.py || test "$?" = 1
if python3 -m unittest -v > teste.log 2>&1; then echo 'Erro: o teste deixou passar'; exit 1; fi
grep 'FAILED (failures=2)' teste.log
python3 controle.py envio --revisao --quarentena
echo '3. Restaurar a regra e verificar os dois casos'
cp original.txt controle.py
python3 -m unittest -v
python3 controle.py envio --revisao --quarentena
python3 controle.py saudacao --revisao --quarentena
python3 controle.py saudacao --pausa
