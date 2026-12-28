#!/usr/bin/env python3
"""Resume las clasificaciones de compare_evals.compare() sobre los *.json de un directorio."""

import argparse
import json
import os
from pathlib import Path
import stat
import sys

from compare_evals import compare, require, unique_object

STATUSES = ("observed_benefit", "regression", "no_clear_benefit", "inconclusive")


def summarize(directory, names, include_synthetic):
    total = 0
    by_status = dict.fromkeys(STATUSES, 0)
    by_task = {}
    excluded = 0
    errors = []
    seen = {}  # (experiment_id, task_id, pair_id) -> primer archivo contado

    for name in sorted(name for name in names if name.endswith(".json")):
        path = Path(directory, name)
        try:
            mode = path.stat().st_mode
            if stat.S_ISDIR(mode):
                continue
            # Abrir un FIFO o un dispositivo podría bloquear el proceso.
            require(stat.S_ISREG(mode), "No es un archivo regular")
            data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)
            result = compare(data)
        except (OSError, ValueError, TypeError, OverflowError, RecursionError) as error:
            errors.append({"archivo": name, "error": str(error)})
            continue

        # Se excluye antes de buscar duplicados: un sintético no contado no desplaza a un registro real.
        if data["synthetic"] and not include_synthetic:
            excluded += 1
            continue

        key = (result["experiment_id"], result["task_id"], result["pair_id"])
        if key in seen:
            errors.append({"archivo": name,
                           "error": f"Duplicado de {seen[key]}: mismos experiment_id, task_id y pair_id"})
            continue
        seen[key] = name

        total += 1
        by_status[result["status"]] += 1
        by_task.setdefault(result["task_id"], dict.fromkeys(STATUSES, 0))[result["status"]] += 1

    return {
        "total": total,
        "por_estado": by_status,
        "por_tarea": by_task,
        "sinteticos_excluidos": excluded,
        "errores": errors,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directorio", metavar="DIRECTORIO", help="directorio con los registros *.json")
    parser.add_argument("--incluir-sinteticos", action="store_true",
                        help="contar también los registros con synthetic true")
    args = parser.parse_args()
    try:
        names = os.listdir(args.directorio)
    except OSError as error:
        print(f"No se puede leer el directorio: {error}", file=sys.stderr)
        return 2
    summary = summarize(args.directorio, names, args.incluir_sinteticos)
    # Salida ASCII (escapes \uXXXX): no depende de la codificación de la consola.
    print(json.dumps(summary, indent=2))
    return 1 if summary["errores"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
