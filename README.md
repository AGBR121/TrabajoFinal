# Trabajo final IS714 · Microcréditos

Repositorio del trabajo final de **IS714 Ingeniería del Software I** de la Universidad Tecnológica de Pereira.

**Equipo:** Angel Gabriel Burbano y Juan José Gálvez.

El trabajo documenta y valida dos casos de uso de una plataforma de microcréditos: **CU01 Registrar cliente** y **CU03 Evaluar solicitud**. Incluye especificación de requerimientos, diseño GRASP, pruebas escritas antes del código, una implementación de referencia y la evidencia de su ejecución.

| Dato | Estado |
| :--- | :--- |
| Documento maestro | `trabajo_final_is714_cu01_y_cu03 V21.md` |
| Versión imprimible | `Trabajo Final IS714 - CU01 y CU03 V21.pdf` |
| Alcance | CU01 y CU03 (2 de los 4 casos de uso de la rúbrica) |
| Implementación | `entrega/microcreditos/` |
| Pruebas | 65 recolectadas: 60 pasan, 5 omitidas, 0 fallan |
| Cobertura | 99 % de líneas y ramas |
| Estado | Documento consolidado, con marcas `[VALIDAR]` abiertas; **no es una versión final, aprobada ni contractual** |

## Tabla de contenido

