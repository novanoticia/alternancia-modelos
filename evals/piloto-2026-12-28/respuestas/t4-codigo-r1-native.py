#!/usr/bin/env python3
"""Summarize the native/plugin pair records of one directory; never call a model."""

import argparse
import json
import os
import sys

# Find compare_evals.py next to this script, whatever the working directory is.
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))

from compare_evals import compare, unique_object  # noqa: E402

STATUSES = ("observed_benefit", "regression", "no_clear_benefit", "inconclusive")


def empty_counts():
    return dict.fromkeys(STATUSES, 0)


def load(path):
    # Opening a FIFO or a device could block forever.
    if not os.path.isfile(path):
        raise OSError("Not a readable regular file")
    with open(path, encoding="utf-8") as handle:
        return json.load(handle, object_pairs_hook=unique_object)


def summarize(directory, include_synthetic=False):
    total, excluded = 0, 0
    by_status, by_task, errors = empty_counts(), {}, []
    first_seen = {}
    for name in sorted(os.listdir(directory)):
        path = os.path.join(directory, name)
        if not name.endswith(".json") or os.path.isdir(path):
            continue
        try:
            data = load(path)
            result = compare(data)  # Validates, so invalid synthetic records are errors.
            if data["synthetic"] and not include_synthetic:
                excluded += 1
                continue
            key = (data["experiment_id"], data["task_id"], data["pair_id"])
            if key in first_seen:
                raise ValueError(f"Duplicate experiment_id, task_id and pair_id; already counted in {first_seen[key]}")
        except (OSError, ValueError, TypeError, OverflowError, RecursionError) as error:
            errors.append({"archivo": name, "error": str(error)})
            continue
        first_seen[key] = name
        total += 1
        by_status[result["status"]] += 1
        by_task.setdefault(data["task_id"], empty_counts())[result["status"]] += 1
    return {"total": total, "por_estado": by_status, "por_tarea": by_task,
            "sinteticos_excluidos": excluded, "errores": errors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directorio", metavar="DIRECTORIO", help="directory with *.json records (not recursive)")
    parser.add_argument("--incluir-sinteticos", action="store_true", help="also count records with synthetic true")
    args = parser.parse_args()
    if not os.path.isdir(args.directorio):
        print(f"No existe o no es un directorio: {args.directorio}", file=sys.stderr)
        return 2
    try:
        summary = summarize(args.directorio, args.incluir_sinteticos)
    except OSError as error:
        print(f"No se puede leer el directorio: {error}", file=sys.stderr)
        return 2
    # ASCII escapes keep the output printable under any locale, even with lone surrogates.
    print(json.dumps(summary, indent=2))
    return 1 if summary["errores"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
