#!/usr/bin/env python3
"""Convierte una lista CIE-10 (CSV o XLSX) en data/cie10.js para el buscador.

Uso:
    python tools/convertir.py data/cie10.csv
    python tools/convertir.py CIE10_MINSA_OFICIAL.xlsx --guardar-csv   (requiere: pip install openpyxl)

Formatos aceptados:
  - Dos columnas: codigo, descripcion (con o sin encabezado).
  - Una sola columna «CODIGO - DESCRIPCION», como el Excel CIE10_MINSA_OFICIAL.xlsx
    del MINSA (REUNIS). Las filas de capítulos y grupos se ignoran.

Los códigos se guardan sin puntos (L02.4 -> L024).
Si la lista trae una categoría de 3 caracteres y su forma con X con el mismo nombre
(N10 y N10X), se deja solo la forma con X, que es la que se registra en el HIS.
--guardar-csv escribe además data/cie10.csv con la lista completa leída.
"""
import csv
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CODIGO = re.compile(r"[A-Z][0-9]{2}[0-9A-Z]{0,3}")
CODIGO_Y_NOMBRE = re.compile(r"\s*([A-Za-z][0-9]{2}(?:\.?[0-9A-Za-z]){0,3})\s+-\s+(.+)", re.S)


def leer_filas(ruta: Path):
    if ruta.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        libro = load_workbook(ruta, read_only=True)
        for hoja in libro.worksheets:
            for fila in hoja.iter_rows(values_only=True):
                yield [("" if c is None else str(c)) for c in fila[:2]]
    else:
        with open(ruta, encoding="utf-8-sig", newline="") as f:
            muestra = f.read(2048)
            f.seek(0)
            sep = ";" if muestra.count(";") > muestra.count(",") else ","
            for fila in csv.reader(f, delimiter=sep):
                yield fila[:2]


def limpiar(texto: str) -> str:
    # «Â» + espacio duro es un resto de conversión de codificación (p. ej., O969 en el Excel MINSA).
    texto = texto.replace("Â ", " ")
    return " ".join(texto.split())


def separar(fila):
    """Devuelve (codigo, descripcion) o None si la fila no es un código."""
    celdas = [c for c in fila if c and c.strip()]
    if not celdas:
        return None
    if len(celdas) == 1:
        m = CODIGO_Y_NOMBRE.fullmatch(celdas[0])
        if not m:
            return None
        codigo, desc = m.group(1), m.group(2)
    else:
        codigo, desc = celdas[0], celdas[1]
    codigo = codigo.strip().upper().replace(".", "").replace(" ", "")
    desc = limpiar(desc)
    if not CODIGO.fullmatch(codigo) or not desc:
        return None
    return codigo, desc


def _clave(nombre: str) -> str:
    return re.sub(r"[^A-Z0-9]+", " ", nombre.upper()).strip()


def quitar_duplicados_x(datos):
    """Quita la categoría de 3 caracteres si la lista trae su forma con X con el mismo
    nombre o el mismo nombre truncado (N10 / N10X). Si los nombres difieren de verdad
    (A09 / A09X), se conservan ambos."""
    nombres = {c: _clave(d) for c, d in datos}
    quitar = set()
    for c, _ in datos:
        x = c + "X"
        if len(c) == 3 and x in nombres:
            a, b = nombres[c], nombres[x]
            if a == b or a.startswith(b) or b.startswith(a):
                quitar.add(c)
    return [fila for fila in datos if fila[0] not in quitar], len(quitar)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    origen = Path(args[0])
    vistos, datos = set(), []
    for fila in leer_filas(origen):
        par = separar(fila)
        if not par or par[0] in vistos:
            continue
        vistos.add(par[0])
        datos.append(list(par))
    datos.sort(key=lambda x: x[0])

    if "--guardar-csv" in sys.argv:
        ruta_csv = RAIZ / "data" / "cie10.csv"
        with open(ruta_csv, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["codigo", "descripcion"])
            w.writerows(datos)
        print(f"{len(datos)} códigos guardados en {ruta_csv}")

    datos, quitados = quitar_duplicados_x(datos)
    destino = RAIZ / "data" / "cie10.js"
    destino.write_text(
        "// Generado por tools/convertir.py. No editar a mano.\n"
        "window.CIE10 = " + json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + ";\n",
        encoding="utf-8",
    )
    print(f"{len(datos)} códigos guardados en {destino}"
          + (f" (se omiten {quitados} categorías de 3 caracteres repetidas en su forma con X)" if quitados else ""))


if __name__ == "__main__":
    main()
