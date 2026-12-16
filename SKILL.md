---
name: kb-creator
description: >
  Builds a structured project knowledge base at knowledge-base/ (project root): a small required core, plus the other canonical and thematic .md files the project actually needs. Has dual mode: silent generation from existing source documents in docs/, or interactive iterative creation from scratch.
  Trigger: When user asks to create, build, or generate a knowledge base for a project, document a project from source documents (.txt, .docx, .pdf), or asks to "armar base de conocimiento" / "crear KB" / "documentar proyecto".
license: Apache-2.0
metadata:
  author: gentleman-programming
  version: "1.1"
---

## When to Use

- Generar una base de conocimiento estructurada y navegable para un proyecto.
- Convertir documentos monolíticos (`.txt`, `.docx`, `.pdf`, `.md` largos) en una KB temática.
- Documentar un sistema desde cero acompañando al usuario como socio estratégico.
- Actualizar una KB existente cuando entran funcionalidades nuevas o cambia el plan (variante `update`).

**Don't use when:**
- Ya existe `knowledge-base/` completa y no hay ningún cambio que registrar. Con un cambio de alcance o de plan, usá la variante `update`.
- El usuario pide UN documento específico (es una skill de KB completa, no de archivos sueltos).

---

## Operating Modes

En fundación, la fase `kb` recibe una variante confirmada. Ejecutá ese plan aunque el modo que se detectaría usando solo `docs/` sea distinto:

- `import`: usá Mode A con las fuentes confirmadas. Pueden estar fuera de `docs/`. Verificá antes que sean archivos accesibles y compatibles; informá si falta alguno y esperá a que se confirme el reemplazo.
- `interview`: usá Mode B. Preguntá por la información necesaria antes de escribir y reutilizá evidencia disponible para evitar preguntas repetidas.
- `reuse`: verificá el núcleo obligatorio, los archivos que lista el índice y el índice de `knowledge-base/` sin escribir en sus archivos. Devolvé las rutas verificadas y la metadata respaldada por la KB. Si falta metadata, el orquestador registra estas rutas y la evidencia disponible en el estado confirmado.
- `update`: actualizá una KB existente a partir de un cambio aprobado. Ver «Variante `update`».

Si hay una KB parcial, no sobrescribas los documentos existentes. Reutilizá como entrada los documentos verificados y acordá cómo completar los faltantes antes de generarlos. Si los documentos existentes pertenecen a la misma ejecución interrumpida, retomá con los pendientes del plan confirmado. Escribí solo los archivos pendientes.

En uso independiente, aplicá esta detección automática:

### Variante `update` — cambios sobre una KB existente

Se usa cuando entran funcionalidades nuevas o cambia una decisión. No regenera la KB.

1. **Impacto, sin escribir.** Leé `knowledge-base/README.md` y los archivos relacionados. Devolvé, por archivo, qué se agrega, qué se reemplaza y qué queda igual, y qué decisiones aprobadas contradice el cambio. Si el orquestador pide solo el impacto, terminá acá.
2. **Aprobación.** Escribí solo los archivos de la lista aprobada. Si aparece otro, volvé a preguntar.
3. **Vigente.** Los archivos de la KB muestran solo lo vigente. No dejes texto tachado ni «antes era».
4. **Archivo.** Copiá el texto reemplazado a `knowledge-base/archivo/<fecha>-<slug>.md`, con la ruta de origen. El índice aclara que `archivo/` no es vigente y no se lee salvo pedido. Lo reemplazado no se borra.
5. **Decisión.** Sumá en `09_decisiones_y_supuestos.md` qué cambió, por qué, qué reemplaza y **quién lo aprobó**. Si no hubo aprobación, escribí `(TBD)`.
6. **IDs.** No renumeres reglas (`RN-XX`) ni historias existentes; no reutilices los retirados.
7. **Contraste.** Buscá en los archivos vigentes los términos reemplazados y verificá que no quede ninguna contradicción. Cerrá `10_preguntas_abiertas.md` en lo que el cambio resolvió.
8. **Índice.** Si el cambio vuelve necesario un condicional o un temático, crealo. Actualizá `README.md` y, si hay estado orquestado, `state.kb.files`, sin incluir `archivo/`.

### Mode A — From existing source docs (silent)

**Trigger automático**: la carpeta `docs/` existe **y** contiene archivos fuente (`.txt`, `.docx`, `.pdf`, o `.md` distintos a un README).

**Comportamiento**: leés todas las fuentes desde `docs/`, analizás, y generás la KB canónica completa en `knowledge-base/` (raíz del proyecto) **sin hacer preguntas**. Fire-and-forget.

### Mode B — From scratch (interactive)

**Trigger automático**: la carpeta `docs/` no existe, está vacía, o solo tiene un README, **y** `knowledge-base/` no existe en raíz.
**Trigger explícito**: el usuario dice "armemos desde cero", "construyamos la KB", "no tengo documentación previa".

**Comportamiento**: actuás como **socio estratégico** — analizás contexto, detectás huecos, hacés 3-5 preguntas estratégicas, proponés enfoques con pros/contras, iterás archivo por archivo con validación.

