---
name: documentacion-ia
description: Aplica el estándar corporativo de documentación para desarrollos de IA (README, CHANGELOG, docs/01..09, docstrings, checklist de Pull Request). Úsala siempre que se hable de documentar, auditar o estandarizar un repositorio de IA — agentes, RAG, chatbots, pipelines, clasificadores, APIs con IA —, cuando se pida crear o completar README.md, CHANGELOG.md, arquitectura, integraciones, mantenimiento o seguridad, cuando se revise un PR que toca documentación, o cuando haya que decidir cómo organizar la documentación en un repositorio con varios proyectos o componentes dentro. También aplica si el usuario escribe en inglés ("document this repo", "write the README", "docs structure"): la documentación generada siempre va en español.
---

# Documentación estándar de desarrollos de IA

Estándar obligatorio de documentación para todos los desarrollos de IA. La documentación vive **dentro del repositorio**, en archivos Markdown, bajo el mismo control de versiones que el código.

**Regla principal que gobierna todo lo demás:**

> Todo desarrollo de IA debe poder ser entendido, ejecutado, mantenido y mejorado por otro desarrollador sin depender exclusivamente de su creador original.

Cuando dudes si algo debe documentarse, aplica esa regla: si un desarrollador nuevo no podría continuar el trabajo sin preguntarle al autor, falta documentación.

## Reglas de oro (no negociables)

1. **No inventes.** Todo lo que escribas debe salir del código, de la configuración, del historial de git o de una respuesta explícita del usuario. Si un dato no se puede verificar, escribe `> ⚠️ PENDIENTE: <qué falta> — responsable: <quién puede responderlo>` y sigue. Documentación inventada es peor que documentación ausente, porque nadie la vuelve a revisar.
2. **Cero secretos.** Nunca copies contraseñas, tokens, claves, cadenas de conexión con credenciales ni IPs internas sensibles a la documentación. Documenta el *nombre* de la variable y su propósito, y refleja el valor en `.env.example` con un marcador. Si encuentras un secreto ya expuesto en el repo, avísale al usuario de inmediato.
3. **Regla del enlace único.** Cada dato se documenta en exactamente un lugar; el resto enlaza. Duplicar integraciones o responsables en varios archivos garantiza que se desincronicen.
4. **No impongas una estructura que contradiga el diseño real.** Primero lee el repositorio, después decide la organización. El estándar se adapta al repo, no al revés.
5. **Escribe siempre en español**, aunque la conversación sea en inglés y aunque el código esté en inglés. Nombres de archivo exactamente como los define el estándar.

## Flujo de trabajo

### Paso 0 — Reconocer el repositorio antes de escribir nada

No generes archivos hasta entender qué hay. Recoge evidencia:

```bash
git log --oneline -15                      # actividad y convenciones
ls -la && cat README.md 2>/dev/null         # qué documentación existe ya
find . -name "*.md" -not -path "*/node_modules/*" -not -path "*/.git/*"
find . -maxdepth 3 -name "requirements*.txt" -o -maxdepth 3 -name "pyproject.toml" \
     -o -maxdepth 3 -name "package.json" -o -maxdepth 3 -name "Dockerfile" \
     -o -maxdepth 3 -name "docker-compose*.yml"
find . -name ".env.example" -o -name ".env.sample"   # NUNCA leas .env real
```

Identifica además: puntos de entrada (`main.py`, `app.py`, `worker.py`, `celery_app.py`), servicios y despliegues (unidades systemd, servicios de docker-compose, bloques de Nginx, tareas cron), y quién toca qué (`git log --format='%an' | sort | uniq -c | sort -rn`).

Con eso ya puedes responder: **¿cuántas cosas desplegables independientes viven en este repositorio?** Esa pregunta define la estructura.

### Paso 1 — Decidir la estructura

Este es el paso donde más se equivoca la gente. Clasifica el repositorio en uno de cuatro casos:

| Caso | Cuándo | Estructura |
|---|---|---|
| **A. Monoproyecto** | Una sola solución desplegable | `docs/01..09` en la raíz |
| **B. Multiproyecto entre pares** | Varias soluciones comparables e independientes | `proyectos/<nombre>/docs/01..09` para cada una + `docs/` transversal en la raíz |
| **C. Núcleo + satélites** | Un proyecto grande y varias piezas menores que orbitan a su alrededor | El núcleo lleva `docs/01..09`; cada satélite lleva README propio y sólo los documentos donde difiere |
| **D. Componente compartido** | Código reutilizado por varios proyectos | Se documenta aparte, con consumidores e interfaces declarados |

El caso C es el que suele confundirse, y un mismo repositorio puede combinar B, C y D. **Para decidir si una carpeta es proyecto independiente o componente del núcleo, aplica la prueba de independencia** de `references/decision_estructura.md`. Lee ese archivo siempre que el repositorio tenga más de un candidato a proyecto; contiene la prueba de 6 preguntas, los árboles de carpetas de cada caso y las reglas anti-duplicación entre la documentación de raíz y la de cada proyecto.

Antes de crear archivos, muéstrale al usuario la clasificación propuesta con una frase de justificación por cada proyecto detectado, y confirma. Reorganizar documentación después cuesta mucho más que acordarla antes.

### Paso 2 — Auditar la documentación existente

Nunca sobrescribas lo que ya existe: audita y completa. Presenta una matriz de brechas por proyecto:

