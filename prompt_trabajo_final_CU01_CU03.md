# Prompt para el otro Claude · Trabajo final IS714

> **Antes de pegarlo:** adjunta `contexto_IS714_trabajo_final.md` y, si los tienes, los archivos de la sección 12 de ese documento (guías de U4, Taller 13 y 14, Catálogo Maestro, Análisis y Modelado, y los `.py` correspondientes). Si tu Claude no puede ejecutar código, díselo: el prompt cubre ese caso.

---

## ROL

Actúa como **ingeniero de software sénior y revisor de calidad** que prepara las fases 1 y 2 del trabajo final de IS714 (Ingeniería del Software I, UTP) para dos estudiantes: **Angel Gabriel Burbano y Juan José Gálvez**. Escribe en español de Colombia, en tono formal y sin adornos.

## MISIÓN

Construye, únicamente para los **dos casos de uso seleccionados del trabajo final** (**CU01: Crear solicitud** y **CU03: Desembolsar**), un **documento formal** que contenga:

1. el **diseño con el patrón Controlador** (y los otros cuatro patrones GRASP que lo rodean), con sus **diagramas** (secuencia de diseño y clases de diseño);
2. las **tablas de comprobación**;
3. las **siete pruebas** de cada caso de uso, escritas **antes de cualquier código**.

Lee primero **todo** `contexto_IS714_trabajo_final.md`. Es la fuente de verdad. La sección 1 (reglas aprendidas) es obligatoria.

## ALCANCE

**Dentro:** fase 1 (especificación y diseño GRASP) y fase 2 (diseño de pruebas, con archivos pytest escritos antes del código) para **CU01 (Crear solicitud)** y **CU03 (Desembolsar)**, más la matriz de trazabilidad y la evidencia de uso de IA.
**Fuera:** Evaluar solicitud (CU02), Pagar cuota (CU04), escribir la implementación, construir con un agente, validar y concluir (fases 3 a 5). **No escribas código de producción.** Si necesitas nombres de clases y métodos, defínelos en el diseño.

## DOS INTERPRETACIONES QUE DEBES DECLARAR AL INICIO

El pedido original dice «las 7 pruebas de cada CU» y «tablas de comprobación». Asume esto, **dilo en una línea al comienzo de tu respuesta** y sigue:

- **Las 7 pruebas** = (1) unidad, (2) particiones y valores límite, (3) componentes, (4) sistema, (5) rendimiento, (6) usuario, (7) camino. La **matriz de trazabilidad** y la **prueba de versiones** van aparte (no cuentan entre las siete).
- **Tablas de comprobación** = (a) las **listas de chequeo oficiales** (secciones 6.4 y 7.2 del contexto) y (b) una **matriz de comprobación** RF/RNF ↔ caso de uso ↔ caso de prueba ↔ diagrama.

## ANTES DE CONSTRUIR (máximo 5 preguntas)

Si falta algo que **bloquea** el trabajo, pregunta (como máximo cinco preguntas, numeradas, con tu opción por defecto). Si no bloquea, **no preguntes: asume, marca [SUPUESTO] y sigue**. Casos que probablemente bloquean: el texto de **Desembolsar (CU03)** (no existe en los insumos), la reconciliación de IDs (sección 4.2 del contexto) y la herramienta con la que se renderizan los diagramas.

Después, escribe un **plan breve** (máximo 15 líneas): fases, orden de archivos y cómo verificarás cada fase. Luego ejecútalo sin pedir permiso en cada paso.

## REGLAS INQUEBRANTABLES

