# Alternancia de modelos

[![Versión en main](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnovanoticia%2Falternancia-modelos%2Fmain%2Fplugins%2Falternancia-modelos%2Fplugin.json&query=%24.version&prefix=v&label=Versi%C3%B3n%20en%20main&color=blue)](https://github.com/novanoticia/alternancia-modelos/blob/main/plugins/alternancia-modelos/plugin.json)
[![Última versión publicada](https://img.shields.io/github/v/release/novanoticia/alternancia-modelos?display_name=tag&label=%C3%9Altima%20versi%C3%B3n%20publicada&color=green)](https://github.com/novanoticia/alternancia-modelos/releases/latest)

Plugin portable para ejecutar tareas con un modelo principal y delegar subtareas
a otros modelos **cuando aportan valor y el entorno lo permite**. Basado en el
skill de Claude aportado por el autor del repositorio.

Mantiene el contexto de la conversación, comprueba las capacidades disponibles,
acota las delegaciones y revisa los resultados antes de incorporarlos. No requiere
claves API, dependencias en ejecución ni un servicio externo.

**En esta página:**
[Resultados medidos](#resultados-medidos) · [Inicio rápido](#inicio-rápido) · [Uso](#uso) · [Idiomas](#idiomas--languages--langues) · [Compatibilidad](#compatibilidad-real) · [Instalación: Claude Code](#instalación-en-claude-code) · [Codex](#instalación-en-codex) · [ChatGPT](#instalación-en-chatgpt) · [Otros clientes](#skill-independiente-y-otros-clientes) · [Objetivo](#objetivo) · [Desarrollo](#desarrollo-y-empaquetado)

## Resultados medidos

**Por ahora no se ha demostrado ninguna ventaja frente a no usar el plugin.** Con la
versión 1.3.0, en Claude Code y con Sonnet como modelo principal (diciembre de 2026):

| Prueba | Calidad con el plugin | Coste con el plugin |
| --- | --- | --- |
| [Piloto](evals/piloto-2026-12-28/README.md): 4 tareas | Igual en 3; algo peor en la traducción | +27 % en total |
| [Ronda de coste](evals/coste-2026-12-28/README.md): 2 tareas | Igual en ambas | +16 % en código; +8 % en actas |

- **No delegó en ninguna de las 12 sesiones con plugin**, ni siquiera con «prioriza coste».
- **Si buscas ahorrar, pide la delegación expresamente**; para eso no necesitas el plugin.
  Al repartir el trabajo entre subagentes con Haiku, revisar código costó un 60 % menos,
  pero tardó más del triple y omitió 1 de 16 errores. Interpretar actas costó un 46 % más.
- **Límites:** pocas tareas, dos repeticiones y encargos que Sonnet ya resolvía casi sin
  fallos. No se han probado trabajos más difíciles ni otros clientes.

*Sección elaborada con asistencia de IA; requiere revisión humana.*

## Inicio rápido

1. **Instálalo** en Claude Code (otras plataformas, más abajo):

   ```text
   /plugin marketplace add novanoticia/alternancia-modelos
   /plugin install alternancia-modelos@alternancia-modelos-marketplace
   ```

2. **Pídele una tarea**: «Usa alternancia de modelos para revisar este proyecto. Prioriza calidad».
3. **Revisa el resultado.** Si el entorno no permite delegar, la tarea se hace igual con el modelo actual.

## Uso

Después de instalarlo, pide:

> Usa alternancia de modelos para revisar este proyecto. Prioriza calidad y delega
> solo las comprobaciones que aporten valor.

También puedes indicar «prioriza coste», «prioriza rapidez» o un límite concreto
de delegaciones. Por defecto se prioriza la calidad, con un presupuesto provisional
de hasta dos llamadas a especialistas, una activa a la vez y sin delegación
recursiva. Este límite es ajustable y no se presenta como óptimo. No consume esas
llamadas si la tarea puede resolverse directamente.

## Idiomas · Languages · Langues

Por defecto nada cambia. Para conversar en otro idioma, escribe la marca en la primera línea:

| Idioma | Marca | Estado (2026-12-22) |
| --- | --- | --- |
| Español | ninguna o `idioma=es` | original |
| English | `idioma=en` | `borrador-ia` |
| Français | `idioma=fr` | `borrador-ia` |

- **English:** `/alternancia-modelos:alternancia-modelos idioma=en` followed by your task.
  Machine translation, not human-reviewed.
- **Français :** `/alternancia-modelos:alternancia-modelos idioma=fr` suivi de ta tâche.
  Traduction automatique, non révisée par une personne.

La marca afecta a la conversación, al contrato de las subtareas y al registro. El
entregable conserva el idioma y el formato que pida la tarea.

Para añadir un idioma, copia `references/i18n/en.md` del skill, tradúcelo, añade su
código al apartado «Idioma» de `SKILL.md`, a esta tabla y a `IDIOMAS` en
`tests/test_idiomas.py`. Si cambias `SKILL.md`, `contrato.md` o `registro.md`, revisa las
traducciones y actualiza su `fuente-sha256`; la prueba indica el valor esperado.

## Compatibilidad real

| Entorno | Instalación | Alternancia automática |
| --- | --- | --- |
| Claude Code | Marketplace o plugin local | Cuando la sesión admite subagentes y selección de modelo. |
| Claude/Cowork | Importación de plugin o skill, si la cuenta la ofrece | Según herramientas y permisos expuestos; no se presupone equivalencia con Code. |
| ChatGPT/Codex | Agent Plugins y marketplace del repositorio en clientes compatibles | Cuando la sesión expone delegación con selección de modelo. |
| Otros clientes Agent Skills | Carpeta del skill con sus referencias | Según las capacidades nativas del cliente. |
| Entorno sin delegación | Instrucciones del skill | Ejecuta la tarea en el modelo actual. |

El plugin no cambia el selector del modelo principal ni añade herramientas que
el cliente no tenga. Delegar al mismo modelo no se presenta como alternancia.
No garantiza el mínimo coste global ni un porcentaje de ahorro sin mediciones.

## Instalación en Claude Code

Desde Claude Code:

```text
/plugin marketplace add novanoticia/alternancia-modelos
/plugin install alternancia-modelos@alternancia-modelos-marketplace
```

Invoca `/alternancia-modelos:alternancia-modelos` seguido de tu tarea, o pide el
protocolo en lenguaje natural. Para probar una copia local desde este repositorio:

```sh
claude --plugin-dir ./plugins/alternancia-modelos
```

## Instalación en Codex

Con una versión de Codex que incluya `plugin marketplace` y `plugin add`:

```sh
codex plugin marketplace add novanoticia/alternancia-modelos
codex plugin add alternancia-modelos@alternancia-modelos-marketplace
```

Para instalar desde una copia local, sustituye `novanoticia/alternancia-modelos`
por la ruta del repositorio (o `.` si estás en su directorio).
Inicia una sesión nueva e invoca `$alternancia-modelos` o pide el protocolo por
su nombre. El catálogo está en `.agents/plugins/marketplace.json`.

## Instalación en ChatGPT

En clientes de escritorio que admitan marketplaces locales, abre la copia del
repositorio como proyecto, reinicia el cliente y busca **Alternancia de modelos**
en la fuente correspondiente del directorio de plugins. Instálalo e invócalo
desde una conversación nueva. Las rutas de importación y su disponibilidad
dependen de la cuenta y del cliente.

El paquete usa el [formato portable documentado por OpenAI](https://developers.openai.com/plugins/build/plugins).
Un repositorio público no equivale a una publicación en el directorio universal
de plugins. Si tu cliente solo acepta servidores MCP, este paquete no se instala
como un servidor: no incluye uno.

## Skill independiente y otros clientes

La carpeta `plugins/alternancia-modelos/skills/alternancia-modelos/` contiene un
skill autónomo. Copia **toda la carpeta**, incluidas sus referencias, al directorio
de skills que indique tu cliente. El ZIP de skill se genera con el comando de
empaquetado que aparece abajo y puede importarse donde se admitan ZIP de skills.

## Objetivo

> Mejorar la calidad verificable de las tareas mediante la selección y coordinación
> de los modelos disponibles, delegando solo cuando el beneficio esperado justifique
> el tiempo y consumo adicionales, dentro de los límites definidos por el usuario.

La calidad es la prioridad predeterminada; el tiempo y el consumo son límites
ajustables. El usuario puede cambiar esa prioridad. El protocolo parte del resultado
buscado y sus criterios de aceptación, decide si conviene delegar, asigna las
subtareas y verifica el resultado conjunto.

El éxito se evalúa frente al comportamiento nativo sin el plugin: mejor calidad
con un incremento aceptable de recursos, o calidad equivalente con menos recursos.
Las [primeras pruebas](#resultados-medidos) no han mostrado esa mejora. Consulta el
[objetivo y sus criterios de éxito](docs/objetivo.md).

Para registrar comparaciones, usa el [comparador local](evals/record-format.md).
Rechaza condiciones incompatibles y distingue mediciones ausentes de valores cero;
los ejemplos incluidos son sintéticos y no acreditan mejoras reales.

## Diseño

- Una única fuente del protocolo compartida por los clientes.
- Manifiesto portable más compatibilidad explícita con Claude y Codex.
- Roles resueltos durante la ejecución, sin generaciones o cuotas fijadas.
- Fallos operativos recuperables y negativas de seguridad tratados por separado.
- Registro de uso observado, sin inventar delegaciones ni modificar formatos cerrados.
- Agente especialista opcional para Claude, con modelo heredado por defecto y
  selección por invocación cuando la plataforma la permita.

Consulta [los cambios respecto al original](docs/origen.md),
[los escenarios de evaluación](evals/README.md) y
[las comprobaciones de publicación](docs/validacion.md).

## Desarrollo y empaquetado

Requiere Python 3.10 o posterior y PyYAML para validar el frontmatter; el plugin
instalado no necesita Python ni PyYAML.

```sh
python -m pip install -r requirements-dev.txt
python scripts/validate.py
python -m unittest discover -s tests -v
python scripts/build.py
python scripts/compare_evals.py evals/examples/synthetic-pair.json
```

Se generan en `dist/` dos ZIP reproducibles: el plugin completo y el skill
independiente, con un archivo `SHA256SUMS`. El plugin no incorpora los scripts de
desarrollo, los tests ni el archivo histórico del skill original.

Para comunicar una vulnerabilidad, consulta [SECURITY.md](SECURITY.md).

*La sección «Idiomas» se ha elaborado con asistencia de IA; requiere revisión humana.*

## Fuentes y alcance

- [Empaquetado de plugins de OpenAI](https://developers.openai.com/plugins/build/plugins).
- [Plugins de Claude Code](https://code.claude.com/docs/en/plugins-reference).
- [Subagentes de Claude Code](https://code.claude.com/docs/en/sub-agents).
- [Agent Skills](https://agentskills.io/specification).

La versión 1.3.0 es un protocolo de instrucciones, no un router de inferencia por
API. Usa la delegación del host y conserva una ejecución útil cuando no existe.

## Colaboradores

- **[novanoticia](https://github.com/novanoticia):** iniciativa, dirección del proyecto
  y aportación del skill original de Claude.
- **OpenAI Codex:** contribución asistida por IA a la adaptación multiplataforma,
  implementación, documentación, pruebas y preparación de la publicación.
