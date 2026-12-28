# Ronda de coste del 2026-12-28

Segunda comparación real, tras el [piloto](../piloto-2026-12-28/README.md): 2 tareas,
3 variantes, 2 repeticiones y 12 sesiones en Claude Code 2.1.358, con el plugin 1.3.0.
Modelo principal `claude-sonnet-5-6`, esfuerzo `high`. Las tres variantes llevaban la
instrucción «Prioriza coste».

**Conclusión: ninguna variante cumplió el criterio de ahorro fijado antes de ejecutar.**
El plugin no delegó en ninguna de sus 4 sesiones y costó algo más que no usarlo.

| Tarea | Variante | Aciertos | Segundos | USD |
| --- | --- | --- | --- | --- |
| Revisar código | Sin plugin | 16/16 | 48,7 | 0,364 |
| | Con plugin | 16/16 | 63,0 | 0,423 (+16 %) |
| | Delegación forzada | 15/16 | 158,2 | 0,146 (−60 %) |
| Interpretar actas | Sin plugin | 30/30 | 55,0 | 0,174 |
| | Con plugin | 30/30 | 51,3 | 0,188 (+8 %) |
| | Delegación forzada | 30/30 | 358,9 | 0,254 (+46 %) |

Son medias de dos repeticiones. «Delegación forzada» es una sesión sin plugin con la
orden de repartir el trabajo entre subagentes con Haiku.

- **Código:** delegar redujo mucho el coste, pero perdió 6,25 puntos de calidad y el
  margen era de 5. Omitió el mismo error (el 7) en ambas repeticiones. Además, `r1`
  añadió al JSON un campo no pedido, `codigo_ok`.
- **Actas:** delegar salió más caro. En los registros se ve que el principal volvió a
  consultar buena parte del material para comprobar las respuestas del subagente.
- **Plugin:** no se conoce la causa de que no delegara. Una hipótesis sin comprobar es
  la regla de `SKILL.md` que, con prioridad de coste, exige «precios conocidos».

## Límites

- Dos tareas preparadas para la prueba y dos repeticiones: no permiten generalizar.
- Las tareas se eligieron tras una calibración en la que Sonnet sin plugin ya acertaba
  todo. Sirven para observar ahorro, no mejoras de calidad.
- La puntuación no fue ciega. La preparación y la puntuación las hizo un asistente de IA.
- Las tres variantes de cada bloque se ejecutaron a la vez, lo que puede afectar al tiempo.
- El coste es el que informa Claude Code a precio de tarifa y depende de la caché.
- No se registró el catálogo de modelos disponibles.
- No se usa `scripts/compare_evals.py`: el protocolo fijó un criterio propio, con el
  tiempo aparte. El comparador exige que no aumente ni el tiempo ni el consumo para
  reconocer un ahorro con calidad equivalente.

## Contenido

- `protocolo.md`: variantes, criterio de ahorro y topes, fijados antes de ejecutar.
- `respuestas/`: respuesta final, coste, uso por modelo y delegaciones de cada sesión.
- `material/`: encargos, claves, actas ficticias y generadores.

Para volver a puntuar las respuestas, desde la raíz del repositorio:

```sh
python evals/coste-2026-12-28/material/puntuar.py
```

Los módulos con errores proceden de la biblioteca estándar de Python y no se copian
aquí. Con Python 3.13.18, este comando los recrea y comprueba que son idénticos:

```sh
python evals/coste-2026-12-28/material/generar_codigo.py /tmp/a-codigo
```

Contienen errores **introducidos a propósito**: no los uses como código válido. No se
incluyen los registros completos de las sesiones.

*Elaborado con asistencia de IA; requiere revisión humana.*