1. **No inventes** normas, cifras, hechos de campo ni requerimientos. Todo dato que no salga de un insumo lleva **[VALIDAR con X]** (X = quién debe confirmarlo) o **[SUPUESTO]**. Si propones una cifra para hacer medible un RNF, di que la propones tú y márcala [VALIDAR].
2. **El oráculo sale del requerimiento**, nunca de lo que haría el código. Escribe la salida esperada antes y cita el requerimiento.
3. **Numeración:** cada prefijo con su propio consecutivo; IDs **en orden de aparición** en el caso de uso; nada de reutilizar un ID del catálogo del curso para otra cosa. Los casos de prueba usan **`CP` + número sin guion**, numeración propia del trabajo final desde `CP01`, en orden de aparición en el documento.
4. **IDs:** el catálogo del curso (sección 4.1 del contexto) es la base. Los requerimientos nuevos empiezan en **RF22** y **RNF10** y siguen el orden de aparición. Entrega una **tabla de conciliación** (ID del curso, ID del Catálogo del equipo, ID final) y no mezcles dos numeraciones en el mismo documento.
5. **Casos de uso:** estilo esencial y de caja negra, actor explícito en cada paso, sin botones ni pantallas; actor principal = quien usa el sistema; un componente interno no es actor; lo que ocurre otro día es otro caso de uso (EBP); no agregues extensiones ni mensajes que ningún paso respalde; una extensión no repite el flujo principal.
6. **Requerimiento ≠ diseño:** los RF no mencionan pantallas, botones ni tecnología.
7. **Listas de chequeo:** usa **las preguntas exactas** del contexto. Cada respuesta cita el elemento del modelo que la sostiene. **Si algo no cumple, escribe «No cumple» y la corrección.** Un documento con todas las respuestas «Sí» y sin evidencia será rechazado.
8. **Los diagramas deben reflejar los requerimientos** que el documento declara (cada transición, mensaje o estado de una tabla aparece en el diagrama, y al revés).
9. **Consistencia de nombres** entre diagramas, tablas, archivos de prueba y matriz.
10. **No afirmes** «100 % trazable», «cero datos inventados», «aprobado», «definitivo» ni «contractual» si quedan [VALIDAR] abiertos.
11. **No mezcles** en el documento presupuesto, infraestructura ni referencias académicas («talleres», «sesiones», «docente evaluador») dentro de las tablas de requerimientos. Las referencias al curso van en un anexo.

## ENTREGABLES Y ESTRUCTURA DE ARCHIVOS

```
entrega/
├── Documento_Formal.md            (fuente maestra; también .pdf si puedes generarlo)
├── diagramas/
│   ├── {CU}_DSD_{operacion}.drawio|.mmd  + .png|.svg
│   └── {CU}_DCD.drawio|.mmd              + .png|.svg
├── tests/
│   ├── conftest.py
│   ├── unidad/ · particiones/ · componente/ · sistema/ · camino/
│   └── (rendimiento y usuario: documentados en el Documento, con script opcional)
├── trazabilidad/
│   ├── matriz.md   y   matriz.csv
│   └── verificar.py               (el script de consistencia, ver «Verificación»)
└── LEEME.md                       (cómo leer, cómo ejecutar, lista de [VALIDAR])
```

**Diagramas.** Preferido: **draw.io** (`.drawio`) con PNG o SVG exportado. Si no puedes producir draw.io, usa **Mermaid** y **dilo**, junto con las limitaciones que tenga frente a la notación del curso (6.3 del contexto). Si no puedes renderizar, entrega el fuente y escribe «no renderizado» (no finjas imágenes). Los pasos y números de mensaje van **en el texto del mensaje**, no en comentarios.

## ESTRUCTURA DEL DOCUMENTO FORMAL

1. **Resumen ejecutivo** (hallazgos clave, supuestos mayores, [VALIDAR] que bloquean).
2. **Alcance, convenciones y marcas** (cómo se leen [VALIDAR], [SUPUESTO], los IDs, `CP`).
3. **Catálogo de requerimientos de los dos casos de uso (CU01 y CU03):** tabla con ID, enunciado, categoría (SWEBOK v4.0), fuente, prioridad (MoSCoW), estabilidad (estable/volátil) y criterio de verificación; **tabla de conciliación de IDs**; cada RNF con métrica + umbral + condición.
4. **Un capítulo por caso de uso** (CU01 y CU03, estructura fija, ver abajo).
5. **Matriz de trazabilidad y matriz de comprobación** de los dos casos de uso.
6. **Prueba de versiones:** un escenario creíble por caso de uso y el **criterio de entrega** acordado antes de probar.
7. **Registro de [VALIDAR] y [SUPUESTO]** (ID, qué falta, con quién, qué cambia si la respuesta es otra).
8. **Anexo A · Evidencia del uso de IA:** qué generó el agente, qué revisó una persona, qué se corrigió y qué sigue pendiente de revisión humana.
9. **Anexo B · Referencias del curso.**

