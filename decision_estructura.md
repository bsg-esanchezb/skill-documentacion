# Decisión de estructura documental

Contenido:
1. Prueba de independencia
2. Caso A — Monoproyecto
3. Caso B — Multiproyecto entre pares
4. Caso C — Núcleo + satélites
5. Caso D — Componente compartido
6. Reglas anti-duplicación
7. Errores frecuentes

---

## 1. Prueba de independencia

Aplícala a **cada carpeta candidata a proyecto**. Responde sí/no:

1. ¿Se despliega o ejecuta por separado? (servicio propio, worker, contenedor, unidad systemd, cron, endpoint independiente)
2. ¿Podría liberarse una versión suya sin liberar el resto del repositorio?
3. ¿Tiene, o debería tener, un responsable técnico propio?
4. ¿Tiene dependencias o configuración propias que no comparte con el resto? (`requirements.txt`, `.env`, credenciales, base de datos)
5. ¿Resuelve un caso de negocio diferenciado, con su propia área usuaria o sistema consumidor?
6. ¿Un desarrollador nuevo podría necesitar entenderlo sin entender el resto del repositorio?

**Lectura del resultado:**

- **4 o más síes** → es un **proyecto independiente**: le corresponde su propio `README.md` y el juego completo `docs/01..09`.
- **3 síes** → zona gris. Decide con la pregunta 1 como desempate: si se despliega por separado, trátalo como proyecto; si no, como satélite. Deja registrada la decisión y su motivo en `docs/lineamientos_repositorio.md` de la raíz, para que la próxima persona no la vuelva a discutir.
- **2 o menos** → es un **componente** del proyecto principal: se documenta dentro de los documentos del núcleo (una sección en `02_arquitectura.md` y, si integra sistemas, en `05_integraciones.md`). No le crees un `docs/` propio.

Si además el código es consumido por más de un proyecto del repositorio, es un **componente compartido** (Caso D), independientemente de su puntaje.

---

## 2. Caso A — Monoproyecto

Una sola solución desplegable.

```text
/
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── docs/
│   ├── 01_contexto_funcional.md
│   ├── 02_arquitectura.md
│   ├── 03_instalacion_configuracion.md
│   ├── 04_uso_operacion.md
│   ├── 05_integraciones.md
│   ├── 06_componente_ia.md
│   ├── 07_pruebas.md
│   ├── 08_mantenimiento.md
│   └── 09_seguridad_riesgos.md
├── src/
├── tests/
├── scripts/
└── requirements.txt | pyproject.toml | package.json
```

---

## 3. Caso B — Multiproyecto entre pares

Varias soluciones comparables, cada una con su ciclo de vida.

```text
/
├── README.md                  <- propósito del repo + tabla de proyectos
├── CHANGELOG.md               <- cambios transversales del repositorio
├── CONTRIBUTING.md
├── docs/
│   ├── arquitectura_general.md
│   ├── integraciones_generales.md
│   └── lineamientos_repositorio.md
├── proyectos/
│   ├── clasificador_solicitudes/
│   │   ├── README.md
│   │   ├── CHANGELOG.md
│   │   ├── docs/01..09
│   │   ├── src/
│   │   └── tests/
│   └── asistente_procedimientos/
│       └── (misma estructura)
└── shared/
    └── componente_compartido/  <- ver Caso D
```

El `README.md` de la raíz debe incluir una tabla de proyectos con: nombre, propósito en una línea, estado (desarrollo / pruebas / producción / suspendido / deprecado), responsable técnico y enlace a su README.

Cada proyecto lleva su propio `CHANGELOG.md` cuando se versiona por separado. Si el repositorio se libera como una sola unidad, basta el CHANGELOG de la raíz, con las entradas prefijadas por proyecto: `- [clasificador] Se ajustó el umbral de confianza a 0.85.`. Decide una de las dos opciones y déjala escrita en `lineamientos_repositorio.md`; mezclarlas es lo que genera confusión.

---

## 4. Caso C — Núcleo + satélites

El caso más común en la práctica: un proyecto principal grande y varias piezas menores que sólo existen en función de él (un worker de transcripción, un script de carga, un panel interno, un webhook).

