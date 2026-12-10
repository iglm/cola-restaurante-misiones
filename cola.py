#!/usr/bin/env python3
"""Cola restaurante determinista: capturar, listar, fogón único, cerrar con evidencia.

Uso:
  cola.py [--file COLA.md] add P1 "texto de la misión"
  cola.py [--file COLA.md] list | next | start Q-07
  cola.py [--file COLA.md] close Q-07 "evidencia verificable"
Sin modelo, sin red, sin cuota. Archivo por defecto: ./cola.md
"""
import re
import sys
from datetime import datetime
from pathlib import Path

COLA = Path("cola.md")
ITEM = re.compile(r"^- \[( |x|~)\] (Q-\d+) (P[0-3]) — (.+)$", re.M)


def leer():
    return COLA.read_text(encoding="utf-8") if COLA.exists() else ""


def agregar(prioridad, texto):
    if prioridad not in {"P0", "P1", "P2", "P3"}:
        raise SystemExit("prioridad debe ser P0, P1, P2 o P3")
    contenido = leer()
    numeros = [int(n) for n in re.findall(r"Q-(\d+)", contenido)]
    qid = f"Q-{(max(numeros) + 1) if numeros else 1:02d}"
    hora = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %z")
    linea = f"- [ ] {qid} {prioridad} — {texto} (capturado {hora})\n"
    COLA.write_text(contenido.rstrip() + "\n" + linea, encoding="utf-8")
    print(f"{qid} {prioridad} capturado")


def abiertos_fifo():
    # Restaurante FIFO: orden de ticket (llegada), no el último mensaje.
    return sorted(
        ((int(q.split("-")[1]), estado, p, q, txt)
         for estado, q, p, txt in ITEM.findall(leer()) if estado != "x")
    )


def listar():
    for _, estado, prioridad, qid, texto in abiertos_fifo():
        marca = "EN FOGÓN" if estado == "~" else "en fila"
        print(f"{qid} {prioridad} [{marca}] — {texto}")
    if not abiertos_fifo():
        print("cola vacía")


def siguiente():
    fogon = [x for x in abiertos_fifo() if x[1] == "~"]
    if fogon:
        print(f"terminar primero {fogon[0][3]} (en el fogón)")
        return
    fila = abiertos_fifo()
    print(f"siguiente ticket: {fila[0][3]} {fila[0][2]} — {fila[0][4]}" if fila else "cola vacía")


def empezar(qid):
    contenido = leer()
    if re.search(r"^- \[~\] Q-\d+", contenido, re.M):
        raise SystemExit("ya hay un pedido en el fogón: terminarlo o declararlo bloqueado primero")
    nuevo, n = re.subn(rf"^- \[ \] {qid} ", f"- [~] {qid} ", contenido, count=1, flags=re.M)
    if n == 0:
        raise SystemExit(f"{qid} no está en fila")
    COLA.write_text(nuevo, encoding="utf-8")
    print(f"{qid} al fogón")


def cerrar(qid, evidencia):
    contenido = leer()
    patron = re.compile(rf"^- \[(?: |~)\] {qid} (P[0-3]) — (.+)$", re.M)
    nuevo, n = patron.subn(rf"- [x] {qid} \1 — \2 | cerrado: {evidencia}", contenido)
    if n == 0:
        raise SystemExit(f"{qid} no está abierto en la cola")
    COLA.write_text(nuevo, encoding="utf-8")
    print(f"{qid} cerrado con evidencia")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--file":
        COLA = Path(sys.argv[2]); sys.argv = [sys.argv[0]] + sys.argv[3:]
    if len(sys.argv) >= 4 and sys.argv[1] == "add":
        agregar(sys.argv[2], " ".join(sys.argv[3:]))
    elif len(sys.argv) == 2 and sys.argv[1] == "list":
        listar()
    elif len(sys.argv) == 2 and sys.argv[1] == "next":
        siguiente()
    elif len(sys.argv) == 3 and sys.argv[1] == "start":
        empezar(sys.argv[2])
    elif len(sys.argv) >= 4 and sys.argv[1] == "close":
        cerrar(sys.argv[2], " ".join(sys.argv[3:]))
    else:
        raise SystemExit(__doc__)