---

## Critical Patterns

### Output location (ambos modos)
Todos los archivos de la KB van a `knowledge-base/` en la **raíz del proyecto**. **NUNCA** mezclar con `docs/` (que contiene los documentos fuente).

### Los archivos justos y necesarios

Generá los archivos que el proyecto necesita: no busques el mínimo ni rellenes para completar una lista. Los nombres de esta tabla son fijos.

**Núcleo obligatorio** (siempre): `01`, `02`, `06`, `09`, `10` y `README.md`.

**Condicionales** (`03`, `04`, `05`, `07`, `08`): crealos cuando haya contenido real para ellos. Sin roles distintos no hay `03`; sin datos persistentes no hay `04`.

| # | Archivo | Contenido |
|---|---------|-----------|
| 01 | `01_vision_y_objetivos.md` | Propósito, objetivos por actor, alcance, fuera de alcance |
| 02 | `02_descripcion_general.md` | Stack tecnológico, arquitectura general, integraciones externas |
| 03 | `03_actores_y_roles.md` | Actores del sistema, tabla RBAC, permisos, rutas públicas |
| 04 | `04_modelo_de_datos.md` | Entidades, ERD, relaciones, seed data |
| 05 | `05_reglas_de_negocio.md` | Reglas codificadas por dominio (con códigos tipo RN-XX) |
| 06 | `06_funcionalidades.md` | Historias de usuario / features organizadas por épica |
| 07 | `07_flujos_principales.md` | Flujos extremo a extremo (auth, dominio principal, etc.) |
| 08 | `08_arquitectura_propuesta.md` | Patrones, estructura de directorios, seguridad, env vars |
| 09 | `09_decisiones_y_supuestos.md` | Decisiones de diseño documentadas + supuestos inferidos |
| 10 | `10_preguntas_abiertas.md` | Inconsistencias detectadas + preguntas abiertas priorizadas |

Más un `README.md` índice en `knowledge-base/README.md`.

Ver `assets/canonical-templates.md` para la estructura interna esperada de cada archivo.

- Omití un condicional solo si **no aplica**. Si aplica pero falta información, crealo y marcá `(TBD)`; si no sabés si aplica, preguntá (o anotalo en `10` en modo silencioso).
- `README.md` lista cada archivo presente y, aparte, cada condicional omitido con su motivo, para distinguir «no aplica» de «se olvidó».
- Cuando más adelante el proyecto necesite un condicional o un temático, crealo en ese momento y sumalo al índice. No renumeres los existentes.

### Archivos temáticos: la cantidad no es fija

Los condicionales y el núcleo conservan su nombre porque `roadmap-generator` y
`agent-instruction` los reconocen. La tabla no es un techo:

- Creá **tantos archivos temáticos como el proyecto necesite** (`11_`, `12_`, …,
  nombre kebab o snake): pantallas, cada integración compleja, operación,
  referencias, etc.
- Cuando un tema no entra con su detalle en un núcleo, pasalo a un temático y
  enlazalo. No resumas hasta perder información.
- Si un archivo del núcleo obligatorio casi no tiene contenido, dejalo breve;
  no lo rellenes.
- `README.md` lista todos los archivos con su contenido.

### Nada en el aire

Si la KB nace de una conversación o de un discovery, antes de cerrar:

1. Contrastá cada decisión, requisito, respuesta y aclaración del usuario contra
   la KB.
2. Escribí un archivo de trazabilidad (`pedido → archivo → estado`) y, si hubo
   preguntas, otro con las preguntas, opciones y respuestas literales.
3. Lo que propusiste vos va marcado como **Suposición**; lo desconocido, **(TBD)**.
4. Las contradicciones (una respuesta posterior que cambia otra, una maqueta que
   no coincide con una decisión) se anotan y se indica cuál manda.
5. Copiá al proyecto las referencias que vivan en carpetas temporales.

### Mode A workflow (silent)

**Mode A → `source: "ingest"`** (see State integration below)

1. Usá las fuentes confirmadas cuando la variante es `import`. En uso independiente, enumerá `docs/*.{txt,docx,pdf,md}` (excluí README).
2. Leé todas las fuentes. Si `.active-orchestrator-state.json` existe y tiene una sección `discovery` de nivel superior (escrita por `discovery-research`, distinta de `kb.discovery`), leela también — ver `assets/state-contract.md` §5 para el mapeo exacto de qué campos pre-completa.
3. Decidí qué condicionales aplican. Para cada archivo a generar, extraé contenido relevante de las fuentes (y de `discovery`, si la leíste) y estructuralo siguiendo `assets/canonical-templates.md`.
4. Si una fuente cubre dominios extra (ej. pagos con un PSP específico), creá un archivo extra `1X_*.md`.
5. Escribí el núcleo, los condicionales que aplican, los temáticos y `README.md`, respetando la regla de reanudación para archivos verificados.
6. Cerrá con una tabla resumen: `archivo → líneas → temas cubiertos`.
7. **Si orquestado**: inferí los 6 campos `discovery` de los docs generados y ejecutá el hook de estado (ver `assets/state-contract.md` §4). Fuente: `"ingest"`.