```text
/
├── README.md                  <- explica el núcleo y lista los satélites
├── CHANGELOG.md
├── docs/                      <- documentación COMPLETA del núcleo (01..09)
│   └── 01..09
├── src/                       <- código del núcleo
├── workers/
│   └── transcriptor/
│       ├── README.md          <- documentación mínima de satélite
│       └── src/
└── scripts/
    └── carga_masiva/
        └── README.md
```

**Documentación mínima de un satélite** — un único `README.md` que responda:

- Propósito, en dos líneas, y por qué existe separado del núcleo.
- Relación con el núcleo: qué le entrega, qué recibe, en qué punto del flujo entra.
- Cómo se ejecuta (comando, servicio, frecuencia si es programado).
- Entradas y salidas: formato, origen, destino.
- Configuración propia, si la tiene, y variables de entorno (nombres, nunca valores).
- Responsable técnico.
- Errores frecuentes y qué hacer ante ellos.
- Enlaces al núcleo para todo lo transversal: `Ver [arquitectura](../../docs/02_arquitectura.md)`.

**Qué NO se duplica en el satélite:** arquitectura general, integraciones del núcleo, seguridad transversal, criterios de aceptación del componente de IA. Eso vive en los `docs/` del núcleo, y el satélite enlaza.

**Cuándo un satélite se promueve a proyecto:** cuando empieza a desplegarse por separado, cuando adquiere su propia base de datos o credenciales, o cuando un segundo consumidor empieza a usarlo. En ese momento se le crea su `docs/01..09` completo y se mueve a `proyectos/`. Registra la promoción en el CHANGELOG del repositorio.

**Un repositorio puede ser mixto:** núcleo con satélites *más* uno o dos proyectos independientes *más* componentes compartidos. Es válido y esperable. Lo que no es válido es que quede ambiguo: la tabla del README de la raíz debe decir, para cada carpeta relevante, si es proyecto, satélite o componente compartido.

---

## 5. Caso D — Componente compartido

Código reutilizado por varios proyectos (un cliente de LLM, una librería de prompts, un módulo de acceso a datos). Se documenta de manera independiente porque romper su interfaz rompe a varios consumidores a la vez.

Su `README.md` debe declarar, sin excepción:

- **Propósito.**
- **Proyectos consumidores** — lista explícita y actualizada. Si añades un consumidor y no actualizas esta lista, el siguiente cambio se hará a ciegas.
- **Interfaces de uso** — funciones, clases o endpoints públicos, con firma y ejemplo mínimo.
- **Dependencias.**
- **Responsable técnico.**
- **Versiones compatibles**, cuando aplique, indicando qué consumidor está en qué versión.

Todo cambio incompatible en un componente compartido se registra en el CHANGELOG con impacto explícito sobre los consumidores.

---

## 6. Reglas anti-duplicación

La documentación de la raíz contiene **únicamente lo compartido por todo el repositorio**: arquitectura transversal, lineamientos técnicos, componentes comunes e integraciones compartidas.

Nunca documentes en archivos generales lo que pertenece a un proyecto: sus integraciones, responsables, riesgos, configuraciones y procedimientos van en los documentos de ese proyecto. Si una integración la usan dos proyectos, documéntala una vez en `docs/integraciones_generales.md` y enlázala desde el `05_integraciones.md` de cada uno, indicando el uso específico que cada proyecto hace de ella.

Prueba rápida de coherencia: cambia mentalmente un dato (una URL de API, un responsable) y cuenta cuántos archivos habría que editar. Si es más de uno, hay duplicación.

---

## 7. Errores frecuentes

- **Crear `docs/01..09` para todo lo que tenga una carpeta.** Un script de 40 líneas con nueve documentos vacíos es ruido: nadie los mantiene y desprestigian el estándar.
- **Documentar todo en la raíz "porque es más fácil de encontrar".** Al tercer proyecto nadie sabe qué párrafo corresponde a qué solución.
- **Copiar la estructura del estándar sin mirar el repositorio.** El propio estándar exige evaluar la estructura definitiva según la arquitectura existente.
- **Dejar el README de la raíz sin la tabla de proyectos.** Es el único mapa del repositorio; sin él, la organización sólo existe en la cabeza de quien la definió.
- **Documentar un satélite duplicando la arquitectura del núcleo.** Se desincroniza en la primera modificación.