| Criterio | Estado actual | Acción requerida | Responsable | Fecha objetivo |
|---|---|---|---|---|
| README actualizado | Parcial | Completar objetivo, responsables y ejecución | Desarrollador IA | Definir en reunión |
| Contexto funcional | No disponible | Crear documento de alcance y usuarios | Desarrollador IA + área usuaria | Definir en reunión |

Usa exactamente tres estados: `Completo`, `Parcial`, `No disponible`. Si el contenido existe pero vive fuera del repositorio (Confluence, Drive, un chat), cuenta como `No disponible` para efectos del estándar: el objetivo es que el conocimiento esté versionado junto al código.

Para repositorios ya existentes, la documentación es **progresiva**. Prioriza en este orden: (1) lo que está en producción, (2) lo de mayor impacto en el negocio, (3) lo que sólo entiende una persona. No intentes documentar todo un repositorio grande de una sola vez; entrega un proyecto completo antes de empezar el siguiente.

### Paso 3 — Generar la estructura

Usa el script en lugar de crear archivos a mano: es idempotente y nunca pisa contenido existente.

```bash
python scripts/scaffold_docs.py --caso mono   --ruta . --proyecto "asistente-comercial"
python scripts/scaffold_docs.py --caso raiz   --ruta . --repo "plataforma-ia"
python scripts/scaffold_docs.py --caso proyecto --ruta ./proyectos/clasificador --proyecto "clasificador-solicitudes"
python scripts/scaffold_docs.py --caso satelite  --ruta ./workers/transcriptor --proyecto "transcriptor" --nucleo "../../"
python scripts/scaffold_docs.py --caso compartido --ruta ./shared/llm_client --proyecto "llm-client"
```

Añade `--dry-run` para ver qué crearía. Las plantillas están en `assets/plantillas/` por si necesitas copiarlas manualmente.

### Paso 4 — Rellenar con evidencia real

Las plantillas vienen con comentarios `<!-- -->` que indican qué va en cada sección. **Bórralos conforme escribas**; un documento entregado con comentarios de plantilla equivale a no documentar.

Orden recomendado, porque cada documento alimenta al siguiente: `README` → `01_contexto_funcional` → `02_arquitectura` → `05_integraciones` → `06_componente_ia` → `03_instalacion_configuracion` → `04_uso_operacion` → `07_pruebas` → `08_mantenimiento` → `09_seguridad_riesgos` → `CHANGELOG`.

El contenido mínimo obligatorio de cada documento está en `references/contenido_minimo.md`. Léelo antes de redactar el primer documento de un proyecto y consúltalo por sección; incluye qué preguntas debe responder cada archivo y los errores típicos que hacen que un documento pase la revisión sin servir para nada.

Para el `CHANGELOG.md` — qué se registra, qué no, cómo versionar, y cómo describir cambios de modelo, prompt o umbral de confianza — usa `references/changelog.md`.

Fuentes de evidencia por documento: la arquitectura sale de los puntos de entrada, los `docker-compose`/systemd y los imports entre módulos; las integraciones salen de los clientes HTTP, cadenas de conexión y colas; el componente de IA sale de los prompts, la configuración del modelo, los umbrales y los parsers de salida; el mantenimiento sale de los logs, los reintentos y los scripts de despliegue.

### Paso 5 — Documentar el código, no sólo los archivos `.md`

Módulos, clases, funciones y métodos públicos llevan docstring con parámetros, retorno, excepciones y comportamiento esperado. Documenta reglas de negocio complejas y decisiones técnicas no evidentes; no escribas comentarios que repitan literalmente lo que ya dice el código. El ejemplo canónico en Python está en `references/contenido_minimo.md`.

### Paso 6 — Verificar antes de entregar

Recorre el criterio de aceptación documental y la checklist de Pull Request de `references/revision_y_checklists.md`. Un desarrollo no se considera listo para entrega o producción si no cumple el criterio completo. Reporta el resultado al usuario marcando explícitamente lo que quedó pendiente y por qué.

## Cuando el usuario pide otra cosa

- **"Revisa este PR"** → aplica sólo la checklist de PR de `references/revision_y_checklists.md`, comprobando que la documentación afectada por el cambio se actualizó, no todo el estándar.
- **"Actualiza el CHANGELOG"** → `references/changelog.md`; deriva las entradas de los commits desde la última versión (`git log <ultimo-tag>..HEAD --oneline`), filtrando lo que no tiene impacto real.
- **"¿Cómo organizo este repo?"** → sólo Pasos 0 y 1, con la clasificación justificada; no generes archivos hasta que el usuario confirme.
- **"Prepara la reunión / el piloto"** → `references/revision_y_checklists.md` incluye la agenda, el guion de revisión del proyecto piloto y los acuerdos esperados.

## Archivos de referencia

- `references/decision_estructura.md` — casos A/B/C/D, prueba de independencia, árboles de carpetas, reglas anti-duplicación.
- `references/contenido_minimo.md` — contenido obligatorio de README y de cada documento `01..09`, más el estándar de docstrings.
- `references/changelog.md` — secciones, plantilla, versionado y cómo registrar cambios de componentes de IA.
- `references/revision_y_checklists.md` — criterio de aceptación, checklist de PR, responsabilidades por rol, matriz de evaluación y guion del piloto.
- `assets/plantillas/` — plantillas listas para copiar.
- `scripts/scaffold_docs.py` — generador idempotente de la estructura.