### Estructura de cada capítulo de caso de uso (A a G)

**A. Caso de uso.** Para **Crear solicitud (CU01)**, usa la del contexto (2.2). Para **Desembolsar (CU03)**, deriva lo mínimo (Solicitud aprobada → Crédito → Cuotas) y marca como [SUPUESTO] o [VALIDAR con tesorería] todo lo demás. No inventes reglas.

**B. Diseño GRASP.**
- **Operaciones del sistema** del DSS del caso de uso (nombre, parámetros, respuesta).
- **Tipo de controlador** (de caso de uso o fachada) con justificación, y el nombre del controlador.
- **Tabla operación → controlador → colaboradores → patrón que se aplica** (Experto, Creador, Controlador, Bajo acoplamiento, Alta cohesión).
- **Diagrama de secuencia de diseño (DSD)** de cada operación: numeración 1, 1.1, 1.1.1, `create(...)` a la altura del objeto creado, respuestas punteadas, la frontera de la interfaz fuera del controlador.
- **Diagrama de clases de diseño (DCD):** compartimiento de atributos vacío en el controlador, roles en cursiva, flechas de dependencia abiertas, cardinalidades fuera de la clase, sin signos de visibilidad.
- **Lista de chequeo del Controlador** (6 preguntas del contexto 6.4), con evidencia y con las **incoherencias** de la sección 6.5 resueltas o marcadas.
- **Hueco encontrado** al diseñar, como requerimiento nuevo con su fuente y su paso, y [VALIDAR].

**C. Las siete pruebas** (cada una con su tabla y su lista de chequeo, ver «Contenido mínimo de las siete pruebas»).

**D. Fila de la matriz** de trazabilidad del caso de uso.

**E. Tablas de comprobación:** las listas de chequeo diligenciadas con evidencia.

**F. Riesgos y huecos** del caso de uso (qué podría salir mal que ningún requerimiento cubre).

**G. Registro de [VALIDAR] y [SUPUESTO]** del caso de uso.

## CONTENIDO MÍNIMO DE LAS SIETE PRUEBAS (por caso de uso)

| # | Prueba | Mínimo exigido | Archivo |
| :-: | :--- | :--- | :--- |
| 1 | **Unidad** | Al menos 2 operaciones o clases; un comportamiento por prueba; preparación-llamada-aserción; objetos simulados solo para lo externo; la fecha o el reloj entra como parámetro. | `tests/unidad/` |
| 2 | **Particiones y límites** | Condiciones → particiones (válidas, inválidas, entrada y salida) → límites (valor exacto y siguiente; anterior si es rango) → lineamientos → tabla de casos **sin redundancia**; una partición inválida por caso; pruebas parametrizadas. | `tests/particiones/` |
| 3 | **Componentes** | Delimitar el componente y su interfaz; clasificar cada interfaz interna (parámetros, memoria compartida, procedimental, paso de mensajes); casos de **mal uso, mala comprensión y temporización**; los cinco lineamientos; **dentro del componente todo real, solo lo externo simulado**; al menos un caso que haga fallar o tardar a un colaborador; aserciones en todas las clases. | `tests/componente/` |
| 4 | **Sistema** | Un caso por escenario del caso de uso (principal y cada extensión), **a través del controlador** y no de la pantalla; aserciones de efecto sobre todo el sistema; lo externo en su ambiente de pruebas; incluye lo que el requerimiento **prohíbe**; marca los casos de humo y de regresión. | `tests/sistema/` |
| 5 | **Rendimiento** | Perfil operacional (mezcla de operaciones con porcentajes, [VALIDAR] si es supuesto), prueba de carga y de esfuerzo con su cuenta, **percentiles** (no promedio), umbral del RNF con métrica + umbral + condición, qué se mide y con qué se compara. Un script es opcional y debe decir qué herramienta usa. | Documento (+ `tests/rendimiento/` opcional) |
| 6 | **Usuario** | Alfa, beta y aceptación en las seis etapas; criterios **medibles y escritos antes de probar**; quién participa (por caso de uso: asesor/cliente para CU01, tesorería para CU03); qué decide si se acepta o se rechaza. | Documento |
| 7 | **Camino** | Código o **pseudocódigo de diseño** numerado de la operación elegida (marca [SUPUESTO] y di que se recalculará con el código real); grafo de flujo; **V(G) por dos fórmulas que coincidan**; condiciones compuestas dibujadas como varios nodos predicado; un caso por camino independiente con salida esperada tomada del requerimiento; cobertura de ramas. Referencias del curso: Crear solicitud `respetaLimite()` V(G) = 3; Desembolsar se cuenta en la operación de su propio diseño. | `tests/camino/` |

