# Trabajo final IS714 · Microcréditos

Repositorio del trabajo final de **IS714 Ingeniería del Software I** (Universidad Tecnológica de Pereira).

**Equipo:** Angel Gabriel Burbano y Juan José Gálvez.

El trabajo gira alrededor de una plataforma de microcréditos y documenta, para dos casos de uso, la especificación de requerimientos, el diseño GRASP, las pruebas escritas antes del código y la validación de una implementación de referencia:

| Caso de uso | Alcance en este repositorio |
| :--- | :--- |
| **CU01 Registrar cliente** | Especificación, diseño, pruebas y código (`microcreditos/clientes.py`). |
| **CU03 Evaluar solicitud** | Especificación, diseño, pruebas y código (`microcreditos/evaluacion.py`). |

> **Estado:** documento consolidado **V21**, con evidencia real de pruebas. Quedan marcas `[VALIDAR]` abiertas, por lo que el trabajo **no es una versión final, aprobada ni contractual**. La entrega cubre 2 de los 4 casos de uso de la rúbrica.

---

## Por dónde empezar

1. **`trabajo_final_is714_cu01_y_cu03 V21.md`** es el documento maestro consolidado. Si solo se va a leer un archivo, es este.
2. **`Trabajo Final IS714 - CU01 y CU03 V21.pdf`** es su versión imprimible.
3. **`entrega/evidencia/resultados_pytest.md`** contiene la ejecución completa de pytest: resumen, detalle por nivel y motivos de las omisiones.
4. **`entrega/microcreditos/`** y **`entrega/tests/`** contienen el código y las pruebas congeladas.
5. **`Catalogo Maestro Requerimientos CU.md`** es el catálogo de requerimientos usado como referencia.

---

## Cambios recientes

- Se consolidó el documento del trabajo en **`trabajo_final_is714_cu01_y_cu03 V21.md`** y su PDF **`Trabajo Final IS714 - CU01 y CU03 V21.pdf`**.
- La versión V21 reemplaza a `entrega/Documento_Formal.md`, `entrega/Documento_Formal.pdf` y `entrega/LEEME.md`, que ya no están en el árbol de trabajo. Siguen disponibles en el historial de Git.
- Se agregó **`entrega/evidencia/resultados_pytest.md`** con la ejecución real: **60 pruebas pasan, 5 se omiten, 0 fallan y 0 errores**.
- Se conservan el código de `microcreditos/`, las pruebas de `tests/`, las demos, los diagramas, la trazabilidad y los logs de evidencia.
- Se actualizó `entrega/trazabilidad/matriz.csv`.

---

## Contenido del repositorio

```text
TrabajoFinal/
├── README.md                                    ← este archivo
├── trabajo_final_is714_cu01_y_cu03 V21.md       ← documento maestro consolidado
├── Trabajo Final IS714 - CU01 y CU03 V21.pdf    ← versión PDF del documento
├── Catalogo Maestro Requerimientos CU.md        ← catálogo de requerimientos del equipo
└── entrega/                                     ← código, pruebas y evidencia
    ├── pytest.ini                               ← configura el paquete microcreditos para pytest
    ├── microcreditos/                           ← código de producción de CU01 y CU03
    ├── tests/                                   ← pruebas escritas antes del código
    ├── demo/                                    ← demos ejecutables de ambos casos de uso
    ├── diagramas/                               ← DSS/DSD, DCD y grafos de flujo
    ├── trazabilidad/                            ← matriz, verificación y estado de los CP
    └── evidencia/                               ← logs de pytest, cobertura, mutación y resultados
```

### Documento consolidado V21

El documento `trabajo_final_is714_cu01_y_cu03 V21.md` está organizado en cinco partes:

| Sección | Contenido |
| :--- | :--- |
| 1 | Especificación de CU01 y CU03, catálogo de requisitos, diseño GRASP, DCD y lista de chequeo del Controlador. |
| 2 | Pruebas antes de construir: particiones, suites de unidad/componente/sistema, matriz de trazabilidad y listas de chequeo. |
| 3 | Rendimiento, pruebas de usuario y prueba del camino. |
| 4 | Construcción asistida por agente: módulos de `microcreditos/` y prompts entregados al agente. |
| 5 | Validación sin modificar pruebas: entorno, resultados de pytest, pruebas omitidas y cobertura. |

