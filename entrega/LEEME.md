# LÉEME · Entrega de las fases 1 y 2 (CU01 Registrar cliente y CU03 Evaluar solicitud)

Borrador para revisión del equipo. Tiene `[VALIDAR]` abiertos: no es una versión final.

## Cómo leer

1. `Documento_Formal.md` es la fuente maestra (`Documento_Formal.pdf` es la misma versión impresa). Empiece por la sección 1 (resumen ejecutivo) y la sección 7 (registro de `[VALIDAR]` y `[SUPUESTO]`).
2. Cada caso de uso tiene un capítulo con siete partes: A caso de uso · B diseño GRASP · C las siete pruebas · D fila de la matriz · E listas de chequeo · F huecos · G marcas.
3. `diagramas/`: por cada diagrama hay un `.mmd` (fuente), un `.png` y un `.svg` (renderizados) y un `.drawio` (editable).
   - `mmd_a_drawio.py` genera los `.drawio` de los DSS y DSD a partir de los `.mmd`.
   - `dcd.py` genera desde una sola especificación el `.drawio` (con la notación del curso) y el `.mmd` de cada DCD.
   - Los `*_grafo_*` son los grafos de flujo de la prueba del camino.
4. `tests/`: las pruebas, escritas antes del código.
   - `simulados.py` tiene los únicos simulados: los servicios externos y el reloj.
   - `conftest.py` tiene las fixtures.
5. `trazabilidad/`: `matriz.md` y `matriz.csv` (generadas) y `verificar.py`.

## Cómo ejecutar

```bash
cd entrega
pip install pytest                        # pytest 9 o superior
python -m py_compile tests/*.py tests/*/*.py
cd tests && python -m pytest -q           # hoy: 65 en rojo por ModuleNotFoundError (no hay código)
cd .. && python trazabilidad/verificar.py --generar
# diagramas (requiere @mermaid-js/mermaid-cli):
cd diagramas && for f in *.mmd; do mmdc -i "$f" -o "${f%.mmd}.png" -s 2 -b white; done
python mmd_a_drawio.py && python dcd.py
```

Para la fase 3, el paquete `microcreditos` (módulos `clientes` y `evaluacion`) debe cumplir los contratos de las secciones 4.1.B.7 y 4.2.B.7. Hay que agregar `microcreditos` al `PYTHONPATH` o instalarlo. **Las pruebas de `tests/` no se modifican.** Haga un commit de `tests/` antes de empezar; la condición 6 de la sección 6.4 lo comprueba con `git diff`.

Marcas de pytest: `-m humo` (CP18 y CP61), `-m regresion` (pruebas del sistema) y `-m hueco` (pruebas que fallan a propósito hasta que el interesado responda).

## `[VALIDAR]` que bloquean la construcción

| ID | Qué falta | Con quién |
| :-- | :--- | :--- |
| V01 | Entregar 2 casos de uso en vez de los 4 de la rúbrica | Docente |
| V13 | Actor principal de CU03 y caso de uso de la revisión manual | Docente |
| V14 | Puntaje mínimo de aprobación y el borde | Gerencia de riesgo |
| V02, V03 | Qué valida RF01 en CU01 y con qué evidencia | Oficial de cumplimiento |
| V05, V20 | Qué hacer si el servicio de validación o el de listas no responden | Oficial de cumplimiento |
| V21 | Cliente sin correo frente a RF03 | Gerencia comercial |
| V33 | Bitácora de consultas de RNF07 | Oficial de cumplimiento y TI |
| V35 | Contratos reales y ambientes de pruebas de los proveedores | TI |

La lista completa (V01–V38 y S01–S14) está en la sección 7 del documento.

## Prompt utilizado

