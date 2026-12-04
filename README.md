# Trabajo final IS714 · Microcréditos

Repositorio del trabajo final de **IS714 Ingeniería del Software I** (Universidad Tecnológica de Pereira).

**Equipo:** Angel Gabriel Burbano y Juan José Gálvez.

El trabajo gira alrededor de una app de microcréditos y cubre, para dos casos de uso, la especificación de requerimientos, el diseño GRASP con el patrón Controlador, el diseño de las siete pruebas antes del código y una construcción de referencia:

| Caso de uso | Alcance en este repositorio |
| :--- | :--- |
| **CU01 Registrar cliente** | Especificación, diseño, pruebas y código (`microcreditos/clientes.py`). |
| **CU03 Evaluar solicitud** | Especificación, diseño, pruebas y código (`microcreditos/evaluacion.py`). |

> **Estado:** borrador para revisión del equipo. Quedan marcas `[VALIDAR]` abiertas, por lo que el documento **no es una versión final, aprobada ni contractual**. La entrega cubre 2 de los 4 casos de uso de la rúbrica.

---

## Por dónde empezar

1. **`entrega/Documento_Formal.md`** es la fuente maestra. Si solo se va a leer un archivo, es este. Su versión impresa es `entrega/Documento_Formal.pdf`.
2. **`entrega/LEEME.md`** explica cómo leer la entrega original de las fases 1 y 2.
3. **`contexto_IS714_trabajo_final.md`** reúne el material y las reglas del curso. Es el insumo de referencia, no el entregable.
4. **`entrega/evidencia/resultados_cp.md`** muestra el resultado real de cada caso de prueba contra el código actual.

---

## Contenido del repositorio

```text
TrabajoFinal/
├── README.md                              ← este archivo
├── contexto_IS714_trabajo_final.md        ← contexto y reglas del curso (fuente de verdad)
├── prompt_trabajo_final_CU01_CU03.md      ← prompt completo usado para generar la entrega
├── Catalogo Maestro Requerimientos CU.md  ← catálogo previo del equipo (insumo con colisiones de IDs)
├── EntregableFinal.pdf                    ← PDF de entregable previo
├── EntregableProyectoFinal.pdf            ← PDF de entregable previo
└── entrega/                               ← entrega del trabajo final
    ├── Documento_Formal.md / .pdf         ← documento maestro (especificación + diseño + pruebas)
    ├── LEEME.md                           ← guía de lectura de las fases 1 y 2
    ├── pytest.ini                         ← configura el paquete microcreditos para pytest
    ├── microcreditos/                     ← código de producción de CU01 y CU03
    ├── tests/                             ← pruebas escritas antes del código
    ├── demo/                              ← demos ejecutables de ambos casos de uso
    ├── diagramas/                         ← DSS/DSD, DCD y grafos de flujo
    ├── trazabilidad/                      ← matriz, verificación y estado de los CP
    └── evidencia/                         ← logs de pruebas, cobertura, mutación y resultados
```

### Documentos de la raíz

| Archivo | Qué contiene |
| :--- | :--- |
| `contexto_IS714_trabajo_final.md` | Reglas aprendidas del curso, casos de uso, catálogo de requerimientos, notación de diagramas, los siete niveles de prueba, listas de chequeo y defectos detectados en entregas anteriores. Es el insumo que se usó para construir la entrega. |
| `prompt_trabajo_final_CU01_CU03.md` | Prompt de trabajo: rol, misión, reglas inquebrantables, entregables, estructura del documento y criterios de verificación. |
| `Catalogo Maestro Requerimientos CU.md` | Catálogo anterior del equipo. Se conserva como insumo histórico; sus IDs desde RF17 chocan con los del curso y la decisión de conciliación está en `Documento_Formal.md` §3.2. |
| `EntregableFinal.pdf`, `EntregableProyectoFinal.pdf` | PDF de entregables anteriores del proyecto. |

### `entrega/Documento_Formal.md`

Documento principal del trabajo. Está organizado así:

| Sección | Contenido |
| :--- | :--- |
| 1 | Resumen ejecutivo: hallazgos, supuestos mayores y `[VALIDAR]` que bloquean. |
| 2 | Alcance, convenciones y significado de las marcas `[VALIDAR]` y `[SUPUESTO]`. |
| 3 | Catálogo de requerimientos de CU01 y CU03, y conciliación de IDs con el Catálogo Maestro del equipo. |
| 4 | Un capítulo por caso de uso con caso de uso, diseño GRASP, las siete pruebas, fila de matriz, listas de chequeo, riesgos y marcas. |
| 5 | Matriz de trazabilidad y matriz de comprobación. |
| 6 | Prueba de versiones y criterio de entrega acordado antes de probar. |
| 7 | Registro completo de `[VALIDAR]` (V01–V38) y `[SUPUESTO]` (S01–S14). |
| 8 | Verificación y autorrevisión contra las reglas del contexto. |
| 9 | Prompts de construcción con agente (fases 3 en adelante). |
| Anexos | Evidencia del uso de IA y referencias del curso. |