- [Resumen y ruta de lectura](#resumen-y-ruta-de-lectura)
- [Estructura del repositorio](#estructura-del-repositorio)
- [Documento consolidado y catálogo](#documento-consolidado-y-catálogo)
- [Código](#código)
- [Pruebas](#pruebas)
- [Demos](#demos)
- [Diagramas](#diagramas)
- [Trazabilidad](#trazabilidad)
- [Evidencia](#evidencia)
- [Ejecución](#ejecución)
- [Resultados actuales](#resultados-actuales)
- [Estado, alcance y limitaciones](#estado-alcance-y-limitaciones)
- [Cambios recientes](#cambios-recientes)

## Resumen y ruta de lectura

Si es la primera vez que se abre el repositorio, esta es la ruta recomendada:

| Si quieres… | Abre… |
| :--- | :--- |
| Leer la entrega completa | `trabajo_final_is714_cu01_y_cu03 V21.md` |
| Leer una versión imprimible | `Trabajo Final IS714 - CU01 y CU03 V21.pdf` |
| Entender los requerimientos de origen | `Catalogo Maestro Requerimientos CU.md` |
| Revisar la implementación | `entrega/microcreditos/clientes.py` y `entrega/microcreditos/evaluacion.py` |
| Revisar las pruebas congeladas | `entrega/tests/` |
| Ver la última ejecución de pytest | `entrega/evidencia/resultados_pytest.md` |
| Ver el resultado de cada CP | `entrega/evidencia/resultados_cp.md` |
| Revisar la matriz de trazabilidad | `entrega/trazabilidad/matriz.md` |
| Ejecutar una demostración | `entrega/demo/cu01.py` y `entrega/demo/cu03.py` |

## Estructura del repositorio

```text
TrabajoFinal/
├── README.md
├── trabajo_final_is714_cu01_y_cu03 V21.md       ← documento maestro consolidado
├── Trabajo Final IS714 - CU01 y CU03 V21.pdf    ← versión imprimible
├── Catalogo Maestro Requerimientos CU.md        ← catálogo de requerimientos
└── entrega/
    ├── pytest.ini                               ← configuración de pytest
    ├── microcreditos/                           ← implementación de CU01 y CU03
    ├── tests/                                   ← pruebas escritas antes del código
    ├── demo/                                    ← demostraciones ejecutables
    ├── diagramas/                               ← DSS, DSD, DCD y grafos
    ├── trazabilidad/                            ← matrices y verificación
    └── evidencia/                               ← resultados, cobertura y mutación
```

La carpeta `entrega/` es la unidad ejecutable y verificable. El documento V21 vive en la raíz para que sea el punto de entrada de la entrega escrita; el código, las pruebas y la evidencia viven juntos en `entrega/`.

## Documento consolidado y catálogo

### `trabajo_final_is714_cu01_y_cu03 V21.md`

Es la fuente maestra. Consolida la especificación, el diseño, las pruebas, la construcción y la validación en cinco secciones:

| Sección | Contenido |
| :--- | :--- |
| 1 | Especificación formal de CU01 y CU03, catálogo de requisitos, diseño GRASP, DCD y lista de chequeo del Controlador. |
| 2 | Pruebas antes de construir: particiones, suites de unidad/componente/sistema, matriz de trazabilidad y listas de chequeo. |
| 3 | Rendimiento, pruebas de usuario y prueba del camino. |
| 4 | Construcción asistida por agente: módulos de `microcreditos/` y prompts entregados al agente. |
| 5 | Validación sin modificar pruebas: entorno, resultados de pytest, pruebas omitidas y cobertura. |

`Trabajo Final IS714 - CU01 y CU03 V21.pdf` es la versión imprimible del mismo documento.

### `Catalogo Maestro Requerimientos CU.md`

Catálogo de requerimientos y matriz de trazabilidad del equipo. La V21 lo usa como referencia para los requisitos de CU01 y CU03. Incluye requerimientos y casos de uso que quedan fuera del alcance de este trabajo.

### Documentos anteriores

La V21 reemplaza a `entrega/Documento_Formal.md`, `entrega/Documento_Formal.pdf` y `entrega/LEEME.md`. Esos archivos ya no están en el árbol de trabajo, pero siguen disponibles en el historial de Git. Algunos docstrings de las pruebas citan `Documento_Formal` como fuente histórica; no son rutas activas.

## Código

### `entrega/microcreditos/`

Implementación de referencia de los dos casos de uso. No es el diseño completo de la plataforma: solo el código necesario para satisfacer los contratos que esperan las pruebas.

| Archivo | Responsabilidad |
| :--- | :--- |
| `clientes.py` | CU01: `Cliente`, `RegistroClientes`, `ValidadorIdentidad`, `Reloj` y `ControladorRegistrarCliente`. |
| `evaluacion.py` | CU03: `Solicitud`, `Evaluacion`, consultores de listas y centrales, `Notificador`, `RegistroSolicitudes` y `ControladorEvaluarSolicitud`. |
| `__init__.py` | Declaración del paquete y punto de entrada público. |

El código conserva en comentarios las marcas `[SUPUESTO · Sxx]` o `[VALIDAR con … · Vxx]` que respaldan las decisiones principales. Los servicios externos se representan mediante interfaces y se simulan en pruebas y demos; no se hacen llamadas reales a listas restrictivas, centrales de riesgo, correo ni validación de identidad.

## Pruebas

### `entrega/tests/`

Pruebas escritas **antes** del código y pensadas para no modificarse durante la construcción. Solo se simulan los servicios externos y el reloj; las clases de `microcreditos` son reales.

| Carpeta | Qué prueba | Casos de prueba |
| :--- | :--- | :--- |
| `unidad/` | Clases y operaciones aisladas. | CP01–CP05 (CU01), CP34–CP40 (CU03) |
| `particiones/` | Particiones de equivalencia y valores límite. | CP06–CP11 (CU01), CP41–CP50 (CU03) |
| `componente/` | Componente completo con su interfaz hacia afuera. | CP12–CP17 (CU01), CP51–CP60 (CU03) |
| `sistema/` | Escenario principal y extensiones a través del controlador. | CP18–CP22 (CU01), CP61–CP68 (CU03) |
| `camino/` | Caminos independientes y cobertura de ramas. | CP28–CP33 (CU01), CP75–CP76 (CU03) |

Archivos de apoyo:

- `conftest.py`: fixtures compartidas y registro de los marcadores de pytest.
- `simulados.py`: dobles de prueba de los servicios externos y del reloj. No contiene lógica de producción.

Marcadores disponibles: `-m humo`, `-m regresion` y `-m hueco`.

Los CP de **rendimiento, usuario y versión** (CP23–CP27, CP69–CP74 y CP77–CP79) no tienen archivo pytest por diseño: están planificados para la fase de validación y se describen en el documento V21.

## Demos

### `entrega/demo/`

Demos de consola que recorren el escenario principal y las extensiones de cada caso de uso, siempre a través de su controlador:

- `demo/cu01.py`: registro de cliente, documento duplicado, falta de autorización, identidad no validada y servicio caído.
- `demo/cu03.py`: aprobación, listas restrictivas, centrales sin respuesta, puntaje fuera de rango y correo caído.

Las demos simulan el reloj y los servicios externos. No requieren credenciales ni conexión a Internet.

## Diagramas

### `entrega/diagramas/`

Diagramas del diseño en formato editable y renderizado:

| Familia | Diagramas | Formatos |
| :--- | :--- | :--- |
| CU01 | `CU01_DSS`, `CU01_DSD_registrarDatos`, `CU01_DSD_autorizarDatos`, `CU01_DCD` | `.mmd`, `.png`, `.svg`; los DSS/DSD/DCD también `.drawio` |
| CU03 | `CU03_DSS`, `CU03_DSD_evaluarSolicitud`, `CU03_DCD` | `.mmd`, `.png`, `.svg`; los DSS/DSD/DCD también `.drawio` |
| Caminos | `CU01_grafo_autorizarDatos`, `CU03_grafo_decidir` | `.mmd`, `.png`, `.svg` |

Scripts de generación:

- `mmd_a_drawio.py`: convierte los `.mmd` de DSS/DSD a `.drawio`.
- `dcd.py`: genera el `.drawio` y el `.mmd` de cada DCD.

> La V21 referencia las imágenes `CU01_DCD_GRASP.drawio.png` y `CU03_DCD_GRASP.drawio.png`, que no están en el repositorio. Los DCD disponibles son `CU01_DCD.*` y `CU03_DCD.*`.

## Trazabilidad

### `entrega/trazabilidad/`

| Archivo | Para qué sirve |
| :--- | :--- |
| `matriz.md` | Matriz de trazabilidad y matriz de comprobación generadas. |
| `matriz.csv` | La misma matriz en formato CSV. |
| `verificar.py` | Comprueba IDs, trazabilidad requerimiento → caso de uso → CP, consistencia de DSD/DCD y responsables de los `[VALIDAR]`. Con `--generar` reescribe las matrices. |
| `estado_pruebas.md` | Registro histórico de la verificación contra el esqueleto (con `NotImplementedError`). No refleja el estado actual de las pruebas. |
| `chequeo_ast.py` | Revisión estática de las pruebas: aserciones, CP duplicados y uso indebido de reloj, azar o red. |

> `verificar.py` y `chequeo_ast.py` todavía buscan `entrega/Documento_Formal.md`. Como ese archivo fue reemplazado por la V21, hay que actualizar su ruta antes de volver a ejecutarlos. Mientras tanto, las matrices generadas siguen disponibles en `matriz.md` y `matriz.csv`.

Para el estado actual de cada CP se deben usar `entrega/evidencia/resultados_cp.md` y `entrega/evidencia/resultados_pytest.md`, no `estado_pruebas.md`.

## Evidencia

### `entrega/evidencia/`

Resultados reales de la construcción y de la calidad:

| Archivo o carpeta | Contenido |
| :--- | :--- |
| `resultados_pytest.md` | Ejecución completa de pytest: resumen, detalle por nivel y motivos de las omisiones. |
| `resultados_cp.md` | Resultado de cada CP contra `microcreditos`. |
| `cobertura_total.log` | Resumen de cobertura de líneas y ramas. |
| `cu01/` y `cu03/` | Logs de pytest por nivel, demos, complejidad ciclomática (`radon`) y mutación (`mutmut`). |
| `analisis_mutacion.md` | Lectura de mutantes sobrevivientes y pruebas que conviene reforzar. |
| `mutantes_manuales.py` y `mutantes_manuales.log` | Mutantes dirigidos que complementan `mutmut`. |

## Ejecución

Los comandos se ejecutan desde la carpeta `entrega/`. No hay `requirements.txt`; las dependencias se instalan según la tarea:

```bash
cd entrega

# Dependencias mínimas para las pruebas
pip install pytest

# Todas las pruebas
python -m pytest -q

# Por nivel
python -m pytest tests/unidad -q
python -m pytest tests/particiones -q
python -m pytest tests/componente -q
python -m pytest tests/sistema -q
python -m pytest tests/camino -q

# Pruebas de humo y de regresión
python -m pytest -m humo -q
python -m pytest -m regresion -q
```

`pytest.ini` agrega `entrega/` al `PYTHONPATH`, de modo que las pruebas importan `microcreditos` sin modificar los archivos de `tests/`. Si el comando `python` no existe en el entorno, use `python3`.

### Demos

```bash
cd entrega
python demo/cu01.py
python demo/cu03.py
```

### Cobertura y mutación

```bash
cd entrega

# Cobertura (requiere pytest-cov)
pip install pytest-cov
python -m pytest --cov=microcreditos --cov-branch

# Complejidad ciclomática (requiere radon)
pip install radon
radon cc microcreditos -s

# Mutantes manuales
python evidencia/mutantes_manuales.py
```

### Trazabilidad

```bash
cd entrega
python trazabilidad/verificar.py             # requiere actualizar la ruta al documento V21
python trazabilidad/verificar.py --generar   # además regenera matriz.md y matriz.csv
python trazabilidad/chequeo_ast.py           # revisión estática de las pruebas
```

### Diagramas

Para regenerar los PNG desde los `.mmd` se necesita `@mermaid-js/mermaid-cli`:

```bash
cd entrega/diagramas
for f in *.mmd; do mmdc -i "$f" -o "${f%.mmd}.png" -s 2 -b white; done
python mmd_a_drawio.py
python dcd.py
```

## Resultados actuales

La ejecución más reciente está registrada en `entrega/evidencia/resultados_pytest.md` y resumida en la sección 5 del documento V21.

**Ejecución:** 3 de diciembre de 2026, Python 3.12.3, pytest 9.2.0 y pytest-cov 7.1.0, desde `entrega/`.

| Métrica | Resultado |
| :--- | -: |
| Pruebas recolectadas | 65 (28 de CU01 y 37 de CU03) |
| Pasan | 60 |
| Fallan | 0 |
| Errores | 0 |
| Omitidas | 5 |
| Cobertura (líneas y ramas) | 99 % |

Pruebas omitidas por huecos `[VALIDAR]`:

| CP | Marca | Motivo |
| :--- | :--- | :--- |
| CP11 | V07 | Formato y obligatoriedad del número de documento sin definir. |
| CP16 | V08 | No está definido si se registra un cliente sin correo. |
| CP52 | V19 | No está definido si una respuesta tardía de centrales cambia una solicitud en revisión manual. |
| CP67 | V21 | RF03 pide notificar por correo a un cliente que no tiene correo. |
| CP68 | V22 | No está definido qué pasa al reevaluar una solicitud que ya tiene decisión. |

### Calidad complementaria

| Evidencia | Resultado |
| :--- | :--- |
| Cobertura | 99 % (200 sentencias, 2 sin cubrir; 28 ramas, 1 parcial) |
| `mutmut` CU01 | 140 mutantes: 102 muertos, 38 sobrevivientes |
| `mutmut` CU03 | 114 mutantes: 107 muertos, 7 sobrevivientes |
| Mutantes manuales | 12 mutantes: 11 muertos, 1 sobreviviente |

El detalle y la lectura de los sobrevivientes están en `entrega/evidencia/analisis_mutacion.md`.

## Estado, alcance y limitaciones

- **Alcance incompleto frente a la rúbrica:** se entregan CU01 y CU03; CU02, CU04 y Desembolsar quedan fuera de este trabajo (`V01`).
- **Marcas abiertas:** el documento conserva marcas `[VALIDAR]` de negocio, integraciones y cumplimiento. No se debe afirmar que el trabajo está «aprobado», «completo», «100 % trazable» o «contractual».
- **Documento maestro:** la V21 reemplaza a `Documento_Formal.md`, `Documento_Formal.pdf` y `LEEME.md`; esos archivos solo están en el historial de Git.
- **Estado de pruebas desactualizado:** `entrega/trazabilidad/estado_pruebas.md` describe la ejecución contra el esqueleto (con `NotImplementedError`) y no la construcción actual. Use `resultados_cp.md` y `resultados_pytest.md`.
- **Scripts de verificación:** `verificar.py` y `chequeo_ast.py` aún apuntan a `entrega/Documento_Formal.md`.
- **Diagramas:** la V21 referencia `CU01_DCD_GRASP.drawio.png` y `CU03_DCD_GRASP.drawio.png`, que no existen en `entrega/diagramas/`.
- **Pruebas no ejecutadas:** rendimiento, usuario y versión siguen planificadas en el documento; no tienen archivo pytest.
- **Pruebas congeladas:** las mejoras sugeridas por mutación no se agregaron a `tests/`; hacerlo requiere aprobación y una nueva versión de las pruebas.
- **Conclusiones:** la V21 termina en la validación y la cobertura; no incluye una sección de recomendaciones y conclusiones.

## Cambios recientes

- Se consolidó el trabajo en `trabajo_final_is714_cu01_y_cu03 V21.md` y su PDF.
- La V21 reemplazó a `entrega/Documento_Formal.md`, `entrega/Documento_Formal.pdf` y `entrega/LEEME.md`.
- Se agregó `entrega/evidencia/resultados_pytest.md` con la ejecución real de las 65 pruebas.
- Se actualizó `entrega/trazabilidad/matriz.csv`.
- Se reorganizó este README para separar lectura, código, pruebas, trazabilidad, evidencia, ejecución y limitaciones.
