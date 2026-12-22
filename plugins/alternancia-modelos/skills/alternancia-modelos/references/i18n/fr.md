<!-- i18n idioma=fr fuentes=SKILL.md,contrato.md,registro.md fuente-sha256=4d96392c2d87 estado=borrador-ia -->

# Alternance de modèles : textes en français

Ajoute cet avis à la note d’exécution, ou dis-le une fois dans la conversation : **Traduction générée automatiquement, non révisée par une personne.** Ne le mets jamais dans le livrable, ni dans du JSON, du code ou tout autre format fermé.

## Textes fixes

| ID | es | fr |
|---|---|---|
| `principal` | Principal | Principal |
| `especialista` | Especialista | Spécialiste |
| `respaldo` | Respaldo | Secours |
| `calidad` | Calidad | Qualité |
| `coste` | Coste | Coût |
| `rapidez` | Rapidez | Rapidité |
| `equilibrio` | Equilibrio | Équilibre |
| `subtarea` | Subtarea | Sous-tâche |
| `rol` | Rol | Rôle |
| `solicitado` | Solicitado | Demandé |
| `efectivo` | Efectivo | Effectif |
| `motivo` | Motivo | Motif |
| `estado` | Estado | État |
| `evidencia` | Evidencia | Preuve |
| `confirmado` | confirmado | confirmé |
| `desconocido` | desconocido | inconnu |
| `c_objetivo` | OBJETIVO DE LA TAREA: | OBJECTIF DE LA TÂCHE : |
| `c_subtarea` | SUBTAREA Y CRITERIOS DE ACEPTACIÓN: | SOUS-TÂCHE ET CRITÈRES D’ACCEPTATION : |
| `c_reglas` | INSTRUCCIONES DEL USUARIO Y REGLAS APLICABLES: | INSTRUCTIONS DE L’UTILISATEUR ET RÈGLES APPLICABLES : |
| `c_contexto` | CONTEXTO Y FUENTES AUTORIZADAS: | CONTEXTE ET SOURCES AUTORISÉES : |
| `c_alcance` | ALCANCE Y ARCHIVOS ASIGNADOS (si hay edición): | PÉRIMÈTRE ET FICHIERS ATTRIBUÉS (en cas de modification) : |
| `c_acciones` | ACCIONES PERMITIDAS Y RESTRICCIONES: | ACTIONS AUTORISÉES ET RESTRICTIONS : |
| `c_presupuesto` | PRESUPUESTO Y CRITERIO DE FINALIZACIÓN: | BUDGET ET CRITÈRE DE FIN : |
| `c_no_delegar` | No delegues de nuevo. | Ne délègue pas à nouveau. |
| `c_estado` | Estado: completado, parcial, fallo operativo o restricción de seguridad/permisos. | État : terminé, partiel, échec opérationnel ou restriction de sécurité/d’autorisation. |
| `n_sin` | Sin delegación: la tarea se resolvió en el modelo actual. | Aucune délégation : la tâche a été réalisée avec le modèle actuel. |
| `n_delegado` | Se delegó la comprobación de X; el resultado se contrastó con Y. | La vérification de X a été déléguée ; le résultat a été confronté à Y. |
| `n_cuota` | El especialista devolvió un error de cuota; el principal completó X. | Le spécialiste a renvoyé une erreur de quota ; le modèle principal a terminé X. |
| `n_sin_eleccion` | El entorno no permite elegir modelos para los subagentes. | L’environnement ne permet pas de choisir les modèles des sous-agents. |

## Règles

- `SKILL.md` et ses références restent la source de chaque étape, limite et autorisation. Si ce fichier les contredit, ils prévalent.
- Si tu traduis le contrat, garde toutes ses interdictions et tout ce qu’il demande de renvoyer. En cas de doute, envoie-le en espagnol.
- N’utilise une note que si elle décrit ce qui s’est réellement passé. Un modèle demandé ne prouve pas le modèle effectif : écris « inconnu » s’il n’est pas observable.
- Comprends les priorités en français : « privilégie la qualité », « privilégie le coût », « privilégie la rapidité », « une délégation au maximum ».
- Déléguer au même modèle est une « délégation au même modèle », pas une « alternance de modèles ».
- Ne promets ni économies ni meilleure qualité sans mesures comparables : parle d’hypothèse.

---

Élaboré avec l’assistance de l’IA ; nécessite une révision humaine.