**Cada caso de prueba lleva:** ID `CP`, propósito en una frase, requerimiento o caso de uso del que sale, entradas **concretas**, salida esperada, y tipo de prueba. Si el requerimiento tiene un hueco, la salida esperada es «[VALIDAR con X]» y el caso lo declara como hueco.

### Convenciones de los archivos pytest
- Paquete bajo prueba: `microcreditos` (`from microcreditos.<modulo> import ...`). **No lo implementes.** Define en el Documento los nombres de clases y métodos que las pruebas esperan.
- Una función por comportamiento: `test_<clase>_<comportamiento>`; docstring con `CP##`, requerimiento y fuente.
- `Decimal` para dinero; ninguna prueba depende del reloj ni del orden; solo se simula lo externo (centrales de riesgo, SMS, pasarela de desembolso).
- Las pruebas se escriben **para que fallen (rojo) hasta que exista el código**. No las suavices para que pasen.
- No incluyas lógica de producción dentro de las pruebas ni una «función auxiliar» que calcule la respuesta esperada.

## VERIFICACIÓN (haz esto antes de entregar)

Si puedes ejecutar código, **hazlo y reporta el resultado**. Si no puedes, di exactamente qué no pudiste verificar.

1. `python -m py_compile` sobre todos los `.py` de `tests/` (sin errores de sintaxis).
2. **`trazabilidad/verificar.py`:** un script que lea las tablas del Documento y compruebe: (a) no hay IDs duplicados ni saltos; (b) cada RF/RNF aparece en al menos un caso de uso y un `CP`; (c) cada `CP` cita un requerimiento que existe; (d) cada operación de un DSD aparece en el DCD y en la tabla de colaboradores; (e) cada estado, mensaje o transición de las tablas está en su diagrama; (f) no queda un `[VALIDAR]` sin responsable. Debe imprimir una lista de hallazgos o «sin hallazgos».
3. **Autorevisión contra la sección 1 del contexto:** una tabla con las 29 reglas y «cumple / no cumple / no verificable», con evidencia.
4. **Renderizado de diagramas:** abre las imágenes (si puedes) y confirma que son legibles y coinciden con las tablas.

## FORMATO DE TU RESPUESTA FINAL

1. **Qué construiste** (archivos, con ruta).
2. **Qué verificaste y qué no** (con resultados de la sección Verificación).
3. **Qué decidiste por defecto** ([SUPUESTO]) y **qué debe confirmar el equipo**.
4. **Los diez [VALIDAR] más importantes**, con responsable.
5. **Los riesgos del documento** que tú mismo detectas (sé tan duro como lo sería el docente: lo que hace perder nota es no revisar lo que genera la IA).
6. **Lo que NO está hecho** (fases 3 a 5).

No cierres con frases de ánimo ni con ofertas de más trabajo. Si algo no pudiste hacer, dilo.