```text
[ROL]
Actúa como ingeniero de software sénior y revisor de calidad. Preparas las fases 1 y 2 del trabajo final de IS714 (Ingeniería del Software I, UTP) para Angel Gabriel Burbano y Juan José Gálvez. Español de Colombia, tono formal, sin adornos.

[MISIÓN]
Solo para CU01 (Crear solicitud) y CU03 (Desembolsar), construye un documento formal con: (1) diseño con el patrón Controlador y los otros cuatro GRASP que lo rodean (Experto, Creador, Bajo acoplamiento, Alta cohesión), con sus diagramas (DSD y DCD); (2) tablas de comprobación; (3) las siete pruebas de cada caso de uso, escritas antes de cualquier código.
Fuente de verdad: `contexto_IS714_trabajo_final.md`, léelo completo primero. Su sección 1 (reglas aprendidas) es obligatoria.
Dentro: fase 1 (especificación y diseño GRASP), fase 2 (diseño de pruebas con pytest escrito antes del código), matriz de trazabilidad y evidencia de uso de IA.
Fuera: CU02, CU04, la implementación, la construcción con agente y las fases 3 a 5. No escribas código de producción; define en el diseño los nombres de clases y métodos.

[INTERPRETACIONES (decláralas en una línea al inicio de tu respuesta)]
- Las 7 pruebas = unidad, particiones y valores límite, componentes, sistema, rendimiento, usuario, camino. La matriz de trazabilidad y la prueba de versiones van aparte.
- Tablas de comprobación = (a) las listas de chequeo oficiales (contexto 6.4 y 7.2) y (b) una matriz RF/RNF ↔ caso de uso ↔ CP ↔ diagrama.

[ANTES DE CONSTRUIR]
Pregunta solo lo que bloquea (máximo 5, numeradas, cada una con tu opción por defecto). Probables bloqueos: el texto de CU03 (no está en los insumos), la reconciliación de IDs (contexto 4.2) y la herramienta de renderizado de diagramas. Si no bloquea, asume y marca [SUPUESTO]. Luego escribe un plan de máximo 15 líneas y ejecútalo sin pedir permiso en cada paso.

[ORDEN DE TRABAJO]
Guarda cada archivo al terminarlo, en este orden:
1. Catálogo de requerimientos y tabla de conciliación de IDs.
2. CU01: capítulo A–B (caso de uso y diseño GRASP con diagramas).
3. CU01: pruebas, `tests/` y capítulos C–G.
4. CU03: lo mismo que 2 y 3.
5. Matrices, prueba de versiones, registro de [VALIDAR]/[SUPUESTO], anexos y `LEEME.md`.
6. Verificación.
Si te quedas sin espacio, detente en un límite limpio y lista lo pendiente. No recortes calidad, no resumas para caber y no finjas completitud.

[REGLAS INQUEBRANTABLES]
1. No inventes normas, cifras, hechos de campo ni requerimientos. Todo dato que no salga de un insumo lleva [VALIDAR con X] (X = quién lo confirma) o [SUPUESTO]. Si propones una cifra para hacer medible un RNF, dilo y márcala [VALIDAR].
2. El oráculo sale del requerimiento, nunca de lo que haría el código. Escribe la salida esperada antes y cita el requerimiento.
3. Numeración: cada prefijo con su propio consecutivo, en orden de aparición en el caso de uso; no reutilices un ID del catálogo del curso para otra cosa. Los casos de prueba usan `CP` + número sin guion (CP01…), en orden de aparición en el documento.
4. IDs: la base es el catálogo del curso (contexto 4.1). Los nuevos empiezan en RF22 y RNF10. Entrega una tabla de conciliación (ID del curso, ID del Catálogo del equipo, ID final) y no mezcles dos numeraciones.
5. Casos de uso: estilo esencial y de caja negra; actor explícito en cada paso; sin botones ni pantallas; actor principal = quien usa el sistema; un componente interno no es actor; lo que ocurre otro día es otro caso de uso (EBP); sin extensiones ni mensajes que ningún paso respalde; una extensión no repite el flujo principal.
6. Los RF no mencionan pantallas, botones ni tecnología.
7. Listas de chequeo: usa las preguntas exactas del contexto y cita el elemento del modelo que sostiene cada respuesta. Si algo no cumple, escribe «No cumple» y la corrección. Un documento con todo «Sí» y sin evidencia será rechazado.
8. Los diagramas reflejan los requerimientos declarados: cada transición, mensaje o estado de una tabla está en el diagrama, y al revés. Los nombres son idénticos en diagramas, tablas, pruebas y matriz.
9. No afirmes «100 % trazable», «cero datos inventados», «aprobado», «definitivo» ni «contractual» si quedan [VALIDAR] abiertos.
10. No mezcles presupuesto, infraestructura ni referencias académicas («talleres», «sesiones», «docente evaluador») en las tablas de requerimientos. Las referencias al curso van en el Anexo B.

[ENTREGABLES]
entrega/
├── Documento_Formal.md (fuente maestra; también .pdf si puedes)
├── diagramas/ {CU}_DSD_{operacion}.drawio|.mmd y {CU}_DCD.drawio|.mmd, cada uno con .png|.svg
├── tests/ conftest.py y unidad/ particiones/ componente/ sistema/ camino/ (rendimiento y usuario van en el Documento; script opcional)
├── trazabilidad/ matriz.md, matriz.csv, verificar.py
└── LEEME.md (cómo leer, cómo ejecutar, lista de [VALIDAR])
Diagramas: preferido draw.io con PNG/SVG exportado. Si usas Mermaid, dilo y lista sus limitaciones frente a la notación del curso (contexto 6.3). Si no puedes renderizar, entrega el fuente y escribe «no renderizado»; no finjas imágenes. Los números de mensaje van en el texto del mensaje, no en comentarios.

[ESTRUCTURA DEL DOCUMENTO]
1 Resumen ejecutivo (hallazgos, supuestos mayores, [VALIDAR] que bloquean) · 2 Alcance, convenciones y marcas · 3 Catálogo de requerimientos de CU01 y CU03 (ID, enunciado, categoría SWEBOK v4.0, fuente, prioridad MoSCoW, estabilidad, criterio de verificación; conciliación de IDs; cada RNF con métrica + umbral + condición) · 4 Un capítulo por caso de uso (A–G) · 5 Matriz de trazabilidad y matriz de comprobación · 6 Prueba de versiones (un escenario creíble por caso de uso y el criterio de entrega acordado antes de probar) · 7 Registro de [VALIDAR] y [SUPUESTO] (ID, qué falta, con quién, qué cambia si la respuesta es otra) · Anexo A Evidencia del uso de IA (qué generó el agente, qué revisó una persona, qué se corrigió, qué sigue pendiente) · Anexo B Referencias del curso.

Capítulo por caso de uso:
A. Caso de uso. CU01: el del contexto 2.2. CU03: deriva lo mínimo (Solicitud aprobada → Crédito → Cuotas) y marca todo lo demás [SUPUESTO] o [VALIDAR con tesorería]; no inventes reglas.
B. Diseño GRASP: operaciones del sistema del DSS (nombre, parámetros, respuesta); tipo de controlador (de caso de uso o fachada), justificado y con nombre; tabla operación → controlador → colaboradores → patrón; DSD por operación (numeración 1, 1.1, 1.1.1; `create(...)` a la altura del objeto creado; respuestas punteadas; frontera de la interfaz fuera del controlador); DCD (atributos vacíos en el controlador, roles en cursiva, dependencias con flecha abierta, cardinalidades fuera de la clase, sin signos de visibilidad); lista de chequeo del Controlador (6 preguntas del contexto 6.4) con evidencia y las incoherencias de 6.5 resueltas o marcadas; huecos hallados como requerimiento nuevo con fuente, paso y [VALIDAR].
C. Las siete pruebas, cada una con su tabla y su lista de chequeo. D. Fila de la matriz. E. Listas de chequeo diligenciadas con evidencia. F. Riesgos y huecos que ningún requerimiento cubre. G. [VALIDAR] y [SUPUESTO] del caso de uso.

[LAS SIETE PRUEBAS (mínimo por caso de uso)]
1 Unidad (`tests/unidad/`): al menos 2 operaciones o clases; un comportamiento por prueba; preparación-llamada-aserción; simulados solo para lo externo; la fecha o el reloj entra como parámetro.
2 Particiones y límites (`tests/particiones/`): condiciones → particiones (válidas e inválidas, de entrada y salida) → límites (valor exacto y siguiente; anterior si es rango) → lineamientos → tabla sin redundancia; una partición inválida por caso; parametrizadas.
3 Componentes (`tests/componente/`): delimita el componente y su interfaz; clasifica cada interfaz interna (parámetros, memoria compartida, procedimental, paso de mensajes); casos de mal uso, mala comprensión y temporización; los cinco lineamientos; dentro del componente todo real, solo lo externo simulado; al menos un caso en que un colaborador falla o tarda; aserciones en todas las clases.
4 Sistema (`tests/sistema/`): un caso por escenario (principal y cada extensión), a través del controlador y no de la pantalla; aserciones de efecto sobre todo el sistema; lo externo en su ambiente de pruebas; incluye lo que el requerimiento prohíbe; marca casos de humo y de regresión.
5 Rendimiento (Documento): perfil operacional (mezcla de operaciones con porcentajes; [VALIDAR] si es supuesto), prueba de carga y de esfuerzo con su cuenta, percentiles (no promedio), umbral del RNF con métrica + umbral + condición, qué se mide y con qué se compara. Script opcional que diga qué herramienta usa.
6 Usuario (Documento): alfa, beta y aceptación en las seis etapas; criterios medibles escritos antes de probar; quién participa (asesor/cliente en CU01, tesorería en CU03); qué decide aceptar o rechazar.
7 Camino (`tests/camino/`): pseudocódigo de diseño numerado de la operación elegida ([SUPUESTO]; se recalculará con el código real); grafo de flujo; V(G) por dos fórmulas que coincidan; condiciones compuestas como varios nodos predicado; un caso por camino independiente con salida esperada tomada del requerimiento; cobertura de ramas. Referencia del curso: Crear solicitud `respetaLimite()` V(G) = 3; Desembolsar se cuenta en la operación de su propio diseño.
Cada caso de prueba lleva: ID CP, propósito en una frase, requerimiento o CU de origen, entradas concretas, salida esperada y tipo. Si el requerimiento tiene un hueco, la salida esperada es «[VALIDAR con X]» y el caso se declara hueco.

[CONVENCIONES PYTEST]
- Paquete bajo prueba: `microcreditos` (`from microcreditos.<modulo> import ...`). No lo implementes; define en el Documento las clases y métodos que las pruebas esperan.
- Una función por comportamiento: `test_<clase>_<comportamiento>`, con docstring de CP##, requerimiento y fuente.
- `Decimal` para dinero; ninguna prueba depende del reloj ni del orden; solo se simula lo externo (centrales de riesgo, SMS, pasarela de desembolso).
- Las pruebas deben fallar (rojo) hasta que exista el código. No las suavices. Sin lógica de producción dentro de las pruebas ni funciones auxiliares que calculen la respuesta esperada.

[VERIFICACIÓN (antes de entregar)]
Si puedes ejecutar código, hazlo y reporta resultados. Si no, di exactamente qué no verificaste.
1. `python -m py_compile` sobre todos los `.py` de `tests/`.
2. `pytest -q`: todas las pruebas deben fallar por módulo, clase o método inexistente (ModuleNotFoundError, ImportError o AttributeError), nunca por un error de la propia prueba. Reporta cuántas fallan por cada causa.
3. `trazabilidad/verificar.py`, que lea las tablas del Documento y compruebe: (a) sin IDs duplicados ni saltos; (b) cada RF/RNF aparece en al menos un caso de uso y un CP; (c) cada CP cita un requerimiento que existe; (d) cada operación de un DSD está en el DCD y en la tabla de colaboradores; (e) cada estado, mensaje o transición de las tablas está en su diagrama; (f) ningún [VALIDAR] sin responsable. Imprime los hallazgos o «sin hallazgos».
4. Autorevisión: tabla con todas las reglas de la sección 1 del contexto (cuéntalas; no asumas un total) y «cumple / no cumple / no verificable», con evidencia.
5. Abre los diagramas renderizados (si puedes) y confirma que son legibles y coinciden con las tablas.

[FORMATO DE TU RESPUESTA FINAL]
1. Qué construiste (archivos con ruta). 2. Qué verificaste y qué no, con resultados. 3. Qué decidiste por defecto ([SUPUESTO]) y qué debe confirmar el equipo. 4. Los diez [VALIDAR] más importantes, con responsable. 5. Los riesgos del documento que detectas, tan duro como lo sería el docente: lo que hace perder nota es no revisar lo que genera la IA. 6. Lo que NO está hecho (fases 3 a 5).
Sin frases de ánimo ni ofertas de más trabajo. Si algo no pudiste hacer, dilo.
```
