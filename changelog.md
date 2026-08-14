# CHANGELOG.md — estándar

Obligatorio en cada repositorio. Registra, de forma resumida y ordenada, los cambios relevantes: **qué cambió, en qué versión, cuándo se incorporó y qué impacto tiene** para usuarios, sistemas integrados o equipos de mantenimiento.

Se actualiza **como parte del Pull Request** que incluye el cambio técnico, no después.

## Secciones

- **Añadido** — nuevas funcionalidades, capacidades, integraciones, componentes o mejoras que no existían.
- **Cambiado** — modificaciones a comportamientos existentes, configuraciones, flujos, interfaces o reglas de negocio.
- **Deprecado** — funcionalidades, endpoints, configuraciones o componentes que siguen disponibles temporalmente pero serán retirados o reemplazados.
- **Eliminado** — lo retirado definitivamente.
- **Corregido** — errores, fallos de lógica, defectos de integración, problemas de rendimiento o incidencias solucionadas.
- **Seguridad** — cambios en credenciales, accesos, permisos, protección de datos, vulnerabilidades o controles.

## Plantilla

```md
# Historial de cambios

Todos los cambios relevantes de este repositorio se documentarán en este archivo.

## [Sin publicar]
### Añadido
-
### Cambiado
-
### Deprecado
-
### Eliminado
-
### Corregido
-
### Seguridad
-

## [1.0.0] - AAAA-MM-DD
### Añadido
- Versión inicial del servicio de clasificación de solicitudes internas.
- Integración con el sistema de gestión de solicitudes.
### Cambiado
- No aplica.
### Deprecado
- No aplica.
### Eliminado
- No aplica.
### Corregido
- No aplica.
### Seguridad
- Se incorporó la configuración de variables de entorno para evitar exponer
  credenciales en el código fuente.
```

## Ejemplo de actualización posterior

```md
## [1.1.0] - AAAA-MM-DD
### Añadido
- Se incorporó una nueva categoría para solicitudes relacionadas con soporte de
  infraestructura.
- Se añadieron pruebas automatizadas para solicitudes con baja confianza de
  clasificación.
### Cambiado
- Se actualizó el umbral mínimo de confianza requerido para aceptar una
  clasificación automática.
- Se modificó la estructura de respuesta del servicio para incluir el
  identificador de trazabilidad.
### Deprecado
- Se marcó como obsoleto el parámetro `categoria_manual`. Será retirado en una
  versión posterior.
### Eliminado
- Se eliminó la configuración anterior utilizada para la clasificación basada
  únicamente en palabras clave.
### Corregido
- Se corrigió el manejo de solicitudes vacías recibidas desde el sistema
  integrado.
- Se corrigió la generación duplicada de registros de auditoría.
### Seguridad
- Se restringió el acceso al endpoint de administración a usuarios con permisos
  autorizados.
```

## Reglas de mantenimiento

- Registrar únicamente cambios relevantes para usuarios, mantenedores, integraciones, operación, seguridad o arquitectura.
- Evitar cambios menores sin impacto: formato, renombrados internos sin efecto funcional, modificaciones temporales.
- Mantener una sección `[Sin publicar]` para lo aún no desplegado.
- Crear una nueva versión al realizar una entrega formal, liberación o despliegue relevante.
- Fechas en formato `AAAA-MM-DD`.
- Versiones en orden descendente: la más reciente primero.
- Indicar claramente si un cambio afecta integraciones, requiere ajustes de configuración o puede generar incompatibilidades.
- Los cambios de seguridad se registran **sin exponer detalles que comprometan la protección del sistema**: qué se corrigió y su impacto, no cómo se explotaba.

## Cambios en componentes de IA

Cuando cambia el comportamiento de un componente de IA, el registro debe ser comprensible para quien no escribió el código. Registrar:

- Ajuste de modelo o de versión de modelo.
- Cambio de prompt, reglas de validación o parámetros relevantes.
- Modificación de umbral de confianza.
- Cambio de fuente de datos o de estrategia de recuperación documental.
- Actualización de métricas o criterios de aceptación.

Estos cambios son los más difíciles de detectar leyendo un diff: un ajuste de una línea en un prompt puede alterar por completo la calidad de las salidas. Describe el efecto esperado, no sólo la modificación.

**Débil:** `- Se actualizó el prompt del clasificador.`
**Correcto:** `- Se actualizó el prompt del clasificador para exigir cita textual del documento fuente. Reduce respuestas sin respaldo documental; aumenta la longitud media de respuesta y el consumo de tokens.`

## Redactar el CHANGELOG a partir de git

Cuando el usuario pide reconstruir o actualizar el historial:

```bash
git log $(git describe --tags --abbrev=0)..HEAD --oneline    # desde el último tag
git log --since="2026-01-01" --oneline                        # desde una fecha
```

Los commits son la materia prima, no el resultado: agrupa por impacto, descarta lo irrelevante, traduce el lenguaje técnico a impacto observable y clasifica en las seis secciones. Un CHANGELOG que replica los commits uno a uno no aporta nada que `git log` no dé ya.

## Repositorios con varios proyectos

Dos opciones válidas; elige una y documéntala en `docs/lineamientos_repositorio.md`:

- **Un CHANGELOG por proyecto** — cuando cada proyecto se libera por separado. La raíz mantiene el suyo sólo para cambios transversales.
- **Un CHANGELOG único en la raíz** — cuando el repositorio se libera como unidad. Cada entrada se prefija con el proyecto: `- [clasificador] Se ajustó el umbral de confianza a 0.85.`
