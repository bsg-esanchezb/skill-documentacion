# Contenido mínimo de cada documento

Contenido:
1. README.md
2. 01_contexto_funcional.md
3. 02_arquitectura.md
4. 03_instalacion_configuracion.md
5. 04_uso_operacion.md
6. 05_integraciones.md
7. 06_componente_ia.md
8. 07_pruebas.md
9. 08_mantenimiento.md
10. 09_seguridad_riesgos.md
11. Estándar de documentación del código

Cada sección indica el contenido obligatorio, la pregunta que el documento debe dejar respondida y el error típico que hace que pase la revisión sin servir.

---

## 1. README.md

Debe permitir comprender el proyecto rápidamente y empezar a usarlo.

- Nombre de la solución.
- Breve descripción del objetivo.
- Problema de negocio que resuelve.
- Estado actual: desarrollo, pruebas, producción, suspendido o deprecado.
- Responsable técnico.
- Equipo involucrado: IA, TI y área usuaria.
- Tecnologías principales.
- Instrucciones resumidas de instalación y ejecución.
- Enlace a los documentos detallados.
- Referencia a los sistemas o módulos integrados.

**Pregunta que responde:** ¿qué es esto, en qué estado está, a quién le pregunto y cómo lo levanto?
**Error típico:** describir la tecnología y omitir el problema de negocio y el estado actual.

---

## 2. 01_contexto_funcional.md

Explica el problema desde el punto de vista del negocio, sin tecnología.

- Situación actual o necesidad identificada.
- Objetivo de la solución.
- Proceso de negocio involucrado.
- Usuarios que utilizarán el desarrollo.
- Alcance funcional.
- Exclusiones o actividades fuera de alcance.
- Beneficio esperado.
- Reglas de negocio relevantes.
- Indicadores esperados.
- Enlace al documento de presupuesto de costos por servicios.

**Pregunta que responde:** ¿por qué existe esto y qué se espera que logre?
**Error típico:** omitir las exclusiones. El fuera de alcance es lo que evita discusiones posteriores sobre lo que la solución "debería" hacer.

---

## 3. 02_arquitectura.md

- Diagrama de arquitectura (Mermaid dentro del `.md`, o imagen versionada en el repositorio).
- Componentes principales.
- Servicios involucrados.
- Flujo general de datos.
- Fuentes de información.
- Bases de datos, almacenamiento, APIs o servicios externos.
- Dependencias técnicas relevantes.
- Ambientes existentes: desarrollo, pruebas y producción.
- Responsables por componente, cuando aplique.

**Pregunta que responde:** ¿dónde empieza y dónde termina el flujo, y qué pieza hace qué?
**Error típico:** un diagrama sin narrativa. El diagrama muestra las cajas; el texto debe explicar qué ocurre entre ellas y qué pasa cuando una falla.

---

## 4. 03_instalacion_configuracion.md

- Requisitos previos.
- Versiones requeridas de lenguajes, librerías o servicios.
- Instrucciones de instalación.
- Variables de entorno necesarias, **sin contraseñas ni secretos**.
- Archivo de configuración de ejemplo (`.env.example`).
- Procedimiento de ejecución local.
- Procedimiento de ejecución en ambiente de pruebas, si existe.
- Problemas frecuentes de instalación.

**Pregunta que responde:** ¿puede otro desarrollador levantar esto en su máquina sin ayuda?
**Error típico:** documentar la versión mayor del lenguaje pero no la exacta usada en producción, ni cómo fijarla.

---

## 5. 04_uso_operacion.md

- Flujo de uso.
- Usuarios o sistemas consumidores.
- Datos de entrada requeridos.
- Resultado esperado.
- Ejemplos de uso, con petición y respuesta reales anonimizadas.
- Criterios de una respuesta, predicción o ejecución exitosa.
- Restricciones conocidas.
- Procedimiento de operación regular.
- Ubicación o mecanismo de consulta de logs.

**Pregunta que responde:** ¿cómo se usa día a día y cómo sé que funcionó bien?
**Error típico:** no definir el criterio de éxito, con lo que nadie puede distinguir una salida degradada de una correcta.

---

## 6. 05_integraciones.md

Por **cada** sistema integrado:

- Nombre del sistema.
- Tipo de integración: API, base de datos, archivo, cola de mensajes u otro.
- Propósito de la integración.
- Datos recibidos.
- Datos enviados.
- Formato de intercambio.
- Frecuencia de ejecución, si aplica.
- Dependencias técnicas.
- Responsable de TI o equipo propietario del sistema.
- Manejo de errores y comportamiento ante indisponibilidad.

