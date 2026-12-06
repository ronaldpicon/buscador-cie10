#!/usr/bin/env python3
"""Convierte una lista CIE-10 (CSV o XLSX) en data/cie10.js para el buscador.

Uso:
    python tools/convertir.py data/cie10.csv
    python tools/convertir.py mi_lista.xlsx      (requiere: pip install openpyxl)

El archivo debe tener dos columnas: codigo, descripcion (con o sin encabezado).
Los códigos se guardan sin puntos (L02.4 -> L024).
"""
import csv
import json
import sys
from pathlib import Path


def leer_filas(ruta: Path):
    if ruta.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        hoja = load_workbook(ruta, read_only=True).active
        for fila in hoja.iter_rows(values_only=True):
            yield [("" if c is None else str(c)) for c in fila[:2]]
    else:
        with open(ruta, encoding="utf-8-sig", newline="") as f:
            muestra = f.read(2048)
            f.seek(0)
            sep = ";" if muestra.count(";") > muestra.count(",") else ","
            for fila in csv.reader(f, delimiter=sep):
                yield fila[:2]


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    origen = Path(sys.argv[1])
    vistos, datos = set(), []
    for fila in leer_filas(origen):
        if len(fila) < 2:
            continue
        codigo = fila[0].strip().upper().replace(".", "").replace(" ", "")
        desc = " ".join(fila[1].split())
        if not codigo or not desc or codigo in ("CODIGO", "CÓDIGO", "COD"):
            continue
        if codigo in vistos:
            continue
        vistos.add(codigo)
        datos.append([codigo, desc])
    datos.sort(key=lambda x: x[0])
    destino = Path(__file__).resolve().parent.parent / "data" / "cie10.js"
    destino.write_text(
        "// Generado por tools/convertir.py. No editar a mano.\n"
        "window.CIE10 = " + json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    print(f"{len(datos)} códigos guardados en {destino}")


if __name__ == "__main__":
    main()
