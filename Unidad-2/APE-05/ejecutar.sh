#!/usr/bin/env bash
# Ejecuta toda la práctica: Python, Java y comparación.
set -e
cd "$(dirname "$0")"
python3 python/lcg.py
javac -d java/bin java/LCG.java
java -cp java/bin LCG "$@"
python3 python/comparar.py
