# Skill: `documentacion-ia`

Skill de Claude Code que aplica el estándar corporativo de documentación para desarrollos de IA.

## Instalación

**Para un solo desarrollador** (disponible en todos sus repositorios):

```bash
cp -r documentacion-ia ~/.claude/skills/
```

**Para el equipo** (versionada junto al repositorio, recomendada para el piloto):

```bash
mkdir -p .claude/skills && cp -r documentacion-ia .claude/skills/
git add .claude/skills/documentacion-ia && git commit -m "Añadir skill de documentación de IA"
```

Verificar con `/skills` dentro de Claude Code.

## Uso

La skill se activa sola cuando la conversación toca documentación. Frases que funcionan bien:

- «Documenta este repositorio siguiendo el estándar»
- «¿Cómo organizo la documentación? Aquí hay un proyecto grande y tres scripts sueltos»
- «Audita qué documentación falta en este proyecto»
- «Actualiza el CHANGELOG con los cambios desde el último release»
- «Revisa si este PR cumple la checklist documental»

## Contenido

```
documentacion-ia/
├── SKILL.md                          Flujo de trabajo y reglas de oro
├── references/
│   ├── decision_estructura.md        Mono / multiproyecto / núcleo+satélites / compartidos
│   ├── contenido_minimo.md           Contenido obligatorio de cada documento
│   ├── changelog.md                  Estándar de CHANGELOG
│   └── revision_y_checklists.md      Aceptación, PR, roles, piloto
├── assets/plantillas/                Plantillas listas para copiar
└── scripts/scaffold_docs.py          Generador idempotente de la estructura
```

## Mantenimiento de la skill

Si el estándar cambia, el orden de edición es: `references/` primero (es donde vive el contenido normativo), plantillas después, y `SKILL.md` sólo si cambia el flujo de trabajo o los criterios de decisión.
