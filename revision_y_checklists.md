# Revisión, checklists y responsabilidades

Contenido:
1. Criterio de aceptación documental
2. Checklist de Pull Request
3. Responsabilidades por rol
4. Flujo de documentación por etapa
5. Matriz de evaluación
6. Guion de revisión del proyecto piloto

---

## 1. Criterio de aceptación documental

Un desarrollo de IA **no debe considerarse listo para entrega o producción** si no cumple, como mínimo:

```text
[ ] El repositorio cuenta con README actualizado.
[ ] El objetivo y alcance funcional están documentados.
[ ] La arquitectura está documentada.
[ ] Las integraciones con TI están documentadas.
[ ] La instalación y configuración están documentadas.
[ ] El componente de IA está documentado.
[ ] Existen pruebas y casos principales documentados.
[ ] Existe un manual básico de operación.
[ ] Existe un procedimiento básico de mantenimiento.
[ ] Existe historial de cambios.
[ ] No existen secretos ni datos sensibles expuestos en la documentación ni en el código.
[ ] Se ha identificado al responsable técnico del desarrollo.
```

Al reportar el resultado, distingue lo que falta de lo que está incompleto, e indica quién puede cerrarlo. Un criterio marcado como cumplido con un documento lleno de comentarios de plantilla no está cumplido.

---

## 2. Checklist de Pull Request

Se agrega como plantilla a cada PR relacionado con desarrollos de IA:

```md
## Checklist de documentación
- [ ] El `README.md` fue actualizado, si el objetivo, ejecución o alcance cambió.
- [ ] La arquitectura fue actualizada, si se modificaron componentes o flujos.
- [ ] La documentación de integraciones fue actualizada, si se modificó una API, base de datos, servicio o contrato.
- [ ] La configuración y las variables de entorno fueron actualizadas, si aplica.
- [ ] El componente de IA fue documentado o actualizado, si cambió el modelo, prompt, reglas, parámetros o evaluación.
- [ ] Los casos de prueba fueron creados o actualizados.
- [ ] El manual de operación y mantenimiento fue actualizado, si aplica.
- [ ] El `CHANGELOG.md` fue actualizado.
- [ ] No se incluyeron credenciales, secretos ni datos sensibles.
- [ ] El cambio fue revisado por al menos un integrante técnico distinto al autor.
```

Punto de verificación obligatorio en toda revisión:

```md
- [ ] El `CHANGELOG.md` fue actualizado si el cambio impacta funcionalidades, integraciones, configuración, comportamiento del componente de IA, operación, mantenimiento o seguridad.
```

**Al revisar un PR con esta checklist**, no verifiques que las casillas estén marcadas: verifica contra el diff que lo marcado sea cierto. Si el diff toca un prompt, un umbral o una versión de modelo, la documentación del componente de IA y el CHANGELOG deben aparecer en el mismo diff.

---

## 3. Responsabilidades por rol

| Rol | Responsabilidades principales |
|---|---|
| **Desarrollador de IA** | Crear y actualizar la documentación técnica del desarrollo. Mantener documentado el componente de IA, configuración, pruebas y mantenimiento. |
| **Revisor técnico de IA** | Verificar calidad, claridad y vigencia de la documentación durante la revisión de código. Mientras no exista un responsable designado, lo asumen las personas involucradas en los desarrollos. |
| **Equipo de TI** | Validar documentación de integraciones, contratos técnicos, ambientes y dependencias de sistemas corporativos. |
| **Responsable funcional** | Validar objetivo, alcance, reglas de negocio y criterios de aceptación funcionales. |
| **Líder técnico o coordinador** | Garantizar cumplimiento del estándar, resolver excepciones y revisar métricas de cumplimiento. |

---

## 4. Flujo de documentación por etapa

**Paso 1 — Creación del proyecto:** crear el repositorio desde la plantilla estándar; asignar responsable técnico; completar el `README.md`; documentar el contexto funcional; registrar las integraciones previstas; crear la arquitectura inicial.

**Paso 2 — Desarrollo:** documentar componentes nuevos o modificados; actualizar archivos de configuración de ejemplo; incorporar pruebas y documentar los casos principales; actualizar la arquitectura si se agregan o eliminan componentes; registrar cambios relevantes en el `CHANGELOG.md`.

**Paso 3 — Revisión de código:** verificar que la documentación se actualizó; validar que las instrucciones de ejecución siguen siendo correctas; revisar cambios en integraciones, variables de entorno o contratos de API; confirmar que no existan secretos ni datos sensibles; asegurar que los cambios tengan pruebas suficientes.

