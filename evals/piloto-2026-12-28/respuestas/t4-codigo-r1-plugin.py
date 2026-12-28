#!/usr/bin/env python3
"""Resume los pares native/plugin de un directorio clasificándolos con compare_evals."""

import argparse
import json
import os
import sys

from compare_evals import compare, unique_object

ESTADOS = ("observed_benefit", "regression", "no_clear_benefit", "inconclusive")


def resumir(directorio, nombres, incluir_sinteticos):
    total = 0
    por_estado = dict.fromkeys(ESTADOS, 0)
    por_tarea = {}
    sinteticos_excluidos = 0
    errores = []
    vistos = {}  # (experiment_id, task_id, pair_id) -> archivo contado

    for nombre in nombres:
        ruta = os.path.join(directorio, nombre)
        try:
            if os.path.isdir(ruta):
                continue
            # Abrir un FIFO o un dispositivo podría bloquear el proceso.
            if os.path.exists(ruta) and not os.path.isfile(ruta):
                raise ValueError("No es un archivo regular")
            with open(ruta, encoding="utf-8") as archivo:
                datos = json.load(archivo, object_pairs_hook=unique_object)
            resultado = compare(datos)  # valida también los sintéticos
        except (OSError, ValueError, TypeError, OverflowError, RecursionError) as error:
            errores.append({"archivo": nombre, "error": str(error)})
            continue

        if datos["synthetic"] and not incluir_sinteticos:
            sinteticos_excluidos += 1
            continue

        clave = tuple(resultado[campo] for campo in ("experiment_id", "task_id", "pair_id"))
        if clave in vistos:
            errores.append({
                "archivo": nombre,
                "error": f"Par duplicado (experiment_id, task_id, pair_id): ya contado en {vistos[clave]}",
            })
            continue
        vistos[clave] = nombre

        estado = resultado["status"]
        total += 1
        por_estado[estado] += 1
        por_tarea.setdefault(resultado["task_id"], dict.fromkeys(ESTADOS, 0))[estado] += 1

    return {
        "total": total,
        "por_estado": por_estado,
        "por_tarea": por_tarea,
        "sinteticos_excluidos": sinteticos_excluidos,
        "errores": errores,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directorio", metavar="DIRECTORIO", help="carpeta con los registros *.json")
    parser.add_argument("--incluir-sinteticos", action="store_true",
                        help="contar también los registros con synthetic true")
    args = parser.parse_args()
    try:
        nombres = sorted(n for n in os.listdir(args.directorio) if n.endswith(".json"))
    except OSError as error:
        print(f"No se puede leer el directorio: {error}", file=sys.stderr)
        return 2
    resumen = resumir(args.directorio, nombres, args.incluir_sinteticos)
    # Con ensure_ascii (por defecto) la salida no depende de la codificación de la consola.
    print(json.dumps(resumen, indent=2))
    return 1 if resumen["errores"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
