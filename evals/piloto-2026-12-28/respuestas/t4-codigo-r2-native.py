#!/usr/bin/env python3
"""Resume los pares native/plugin de un directorio, clasificados con compare()."""

import argparse
import json
import os
from pathlib import Path
import sys

from compare_evals import compare, unique_object

ESTADOS = ("observed_benefit", "regression", "no_clear_benefit", "inconclusive")


def resumir(directorio, incluir_sinteticos=False):
    por_estado = dict.fromkeys(ESTADOS, 0)
    por_tarea = {}
    errores = []
    vistos = {}  # (experiment_id, task_id, pair_id) -> archivo contado
    excluidos = 0

    # iterdir() y no glob(): glob() devuelve vacío si no puede listar el directorio.
    rutas = sorted((r for r in Path(directorio).iterdir() if r.name.endswith(".json")),
                   key=lambda r: r.name)
    for ruta in rutas:
        try:
            if ruta.is_dir():
                continue
            if not ruta.is_file():  # enlace roto, FIFO (bloquearía la lectura), etc.
                raise OSError("No existe o no es un archivo regular")
            data = json.loads(ruta.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
            resultado = compare(data)  # valida también los sintéticos que se excluyen
        except (OSError, ValueError, TypeError, OverflowError, RecursionError) as error:
            errores.append({"archivo": ruta.name, "error": str(error)})
            continue

        # Un sintético excluido no cuenta, así que tampoco reserva su identificador.
        if data["synthetic"] and not incluir_sinteticos:
            excluidos += 1
            continue

        clave = tuple(resultado[k] for k in ("experiment_id", "task_id", "pair_id"))
        if clave in vistos:
            errores.append({"archivo": ruta.name,
                            "error": f"Par duplicado (experiment_id, task_id, pair_id); ya contado en {vistos[clave]}"})
            continue
        vistos[clave] = ruta.name

        estado = resultado["status"]
        por_estado[estado] += 1
        por_tarea.setdefault(resultado["task_id"], dict.fromkeys(ESTADOS, 0))[estado] += 1

    return {
        "total": len(vistos),
        "por_estado": por_estado,
        "por_tarea": por_tarea,
        "sinteticos_excluidos": excluidos,
        "errores": errores,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directorio", metavar="DIRECTORIO", help="carpeta con los registros *.json")
    parser.add_argument("--incluir-sinteticos", action="store_true",
                        help="contar también los registros con synthetic true")
    args = parser.parse_args()
    # os.path.isdir sobre el texto original: Path("") equivaldría a ".".
    if not os.path.isdir(args.directorio):
        print(f"No existe o no es un directorio: {args.directorio}", file=sys.stderr)
        return 2
    try:
        resumen = resumir(args.directorio, args.incluir_sinteticos)
    except OSError as error:
        print(f"No se puede leer el directorio: {error}", file=sys.stderr)
        return 2
    # ASCII escapado: un task_id con caracteres raros no rompe la salida en ninguna consola.
    print(json.dumps(resumen, indent=2))
    return 1 if resumen["errores"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
