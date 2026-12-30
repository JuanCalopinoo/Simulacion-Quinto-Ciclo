#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
python3 python/pruebas.py
javac -d java/bin java/Pruebas.java
java -cp java/bin Pruebas
python3 python/comparar.py
