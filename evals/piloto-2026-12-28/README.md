# Piloto del 2026-12-28

Primera comparación real con y sin el plugin 1.3.0: 4 tareas, 2 repeticiones y 16
sesiones en Claude Code 2.1.358 con `claude-sonnet-5-6` y esfuerzo `high`.

**Conclusión: no se observó ninguna mejora.** En ninguna sesión hubo delegación, así
que el piloto mide el coste de cargar el protocolo, no si delegar aporta valor.

| Tarea | Calidad sin → con | Segundos sin → con | USD sin → con |
| --- | --- | --- | --- |
| `t1-errata` | 100 → 100 | 4,7 → 4,9 | 0,047 → 0,058 |
| `t2-revision` | 100 → 100 | 18,6 → 17,2 | 0,071 → 0,082 |
| `t3-traduccion` | 100 → 93,75 | 8,7 → 13,7 | 0,048 → 0,066 |
| `t4-codigo` | 100 → 100 | 40,8 → 50,2 | 0,137 → 0,178 |

Son medias de dos repeticiones. En total, con el plugin: +27 % de coste, +18 % de
tiempo y unos 5.000 tokens más de contexto inicial. De los 8 pares, el comparador
clasifica 7 como `no_clear_benefit` y 1 como `regression` (`t3-traduccion-r1`, donde
se omitió la alteración `contraste`).

## Límites

- Las tareas resultaron demasiado fáciles: sin plugin ya se alcanzaba el 100, por lo
  que no era posible observar una mejora de calidad.
- Las tareas y los defectos se prepararon para la prueba; no son encargos reales.
- Dos repeticiones y un solo modelo principal no permiten generalizar.
- La puntuación no fue ciega: se comparó cada respuesta con las claves conociendo la
  condición. La preparación y la puntuación las hizo un asistente de IA.
- El coste es el que informa Claude Code a precio de tarifa y depende de la caché.
- `tokens` y `calls` quedan como `null` en los registros: no se consolidaron. El
  desglose de tokens por modelo está en `respuestas/`.
- `available_models` recoge solo el modelo observado; no se consultó el catálogo.

## Contenido

- `protocolo.md`: condiciones, umbrales y rúbrica, fijados antes de ejecutar.
- `registros/`: los 8 pares, en el formato de `scripts/compare_evals.py`.
- `respuestas/`: respuesta final y métricas de cada sesión, y los scripts creados en `t4`.
- `material/`: encargos, claves, archivos con defectos **introducidos a propósito** y
  pruebas ocultas. No uses esos archivos alterados como código o traducción válidos.

No se incluyen los registros completos de las sesiones.

*Elaborado con asistencia de IA; requiere revisión humana.*
