"""Puntúa las respuestas guardadas y muestra las medias. Uso: python puntuar.py

En código, un acierto exige el mismo archivo y una línea a 4 o menos de la clave. La
descripción se revisó aparte, leyéndola: este script no la comprueba.
"""
import collections
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
codigo = json.loads((BASE / "material/claves-codigo.json").read_text(encoding="utf-8"))
actas = json.loads((BASE / "material/claves-actas.json").read_text(encoding="utf-8"))
grupos = collections.defaultdict(list)
for ruta in sorted((BASE / "respuestas").glob("*.json")):
    sesion = json.loads(ruta.read_text(encoding="utf-8"))
    respuesta = json.loads(sesion["respuesta"])
    tarea, variante = ruta.stem[:-3 - len(ruta.stem.rsplit("-", 1)[1]) - 1], ruta.stem.rsplit("-", 1)[1]
    if tarea == "a-codigo":
        fallos = [c["id"] for c in codigo if not any(
            x["archivo"].removesuffix(".py") == c["archivo"].removesuffix(".py")
            and abs(x["linea"] - c["linea"]) <= 4 for x in respuesta)]
        total = len(codigo)
        extra = sorted({k for x in respuesta for k in x} - {"archivo", "linea", "problema"})
    else:
        fallos = [p for p, valor in actas.items() if respuesta.get(p) != valor]
        total, extra = len(actas), sorted(set(respuesta) - set(actas))
    grupos[tarea, variante].append((total - len(fallos), sesion["segundos"], sesion["coste_usd"]))
    print(f"{ruta.stem}: {total - len(fallos)}/{total} fallos={fallos} campos_no_pedidos={extra}")
print()
for (tarea, variante), filas in grupos.items():
    aciertos, segundos, coste = (sum(c) / len(c) for c in zip(*filas))
    print(f"{tarea} {variante}: aciertos={aciertos:g} segundos={segundos:.1f} usd={coste:.3f}")