**Pregunta que responde:** si ese sistema cae o cambia su contrato, ¿qué se rompe y a quién se llama?
**Error típico:** listar los endpoints y omitir el responsable del otro lado y el comportamiento ante indisponibilidad.

---

## 7. 06_componente_ia.md

El documento diferencial del estándar. Por cada componente de IA:

- Tipo de solución: clasificación, extracción, RAG, agente, visión, predicción u otro.
- Propósito del componente de IA.
- Modelo, servicio o enfoque utilizado, **con versión**.
- Datos de entrada.
- Resultado generado, con su estructura.
- Parámetros relevantes: temperatura, umbrales, tamaño de contexto, estrategia de recuperación.
- Criterios de evaluación.
- Métricas utilizadas, si aplican.
- Limitaciones conocidas.
- Riesgos identificados: respuestas incorrectas, alucinaciones, sesgo, baja cobertura.
- Acciones de mitigación o validación.

Los prompts se referencian indicando su ubicación en el código; no los transcribas completos, porque la copia se desactualiza. Sí documenta su intención, sus variables y las reglas de validación de la salida.

**Pregunta que responde:** ¿qué hace la IA aquí, cuándo se equivoca y qué se hizo para contenerlo?
**Error típico:** declarar el modelo y saltarse limitaciones, riesgos y mitigaciones, que es justamente lo que nadie más puede reconstruir leyendo el código.

---

## 8. 07_pruebas.md

- Tipos de prueba realizados.
- Casos de prueba principales.
- Datos de prueba permitidos.
- Resultado esperado.
- Resultado obtenido.
- Criterios de aceptación.
- Pruebas de integración con TI.
- Limitaciones o casos pendientes de validación.

**Pregunta que responde:** ¿qué está verificado y qué no?
**Error típico:** ocultar lo no validado. Los casos pendientes son información valiosa para quien recibe el desarrollo.

---

## 9. 08_mantenimiento.md

- Componentes críticos.
- Dependencias principales.
- Procedimiento para revisar logs.
- Errores frecuentes, posibles causas y acciones de solución conocidas.
- Procedimiento de despliegue.
- Procedimiento de reversión.
- Procedimiento de monitoreo.
- Actividades manuales.
- Deuda técnica identificada.
- Mejoras pendientes.
- Procedimiento de envío de facturas — enlace.
- Documento de manejo de costos — enlace.

El **monitoreo** se detalla en este documento e incluye: endpoints de health check, consulta y filtrado de logs, revisión de respuestas intermedias y finales (y supervisión humana si aplica) y monitoreo de costos.

**Pregunta que responde:** son las 2 de la mañana y el servicio falla, ¿qué hago?
**Error típico:** documentar el despliegue y no la reversión.

---

## 10. 09_seguridad_riesgos.md

- Tipo de datos procesados.
- Datos sensibles o personales involucrados, si existieran.
- Accesos requeridos.
- Restricciones de uso.
- Gestión de secretos y credenciales.
- Riesgos técnicos y operativos.
- Controles implementados.
- Consideraciones de privacidad y seguridad.

**Pregunta que responde:** ¿qué datos toca esto y qué pasa si alguien accede a donde no debe?
**Error típico:** describir controles con un nivel de detalle que en sí mismo facilita vulnerarlos. Registra el control, no la forma de saltarlo.

---

## 11. Estándar de documentación del código

- Documentar módulos, clases, funciones y métodos públicos.
- Usar docstrings o el estándar equivalente del lenguaje.
- Documentar parámetros de entrada, salida, excepciones y comportamiento esperado.
- Explicar reglas de negocio complejas.
- Explicar decisiones técnicas que no sean evidentes en el código.
- Mantener nombres claros para funciones, clases, variables y archivos.
- Evitar comentarios que sólo repiten literalmente lo que ya expresa el código.
- No incluir credenciales, tokens, claves de acceso ni información sensible en comentarios.

```python
def clasificar_solicitud(texto: str, umbral_confianza: float = 0.80) -> dict:
    """
    Clasifica una solicitud interna según las categorías configuradas.

    Args:
        texto: Contenido de la solicitud enviada por el usuario.
        umbral_confianza: Valor mínimo requerido para aceptar una clasificación
            automática.

    Returns:
        Un diccionario con la categoría identificada, nivel de confianza y
        estado de clasificación.

    Raises:
        ValueError: Si el texto recibido está vacío.

    Notes:
        Si el nivel de confianza es menor al umbral configurado, la solicitud
        debe ser derivada a revisión manual.
    """
```

Lo que hace útil a este ejemplo no es el formato, sino la sección `Notes`: documenta una regla de negocio que no se deduce de la firma.