### `entrega/microcreditos/`

Implementación de referencia de los dos casos de uso. No es el diseño completo del sistema: solo el código necesario para satisfacer los contratos que esperan las pruebas.

| Archivo | Responsabilidad |
| :--- | :--- |
| `clientes.py` | CU01: `Cliente`, `RegistroClientes`, `ValidadorIdentidad`, `Reloj` y `ControladorRegistrarCliente`. |
| `evaluacion.py` | CU03: `Solicitud`, `Evaluacion`, consultores de listas y centrales, `Notificador`, `RegistroSolicitudes` y `ControladorEvaluarSolicitud`. |
| `__init__.py` | Declaración del paquete. |

Cada clase y decisión conserva en comentarios la marca `[SUPUESTO · Sxx]` o `[VALIDAR con … · Vxx]` que la respalda.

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

Los CP de **rendimiento, usuario y versión** (CP23–CP27, CP69–CP74 y CP77–CP79) no tienen archivo pytest: se ejecutan en la fase de validación y están descritos en el Documento.

Etiquetas de pytest disponibles: `-m humo`, `-m regresion` y `-m hueco`.

### `entrega/demo/`

Demos de consola que recorren el escenario principal y las extensiones de cada caso de uso, siempre a través de su controlador:

- `demo/cu01.py`: registro de cliente, documento duplicado, falta de autorización, identidad no validada y servicio caído.
- `demo/cu03.py`: aprobación, listas restrictivas, centrales sin respuesta, puntaje fuera de rango y correo caído.

### `entrega/diagramas/`

Diagramas del diseño, en formato editable y renderizado:

- Por cada diagrama hay `.mmd` (fuente Mermaid), `.png` y `.svg` (renderizados); los DSS, DSD y DCD incluyen además `.drawio` editable.
- `CU01_DSS`, `CU01_DSD_registrarDatos`, `CU01_DSD_autorizarDatos` y `CU01_DCD`.
- `CU03_DSS`, `CU03_DSD_evaluarSolicitud` y `CU03_DCD`.
- `CU01_grafo_autorizarDatos` y `CU03_grafo_decidir`: grafos de flujo de la prueba del camino.
- Scripts de generación: `mmd_a_drawio.py` (convierte los `.mmd` de DSS/DSD a `.drawio`) y `dcd.py` (genera el `.drawio` y el `.mmd` de cada DCD).

### `entrega/trazabilidad/`

| Archivo | Para qué sirve |
| :--- | :--- |
| `verificar.py` | Comprueba IDs, trazabilidad requerimiento → caso de uso → CP, consistencia de DSD/DCD y responsables de los `[VALIDAR]`. Con `--generar` reescribe las matrices. |
| `matriz.md` | Matriz de trazabilidad y matriz de comprobación generadas. |
| `matriz.csv` | La misma matriz en formato CSV. |
| `estado_pruebas.md` | Relación CP → archivo::función → requerimiento → estado. |
| `chequeo_ast.py` | Revisión estática de las pruebas: aserciones, CP duplicados y uso indebido de reloj, azar o red. |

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

### Demos

```bash
cd entrega
python demo/cu01.py
python demo/cu03.py
```

### Trazabilidad

```bash
cd entrega
python trazabilidad/verificar.py             # solo verifica
python trazabilidad/verificar.py --generar   # además regenera matriz.md y matriz.csv
python trazabilidad/chequeo_ast.py           # revisión estática de las pruebas
```

Si el comando `python` no existe en el entorno, use `python3`.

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

## Estado actual y pendientes

- **Código y pruebas:** según la evidencia del 3 de diciembre de 2026, hay **60 pruebas que pasan y 5 omitidas** (CP11, CP16, CP52, CP67 y CP68), estas últimas por huecos del requerimiento. La cobertura reportada es del **99 %** de líneas y ramas en `microcreditos/`.
- **Alcance incompleto frente a la rúbrica:** se entregan CU01 y CU03; CU02, CU04 y Desembolsar quedan fuera de este trabajo (`V01`).
- **Marcas abiertas:** el registro completo está en el Documento §7. Los bloqueos principales son `V01` (alcance), `V13` (actor de CU03), `V14` (puntaje mínimo), `V02`/`V03` (qué valida RF01), `V05`/`V20` (servicios caídos), `V21` (cliente sin correo), `V33` (bitácora de RNF07) y `V35` (contratos reales de los proveedores).
- **Documento vs. código:** `Documento_Formal.md` conserva la verificación de las fases 1 y 2, cuando todavía no existía `microcreditos`. El estado posterior a la construcción está en `evidencia/` y en el Anexo A del propio documento.
- **Fases 3 a 5:** la construcción ya tiene una implementación de referencia y evidencia; la validación formal, las pruebas reales de rendimiento y usuario, y las conclusiones siguen pendientes.

No se debe afirmar que el trabajo está «aprobado», «completo», «100 % trazable» o «contractual» mientras existan marcas `[VALIDAR]` abiertas.