### `Catalogo Maestro Requerimientos CU.md`

Catálogo de requerimientos y matriz de trazabilidad del equipo. La V21 lo usa como referencia para los requisitos de CU01 y CU03. Incluye requerimientos y casos de uso que quedan fuera de este alcance.

### `entrega/microcreditos/`

Implementación de referencia de los dos casos de uso. No es el diseño completo de la plataforma: solo el código necesario para satisfacer los contratos que esperan las pruebas.

| Archivo | Responsabilidad |
| :--- | :--- |
| `clientes.py` | CU01: `Cliente`, `RegistroClientes`, `ValidadorIdentidad`, `Reloj` y `ControladorRegistrarCliente`. |
| `evaluacion.py` | CU03: `Solicitud`, `Evaluacion`, consultores de listas y centrales, `Notificador`, `RegistroSolicitudes` y `ControladorEvaluarSolicitud`. |
| `__init__.py` | Declaración del paquete. |

El código conserva en comentarios las marcas `[SUPUESTO · Sxx]` o `[VALIDAR con … · Vxx]` que respaldan las decisiones principales.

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

- `conftest.py`: fixtures compartidas; los simulados representan el ambiente de pruebas de cada proveedor externo.
- `simulados.py`: dobles de prueba de los servicios externos y del reloj. No contiene lógica de producción.

Los CP de **rendimiento, usuario y versión** (CP23–CP27, CP69–CP74 y CP77–CP79) no tienen archivo pytest: se ejecutan en la fase de validación y están descritos en el documento V21.

Etiquetas de pytest disponibles: `-m humo`, `-m regresion` y `-m hueco`.

### `entrega/demo/`

Demos de consola que recorren el escenario principal y las extensiones de cada caso de uso, siempre a través de su controlador:

- `demo/cu01.py`: registro de cliente, documento duplicado, falta de autorización, identidad no validada y servicio caído.
- `demo/cu03.py`: aprobación, listas restrictivas, centrales sin respuesta, puntaje fuera de rango y correo caído.

### `entrega/diagramas/`

Diagramas del diseño en formato editable y renderizado:

- Por cada diagrama hay `.mmd` (fuente Mermaid), `.png` y `.svg` (renderizados); los DSS, DSD y DCD incluyen además `.drawio` editable.
- `CU01_DSS`, `CU01_DSD_registrarDatos`, `CU01_DSD_autorizarDatos` y `CU01_DCD`.
- `CU03_DSS`, `CU03_DSD_evaluarSolicitud` y `CU03_DCD`.
- `CU01_grafo_autorizarDatos` y `CU03_grafo_decidir`: grafos de flujo de la prueba del camino.
- Scripts de generación: `mmd_a_drawio.py` (convierte los `.mmd` de DSS/DSD a `.drawio`) y `dcd.py` (genera el `.drawio` y el `.mmd` de cada DCD).

> La V21 referencia las imágenes `CU01_DCD_GRASP.drawio.png` y `CU03_DCD_GRASP.drawio.png`, que no están en el repositorio. Los DCD disponibles son `CU01_DCD.*` y `CU03_DCD.*`.

### `entrega/trazabilidad/`

| Archivo | Para qué sirve |
| :--- | :--- |
| `verificar.py` | Comprueba IDs, trazabilidad requerimiento → caso de uso → CP, consistencia de DSD/DCD y responsables de los `[VALIDAR]`. Con `--generar` reescribe las matrices. |
| `matriz.md` | Matriz de trazabilidad y matriz de comprobación generadas. |
| `matriz.csv` | La misma matriz en formato CSV. |
| `estado_pruebas.md` | Relación CP → archivo::función → requerimiento → estado. |
| `chequeo_ast.py` | Revisión estática de las pruebas: aserciones, CP duplicados y uso indebido de reloj, azar o red. |

> `verificar.py` y `chequeo_ast.py` todavía buscan `entrega/Documento_Formal.md`. Como ese archivo fue reemplazado por la V21, hay que actualizar su ruta antes de volver a ejecutarlos. Mientras tanto, las matrices generadas siguen disponibles en `matriz.md` y `matriz.csv`.

