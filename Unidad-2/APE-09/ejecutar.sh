#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
python3 python/aceptacion_rechazo.py
javac -d java/bin java/AceptacionRechazo.java
java -cp java/bin AceptacionRechazo
