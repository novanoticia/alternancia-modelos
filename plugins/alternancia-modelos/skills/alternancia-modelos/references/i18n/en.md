<!-- i18n idioma=en fuentes=SKILL.md,contrato.md,registro.md fuente-sha256=4d96392c2d87 estado=borrador-ia -->

# Model alternation: English texts

Add this notice to the execution note, or say it once in the conversation: **Translation machine-generated, not human-reviewed.** Never put it inside the deliverable, nor in JSON, code or any other closed format.

## Fixed texts

| ID | es | en |
|---|---|---|
| `principal` | Principal | Main |
| `especialista` | Especialista | Specialist |
| `respaldo` | Respaldo | Fallback |
| `calidad` | Calidad | Quality |
| `coste` | Coste | Cost |
| `rapidez` | Rapidez | Speed |
| `equilibrio` | Equilibrio | Balance |
| `subtarea` | Subtarea | Subtask |
| `rol` | Rol | Role |
| `solicitado` | Solicitado | Requested |
| `efectivo` | Efectivo | Effective |
| `motivo` | Motivo | Reason |
| `estado` | Estado | Status |
| `evidencia` | Evidencia | Evidence |
| `confirmado` | confirmado | confirmed |
| `desconocido` | desconocido | unknown |
| `c_objetivo` | OBJETIVO DE LA TAREA: | TASK OBJECTIVE: |
| `c_subtarea` | SUBTAREA Y CRITERIOS DE ACEPTACIÓN: | SUBTASK AND ACCEPTANCE CRITERIA: |
| `c_reglas` | INSTRUCCIONES DEL USUARIO Y REGLAS APLICABLES: | USER INSTRUCTIONS AND APPLICABLE RULES: |
| `c_contexto` | CONTEXTO Y FUENTES AUTORIZADAS: | CONTEXT AND AUTHORIZED SOURCES: |
| `c_alcance` | ALCANCE Y ARCHIVOS ASIGNADOS (si hay edición): | SCOPE AND ASSIGNED FILES (if editing): |
| `c_acciones` | ACCIONES PERMITIDAS Y RESTRICCIONES: | ALLOWED ACTIONS AND RESTRICTIONS: |
| `c_presupuesto` | PRESUPUESTO Y CRITERIO DE FINALIZACIÓN: | BUDGET AND COMPLETION CRITERION: |
| `c_no_delegar` | No delegues de nuevo. | Do not delegate again. |
| `c_estado` | Estado: completado, parcial, fallo operativo o restricción de seguridad/permisos. | Status: completed, partial, operational failure, or safety/permission restriction. |
| `n_sin` | Sin delegación: la tarea se resolvió en el modelo actual. | No delegation: the task was completed with the current model. |
| `n_delegado` | Se delegó la comprobación de X; el resultado se contrastó con Y. | The check of X was delegated; the result was verified against Y. |
| `n_cuota` | El especialista devolvió un error de cuota; el principal completó X. | The specialist returned a quota error; the main model completed X. |
| `n_sin_eleccion` | El entorno no permite elegir modelos para los subagentes. | The environment does not allow choosing models for subagents. |

## Rules

- `SKILL.md` and its references stay the source for every step, limit and permission. If this file disagrees with them, they prevail.
- When you translate the contract, keep all its prohibitions and everything it asks to return. If in doubt, send it in Spanish.
- Use a note only when it describes what actually happened. A requested model does not prove the effective model: write `unknown` when it cannot be observed.
- Understand priorities in English: “prioritize quality”, “prioritize cost”, “prioritize speed”, “at most one delegation”.
- Delegating to the same model is “delegation to the same model”, not “model alternation”.
- Do not promise savings or better quality without comparable measurements: call it a hypothesis.

---

AI-assisted; requires human review.