**Paso 4 — Entrega o despliegue:** completar el manual de operación; completar el procedimiento de mantenimiento y reversión; validar la documentación de integraciones; actualizar el estado del proyecto; registrar la versión liberada en el `CHANGELOG.md`.

---

## 5. Matriz de evaluación

Formato para reportar el estado documental de un proyecto. Estados: `Completo`, `Parcial`, `No disponible`.

| Criterio | Estado actual | Acción requerida | Responsable | Fecha objetivo |
|---|---|---|---|---|
| README actualizado | Parcial | Completar objetivo, responsables y ejecución | Desarrollador IA | Definir en reunión |
| Contexto funcional | No disponible | Crear documento de alcance y usuarios | Desarrollador IA + área usuaria | Definir en reunión |
| Arquitectura | Parcial | Elaborar diagrama y flujo de datos | Desarrollador IA | Definir en reunión |
| Integraciones TI | No disponible | Documentar API, entradas, salidas y responsable TI | IA + TI | Definir en reunión |
| Componente IA | Parcial | Documentar modelo, parámetros, límites y evaluación | Desarrollador IA | Definir en reunión |
| Pruebas | Parcial | Registrar casos y resultados de prueba | Desarrollador IA | Definir en reunión |
| Mantenimiento | No disponible | Crear guía de logs, errores frecuentes y reversión | IA + TI | Definir en reunión |
| Historial de cambios | No disponible | Crear `CHANGELOG.md` | Desarrollador IA | Definir en reunión |

---

## 6. Guion de revisión del proyecto piloto

La implementación empieza con **un solo desarrollo representativo**, no con todos los proyectos a la vez.

**Participantes sugeridos:** los desarrolladores de IA, el líder o responsable del área de IA, un representante técnico de TI y, de ser necesario, el responsable funcional del proyecto piloto. **Duración:** 60 a 90 minutos.

| Tiempo | Tema | Resultado esperado |
|---|---|---|
| 10 min | Presentación del problema actual | Alineamiento sobre riesgos de documentación dispersa y dependencia de personas |
| 15 min | Presentación de la estructura estándar | Validación de carpetas y documentos mínimos por repositorio |
| 20 min | Revisión de un desarrollo real como piloto | Identificación de documentación existente y brechas |
| 15 min | Validación de responsabilidades | Definir quién documenta, quién revisa y en qué momento |
| 15 min | Aprobación de la checklist de PR | Acordar el criterio mínimo de aprobación |
| 10 min | Plan de implementación | Definir responsables, repositorios prioritarios y fechas |

**Preguntas de revisión del piloto**

*Contexto y propósito:* ¿está claro qué necesidad de negocio resuelve? ¿se conoce el área usuaria y el responsable funcional? ¿el alcance está definido? ¿se conocen las limitaciones actuales?

*Arquitectura y código:* ¿existe un diagrama actualizado? ¿se entiende dónde inicia y termina el flujo? ¿se identifican los módulos principales? ¿las funciones o clases críticas tienen documentación técnica? ¿las variables de configuración están identificadas?

*IA y datos:* ¿está documentado el tipo de IA utilizado? ¿están definidas las entradas y salidas? ¿se conocen las métricas, criterios o validaciones de calidad? ¿están documentadas las limitaciones del componente de IA? ¿se sabe qué hacer si el resultado no cumple la calidad esperada?

*Integraciones y operación:* ¿se conocen los sistemas de TI integrados? ¿están documentadas entradas, salidas y responsables? ¿se sabe cómo ejecutar el proyecto? ¿dónde consultar logs? ¿existe un procedimiento para atender errores? ¿se sabe cómo desplegar o revertir una versión?

**Acuerdos esperados al cierre:** la estructura será obligatoria para nuevos desarrollos; se selecciona un proyecto piloto; los proyectos existentes se documentan de forma progresiva priorizando producción e impacto; cada PR incluye la checklist documental; todo desarrollo tiene responsable técnico identificado; la documentación se revisa como parte de la entrega técnica; se hace revisión de avance cada dos semanas durante la implementación.

**Resultado esperado del piloto:** un repositorio de referencia completamente documentado, una plantilla reutilizable, un checklist de revisión, un criterio claro de "documentación suficiente para entrega", una lista priorizada de desarrollos por documentar y lecciones aprendidas para ajustar el estándar antes de extenderlo.