### `entrega/evidencia/`

Resultados reales de la construcción y de la calidad:

- `resultados_pytest.md`: ejecución completa de pytest con resumen, detalle por nivel y motivos de las omisiones.
- `resultados_cp.md`: resultado de cada CP contra `microcreditos`.
- `cobertura_total.log` y `cu01/cobertura.log`, `cu03/cobertura.log`: cobertura de líneas y ramas.
- `cu01/` y `cu03/`: logs de pytest por nivel, demos, complejidad ciclomática (`radon`) y mutación (`mutmut`).
- `analisis_mutacion.md`: lectura de mutantes sobrevivientes y pruebas que conviene reforzar.
- `mutantes_manuales.py` y `mutantes_manuales.log`: mutantes dirigidos que complementan `mutmut`.

---

## Cómo ejecutar

Los comandos se ejecutan desde la carpeta `entrega/`:

```bash
cd entrega

# Dependencias mínimas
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

`pytest.ini` agrega `entrega/` al `PYTHONPATH`, de modo que las pruebas importan `microcreditos` sin modificar los archivos de `tests/`.

Si el comando `python` no existe en el entorno, use `python3`.

### Demos

```bash
cd entrega
python demo/cu01.py
python demo/cu03.py
```

### Trazabilidad

```bash
cd entrega
python trazabilidad/verificar.py             # requiere actualizar la ruta al documento V21
python trazabilidad/verificar.py --generar   # además regenera matriz.md y matriz.csv
python trazabilidad/chequeo_ast.py           # revisión estática de las pruebas
```

### Evidencia de calidad

```bash
cd entrega

# Cobertura (requiere pytest-cov)
python -m pytest --cov=microcreditos --cov-branch

# Complejidad ciclomática (requiere radon)
radon cc microcreditos -s

# Mutantes manuales
python evidencia/mutantes_manuales.py
```

### Diagramas

Para regenerar los PNG desde los `.mmd` se necesita `@mermaid-js/mermaid-cli`:

```bash
cd entrega/diagramas
for f in *.mmd; do mmdc -i "$f" -o "${f%.mmd}.png" -s 2 -b white; done
python mmd_a_drawio.py
python dcd.py
```

---

## Resultados de pytest

La ejecución más reciente está registrada en `entrega/evidencia/resultados_pytest.md` y resumida en la sección 5 del documento V21.

| Métrica | Resultado |
| :--- | -: |
| Pruebas recolectadas | 65 |
| Pasan | 60 |
| Fallan | 0 |
| Errores | 0 |
| Omitidas | 5 |
| Cobertura (líneas y ramas) | 99 % |

Pruebas omitidas por huecos `[VALIDAR]`: CP11 (V07), CP16 (V08), CP52 (V19), CP67 (V21) y CP68 (V22).

---

## Estado actual y pendientes

- **Documento:** la V21 consolida especificación, diseño, pruebas, construcción y validación con evidencia real.
- **Código y pruebas:** hay **60 pruebas que pasan y 5 omitidas** sobre el código actual de `microcreditos/`. No hay fallos ni errores en pytest.
- **Alcance incompleto frente a la rúbrica:** se entregan CU01 y CU03; CU02, CU04 y Desembolsar quedan fuera de este trabajo (`V01`).
- **Marcas abiertas:** el documento conserva marcas `[VALIDAR]` de negocio, integraciones y cumplimiento. No se debe afirmar que el trabajo está «aprobado», «completo», «100 % trazable» o «contractual».
- **Verificación pendiente de actualizar:** `trazabilidad/verificar.py` y `trazabilidad/chequeo_ast.py` aún apuntan a `entrega/Documento_Formal.md`.
- **Diagramas pendientes:** la V21 referencia `CU01_DCD_GRASP.drawio.png` y `CU03_DCD_GRASP.drawio.png`, que no existen en `entrega/diagramas/`.
- **Pruebas no ejecutadas:** rendimiento, usuario y versión siguen planificadas en el documento; no tienen archivo pytest.
- **Conclusiones:** la V21 termina en la validación y la cobertura; no incluye una sección de recomendaciones y conclusiones.