**No hagas preguntas en este modo.** Si una fuente es ambigua, registrá la duda en `10_preguntas_abiertas.md` y seguí. Si un campo `discovery` no puede inferirse con confianza, registrá la incertidumbre en `10_preguntas_abiertas.md` — nunca inventes un valor.

### Mode B workflow (interactive)

**Mode B → `source: "interactive"`** (see State integration below)

1. Analizá contexto disponible (nombre del repo, mensaje del usuario, archivos visibles). Si `.active-orchestrator-state.json` existe y tiene una sección `discovery` de nivel superior (escrita por `discovery-research`), leela — ver `assets/state-contract.md` §5. Esto viene de una fase previa OPCIONAL de investigación de mercado, distinta de tu propio `kb.discovery`.
2. Resumí en un párrafo qué entendés del proyecto.
3. Listá las **incertidumbres principales** (3-5).
4. Proponé 2-3 enfoques iniciales con pros y contras.
5. Hacé las **3-5 preguntas estratégicas** (ver `assets/strategic-questions.md`), incluyendo las preguntas de discovery P0-sys y P0-scale que mapean a `system_type` y `scale`. Si algún campo ya salió de `discovery` (§5 del state-contract), NO lo vuelvas a preguntar de cero — mostralo como algo a confirmar en vez de pregunta abierta.
6. Esperá respuesta del usuario antes de generar archivos.
7. Después, proponé estructura inicial de la KB y validá.
8. Iterá archivo por archivo, escribiendo + pidiendo feedback.
9. **Si orquestado**: registrá los 6 campos `discovery` de las respuestas del usuario y ejecutá el hook de estado (ver `assets/state-contract.md` §4). Fuente: `"interactive"`.

### Tono según modo
- **Mode A**: eficiente, factual, sin floreos.
- **Mode B**: arquitecto senior + product manager. Cuestiona decisiones débiles. Marcá supuestos con `**Suposición:**`. Proponé alternativas. Detectá riesgos.

---

## State integration (orchestrated)

Este hook es **condicional y standalone-safe**: se ejecuta solo si `.active-orchestrator-state.json` ya existe en la raíz del proyecto (run orquestado por active-orchestrator). Si el archivo no existe, el comportamiento es idéntico al de hoy — ningún archivo de estado es creado.

**Cuándo corre**: verificá los archivos y ejecutá el hook inmediatamente después de escribir la KB en Mode A o B. En `reuse` el orquestador registra la metadata tras validar el resultado.

**Qué escribe**: solo `state.kb` — nunca toca `step`, `owner`, `roadmap`, `skills`, ni `agents`.

**Mode → source mapping**:
| Modo | `state.kb.source` |
|---|---|
| Mode A (silent, desde `docs/`) | `"ingest"` |
| Mode B (interactive, desde cero) | `"interactive"` |
Mixed runs: si el run comenzó desde `docs/` (trigger Mode A), resuelve a `"ingest"` aunque se hayan completado huecos con preguntas. El origen dominante determina `source`.

**Algoritmo completo, reglas de inferencia para Mode A y low-confidence rule**: ver [`assets/state-contract.md`](assets/state-contract.md).

---

## Code Examples

### Mode A: tabla resumen al cerrar

```markdown
## KB generada en knowledge-base/

| Archivo | Líneas | Temas cubiertos |
|---------|--------|-----------------|
| 01_vision_y_objetivos.md | 84 | Propósito, 3 actores, alcance v5.0 |
| 02_descripcion_general.md | 132 | FastAPI + React, REST, 14 endpoints |
| ...
```

### Mode B: pregunta estratégica modelo

```markdown
**Pregunta 2 de 4 — Alcance del MVP**

¿Cuál es el alcance MÍNIMO viable para considerar el sistema "lanzable"?

- (a) Solo flujo de compra (catálogo + carrito + checkout simulado).
- (b) Flujo completo con pago real integrado.
- (c) Pago + panel admin con métricas.

**Por qué importa**: define qué entra en la primera versión y qué se posterga. Una respuesta vaga acá te genera scope creep en sprint 2.
```

---

## Commands

```bash
# Instalar la skill
npx skills add https://github.com/Group-Active-IA/kb-creator

# Invocar en el agente (carga automática por contexto):
"crear base de conocimiento del proyecto"
"generar KB desde los docs"
"armemos la documentación desde cero"
```

---

## Resources

- **Templates**: ver [assets/canonical-templates.md](assets/canonical-templates.md) — estructura interna esperada de los archivos canónicos.
- **Strategic questions**: ver [assets/strategic-questions.md](assets/strategic-questions.md) — banco de preguntas para Mode B (incluye P0-sys y P0-scale para discovery orquestado).
- **State contract**: ver [assets/state-contract.md](assets/state-contract.md) — schema slice `state.kb`, algoritmo de escritura condicional, reglas de inferencia Mode A, low-confidence rule, y §5 (pre-fill opcional desde `discovery-research`).
