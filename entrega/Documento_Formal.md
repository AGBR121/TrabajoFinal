# Trabajo final IS714 · Fases 1 y 2: especificación, diseño GRASP y diseño de pruebas de CU01 Registrar cliente y CU03 Evaluar solicitud

| Campo | Valor |
| :--- | :--- |
| Asignatura | IS714 Ingeniería del Software I · Universidad Tecnológica de Pereira |
| Equipo | Angel Gabriel Burbano y Juan José Gálvez |
| Caso guía | App de microcréditos, flujo «Solicitud de crédito» |
| Fecha | Diciembre de 2026 |
| Estado | Borrador para revisión del equipo. Tiene `[VALIDAR]` abiertos: no es una versión final. |

## 1. Resumen ejecutivo

**Qué contiene.** La especificación, el diseño con el patrón Controlador (y Experto, Creador, Bajo acoplamiento y Alta cohesión) y las siete pruebas de CU01 Registrar cliente y CU03 Evaluar solicitud, escritas antes de cualquier código. Son 17 requerimientos (12 del catálogo del curso y 5 nuevos: RF22 a RF25 y RNF10), 7 DSS/DSD, 2 DCD, 2 grafos de flujo y 79 casos de prueba (CP01 a CP79). De ellos, 65 son pruebas pytest en `tests/`, que hoy fallan todas porque el paquete `microcreditos` no existe (rojo esperado). Los otros 14 (rendimiento, usuario y versión) se ejecutan en la fase de validación.

**Hallazgos principales**

| # | Hallazgo | Consecuencia |
| :-: | :--- | :--- |
| 1 | La rúbrica pide 4 casos de uso; este documento cubre 2 | Se pierde parte del 15 % (especificación) y del 30 % (pruebas antes de construir) [VALIDAR con el docente · V01] |
| 2 | Los insumos no traen el texto de CU01 | Se derivó la versión mínima desde RF01, RNF02 y la precondición de CU02; los datos del registro y el servicio de validación son supuestos |
| 3 | El catálogo asocia CU03 al analista de riesgo, pero la evaluación automática ocurre en la sentada del cliente y la decisión del analista es otro día (prueba del EBP) | CU03 se escribió con el cliente como actor principal; falta el caso de uso de la revisión manual (RF20) [VALIDAR con el docente · V13] |
| 4 | No existe un puntaje mínimo de aprobación en los insumos | Se creó RF23 sin valor; las pruebas usan 600 como valor de prueba [VALIDAR con gerencia de riesgo · V14] |
| 5 | RF03 exige notificar por correo, pero nada obliga al cliente a tener correo | Hueco en CU01 (CP16) y en CU03 (CP67) [VALIDAR con gerencia comercial · V08, V21] |
| 6 | RNF07 (cada consulta queda registrada) no tiene una clase en el diseño | CP79 fallará si no se diseña una bitácora antes de construir [VALIDAR con cumplimiento y TI · V33] |
| 7 | La lista de chequeo del Controlador no cumple la pregunta 3 en `autorizarDatos` y `evaluarSolicitud` | Se dejó como «No cumple», con la alternativa evaluada [VALIDAR con el docente · V31] |
| 8 | El contexto tenía dos errores: decía que rendimiento, usuario y camino no tienen lista oficial (sí la tienen) y no listaba CU05 y CU06 del curso | Se usaron las listas oficiales de las Sesiones 07 y 08 |

**Supuestos mayores:** S01 (texto de CU01), S05 (servicios externos y sus contratos), S08 (actor de CU03), S09 (mínimo 600) y S11 (perfil operacional).

**`[VALIDAR]` que bloquean la construcción:** V01 (alcance), V13 (actor de CU03), V14 (puntaje mínimo), V02 y V03 (qué valida RF01 en CU01), V05 y V20 (servicios caídos), V21 (cliente sin correo), V33 (bitácora de RNF07) y V35 (contratos reales de los proveedores).

**Lo que no está hecho:** el código, la construcción con el agente, la validación y las conclusiones (fases 3 a 5).

## 2. Alcance, convenciones y marcas

### 2.1 Alcance

| Dentro | Fuera |
| :--- | :--- |
| CU01 Registrar cliente y CU03 Evaluar solicitud: especificación, diseño GRASP (patrón Controlador con Experto, Creador, Bajo acoplamiento y Alta cohesión), DSS, DSD y DCD | CU02 Crear solicitud, CU04 Pagar cuota y Desembolsar |
| Las siete pruebas de cada caso de uso, diseñadas antes de escribir código, y las pruebas pytest en `tests/` | El código de producción del paquete `microcreditos`: aquí solo se define el contrato de clases y métodos que las pruebas esperan (sección 4.1.B.7 y 4.2.B.7) |
| Matriz de trazabilidad, matriz de comprobación y prueba de versiones de los dos casos de uso | La ejecución de la construcción con agente (sus prompts están en la sección 9), la validación y las conclusiones |
| Registro de `[VALIDAR]` y `[SUPUESTO]` y evidencia del uso de IA | Cualquier decisión de presupuesto o de infraestructura |

**Riesgo de alcance (bloqueante para la nota).** La rúbrica pide «los 4 casos de uso» en especificación, pruebas antes de construir, construcción y validación. El equipo decidió entregar dos (CU01 y CU03). Esto deja incompleta, al menos, la parte de la especificación (15 %) y la de pruebas antes de construir (30 %) que corresponden a CU02 y CU04. [VALIDAR con el docente · V01]

### 2.2 Convenciones

| Convención | Regla aplicada en este documento |
| :--- | :--- |
| IDs de requerimientos | La base son los IDs del catálogo del curso. Cada prefijo tiene su propio consecutivo; los nuevos empiezan en RF22 y RNF10 y se numeran en el orden en que aparecen en los casos de uso (CU01 antes que CU03). |
| IDs de casos de uso | Los del curso: CU01 Registrar cliente, CU03 Evaluar solicitud. |
| Casos de prueba | `CP` + número sin guion (CP01, CP02…), en el orden en que aparecen en este documento. |
| Nombres | Un nombre por concepto, igual en caso de uso, diagramas, tablas, pruebas y matriz (por ejemplo, `ControladorRegistrarCliente.autorizarDatos`). Las operaciones y atributos se escriben en camelCase, como en el material del curso. |
| Dinero | `Decimal`. En CU01 y CU03 no se opera con dinero; el monto de la solicitud solo se transporta. |
| Estados de la solicitud | Los nombres del curso: «En evaluación», «Aprobada», «Rechazada», «En revisión manual». |
| Estados del cliente | «Pendiente de validación», «Identidad validada», «Identidad no validada» [SUPUESTO · S12]. |

### 2.3 Marcas

| Marca | Significado |
| :--- | :--- |
| [VALIDAR con X · Vnn] | Dato o regla que ningún insumo trae; lo confirma X. `Vnn` es su fila en el registro de la sección 7. |
| [SUPUESTO · Snn] | Decisión tomada para poder avanzar; se dice explícitamente y se registra en la sección 7. |
| Hueco | Situación que ningún requerimiento decide. Su caso de prueba no tiene salida esperada: la prueba falla con el mensaje «HUECO … [VALIDAR con X]» hasta que el interesado responda. |

## 3. Catálogo de requerimientos de CU01 y CU03

### 3.1 Requerimientos

Categoría según SWEBOK v4.0, con las tres preguntas en orden: (1) ¿restringe el producto o el proyecto?; (2) si es de producto: ¿funcional, restricción tecnológica o calidad de servicio?; (3) ¿lo cumple solo el software o el sistema completo? Toda calidad de servicio lleva métrica, umbral y condición. Los casos de prueba de cada requerimiento están en la matriz de la sección 5.

La prioridad (MoSCoW) y la estabilidad son una propuesta del equipo: ningún insumo las fija [VALIDAR con gerencia comercial · V34].

| ID | Enunciado | Categoría (SWEBOK v4.0) | Fuente | Prioridad | Estabilidad | Criterio de verificación | CU |
| :-- | :--- | :--- | :--- | :-- | :-- | :--- | :-- |
| RF01 | Validar la identidad del solicitante antes de registrar la solicitud (KYC). | Producto · funcional · software | Oficial de cumplimiento | Must | Estable | Un cliente cuya identidad no fue validada no queda registrado. Interpretación para CU01 [VALIDAR con cumplimiento · V02] | CU01 |
| RNF02 | Autorización expresa para tratar datos (Ley 1581 de 2012). | Producto · restricción legal de calidad de servicio · sistema | Ley 1581 de 2012 | Must | Estable | Ningún dato se envía al servicio de validación ni se registra sin autorización con fecha y hora | CU01 |
| RF22 | Rechazar el registro de un cliente cuyo número de documento ya esté registrado e informarle que ya existe. | Producto · funcional · software | Hallazgo de diseño, CU01 paso 2 [VALIDAR con cumplimiento · V06] | Must | Volátil | Nunca hay dos clientes con el mismo número de documento | CU01 |
| RNF04 | La app móvil funciona en Android 9 o superior. | Producto · restricción tecnológica · software | Fuente por confirmar [VALIDAR con TI · V12] | Must | Estable | El registro se completa en dispositivos con Android 9 durante la prueba beta | CU01 |
| RNF07 | Datos personales cifrados en tránsito y reposo; solo roles autorizados; cada consulta queda registrada con usuario, fecha y hora (propiedad emergente). | Producto · calidad de servicio (seguridad) · sistema | Cumplimiento; Ley | Must | Estable | Inspección y prueba de la versión integrada [VALIDAR con cumplimiento y TI · V33] | CU01, CU03 |
| RNF10 | El 95 % de los registros de cliente se completa en menos de 30 s, medidos desde que el cliente autoriza hasta que recibe la respuesta, con la carga de una hora de quincena (sección 4.1.C.5). Cifra propuesta por el equipo. | Producto · calidad de servicio (rendimiento) · sistema | Propuesta del equipo para hacer medible el registro [VALIDAR con TI y gerencia comercial · V09] | Should | Volátil | Percentil 95 del tiempo de registro en la prueba de carga | CU01 |
| RF04 | Consultar listas restrictivas (SARLAFT) y rechazar automáticamente a quien aparezca, registrando el motivo. | Producto · funcional · software | Regulador | Must | Estable | Quien aparece en listas queda «Rechazada» con motivo registrado | CU03 |
| RF02 | Calcular un puntaje de riesgo entre 0 y 1000 para cada solicitud completa. | Producto · funcional · software | Gerente de riesgo | Must | Estable | El puntaje que se usa para decidir está entre 0 y 1000 y solo se obtiene para solicitudes completas | CU03 |
| RF10 | Si la consulta a las centrales no responde en 10 s, la solicitud queda «en revisión manual» y se avisa al cliente [VALIDAR los 10 s con TI · V17]. | Producto · funcional · software | ENT02 | Must | Volátil | Centrales sin respuesta → «En revisión manual» y aviso | CU03 |
| RF23 | Aprobar la solicitud cuyo puntaje sea igual o mayor que el puntaje mínimo de aprobación y rechazar la que tenga un puntaje menor, registrando el motivo. | Producto · funcional · software | Hallazgo de diseño, CU03 paso 3 [VALIDAR con gerencia de riesgo · V14: valor del mínimo e inclusión del borde] | Must | Volátil | Puntaje ≥ mínimo → «Aprobada»; menor → «Rechazada» con motivo | CU03 |
| RF11 | Registrar el motivo de cada rechazo, con fecha, hora y regla aplicada. | Producto · funcional · software | ENT02 | Must | Estable | Todo rechazo tiene motivo con fecha, hora y regla | CU03 |
| RF18 | Si la persona aparece en listas restrictivas, informar al cliente un rechazo general sin revelar el motivo; el motivo real queda registrado solo para cumplimiento. | Producto · funcional · software | Fuente original por confirmar [VALIDAR con cumplimiento · V29] | Must | Estable | El mensaje al cliente no menciona las listas y el motivo queda marcado solo para cumplimiento | CU03 |
| RF03 | Notificar la decisión en la app y por correo. | Producto · funcional · software | Gerencia comercial | Must | Volátil | La decisión llega al buzón de la app y al correo | CU03 |
| RF24 | Si las centrales devuelven un puntaje fuera del rango de 0 a 1000, no decidir con ese puntaje: la solicitud queda «en revisión manual» y se avisa al cliente. | Producto · funcional · software | Hallazgo de diseño, CU03 extensión 2b [VALIDAR con gerencia de riesgo · V15] | Should | Volátil | Puntaje −1 o 1001 → «En revisión manual» | CU03 |
| RF25 | Si la notificación de la decisión no se puede entregar por correo, conservar la decisión registrada y dejar la notificación pendiente de reenvío. | Producto · funcional · software | Hallazgo de diseño, CU03 extensión 4a [VALIDAR con gerencia comercial · V16: plazo y número de reintentos] | Should | Volátil | Proveedor de correo caído → decisión guardada y notificación pendiente | CU03 |
| RNF01 | El 95 % de las decisiones se entrega en menos de 30 segundos. Condición de carga: la de RNF03 [VALIDAR con gerencia comercial · V25]. | Producto · calidad de servicio (rendimiento) · sistema | Gerencia comercial | Must | Estable | Percentil 95 del tiempo de decisión < 30 s en la prueba de carga | CU03 |
| RNF03 | Procesar 500 solicitudes por hora entre los días 14 a 16 y 29 a 31 de cada mes con disponibilidad ≥ 99,5 %. | Producto · calidad de servicio (capacidad y disponibilidad) · sistema | Gerencia comercial | Must | Estable | 500 evaluaciones por hora sin pérdidas; la disponibilidad se mide en operación [VALIDAR con TI · V28] | CU03 |

**Requerimientos del curso relacionados que quedan fuera de este alcance**

| ID | Por qué no entra |
| :-- | :--- |
| RF20 | El analista decide la revisión manual otro día (hasta 1 día hábil). Por la prueba del EBP es otro caso de uso, que no existe en los insumos. Se registra como hueco H03-1. |
| RF21 | Regula quién consulta el motivo de un rechazo. Esa consulta es otra operación y otro caso de uso. CU03 solo deja el motivo marcado para cumplimiento (RF18). |
| RNF06 | Despliegue en AWS. Restricción de todo el sistema; aquí solo condiciona el ambiente de la prueba de rendimiento (4.2.C.5). |
| RF14, RNF08, RNF09 | Pertenecen a CU02 (autorización resumida, foto del documento y datos sin conexión durante la solicitud). |

### 3.2 Tabla de conciliación de IDs

La base es el catálogo del curso. El Catálogo Maestro del equipo coincide con el del curso en RF01 a RF14 y RF16. Desde RF17 sus IDs significan otra cosa, así que no se usan.

| ID del curso | ID en el Catálogo del equipo | ID final en este documento | Decisión |
| :-- | :-- | :-- | :--- |
| RF01, RF02, RF03, RF04, RF10, RF11 | Mismo ID, mismo sentido | Igual | Se conserva el texto del curso. |
| RF18 (rechazo general por listas) | RF18 = «verificar cobertura / faltante / varias cuotas» (CU04) | RF18 con el sentido del curso | El sentido del equipo es de CU04 (fuera de alcance); al incorporar CU04 recibe un ID nuevo. |
| — (no existe en el curso) | RF22 a RF28 (medios de pago, contingencia SMS, vueltas, reversión, cartera castigada, alerta, bloqueo concurrente) | No se usan | Son de CU04 y sus cifras no tienen fuente. Chocan con RF22 a RF25 de este documento: al incorporar CU04 se renumeran desde RF26 y cada cifra se marca para validar [VALIDAR con el equipo · V30]. |
| — | — | RF22, RF23, RF24, RF25 | Nuevos, hallados en el diseño de CU01 y CU03, en orden de aparición. |
| RNF01, RNF02, RNF03, RNF04, RNF07 | Mismo ID, mismo sentido | Igual | Se conserva el texto del curso. |
| — | RNF10 a RNF12 (propagación, idempotencia, sincronización) | No se usan | Son de CU04, RNF10 y RNF12 se solapan y sus cifras no tienen fuente. Al incorporar CU04 se renumeran desde RNF11. |
| — | — | RNF10 | Nuevo: rendimiento del registro (CU01). |
| CU01 Registrar cliente, CU03 Evaluar solicitud | CU01 y CU03 del Catálogo del equipo (en el equipo, CU03 tenía como actor principal a «Asesor comercial / Sistema») | CU01 y CU03 con el texto de este documento | Se corrige el actor de CU03 (sección 4.2.A). |

## 4. Casos de uso

### 4.1 CU01 Registrar cliente

#### 4.1.A Caso de uso

Los insumos no traen el texto de CU01. Solo dicen que existe (CU01 Registrar cliente), que RF01 exige validar la identidad (KYC) y que CU02 tiene como precondición «cliente registrado e identidad validada (CU01, RF01)». Lo que sigue es la versión mínima que exigen esos insumos. Todo lo demás está marcado [SUPUESTO · S01].

| Sección | Contenido |
| :--- | :--- |
| Nombre | CU01 Registrar cliente |
| Nivel | Objetivo de usuario (una sola sentada) |
| Actor principal | Cliente solicitante: es quien usa la app para registrarse. |
| Actores de apoyo | Servicio de validación de identidad: presta al sistema la validación KYC. Que sea un servicio externo es un supuesto [SUPUESTO · S05] [VALIDAR con cumplimiento y TI · V04]. |
| Interesados | Cliente: registrarse sin dar sus datos sin autorización. Oficial de cumplimiento: identidad validada (RF01), autorización de datos (RNF02) y trazabilidad (RNF07). Gerencia comercial: clientes habilitados para pedir crédito. |
| Fuera de alcance | El asesor comercial que diligencia por el cliente: corresponde a CU06 Diligenciar por el cliente (catálogo del curso), que no se trata aquí. |
| Precondiciones | Ninguna. |
| Garantías mínimas | Si el registro no termina, no queda ningún cliente guardado y ningún dato llega al servicio de validación sin autorización (RNF02). |
| Garantías de éxito | El cliente queda registrado con identidad validada (RF01) y con su autorización de datos fechada (RNF02). Queda habilitado para CU02. |

**Escenario principal de éxito**

1. El cliente registra sus datos de identificación: tipo y número de documento, nombre completo, celular y correo [SUPUESTO · S02] [VALIDAR con cumplimiento · V03].
2. El sistema verifica que el número de documento no esté registrado (RF22) y presenta la autorización de tratamiento de datos (RNF02).
3. El cliente autoriza el tratamiento de sus datos.
4. El sistema valida la identidad del cliente con el servicio de validación de identidad (RF01).
5. El sistema registra al cliente con su identidad validada y la autorización con fecha y hora (RNF02).
6. El sistema informa al cliente que quedó registrado.

El orden de los pasos 3 y 4 sale de RNF02: el sistema no puede tratar (enviar a validar) datos personales antes de tener la autorización [SUPUESTO · S04].

**Extensiones**

| Extensión | Qué pasa | Requerimiento |
| :--- | :--- | :--- |
| 2a | El número de documento ya está registrado: el sistema informa que ya existe un cliente con ese documento y termina sin registrar. | RF22 |
| 3a | El cliente no autoriza: el sistema informa que sin autorización no puede registrarlo y termina sin registrar y sin consultar el servicio de validación. | RNF02 |
| 4a | El servicio no valida la identidad: el sistema informa que no pudo validar la identidad y termina sin registrar. | RF01 |
| 4b | El servicio de validación no responde: el sistema informa que no pudo completar el registro y termina sin registrar. | RF01. Qué se hace después (reintento, registro pendiente, tiempo de espera) es un hueco [SUPUESTO · S06] [VALIDAR con cumplimiento · V05]. |

**Requerimientos especiales:** RNF02, RNF04, RNF07 y RNF10.

**Frecuencia:** ningún insumo la da [VALIDAR con gerencia comercial · V10]. Para la prueba de rendimiento se supone un máximo de 100 registros por hora (sección 4.1.C.5).

**Lo que este caso de uso no decide (huecos)**

- H01-1: qué datos exactos pide el registro y si el correo es obligatorio. Un cliente sin correo no podría recibir la decisión por correo (RF03 en CU03) [VALIDAR con gerencia comercial · V08].
- H01-2: si la unicidad del cliente es por número de documento o por tipo y número [VALIDAR con cumplimiento · V06].
- H01-3: qué evidencia usa la validación de identidad. La foto del documento se toma en CU02 paso 5 (RNF08), no aquí [VALIDAR con cumplimiento · V03].
- H01-4: el formato y la obligatoriedad del número de documento (por ejemplo, un documento vacío) [VALIDAR con cumplimiento · V07].

#### 4.1.B Diseño GRASP

##### 4.1.B.1 Operaciones del sistema (DSS)

Archivo `diagramas/CU01_DSS.png` (fuente `CU01_DSS.mmd`, editable `CU01_DSS.drawio`). No se incluye como figura: el documento solo muestra los diagramas del diseño con el controlador (DSD y DCD).

| Operación del sistema | Parámetros | Respuesta | Pasos del caso de uso |
| :--- | :--- | :--- | :--- |
| registrarDatos | tipoDocumento, numeroDocumento, nombre, celular, correo | RespuestaRegistro: AUTORIZACION_REQUERIDA o YA_REGISTRADO | 1, 2, 2a |
| autorizarDatos | acepta | RespuestaRegistro: REGISTRADO, SIN_AUTORIZACION, IDENTIDAD_NO_VALIDADA, YA_REGISTRADO o SERVICIO_NO_DISPONIBLE | 3, 4, 5, 6, 3a, 4a, 4b |

Mensajes del DSS:

| N.º | Mensaje | Emisor | Receptor |
| :-- | :--- | :--- | :--- |
| P1 | registrarDatos(tipoDocumento, numeroDocumento, nombre, celular, correo) | Cliente | :App de microcréditos |
| 2a | cliente ya registrado | :App de microcréditos | Cliente |
| P2 | autorización de tratamiento de datos | :App de microcréditos | Cliente |
| P3 | autorizarDatos(acepta) | Cliente | :App de microcréditos |
| 3a | sin autorización: no se registra | :App de microcréditos | Cliente |
| P4 | consultar(tipoDocumento, numeroDocumento, nombre) | :App de microcréditos | Servicio de validación de identidad |
| P4 | resultado de la validación | Servicio de validación de identidad | :App de microcréditos |
| P6 | cliente registrado | :App de microcréditos | Cliente |
| 4a | identidad no validada | :App de microcréditos | Cliente |
| 4b | registro no completado | :App de microcréditos | Cliente |

El paso 5 (registrar) ocurre dentro del sistema y no cruza la frontera: no tiene mensaje en el DSS.

##### 4.1.B.2 Tipo de controlador

**Decisión: controlador de caso de uso `ControladorRegistrarCliente`.**

| Opción | A favor | En contra | Decisión |
| :--- | :--- | :--- | :--- |
| Fachada `AppMicrocreditos` | Un solo punto de entrada | Juntaría las operaciones de los cuatro casos de uso y más (registro, solicitud, evaluación, pagos): un controlador inflado, de baja cohesión | Descartada |
| Caso de uso `ControladorRegistrarCliente` | Recuerda la conversación entre `registrarDatos` y `autorizarDatos` (el cliente en registro) y agrupa solo las operaciones de CU01 | Una clase más | Elegida |

##### 4.1.B.3 Operaciones, controlador, colaboradores y patrones

| Operación del sistema | Controlador | Colaboradores | Patrón que lo justifica |
| :--- | :--- | :--- | :--- |
| registrarDatos | ControladorRegistrarCliente | RegistroClientes (`existe`), Cliente (`create`) | Controlador; Alta cohesión (RegistroClientes solo guarda y busca clientes); Creador (el controlador crea `Cliente` porque recibe todos sus datos de inicialización, criterio 4) |
| autorizarDatos | ControladorRegistrarCliente | Reloj (`ahora`), Cliente (`autorizarTratamiento`, `validarIdentidad`), AutorizacionDatos (`create`), ValidadorIdentidad (`validar`), RegistroClientes (`guardar`) | Controlador; Experto (Cliente conoce sus datos y su autorización: decide si puede validarse); Creador (Cliente crea AutorizacionDatos porque la contiene, criterio 1); Bajo acoplamiento (solo ValidadorIdentidad conoce el servicio externo; solo Reloj da la hora); Alta cohesión (RegistroClientes) |

**Quién crea cada objeto (Creador)**

| Objeto | Candidatos | Criterios que cumple (1 contiene · 2 registra · 3 usa de cerca · 4 tiene los datos de inicio) | Elegido |
| :--- | :--- | :--- | :--- |
| Cliente | ControladorRegistrarCliente | 3 y 4: recibe en `registrarDatos` todos los datos de inicio y usa al cliente durante la conversación | **Sí** |
| Cliente | RegistroClientes | 2: lo registra | No: es una clase de persistencia; crear clientes mezclaría dos trabajos (baja cohesión). |
| AutorizacionDatos | Cliente | 1 y 4: la contiene y recibe la fecha y hora en `autorizarTratamiento` | **Sí** |
| AutorizacionDatos | ControladorRegistrarCliente | 4 | No: Cliente la contiene, y se prefiere al que contiene. |

En el Taller 14, el equipo había tomado como virtud que el controlador no cree objetos del negocio. Aquí sí crea a `Cliente`, por el criterio 4 de Larman (en su ejemplo, el Registro crea la Venta) y porque no hay una clase del dominio que contenga a los clientes. Se registra para que el docente lo confirme [VALIDAR con el docente · V32].

##### 4.1.B.4 DSD de `registrarDatos`

Figura `diagramas/CU01_DSD_registrarDatos.png` (fuente `.mmd`, editable `.drawio`).

![CU01_DSD_registrarDatos](diagramas/CU01_DSD_registrarDatos.png)

| N.º | Mensaje | Emisor | Receptor |
| :-- | :--- | :--- | :--- |
| 1 | registrarDatos(tipoDocumento, numeroDocumento, nombre, celular, correo) | :InterfazApp | :ControladorRegistrarCliente |
| 1.1 | existe(numeroDocumento) | :ControladorRegistrarCliente | clientes:RegistroClientes |
| 1.2 | create(tipoDocumento, numeroDocumento, nombre, celular, correo) | :ControladorRegistrarCliente | c:Cliente |

La respuesta es `RespuestaRegistro`: YA_REGISTRADO en la extensión 2a y AUTORIZACION_REQUERIDA en el escenario principal.

##### 4.1.B.5 DSD de `autorizarDatos`

Figura `diagramas/CU01_DSD_autorizarDatos.png` (fuente `.mmd`, editable `.drawio`).

![CU01_DSD_autorizarDatos](diagramas/CU01_DSD_autorizarDatos.png)

| N.º | Mensaje | Emisor | Receptor |
| :-- | :--- | :--- | :--- |
| 1 | autorizarDatos(acepta) | :InterfazApp | :ControladorRegistrarCliente |
| 1.1 | ahora() | :ControladorRegistrarCliente | reloj:Reloj |
| 1.2 | autorizarTratamiento(fechaHora) | :ControladorRegistrarCliente | c:Cliente |
| 1.2.1 | create(fechaHora) | c:Cliente | a:AutorizacionDatos |
| 1.3 | validarIdentidad(validador) | :ControladorRegistrarCliente | c:Cliente |
| 1.3.1 | validar(tipoDocumento, numeroDocumento, nombre) | c:Cliente | validador:ValidadorIdentidad |
| 1.3.1.1 | consultar(tipoDocumento, numeroDocumento, nombre) | validador:ValidadorIdentidad | Servicio de validación de identidad |
| 1.4 | guardar(c) | :ControladorRegistrarCliente | clientes:RegistroClientes |

Fragmentos: `alt` con tres guardas que no se cruzan: [sin registro en curso] (lanza SinRegistroEnCurso) · [hay registro y acepta = falso] (SIN_AUTORIZACION, extensión 3a) · [hay registro y acepta = verdadero]. Dentro de «acepta», el `alt` del resultado: VALIDADA (mensaje 1.4; si `guardar` lanza DocumentoDuplicado, responde YA_REGISTRADO), NO_VALIDADA (extensión 4a) y servicio no disponible (extensión 4b). En todos los finales el controlador descarta al cliente en registro.

##### 4.1.B.6 DCD

Figura `diagramas/CU01_DCD.png`. El editable `CU01_DCD.drawio` es la versión con la notación del curso; el `.png` se renderiza desde `CU01_DCD.mmd` (ver la sección 4.1.B.9).

![CU01_DCD](diagramas/CU01_DCD.png)

| Clase | Atributos | Operaciones | Patrón |
| :--- | :--- | :--- | :--- |
| ControladorRegistrarCliente | (vacío: solo roles *clientes*, *validador*, *reloj*, *clienteEnRegistro*) | registrarDatos(tipoDocumento, numeroDocumento, nombre, celular, correo), autorizarDatos(acepta) | Controlador |
| Cliente | tipoDocumento, numeroDocumento, nombre, celular, correo, estado | autorizarTratamiento(fechaHora), validarIdentidad(validador), tieneAutorizacion() | Experto |
| AutorizacionDatos | fechaHora | — | Creado por Cliente |
| RegistroClientes | — | existe(numeroDocumento), guardar(cliente), buscar(numeroDocumento), cantidad() | Alta cohesión |
| ValidadorIdentidad | — | validar(tipoDocumento, numeroDocumento, nombre) | Bajo acoplamiento (adaptador del servicio externo) |
| Reloj | — | ahora() | Bajo acoplamiento (la hora entra desde fuera; en las pruebas se fija) |
| RespuestaRegistro | resultado, mensaje | — | Objeto de respuesta del controlador |

| Asociación | Rol | Multiplicidad |
| :--- | :--- | :--- |
| ControladorRegistrarCliente → RegistroClientes | *clientes* | 1 |
| ControladorRegistrarCliente → ValidadorIdentidad | *validador* | 1 |
| ControladorRegistrarCliente → Reloj | *reloj* | 1 |
| ControladorRegistrarCliente → Cliente | *clienteEnRegistro* | 0..1 |
| RegistroClientes → Cliente | *registrados* | 0..* |
| Cliente → AutorizacionDatos | *autorizacion* | 0..1 |
| Cliente ⇢ ValidadorIdentidad | dependencia (parámetro de validarIdentidad) | — |
| ControladorRegistrarCliente ⇢ RespuestaRegistro | dependencia (la crea como respuesta) | — |

##### 4.1.B.7 Contrato que esperan las pruebas (módulo `microcreditos.clientes`)

| Elemento | Contrato |
| :--- | :--- |
| `Cliente(tipoDocumento, numeroDocumento, nombre, celular, correo)` | Nace con `estado == "Pendiente de validación"` y `autorizacion is None`. `autorizarTratamiento(fechaHora)` crea `AutorizacionDatos(fechaHora)`. `validarIdentidad(validador)` lanza `ValidacionSinAutorizacion` si no hay autorización (sin llamar al validador). Si no, pide `validador.validar(tipoDocumento, numeroDocumento, nombre)` y deja el estado en «Identidad validada» o «Identidad no validada». Devuelve el resultado. Si el validador lanza `ServicioNoDisponible`, lo propaga sin cambiar el estado. |
| `AutorizacionDatos(fechaHora)` | Atributo `fechaHora`. |
| `ValidadorIdentidad(servicio)` | `validar(...)` llama `servicio.consultar(tipoDocumento, numeroDocumento, nombre)` y devuelve `"VALIDADA"` o `"NO_VALIDADA"`. Una respuesta distinta de esas dos cuenta como no validada [SUPUESTO · S07]. Si el servicio lanza `TimeoutError` o `ConnectionError`, lanza `ServicioNoDisponible`. |
| `RegistroClientes()` | `existe(numeroDocumento)`, `guardar(cliente)` (lanza `DocumentoDuplicado` si el número ya existe), `buscar(numeroDocumento)` (devuelve `None` si no existe) y `cantidad()`. |
| `ControladorRegistrarCliente(clientes, validador, reloj)` | `registrarDatos(...)` y `autorizarDatos(acepta)` devuelven `RespuestaRegistro(resultado, mensaje)`. `autorizarDatos` sin registro en curso lanza `SinRegistroEnCurso`. |
| Excepciones | `ValidacionSinAutorizacion`, `ServicioNoDisponible`, `DocumentoDuplicado`, `SinRegistroEnCurso`. |
| Servicio externo (simulado en las pruebas) | `consultar(tipoDocumento, numeroDocumento, nombre) -> str`, y `TimeoutError` si no responde. Es un contrato supuesto: el del proveedor real puede ser otro [VALIDAR con TI · V35]. |

##### 4.1.B.8 Lista de chequeo del Controlador

| # | Pregunta | Resultado | Evidencia en el modelo |
| :-: | :--- | :--- | :--- |
| 1 | ¿Cada operación del DSS llega al controlador? | Sí | `registrarDatos` (DSS P1) y `autorizarDatos` (DSS P3) son las dos operaciones de `ControladorRegistrarCliente` (DCD; mensaje 1 de cada DSD). |
| 2 | ¿La interfaz está libre de reglas? | Sí | `:InterfazApp` solo envía el mensaje 1 de cada DSD. No verifica documentos ni autorización. |
| 3 | ¿Cada operación es una o dos llamadas? | **No cumple** en `autorizarDatos` | `registrarDatos` hace 2 (1.1 existe y 1.2 create). `autorizarDatos` hace 4: 1.1 ahora, 1.2 autorizarTratamiento, 1.3 validarIdentidad y 1.4 guardar. Corrección evaluada: juntar 1.2 y 1.3 en una sola operación de Cliente. Se descarta porque mezclaría «autorizar» y «validar» y rompería Alta cohesión. Se propone contar aparte las llamadas de infraestructura (reloj y persistencia), con lo que quedarían 2 llamadas al dominio [VALIDAR con el docente · V31]. |
| 4 | ¿El controlador está libre de datos del dominio? | Sí | En el DCD el compartimiento de atributos del controlador está vacío. Solo tiene roles (*clientes*, *validador*, *reloj*, *clienteEnRegistro*). Las decisiones las toman los expertos: si el documento existe lo responde `RegistroClientes.existe`; si se puede validar lo decide `Cliente.validarIdentidad` (RNF02). El controlador solo encamina la respuesta. |
| 5 | ¿El tipo de controlador está justificado? | Sí | Sección 4.1.B.2. |
| 6 | ¿Se cumplen los otros cuatro patrones? | Sí | Experto: `Cliente.validarIdentidad`. Creador: tabla de 4.1.B.3. Bajo acoplamiento: solo `ValidadorIdentidad` conoce el servicio externo y solo `Reloj` da la hora. Alta cohesión: `RegistroClientes` solo guarda y busca. |

**Incoherencias de la sección 6.5 del contexto.** Todas son de CU04 (montoAprobado, Comprobante, estados del pago, canal del comprobante, cobertura y tope SARLAFT) o de CU02 (`ControladorSolicitarCredito`). Ninguna aplica a CU01. La lección de fondo sí se aplicó: aquí el controlador no evalúa reglas. Se registra para que no se dé por resuelta: cuando se incorpore CU04 hay que resolverlas allí.

##### 4.1.B.9 Diagramas: herramienta y limitaciones

DSS y DSD: un solo fuente Mermaid (`.mmd`). El PNG/SVG se renderiza con `mmdc` y el `.drawio` editable sale del mismo texto, convertido por el servidor MCP de draw.io. DCD: el `.drawio` se escribió a mano con la notación del curso; el PNG/SVG sale de un Mermaid equivalente, y `trazabilidad/verificar.py` comprueba que los dos tengan las mismas clases y operaciones.

Limitaciones de Mermaid frente a la notación del curso:

- Los nombres de rol no salen en cursiva en el PNG del DCD; sí en el `.drawio`.
- Mermaid no distingue «flecha de dependencia abierta» de asociación con la misma precisión; en el PNG la dependencia es una línea punteada.
- En los DSD, `create(...)` llega a la altura del objeto creado (Mermaid `create participant`), pero el mensaje 1 sale de una línea de vida de la interfaz y no de un actor.
- Los fragmentos `alt` se dibujan con el estilo de Mermaid, no con el del curso.

#### 4.1.C Las siete pruebas de CU01

Todas se diseñaron antes de escribir código. La salida esperada sale del requerimiento citado, nunca de lo que haría el código. Las pruebas pytest están en `tests/` y deben fallar (rojo) mientras no exista el paquete `microcreditos`.

##### 4.1.C.1 Prueba de unidad (`tests/unidad/test_cu01_unidad.py`)

Clases probadas: Cliente, ValidadorIdentidad y RegistroClientes. El único simulado es el servicio externo de validación. La hora entra como parámetro.

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP01 | La autorización queda guardada con su fecha y hora | RNF02 | Cliente CC 1088000001; `autorizarTratamiento(2027-03-15 10:30:00)` | `autorizacion.fechaHora` = 2027-03-15 10:30:00 | Unidad |
| CP02 | Un cliente nuevo no tiene identidad validada ni autorización | RF01 | Cliente CC 1088000001, «Ana Gómez», 3001234567, ana@correo.co | estado «Pendiente de validación»; `autorizacion` nula; los cinco datos guardados tal como entraron | Unidad |
| CP03 | El adaptador informa «servicio no disponible» si el servicio no responde | RF01 (CU01 4b) | Servicio que no responde; `validar("CC", "1088000001", "Ana Gómez")` | Lanza ServicioNoDisponible | Unidad |
| CP04 | Un documento guardado existe; otro no | RF22 | Guardar CC 1088000001; preguntar 1088000001 y 1088000002 | Verdadero y falso | Unidad |
| CP05 | No se guardan dos clientes con el mismo documento | RF22 | Guardar dos clientes con 1088000001 | Lanza DocumentoDuplicado; `cantidad()` = 1 | Unidad |

**Lista de chequeo de la prueba de unidad**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Prueba un solo comportamiento y su nombre dice cuál? | Sí | Una función por CP; por ejemplo, `test_registroClientes_rechaza_documento_duplicado`. |
| 2 | ¿Se ven sus tres partes: preparación, llamada y aserción? | Sí | Comentadas en CP01; separadas por línea en blanco en las demás. |
| 3 | ¿La salida esperada sale del requerimiento, no del código? | Sí | CP01 sale de RNF02, CP02 de RF01 y CP04 y CP05 de RF22. CP03 sale de la extensión 4b, que es un supuesto (S06). |
| 4 | ¿Funciona sola, sin depender de otra prueba ni del orden? | Sí | Cada prueba crea sus propios objetos; no hay estado global. |
| 5 | ¿Usa objetos simulados en lugar de servicios externos reales? | Sí | `ServicioValidacionSimulado` (en `tests/simulados.py`) en CP03. |
| 6 | ¿Se ejecuta automáticamente y en segundos? | Sí | Sin esperas: la hora entra como dato y la falla del servicio es inmediata. |

##### 4.1.C.2 Particiones y valores límite (`tests/particiones/test_cu01_particiones.py`)

Operación: `Cliente.validarIdentidad(validador)`. Es la operación que concentra las reglas de RF01 y RNF02.

**Paso 1 · Condiciones**

| Entrada | Condición | Tipo (Pressman) | Fuente |
| :--- | :--- | :--- | :--- |
| Autorización | Debe existir antes de tratar los datos | Sí o no | RNF02 |
| Respuesta del servicio | Pertenece a {VALIDADA, NO_VALIDADA} | Conjunto | RF01; contrato supuesto (S05) |
| El servicio responde | Responde o no | Sí o no | CU01 4b |
| Número de documento | Obligatorio y con formato definido | No definido: hueco | [VALIDAR con cumplimiento · V07] |

**Paso 2 · Particiones**

| Partición | Condición | Tipo | Salida esperada |
| :--- | :--- | :--- | :--- |
| P1 | Con autorización y respuesta VALIDADA | Válida | estado «Identidad validada» |
| P2 | Con autorización y respuesta NO_VALIDADA | Válida del conjunto, salida de rechazo | estado «Identidad no validada» |
| P3 | Sin autorización | Inválida | ValidacionSinAutorizacion; el servicio no se consulta |
| P4 | Respuesta fuera del conjunto | Inválida | La identidad no queda validada |
| P5 | El servicio no responde | Inválida | ServicioNoDisponible; estado sin cambio |

**Paso 3 · Valores límite.** RF01, RNF02 y RF22 no tienen valores numéricos ni rangos, así que no hay bordes numéricos que probar. No se inventan límites (por ejemplo, la longitud del documento) que ningún requerimiento trae.

**Paso 4 · Lineamientos aplicados.** Entrada vacía: documento «» (CP11, hueco). Repetir la misma entrada: registrar dos veces el mismo documento ya está cubierto por CP05 y CP19, así que no se agrega otro caso.

**Paso 5 · Tabla de casos (sin redundancia, una inválida por caso)**

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP06 | P1 | RF01 | Cliente autorizado; respuesta VALIDADA | «Identidad validada» | Partición válida |
| CP07 | P2 | RF01 | Cliente autorizado; respuesta NO_VALIDADA | «Identidad no validada» | Partición válida (salida de rechazo) |
| CP08 | P3 | RNF02 | Cliente sin autorización; servicio que respondería VALIDADA | ValidacionSinAutorizacion; servicio sin llamadas | Partición inválida |
| CP09 | P4 | RF01 | Cliente autorizado; respuesta «OK» | estado distinto de «Identidad validada» | Partición inválida |
| CP10 | P5 | RF01 | Cliente autorizado; servicio que no responde | ServicioNoDisponible; estado «Pendiente de validación» | Partición inválida |
| CP11 | Documento vacío | RF01 | Cliente con número de documento «» | Hueco: [VALIDAR con cumplimiento · V07] | Lineamiento (hueco) |

CP06 y CP07 van en una sola prueba parametrizada. Las demás tienen una forma de salida distinta (excepción o desigualdad) y por eso van aparte.

**Lista de chequeo de particiones y límites**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Cada partición válida tiene al menos un caso? | Sí | P1 con CP06 y P2 con CP07. |
| 2 | ¿Cada partición inválida tiene su propio caso, una a la vez? | Sí | P3 con CP08, P4 con CP09 y P5 con CP10, cada una con las demás entradas válidas. |
| 3 | ¿Cada borde tiene un caso en el límite y otro justo encima? | No aplica | No hay bordes numéricos (paso 3). |
| 4 | ¿Cada salida distinta aparece en algún caso? | Sí | Validada (CP06), no validada (CP07, CP09), sin autorización (CP08) y servicio no disponible (CP10). |
| 5 | ¿Se aplicaron los lineamientos que tocan? | Sí | Vacío (CP11). «Repetir» está cubierto por CP05 y CP19. |
| 6 | ¿Ningún par de casos prueba lo mismo? | Sí | Cada CP cubre una partición distinta. |

##### 4.1.C.3 Prueba de componente (`tests/componente/test_cu01_componente.py`)

**Paso 1 · Delimitar.** Componente «Registro de cliente»: ControladorRegistrarCliente, Cliente, AutorizacionDatos, RegistroClientes y ValidadorIdentidad. Las cinco clases son reales. Su interfaz hacia afuera es `registrarDatos(...)` y `autorizarDatos(acepta)`. Fuera del componente, y simulado, solo queda el servicio de validación de identidad.

**Paso 2 · Interfaces internas**

| Interfaz | Entre | Tipo |
| :--- | :--- | :--- |
| registrarDatos / autorizarDatos | :InterfazApp y ControladorRegistrarCliente | De parámetros (interfaz del componente) |
| validarIdentidad(validador) y validar(...) | Cliente y ValidadorIdentidad | Procedimental |
| consultar(...) | ValidadorIdentidad y el servicio externo | Procedimental (síncrona) hacia afuera |
| Clientes guardados | RegistroClientes, leído por este y por otros controladores (CU02) | De memoria compartida |

**Paso 3 · Errores posibles**

| Interfaz | Error | Qué podría pasar |
| :--- | :--- | :--- |
| validar(...) → consultar(...) | Mal uso | Pasar los parámetros en otro orden, o el número de documento como nombre |
| consultar(...) | Mala comprensión | El servicio responde un código distinto de VALIDADA («OK», «validada») y se toma como validado |
| RegistroClientes | Temporización | Dos registros del mismo documento empiezan antes de que alguno guarde |
| autorizarDatos | Mal uso de la secuencia | Se llama sin un `registrarDatos` previo |

**Paso 4 · Casos (lineamientos de Sommerville)**

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP12 | El servicio recibe los datos correctos (mal uso) | RF01 | Registro completo de CC 1088000001, «Ana Gómez» | El servicio recibió exactamente («CC», «1088000001», «Ana Gómez») | Componente · lineamiento 1 |
| CP13 | Un código desconocido no registra (mala comprensión) | RF01 | Servicio responde «OK» | Resultado distinto de REGISTRADO; documento no existe | Componente |
| CP14 | Registros intercalados no duplican (temporización) | RF22 | Dos controladores sobre el mismo RegistroClientes; ambos `registrarDatos`, luego ambos `autorizarDatos(True)` | REGISTRADO y YA_REGISTRADO; `cantidad()` = 1 | Componente · lineamiento 4 |
| CP15 | Servicio caído (hacer fallar al llamado) | RF01 | Servicio que no responde | Resultado distinto de REGISTRADO; `cantidad()` = 0; una sola consulta | Componente · lineamiento 5 |
| CP16 | Cliente sin correo (referencia nula) | CU01 paso 1 | Correo nulo | Hueco: [VALIDAR con gerencia comercial · V08] | Componente · lineamiento 2 (hueco) |
| CP17 | Autorizar sin registro en curso (mal uso de la secuencia) | CU01 garantías mínimas | `autorizarDatos(True)` sin `registrarDatos` | SinRegistroEnCurso; `cantidad()` = 0; servicio sin llamadas | Componente |

El lineamiento 3 (muchos más mensajes de los esperados) no aplica: el componente no envía mensajes asíncronos. El volumen se prueba en rendimiento (4.1.C.5).

**Lista de chequeo de la prueba de componente**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Está claro qué clases forman el componente y cuál es su interfaz? | Sí | Paso 1. |
| 2 | ¿Cada interfaz interna tiene al menos un caso? | Sí | Parámetros: CP17. Procedimental: CP12 y CP13. Memoria compartida: CP14. |
| 3 | ¿Hay casos para mal uso, mala comprensión y temporización? | Sí | CP12 y CP17 (mal uso), CP13 (mala comprensión) y CP14 (temporización). |
| 4 | ¿Las clases del componente son reales y solo lo externo se simula? | Sí | `_componente()` arma las clases reales de `microcreditos.clientes`; solo `ServicioValidacionSimulado` es simulado. |
| 5 | ¿Algún caso hace fallar o tardar a un colaborador? | Sí | CP15: el servicio no responde. |
| 6 | ¿Se revisa el efecto en todas las clases, no solo la respuesta? | Sí | Además de la respuesta, se revisan RegistroClientes (`cantidad`, `existe`) y lo que recibió el servicio (`llamadas`). |

##### 4.1.C.4 Prueba del sistema (`tests/sistema/test_cu01_sistema.py`)

Un caso por escenario de CU01, a través de `ControladorRegistrarCliente` y no de la pantalla. Todas las clases son reales y el servicio de validación está en su ambiente de pruebas (fixture `servicio_validacion`). Todas las pruebas son de regresión; CP18 es la prueba de humo.

| CP | Propósito | Origen | Entradas | Salida esperada en todo el sistema | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP18 | Escenario principal | RF01, RNF02 | CC 1088000001, «Ana Gómez», 3001234567, ana@correo.co; acepta | Respuestas AUTORIZACION_REQUERIDA y REGISTRADO; `buscar` devuelve el cliente con estado «Identidad validada» y autorización a las 2027-03-15 10:30:00; una consulta al servicio | Sistema · humo |
| CP19 | Extensión 2a | RF22 | Mismo documento por segunda vez | YA_REGISTRADO; el servicio no se consulta otra vez; `cantidad()` = 1 | Sistema |
| CP20 | Extensión 3a: lo que se prohíbe | RNF02 | No acepta | SIN_AUTORIZACION; el servicio no recibe datos; `cantidad()` = 0 | Sistema · prohibición |
| CP21 | Extensión 4a: lo que se prohíbe | RF01 | Servicio responde NO_VALIDADA | IDENTIDAD_NO_VALIDADA; el documento no existe | Sistema · prohibición |
| CP22 | Extensión 4b | RF01 | Servicio que no responde | Resultado distinto de REGISTRADO; el documento no existe. El mensaje y lo que sigue son un hueco [VALIDAR con cumplimiento · V05] | Sistema |

**Lista de chequeo del sistema (preguntas 1 a 3)**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Cada escenario del caso de uso tiene al menos un caso? | Sí | Principal (CP18), 2a (CP19), 3a (CP20), 4a (CP21) y 4b (CP22). |
| 2 | ¿Los componentes son reales y lo externo está en ambiente de pruebas? | Sí, con una salvedad | Las clases son reales. El ambiente de pruebas del proveedor todavía no existe: la fixture lo reemplaza por un simulado con el contrato supuesto [VALIDAR con TI · V35]. |
| 3 | ¿Las aserciones revisan el efecto en todo el sistema, no solo la pantalla? | Sí | Revisan la respuesta, el RegistroClientes, la autorización guardada y las llamadas al servicio. |

##### 4.1.C.5 Prueba de rendimiento (en el documento)

| Elemento | Decisión |
| :--- | :--- |
| Requerimiento | RNF10 (propuesto): el 95 % de los registros se completa en menos de 30 s, medidos desde que el cliente autoriza hasta que recibe la respuesta, con la carga de una hora de quincena [VALIDAR con TI y gerencia comercial · V09]. |
| Perfil operacional (hora de quincena) | Consultar «Mi crédito» 55 % (1.100), pagar cuota 25 % (500), solicitar crédito 15 % (300), otras 5 % (100). Total: 2.000 operaciones por hora [SUPUESTO · S11] [VALIDAR con gerencia comercial · V10]. Dentro de «otras», el registro se toma como el total de esas 100 operaciones, como cota superior. |
| Carga (CP23) | 100 registros por hora, junto con las otras 1.900 operaciones del perfil, durante 1 hora. |
| Esfuerzo (CP24) | El doble: 200 registros por hora y 3.800 operaciones más, hasta ver cómo falla. |
| Qué se mide | Tiempo de cada `autorizarDatos`, desde la petición hasta la respuesta. Se guarda cada tiempo, no solo el promedio. También el máximo, los errores y los registros perdidos o duplicados. |
| Cómo se calcula el percentil 95 | Se ordenan los n tiempos de menor a mayor y se toma el valor de la posición ⌈0,95 × n⌉. Con 100 registros, es el valor número 95. |
| Con qué se compara | Con el umbral de RNF10 (30 s), no con el promedio. |
| Ambiente | Copia del ambiente de la nube corporativa (RNF06), con el servicio de validación en su ambiente de pruebas. El tiempo de ese servicio puede no ser igual al de producción [VALIDAR con TI · V09]. |
| Herramienta | No se entrega guion de carga en esta fase. |

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP23 | Carga de quincena | RNF10 | 100 registros/h + 1.900 operaciones/h del perfil, 1 h | Percentil 95 del tiempo de registro < 30 s | Rendimiento · carga |
| CP24 | Esfuerzo al doble | RNF10, RF22 | 200 registros/h + 3.800 operaciones/h | Falla suave: más lento, pero ningún registro perdido ni duplicado. «Falla suave» es criterio del equipo [VALIDAR con TI · V26] | Rendimiento · esfuerzo |

##### 4.1.C.6 Prueba de usuario (en el documento)

| Tipo | Quién y dónde | Para qué |
| :--- | :--- | :--- |
| Alfa | Tres asesores comerciales hacen de clientes junto con el equipo durante una semana, con sus propios celulares [SUPUESTO] [VALIDAR con gerencia comercial · V11] | Encontrar problemas pronto: textos de la autorización, datos que se piden |
| Beta | Clientes reales que se registran en tiendas aliadas de Pereira y Dosquebradas durante un mes, en su propio celular [VALIDAR con gerencia comercial · V11] | Ver el registro con mala señal, con prisa y en celulares viejos (RNF04) |
| Aceptación | Gerencia comercial y oficial de cumplimiento, con los resultados de la beta | Decidir si se acepta CU01 |

**Las seis etapas de la aceptación**

| Etapa | En CU01 |
| :--- | :--- |
| 1. Criterios | CP25 a CP27, acordados antes de probar con gerencia comercial y cumplimiento. |
| 2. Planear | Una semana de alfa y un mes de beta [VALIDAR con gerencia comercial · V11]; tiendas y dispositivos por definir. |
| 3. Derivar pruebas | De cada criterio: observación de la tarea (CP25), matriz de dispositivos (CP26) y revisión de registros (CP27). |
| 4. Ejecutar | En las tiendas, con clientes reales y la versión beta. |
| 5. Negociar | Si un criterio falla, comercial y cumplimiento deciden qué se corrige antes de aceptar. RNF02 no es negociable porque es ley. |
| 6. Aceptar o rechazar | Decisión formal de gerencia comercial y cumplimiento. |

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP25 | Los clientes se registran sin ayuda | CU01 | Clientes de la beta, observados | Al menos 8 de cada 10 completan el registro sin ayuda. Cifra propuesta por el equipo [VALIDAR con gerencia comercial · V11] | Usuario · aceptación |
| CP26 | El registro funciona en Android 9 | RNF04 | Celulares con Android 9 en la beta | Ningún registro falla por la versión del sistema operativo. Cuántos dispositivos [VALIDAR con TI · V12] | Usuario · beta |
| CP27 | Nadie queda registrado sin autorización | RNF02 | Todos los clientes registrados en la beta | Cada cliente registrado tiene autorización con fecha y hora (0 excepciones) | Usuario · aceptación |

**Lista de chequeo de rendimiento y aceptación (Sesión 07)**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿La carga sigue un perfil operacional, con su fuente o su `[VALIDAR]`? | Sí | Perfil de 4.1.C.5, marcado V10. |
| 2 | ¿Hay prueba de carga y prueba de esfuerzo? | Sí | CP23 y CP24. |
| 3 | ¿Se reporta la medida que pide el RNF? | Sí | Percentil 95 (RNF10). |
| 4 | ¿El ambiente se parece al real? | Parcial | Copia de la nube corporativa; el servicio de validación de pruebas puede no tener la latencia real (V09). |
| 5 | ¿Los criterios de aceptación se acordaron antes de probar? | No todavía | CP25 a CP27 están escritos antes de probar, pero aún no los confirman comercial y cumplimiento (V11). |
| 6 | ¿Prueban usuarios reales en su entorno? | Sí | Beta en tiendas aliadas. |

##### 4.1.C.7 Prueba del camino (`tests/camino/test_cu01_camino.py`)

Operación elegida: `ControladorRegistrarCliente.autorizarDatos(acepta)`. Es la de más decisiones en CU01. El pseudocódigo es de diseño [SUPUESTO]: cuando exista el código real, el grafo y V(G) se recalculan sobre él.

```text
1   si clienteEnRegistro es nulo:
2       lanzar SinRegistroEnCurso
3   si no acepta:
4       descartar clienteEnRegistro; responder SIN_AUTORIZACION
5   clienteEnRegistro.autorizarTratamiento(reloj.ahora())
    resultado = clienteEnRegistro.validarIdentidad(validador)      ← puede lanzar ServicioNoDisponible
6       [ServicioNoDisponible] descartar; responder SERVICIO_NO_DISPONIBLE
7   si resultado ≠ VALIDADA:
8       descartar; responder IDENTIDAD_NO_VALIDADA
9   clientes.guardar(clienteEnRegistro)                            ← puede lanzar DocumentoDuplicado
10      [DocumentoDuplicado] descartar; responder YA_REGISTRADO
11  descartar; responder REGISTRADO
12  fin
```

Grafo de flujo (archivo, no se incluye como figura): `diagramas/CU01_grafo_autorizarDatos.png`. Nodos predicado: 1, 3, 5, 7 y 9; una excepción posible es una decisión. No hay condiciones compuestas (sin `and` ni `or`).

| Forma | Cálculo |
| :--- | :--- |
| Aristas y nodos | 16 aristas (1-2, 1-3, 2-12, 3-4, 3-5, 4-12, 5-6, 5-7, 6-12, 7-8, 7-9, 8-12, 9-10, 9-11, 10-12, 11-12) y 12 nodos: 16 − 12 + 2 = **6** |
| Nodos predicado | 5 predicados + 1 = **6** |
| Regiones | 5 regiones cerradas + la exterior = **6** |

| CP | Camino | Nodos | Arista nueva | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :-- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| CP28 | C1 | 1-2-12 | 1→2 | Sin registro en curso | CU01 garantías mínimas | `autorizarDatos(True)` sin registro en curso | SinRegistroEnCurso | Camino |
| CP29 | C2 | 1-3-4-12 | 3→4 | No acepta | RNF02 | Registro en curso; acepta = falso | SIN_AUTORIZACION; servicio sin llamadas | Camino |
| CP30 | C3 | 1-3-5-6-12 | 5→6 | Servicio no disponible | RF01 | Servicio que no responde | Resultado distinto de REGISTRADO; nada guardado. Mensaje: [VALIDAR con cumplimiento · V05] | Camino |
| CP31 | C4 | 1-3-5-7-8-12 | 7→8 | Identidad no validada | RF01 | Servicio responde NO_VALIDADA | IDENTIDAD_NO_VALIDADA; nada guardado | Camino |
| CP32 | C5 | 1-3-5-7-9-10-12 | 9→10 | Documento duplicado al guardar | RF22 | Otro cliente con el mismo documento guardado entre las dos operaciones | YA_REGISTRADO; `cantidad()` = 1 | Camino |
| CP33 | C6 | 1-3-5-7-9-11-12 | 9→11 | Registro completo | RF01, RNF02 | Servicio responde VALIDADA | REGISTRADO; autorización guardada con su hora | Camino |

Comparación con la caja negra: los seis caminos ya los recorrían CP17, CP20, CP22, CP21, CP14 y CP18. La prueba del camino lo confirma con una medida y deja una prueba unitaria por camino. Hay que medir la cobertura de ramas cuando exista el código (`pytest --cov --cov-branch`): no se puede medir sin código.

**Lista de chequeo de la prueba del camino (Sesión 08)**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Cada condición simple es su propio nodo predicado? | Sí | Un predicado por `si` o por excepción; no hay condiciones compuestas. |
| 2 | ¿V(G) da lo mismo calculada de dos formas? | Sí | 6 por aristas y nodos, por predicados y por regiones. |
| 3 | ¿Hay tantos caminos como V(G) y cada uno trae una arista nueva? | Sí | C1 a C6, columna «Arista nueva». |
| 4 | ¿Cada camino tiene datos concretos que lo fuerzan? | Sí | Columna «Datos». |
| 5 | ¿La salida esperada de cada caso sale del requerimiento? | Sí | Columna «Salida esperada y fuente». |
| 6 | ¿La cobertura de ramas medida es completa? | No verificable | No hay código todavía; se mide en la fase de validación. |

#### 4.1.D Fila de la matriz de trazabilidad

| Requerimiento | Paso de CU01 | Diseño | Diagrama | Casos de prueba |
| :--- | :--- | :--- | :--- | :--- |
| RF01 | 4, 4a, 4b | Cliente.validarIdentidad, ValidadorIdentidad.validar | CU01_DSD_autorizarDatos, CU01_DCD | CP02, CP03, CP06, CP07, CP09, CP10, CP11, CP12, CP13, CP15, CP18, CP21, CP22, CP30, CP31, CP33, CP77 |
| RNF02 | 2, 3, 5, 3a | Cliente.autorizarTratamiento, AutorizacionDatos | CU01_DSD_autorizarDatos, CU01_DCD | CP01, CP08, CP18, CP20, CP27, CP29, CP33, CP77 |
| RF22 | 2, 2a | RegistroClientes.existe, RegistroClientes.guardar | CU01_DSD_registrarDatos, CU01_DSD_autorizarDatos, CU01_DCD | CP04, CP05, CP14, CP19, CP24, CP32, CP77 |
| RNF04 | Requerimiento especial | (todo CU01 en la app) | — | CP26, CP77 |
| RNF10 | Requerimiento especial | ControladorRegistrarCliente.autorizarDatos | CU01_DSD_autorizarDatos | CP23, CP24, CP77 |
| RNF07 | Requerimiento especial | Sistema completo (propiedad emergente) | — | CP79 |

#### 4.1.E Listas de chequeo diligenciadas

Cada técnica ya tiene su lista en 4.1.C. Aquí va la lista del caso de prueba, aplicada a CP01–CP33:

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Tiene identificador y una frase que dice qué se prueba? | Sí | Columnas «CP» y «Propósito» de cada tabla; docstring de cada prueba. |
| 2 | ¿Cita el requerimiento o caso de uso del que sale? | Sí | Columna «Origen». CP16, CP17, CP25 y CP28 citan el caso de uso porque ningún requerimiento las cubre. |
| 3 | ¿Las entradas son valores concretos? | Sí, con una salvedad | Documento 1088000001, fecha 2027-03-15 10:30:00, códigos del servicio. CP23 a CP27 usan cifras propuestas, marcadas V09 a V12. |
| 4 | ¿La salida esperada sale del requerimiento y se escribió antes de ejecutar? | Sí | No existe código: todo se escribió antes. |
| 5 | ¿Se puede decir sin discutir si pasa o falla? | No en todos | Los huecos CP11 y CP16 no tienen salida esperada. CP22 y CP30 afirman solo lo que exige RF01. |
| 6 | ¿Las dudas del requerimiento quedaron marcadas `[VALIDAR]`? | Sí | V05, V07, V08, V09, V10, V11 y V12. |

#### 4.1.F Riesgos y huecos que ningún requerimiento cubre

| ID | Hueco o riesgo | Impacto | Responsable |
| :-- | :--- | :--- | :--- |
| H01-1 | Correo obligatorio u opcional (CP16) | Un cliente sin correo no puede recibir la decisión por correo (RF03 en CU03) | Gerencia comercial · V08 |
| H01-2 | Unicidad por número o por tipo y número de documento | RF22 puede rechazar a dos personas distintas (CC y CE con el mismo número) | Cumplimiento · V06 |
| H01-3 | Qué evidencia valida la identidad; la foto se toma en CU02 | El KYC de CU01 puede no ser suficiente para RF01 | Cumplimiento · V03 |
| H01-4 | Formato del documento (CP11) | Se registran documentos vacíos o mal escritos | Cumplimiento · V07 |
| H01-5 | Servicio de validación caído (CP22, CP30) | El cliente no puede registrarse y no se sabe si se reintenta | Cumplimiento · V05 |
| H01-6 | Ninguna fuente de los insumos da RNF10 | La prueba de rendimiento de CU01 compara contra una cifra que nadie pidió | TI y gerencia comercial · V09 |

#### 4.1.G `[VALIDAR]` y [SUPUESTO] de CU01

V02, V03, V04, V05, V06, V07, V08, V09, V10, V11, V12, V31, V32, V35 · S01 a S07, S11, S12. El detalle está en la sección 7.

### 4.2 CU03 Evaluar solicitud

#### 4.2.A Caso de uso

**Sobre el actor principal.** El contexto del curso asocia CU03 al analista de riesgo, por la revisión manual (RF10, RF20). Pero la evaluación automática ocurre en la misma sentada en que el cliente envía su solicitud: CU02 paso 8 «inicia CU03», y RNF01 promete la decisión en menos de 30 s. En cambio, el analista decide la revisión manual otro día (hasta 1 día hábil, RF20): por la prueba del EBP, eso es otro caso de uso. Por eso aquí el actor principal es el cliente solicitante, y el analista es un interesado que recibe las solicitudes en revisión manual. Esta interpretación se registra para que el docente la confirme [VALIDAR con el docente · V13] [SUPUESTO · S08].

| Sección | Contenido |
| :--- | :--- |
| Nombre | CU03 Evaluar solicitud |
| Nivel | Subfunción incluida por CU02 (paso 8), en la misma sentada |
| Actor principal | Cliente solicitante: envió la solicitud en CU02 y espera la decisión. |
| Actores de apoyo | Servicio de listas restrictivas (SARLAFT) [SUPUESTO: servicio externo · S05] [VALIDAR con cumplimiento · V04]; centrales de riesgo; proveedor de correo (RF03). |
| Interesados | Cliente: decisión rápida (RNF01). Gerencia de riesgo: puntaje y decisión según la política (RF02, RF23). Cumplimiento: quien esté en listas queda rechazado y el motivo es reservado (RF04, RF18). Gerencia comercial: notificación de la decisión (RF03) y capacidad en quincena (RNF03). Analista de riesgo: recibe las solicitudes «En revisión manual» y las decide en otro caso de uso (RF20). |
| Precondiciones | La solicitud está «En evaluación», completa, y es de un cliente registrado (CU01, CU02). |
| Disparador | CU02 paso 8: el sistema registra la solicitud enviada e inicia CU03. |
| Garantías mínimas | Ninguna solicitud se aprueba sin consultar las listas restrictivas (RF04). Todo rechazo queda con su motivo (RF11). |
| Garantías de éxito | La solicitud queda «Aprobada» o «Rechazada» con su puntaje y, si es un rechazo, con su motivo. El cliente queda notificado (RF03). |

**Escenario principal de éxito**

1. El sistema consulta si el solicitante aparece en las listas restrictivas (RF04).
2. El sistema consulta a las centrales de riesgo el puntaje de riesgo del solicitante, entre 0 y 1000 (RF02).
3. El sistema compara el puntaje con el puntaje mínimo de aprobación y registra la decisión «Aprobada» (RF23).
4. El sistema notifica la decisión al cliente en la app y por correo (RF03).

**Extensiones**

| Extensión | Qué pasa | Requerimiento |
| :--- | :--- | :--- |
| 1a | El solicitante aparece en las listas restrictivas: el sistema registra la decisión «Rechazada» con el motivo real, su fecha, hora y regla, marcado solo para cumplimiento, y sigue en el paso 4 con un mensaje de rechazo general que no revela el motivo. | RF04, RF11, RF18 |
| 2a | Las centrales no responden en 10 s: el sistema registra la solicitud «En revisión manual» y sigue en el paso 4 con un aviso al cliente. | RF10 |
| 2b | Las centrales devuelven un puntaje fuera del rango de 0 a 1000: el sistema no decide con ese puntaje, registra la solicitud «En revisión manual» y sigue en el paso 4 con un aviso al cliente. | RF24 |
| 3a | El puntaje es menor que el mínimo: el sistema registra la decisión «Rechazada» con su motivo, fecha, hora y regla, y sigue en el paso 4. | RF23, RF11 |
| 4a | El correo no se puede entregar: la decisión queda registrada y la notificación por correo queda pendiente de reenvío. | RF25 |

**Requerimientos especiales:** RNF01, RNF03 y RNF07.

**Frecuencia:** hasta 500 solicitudes por hora en quincena (RNF03).

**Lo que este caso de uso no decide (huecos)**

- H03-1: la decisión del analista en revisión manual y su escalamiento (RF20). Es otro caso de uso, que los insumos no traen.
- H03-2: qué pasa si el servicio de listas no responde. Se sabe lo que no puede pasar: aprobar sin consultar (RF04) [VALIDAR con cumplimiento · V20].
- H03-3: qué pasa si la respuesta de las centrales llega cuando la solicitud ya está «En revisión manual» [VALIDAR con gerencia de riesgo · V19].
- H03-4: un cliente sin correo no puede recibir la notificación por correo (RF03) [VALIDAR con gerencia comercial · V21].
- H03-5: qué pasa si se pide evaluar una solicitud que ya tiene decisión [VALIDAR con gerencia de riesgo · V22].
- H03-6: si el motivo de un rechazo por puntaje también es solo para cumplimiento. RF18 solo lo dice para las listas [VALIDAR con cumplimiento · V23].
- H03-7: si alguien aparece en listas y además las centrales no responden, el diseño rechaza: las listas se consultan primero (RF04). El orden lo confirma cumplimiento [VALIDAR con cumplimiento · V18].
- H03-8: por qué canal llega el aviso de RF10. El diseño usa la misma notificación de la decisión (app y correo) [SUPUESTO · S10] [VALIDAR con gerencia comercial · V24].
- H03-9: RF02 dice «calcular» el puntaje, pero en el diseño el puntaje lo entregan las centrales. Hay que confirmar si la app hace algún cálculo propio [VALIDAR con gerencia de riesgo · V38].

#### 4.2.B Diseño GRASP

##### 4.2.B.1 Operaciones del sistema (DSS)

Archivo `diagramas/CU03_DSS.png` (fuente `CU03_DSS.mmd`, editable `CU03_DSS.drawio`). No se incluye como figura: el documento solo muestra los diagramas del diseño con el controlador (DSD y DCD).

| Operación del sistema | Parámetros | Respuesta | Pasos del caso de uso |
| :--- | :--- | :--- | :--- |
| evaluarSolicitud | numeroSolicitud | La decisión: «Aprobada», «Rechazada» o «En revisión manual» | 1 a 4 y todas las extensiones |

`evaluarSolicitud` no la envía un actor desde una pantalla. La genera el sistema al terminar `autorizarYEnviar()` de CU02 (paso 8). Así se registra para que el docente lo confirme [VALIDAR con el docente · V36].

Mensajes del DSS:

| N.º | Mensaje | Emisor | Receptor |
| :-- | :--- | :--- | :--- |
| inicio | CU02 P7: autorizarYEnviar() | Cliente | :App de microcréditos |
| P1 | consultar(documento) | :App de microcréditos | Servicio de listas restrictivas |
| P1 | enListas | Servicio de listas restrictivas | :App de microcréditos |
| P2 | consultar(documento, timeout) | :App de microcréditos | Centrales de riesgo |
| P2 | puntaje | Centrales de riesgo | :App de microcréditos |
| 2a | sin respuesta en 10 s | Nota sobre :App de microcréditos y Centrales de riesgo | — |
| 2b | puntaje fuera de 0 a 1000 | Centrales de riesgo | :App de microcréditos |
| P4 | decisión en la app | :App de microcréditos | Cliente |
| P4 | enviar(correo, mensaje) | :App de microcréditos | Proveedor de correo |
| 4a | error de entrega | Proveedor de correo | :App de microcréditos |

La extensión 2a no tiene mensaje de respuesta (las centrales no responden); se dibuja como nota sobre las dos líneas de vida. 1a y 3a no tienen mensajes propios: cambian la decisión que viaja en P4.

##### 4.2.B.2 Tipo de controlador

**Decisión: controlador de caso de uso `ControladorEvaluarSolicitud`.** Una fachada `AppMicrocreditos` juntaría las operaciones de todos los casos de uso (controlador inflado). Además, CU03 se dispara desde CU02: un controlador propio permite que `ControladorSolicitarCredito` (CU02) lo invoque sin conocer las clases de la evaluación (bajo acoplamiento entre casos de uso). CU03 tiene una sola operación, así que no hay estado de conversación que guardar.

##### 4.2.B.3 Operación, controlador, colaboradores y patrones

| Operación del sistema | Controlador | Colaboradores | Patrón que lo justifica |
| :--- | :--- | :--- | :--- |
| evaluarSolicitud | ControladorEvaluarSolicitud | RegistroSolicitudes (`buscar`, `guardar`), Reloj (`ahora`), Evaluacion (`evaluar`, `decidir`), Solicitud (`documentoCliente`, `registrarDecision`), MotivoRechazo (`create`), ConsultorListas (`consultar`), ConsultorCentrales (`consultar`), Notificador (`notificarDecision`) | Controlador; Experto (Evaluacion decide con el puntaje y la política; Solicitud cambia su propio estado y guarda su motivo); Creador (Solicitud crea MotivoRechazo porque lo contiene, criterio 1); Bajo acoplamiento (ConsultorListas, ConsultorCentrales y Notificador son los únicos que conocen los servicios externos); Alta cohesión (RegistroSolicitudes solo guarda y busca) |

**Quién crea cada objeto (Creador)**

| Objeto | Candidatos | Criterios | Elegido |
| :--- | :--- | :--- | :--- |
| MotivoRechazo | Solicitud | 1 (lo contiene) y 4 (recibe regla y fecha en `registrarDecision`) | **Sí** |
| MotivoRechazo | Evaluacion | 4 (conoce la regla) | No: Solicitud lo contiene. |

Evaluacion, los consultores y el notificador no se crean en este caso de uso. Se arman una vez, al iniciar la aplicación, y el controlador los recibe al construirse.

##### 4.2.B.4 DSD de `evaluarSolicitud`

Figura `diagramas/CU03_DSD_evaluarSolicitud.png` (fuente `.mmd`, editable `.drawio`).

![CU03_DSD_evaluarSolicitud](diagramas/CU03_DSD_evaluarSolicitud.png)

| N.º | Mensaje | Emisor | Receptor |
| :-- | :--- | :--- | :--- |
| 1 | evaluarSolicitud(numeroSolicitud) | :ControladorSolicitarCredito | :ControladorEvaluarSolicitud |
| 1.1 | buscar(numeroSolicitud) | :ControladorEvaluarSolicitud | solicitudes:RegistroSolicitudes |
| 1.2 | ahora() | :ControladorEvaluarSolicitud | reloj:Reloj |
| 1.3 | evaluar(s, fechaHora) | :ControladorEvaluarSolicitud | evaluacion:Evaluacion |
| 1.3.1 | documentoCliente() | evaluacion:Evaluacion | s:Solicitud |
| 1.3.2 | consultar(documento) | evaluacion:Evaluacion | consultorListas:ConsultorListas |
| 1.3.2.1 | consultar(documento) | consultorListas:ConsultorListas | Servicio de listas restrictivas |
| 1.3.3 | consultar(documento) | evaluacion:Evaluacion | consultorCentrales:ConsultorCentrales |
| 1.3.3.1 | consultar(documento, timeout) | consultorCentrales:ConsultorCentrales | Centrales de riesgo |
| 1.3.4 | decidir(enListas, respondieron, puntaje, minimo) | evaluacion:Evaluacion | evaluacion:Evaluacion |
| 1.3.5 | registrarDecision(decision, fechaHora, regla, puntaje) | evaluacion:Evaluacion | s:Solicitud |
| 1.3.5.1 | create(regla, fechaHora, soloCumplimiento) | s:Solicitud | m:MotivoRechazo |
| 1.3.6 | notificarDecision(numeroSolicitud, cliente, mensaje) | evaluacion:Evaluacion | notificador:Notificador |
| 1.3.6.1 | enviar(correo, mensaje) | notificador:Notificador | Proveedor de correo |
| 1.4 | guardar(s) | :ControladorEvaluarSolicitud | solicitudes:RegistroSolicitudes |

Fragmentos: `opt` [no está en listas] alrededor de 1.3.3 (extensión 1a: no se consulta a las centrales). Dentro, un `alt` con la respuesta de las centrales: puntaje, TiempoAgotado (2a) o PuntajeFueraDeRango (2b). Después, `opt` [decision = Rechazada] alrededor de 1.3.5.1 (1a y 3a) y `opt` [el correo falla] alrededor del registro del pendiente (4a).

Reglas que aplica cada paso (para el código):

- `decidir`: si está en listas → «Rechazada»; si las centrales no respondieron (o dieron un puntaje fuera de rango) → «En revisión manual»; si el puntaje es igual o mayor que el mínimo → «Aprobada»; si no → «Rechazada».
- `regla` del motivo: «RF04» si está en listas y «RF23» si el puntaje no alcanza. `soloCumplimiento` es verdadero cuando la regla es RF04 (RF18).
- Mensaje al cliente: uno para «Aprobada», el mismo mensaje general para todo rechazo (así nunca revela las listas, RF18) y uno para «En revisión manual». Los textos exactos los define comercial [SUPUESTO · S10].

##### 4.2.B.5 DCD

Figura `diagramas/CU03_DCD.png`; editable `CU03_DCD.drawio`. Los dos salen de `diagramas/dcd.py`.

![CU03_DCD](diagramas/CU03_DCD.png)

| Clase | Atributos | Operaciones | Patrón |
| :--- | :--- | :--- | :--- |
| ControladorEvaluarSolicitud | (vacío: solo roles *solicitudes*, *evaluacion*, *reloj*) | evaluarSolicitud(numeroSolicitud) | Controlador |
| Evaluacion | puntajeMinimo | evaluar(solicitud, fechaHora), decidir(enListas, respondieron, puntaje, minimo) | Experto |
| Solicitud | numero, monto, estado, puntaje | documentoCliente(), registrarDecision(decision, fechaHora, regla, puntaje) | Experto; Creador de MotivoRechazo |
| MotivoRechazo | regla, fechaHora, soloCumplimiento | — | Creado por Solicitud |
| ConsultorListas | — | consultar(documento) | Bajo acoplamiento |
| ConsultorCentrales | tiempoMaximoSegundos | consultar(documento) | Bajo acoplamiento |
| Notificador | buzonApp, pendientes | notificarDecision(numeroSolicitud, cliente, mensaje) | Bajo acoplamiento |
| RegistroSolicitudes | — | buscar(numeroSolicitud), guardar(solicitud) | Alta cohesión |
| Reloj | — | ahora() | Bajo acoplamiento |
| Cliente (de CU01) | numeroDocumento, correo | — | — |

| Asociación | Rol | Multiplicidad |
| :--- | :--- | :--- |
| ControladorEvaluarSolicitud → RegistroSolicitudes | *solicitudes* | 1 |
| ControladorEvaluarSolicitud → Evaluacion | *evaluacion* | 1 |
| ControladorEvaluarSolicitud → Reloj | *reloj* | 1 |
| RegistroSolicitudes → Solicitud | *registradas* | 0..* |
| Evaluacion → ConsultorListas | *consultorListas* | 1 |
| Evaluacion → ConsultorCentrales | *consultorCentrales* | 1 |
| Evaluacion → Notificador | *notificador* | 1 |
| Solicitud → Cliente | *solicitante* | 1 |
| Solicitud → MotivoRechazo | *motivoRechazo* | 0..1 |
| Evaluacion ⇢ Solicitud | dependencia (parámetro de evaluar) | — |
| Notificador ⇢ Cliente | dependencia (parámetro de notificarDecision) | — |

##### 4.2.B.6 Valores de prueba

El puntaje mínimo de aprobación no existe en los insumos. Las pruebas usan 600 como valor de prueba y lo pasan como parámetro de `Evaluacion`; no es un valor del negocio [SUPUESTO · S09] [VALIDAR con gerencia de riesgo · V14].

##### 4.2.B.7 Contrato que esperan las pruebas (módulo `microcreditos.evaluacion`)

| Elemento | Contrato |
| :--- | :--- |
| `Solicitud(numero, cliente, monto)` | Nace en «En evaluación», sin puntaje ni motivo. `documentoCliente()` devuelve `cliente.numeroDocumento` y lanza `SolicitudIncompleta` si no hay cliente. `registrarDecision(decision, fechaHora, regla=None, puntaje=None)` deja el estado en `decision` y guarda el puntaje. Si la decisión es «Rechazada», crea `MotivoRechazo(regla, fechaHora, soloCumplimiento=(regla == "RF04"))`. Fuera de «En evaluación» lanza `TransicionInvalida` [SUPUESTO; VALIDAR con gerencia de riesgo · V19]. |
| `MotivoRechazo(regla, fechaHora, soloCumplimiento)` | Atributos con esos nombres. |
| `Evaluacion(consultorListas, consultorCentrales, notificador, puntajeMinimo)` | `evaluar(solicitud, fechaHora)` aplica las reglas de 4.2.B.4 y devuelve la decisión. `decidir(enListas, respondieron, puntaje, minimo)` devuelve «Rechazada», «En revisión manual» o «Aprobada». |
| `ConsultorListas(servicio)` | `consultar(documento)` devuelve `servicio.consultar(documento)`. Si el servicio lanza `TimeoutError` o `ConnectionError`, lanza `ServicioListasNoDisponible`. |
| `ConsultorCentrales(central, tiempoMaximoSegundos=10)` | `consultar(documento)` llama `central.consultar(documento, timeout=tiempoMaximoSegundos)`. Si la central lanza `TimeoutError`, lanza `TiempoAgotado`. Si el puntaje está fuera de 0 a 1000, lanza `PuntajeFueraDeRango`. |
| `Notificador(proveedorCorreo)` | `notificarDecision(numeroSolicitud, cliente, mensaje)` agrega `(numeroSolicitud, mensaje)` a `buzonApp` y llama `proveedorCorreo.enviar(cliente.correo, mensaje)`. Si el proveedor falla, agrega `numeroSolicitud` a `pendientes` y no propaga el error (RF25). |
| `RegistroSolicitudes()` | `guardar(solicitud)` y `buscar(numero)`. |
| `ControladorEvaluarSolicitud(solicitudes, evaluacion, reloj)` | `evaluarSolicitud(numeroSolicitud)` devuelve la decisión. |
| Excepciones | `TiempoAgotado`, `PuntajeFueraDeRango`, `SolicitudIncompleta`, `ServicioListasNoDisponible`, `TransicionInvalida`. |
| Servicios externos (simulados en las pruebas) | Listas: `consultar(documento) -> bool`. Centrales: `consultar(documento, timeout) -> int`. Correo: `enviar(correo, texto)`. Contratos supuestos [VALIDAR con TI · V35]. |

##### 4.2.B.8 Lista de chequeo del Controlador

| # | Pregunta | Resultado | Evidencia en el modelo |
| :-: | :--- | :--- | :--- |
| 1 | ¿Cada operación del DSS llega al controlador? | Sí | La única operación, `evaluarSolicitud`, es el mensaje 1 del DSD y la operación de `ControladorEvaluarSolicitud` en el DCD. |
| 2 | ¿La interfaz está libre de reglas? | Sí | Quien la invoca (`:ControladorSolicitarCredito`, CU02) solo envía el número de la solicitud. |
| 3 | ¿Cada operación es una o dos llamadas? | **No cumple** | Hace 4 llamadas: 1.1 buscar, 1.2 ahora, 1.3 evaluar y 1.4 guardar. Al dominio solo va una (1.3); las otras son persistencia y reloj. Se propone contarlas aparte [VALIDAR con el docente · V31]. |
| 4 | ¿El controlador está libre de datos del dominio? | Sí | Compartimiento de atributos vacío en el DCD. No compara puntajes ni decide: eso lo hace `Evaluacion.decidir`. |
| 5 | ¿El tipo de controlador está justificado? | Sí | Sección 4.2.B.2. |
| 6 | ¿Se cumplen los otros cuatro patrones? | Sí | Experto: `Evaluacion.decidir` y `Solicitud.registrarDecision`. Creador: `Solicitud` crea `MotivoRechazo`. Bajo acoplamiento: los consultores y el notificador son los únicos que conocen los servicios externos. Alta cohesión: `RegistroSolicitudes`. |

**Incoherencias de la sección 6.5 del contexto.** Ninguna es de CU03. La de `ControladorSolicitarCredito` (CU02) toca a CU03 en un punto: allí la evaluación se crea con `create()` en el mensaje 1.1.2 de `autorizarYEnviar`. En este diseño, CU02 llama a `evaluarSolicitud` y no crea la evaluación. Cuando se diseñe CU02 hay que alinear ese mensaje [VALIDAR con el docente · V36].

#### 4.2.C Las siete pruebas de CU03

Puntaje mínimo usado en todas las pruebas: 600, valor de prueba [SUPUESTO · S09] [VALIDAR con gerencia de riesgo · V14]. Si riesgo define otro valor, cambian las entradas de CP41 a CP46, no la forma de las pruebas.

##### 4.2.C.1 Prueba de unidad (`tests/unidad/test_cu03_unidad.py`)

Clases probadas: Solicitud, ConsultorCentrales y Notificador. Se simulan solo las centrales y el proveedor de correo.

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP34 | Registrar una aprobación | RF23 | Solicitud S-0001; `registrarDecision("Aprobada", 2027-03-15 10:30, puntaje=800)` | estado «Aprobada»; puntaje 800; sin motivo de rechazo | Unidad |
| CP35 | Un rechazo guarda su motivo con fecha, hora y regla | RF11, RF23 | `registrarDecision("Rechazada", 2027-03-15 10:30, regla="RF23", puntaje=450)` | Motivo con regla «RF23» y fecha 2027-03-15 10:30 | Unidad |
| CP36 | El motivo de un rechazo por listas es solo para cumplimiento | RF18, RF04 | `registrarDecision("Rechazada", …, regla="RF04")` | `soloCumplimiento` verdadero | Unidad |
| CP37 | Se consulta a las centrales con un máximo de 10 s | RF10 | `consultar("1088000002")` | Las centrales reciben («1088000002», 10) | Unidad |
| CP38 | Sin respuesta de las centrales se informa TiempoAgotado | RF10 | Centrales que no responden | Lanza TiempoAgotado | Unidad |
| CP39 | Correo caído: la notificación queda pendiente | RF25 | Proveedor caído; `notificarDecision("S-0001", cliente, …)` | `pendientes` = [«S-0001»]; no se lanza error | Unidad |
| CP40 | La notificación va a la app y al correo | RF03 | Cliente con luis@correo.co | Queda en `buzonApp` y se envía a luis@correo.co | Unidad |

**Lista de chequeo de la prueba de unidad**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Prueba un solo comportamiento y su nombre dice cuál? | Sí | Por ejemplo, `test_notificador_correo_caido_queda_pendiente`. |
| 2 | ¿Se ven sus tres partes? | Sí | Preparación, llamada y aserción separadas por línea en blanco. |
| 3 | ¿La salida esperada sale del requerimiento, no del código? | Sí | Columna «Origen». CP34 y CP35 dependen del mínimo [VALIDAR · V14]. |
| 4 | ¿Funciona sola, sin depender de otra prueba ni del orden? | Sí | `_solicitud()` crea objetos nuevos en cada prueba. |
| 5 | ¿Usa objetos simulados en lugar de servicios externos reales? | Sí | `CentralesSimuladas` y `ProveedorCorreoSimulado`. |
| 6 | ¿Se ejecuta automáticamente y en segundos? | Sí | El «no responde» de las centrales es una excepción inmediata: no se esperan 10 s. |

##### 4.2.C.2 Particiones y valores límite (`tests/particiones/test_cu03_particiones.py`)

Operaciones: `Evaluacion.decidir(enListas, respondieron, puntaje, minimo)` y `ConsultorCentrales.consultar(documento)`.

**Paso 1 · Condiciones**

| Entrada | Condición | Tipo (Pressman) | Fuente |
| :--- | :--- | :--- | :--- |
| puntaje (en `decidir`) | Igual o mayor que el mínimo → aprobada; menor → rechazada | Rango con un umbral | RF23 [VALIDAR · V14] |
| puntaje (en `consultar`) | Entre 0 y 1000 | Rango | RF02, RF24 |
| enListas | Aparece o no | Sí o no | RF04 |
| respondieron | Las centrales respondieron o no | Sí o no | RF10 |

**Paso 2 · Particiones**

| Partición | Condición | Tipo | Salida esperada |
| :--- | :--- | :--- | :--- |
| P1 | puntaje de mínimo a 1000 | Válida | «Aprobada» |
| P2 | puntaje de 0 a mínimo − 1 | Válida (salida de rechazo) | «Rechazada» |
| P3 | puntaje de las centrales menor que 0 | Inválida | PuntajeFueraDeRango |
| P4 | puntaje de las centrales mayor que 1000 | Inválida | PuntajeFueraDeRango |
| P5 | Está en listas | Inválida | «Rechazada»: la cubre CP75 (camino, misma operación) |
| P6 | Centrales sin respuesta | Inválida | «En revisión manual»: la cubre CP76 (camino, misma operación) |

**Paso 3 · Valores límite**

| Borde | Valor exacto | Valor del otro lado | Duda |
| :--- | :--- | :--- | :--- |
| Mínimo de aprobación | 600 (CP43) | 599 (CP44) | RF23 dice «igual o mayor»; el borde está marcado [VALIDAR · V14] |
| Límite inferior de RF02 | 0 (CP45 en `decidir`, CP48 en `consultar`) | −1 (CP47) | — |
| Límite superior de RF02 | 1000 (CP46 en `decidir`, CP49 en `consultar`) | 1001 (CP50) | — |
| 10 s de RF10 | No se puede probar en unidad | — | El tiempo lo corta la librería de la central, no nuestro código. Se verifica en la prueba de rendimiento (CP71) [VALIDAR los 10 s con TI · V17] |

**Paso 4 · Lineamientos.** Primero y último del rango: 0 y 1000. Entrada vacía y referencia nula: solicitud sin cliente (CP55). Repetir la misma entrada: evaluar dos veces (CP68).

**Paso 5 · Tabla de casos**

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP41 | P1, valor típico | RF23 | Sin listas; respondieron; puntaje 800; mínimo 600 | «Aprobada» | Partición válida |
| CP42 | P2, valor típico | RF23 | Puntaje 450 | «Rechazada» | Partición válida |
| CP43 | Borde: valor exacto del mínimo | RF23 | Puntaje 600 | «Aprobada» [VALIDAR con gerencia de riesgo · V14] | Límite |
| CP44 | Borde: valor anterior | RF23 | Puntaje 599 | «Rechazada» | Límite |
| CP45 | Extremo inferior del rango | RF02, RF23 | Puntaje 0 | «Rechazada» | Límite |
| CP46 | Extremo superior del rango | RF02, RF23 | Puntaje 1000 | «Aprobada» | Límite |
| CP47 | P3: justo debajo de 0 | RF24 | Centrales devuelven −1 | PuntajeFueraDeRango | Partición inválida |
| CP48 | Borde inferior válido | RF02 | Centrales devuelven 0 | 0 | Límite |
| CP49 | Borde superior válido | RF02 | Centrales devuelven 1000 | 1000 | Límite |
| CP50 | P4: justo encima de 1000 | RF24 | Centrales devuelven 1001 | PuntajeFueraDeRango | Partición inválida |

**Lista de chequeo de particiones y límites**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Cada partición válida tiene al menos un caso? | Sí | P1 con CP41 y P2 con CP42. |
| 2 | ¿Cada partición inválida tiene su propio caso, una a la vez? | Sí | P3 con CP47, P4 con CP50, P5 con CP75 y P6 con CP76. |
| 3 | ¿Cada borde tiene un caso en el límite y otro justo encima? | Sí | 600/599, 0/−1 y 1000/1001. El borde de 10 s no aplica en unidad (paso 3). |
| 4 | ¿Cada salida distinta aparece en algún caso? | Sí | Aprobada, Rechazada, En revisión manual (CP76) y PuntajeFueraDeRango. |
| 5 | ¿Se aplicaron los lineamientos que tocan? | Sí | Paso 4. |
| 6 | ¿Ningún par de casos prueba lo mismo? | Sí | Un caso por partición o borde. Los bordes 0 y 1000 se prueban en dos operaciones distintas, porque cada una tiene su propia regla. |

##### 4.2.C.3 Prueba de componente (`tests/componente/test_cu03_componente.py`)

**Paso 1 · Delimitar.** Componente «Evaluación»: Evaluacion, ConsultorListas, ConsultorCentrales y Notificador, más la Solicitud que se evalúa. Todos reales. Interfaz hacia afuera: `evaluar(solicitud, fechaHora)`. Fuera del componente, y simulados: el servicio de listas, las centrales y el proveedor de correo.

**Paso 2 · Interfaces internas**

| Interfaz | Entre | Tipo |
| :--- | :--- | :--- |
| evaluar(solicitud, fechaHora) | Quien pide y Evaluacion | De parámetros |
| consultar(documento) | Evaluacion y ConsultorListas (y este con el servicio) | Procedimental |
| consultar(documento) | Evaluacion y ConsultorCentrales (y este con las centrales) | Procedimental, con tiempo máximo |
| notificarDecision(...) y enviar(...) | Evaluacion, Notificador y el proveedor de correo | Paso de mensajes |
| Estado de la solicitud | Evaluacion escribe; RegistroSolicitudes y el analista leen | De memoria compartida |

**Paso 3 · Errores posibles**

| Interfaz | Error | Qué podría pasar |
| :--- | :--- | :--- |
| consultar(documento) | Mal uso | Enviar el número de la solicitud en vez del documento del cliente |
| consultar(documento) a centrales | Temporización | Responden después de los 10 s, cuando la solicitud ya está en revisión manual |
| consultar(documento) a centrales | Mala comprensión | Puntaje fuera de 0 a 1000 que se usa sin revisarlo |
| notificarDecision | Falla del llamado | El correo cae y se pierde la decisión |
| evaluar | Mal uso | Solicitud sin cliente |

**Paso 4 · Casos**

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP51 | Centrales sin respuesta | RF10 | Centrales que no responden | «En revisión manual»; aviso en el buzón de la app | Componente · lineamiento 5 |
| CP52 | Respuesta tardía de las centrales | RF10 | Solicitud ya en revisión manual; llega puntaje 800 | Hueco: [VALIDAR con gerencia de riesgo · V19] | Componente · lineamiento 4 (hueco) |
| CP53 | Puntaje 1001 (mala comprensión) | RF24 | Centrales devuelven 1001 | «En revisión manual» | Componente · lineamiento 1 |
| CP54 | Puntaje 1000 (extremo válido) | RF02, RF23 | Centrales devuelven 1000 | «Aprobada» | Componente · lineamiento 1 |
| CP55 | Solicitud sin cliente | RF02 | Solicitud con cliente nulo | SolicitudIncompleta; no se consultan servicios ni se notifica | Componente · lineamiento 2 |
| CP56 | Correo caído | RF25 | Puntaje 800; proveedor caído | «Aprobada»; `pendientes` = [«S-0001»] | Componente · lineamiento 5 |
| CP57 | Se consulta con el documento del cliente | RF02, RF04 | Cliente con documento 1088000002 | Listas y centrales reciben «1088000002» | Componente · mal uso |
| CP58 | Servicio de listas caído | RF04 | Servicio de listas que no responde | La solicitud no queda «Aprobada». El resto es un hueco [VALIDAR con cumplimiento · V20] | Componente · lineamiento 5 (hueco) |
| CP59 | En listas y centrales caídas a la vez | RF04 | En listas; centrales que no responden | «Rechazada» (orden [VALIDAR con cumplimiento · V18]) | Componente · lineamiento 4 |
| CP60 | Volumen de una hora de quincena | RNF03 | 500 solicitudes evaluadas seguidas | 500 decididas; 500 notificaciones en el buzón | Componente · lineamiento 3 |

**Lista de chequeo de la prueba de componente**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Está claro qué clases forman el componente y cuál es su interfaz? | Sí | Paso 1. |
| 2 | ¿Cada interfaz interna tiene al menos un caso? | Sí | Parámetros: CP55. Listas: CP57, CP58. Centrales: CP51, CP53. Mensajes: CP56, CP60. Memoria compartida: CP52. |
| 3 | ¿Hay casos para mal uso, mala comprensión y temporización? | Sí | CP55 y CP57 (mal uso), CP53 (mala comprensión), CP52 y CP59 (temporización y orden). |
| 4 | ¿Las clases del componente son reales y solo lo externo se simula? | Sí | `_componente()` arma las clases reales; solo los tres servicios son simulados. |
| 5 | ¿Algún caso hace fallar o tardar a un colaborador? | Sí | CP51, CP56 y CP58. |
| 6 | ¿Se revisa el efecto en todas las clases, no solo la respuesta? | Sí | Estado de la solicitud, `buzonApp` y `pendientes` del notificador, y `llamadas` de los servicios. |

##### 4.2.C.4 Prueba del sistema (`tests/sistema/test_cu03_sistema.py`)

A través de `ControladorEvaluarSolicitud`, con RegistroSolicitudes y todas las clases reales, y los servicios externos en su ambiente de pruebas (fixtures `servicio_listas`, `centrales` y `proveedor_correo`). La solicitud S-0001 se guarda antes, como la dejaría CU02. Todas las pruebas son de regresión; CP61 es la prueba de humo.

| CP | Propósito | Origen | Entradas | Salida esperada en todo el sistema | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP61 | Escenario principal | RF02, RF23, RF03 | S-0001; sin listas; puntaje 800 | Devuelve «Aprobada»; guardada «Aprobada» con puntaje 800; un mensaje en la app; correo a luis@correo.co | Sistema · humo |
| CP62 | Extensión 1a, y lo que RF18 prohíbe | RF04, RF11, RF18 | Aparece en listas | «Rechazada»; motivo («RF04», 2027-03-15 10:30, solo cumplimiento); ningún mensaje al cliente menciona «lista», «restrictiva» ni «SARLAFT» | Sistema · prohibición |
| CP63 | Extensión 2a | RF10 | Centrales que no responden | «En revisión manual»; guardada así; un aviso en la app | Sistema |
| CP64 | Extensión 2b | RF24 | Centrales devuelven −1 | «En revisión manual» | Sistema |
| CP65 | Extensión 3a | RF23, RF11, RF03 | Puntaje 450 | «Rechazada»; motivo («RF23», 2027-03-15 10:30); notificado en la app y por correo | Sistema |
| CP66 | Extensión 4a | RF25 | Proveedor de correo caído | «Aprobada» guardada; `pendientes` = [«S-0001»] | Sistema |
| CP67 | Combinación con CU01: cliente sin correo | RF03 | Cliente con correo nulo | Hueco: [VALIDAR con gerencia comercial · V21] | Sistema (hueco) |
| CP68 | Evaluar dos veces la misma solicitud | CU03 (precondición) | Segunda llamada con S-0001 | Hueco: [VALIDAR con gerencia de riesgo · V22] | Sistema (hueco) |

**Lista de chequeo del sistema (preguntas 1 a 3)**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Cada escenario del caso de uso tiene al menos un caso? | Sí | Principal (CP61), 1a (CP62), 2a (CP63), 2b (CP64), 3a (CP65) y 4a (CP66). |
| 2 | ¿Los componentes son reales y lo externo está en ambiente de pruebas? | Sí, con una salvedad | Igual que en CU01: los ambientes de pruebas de los proveedores no existen todavía; las fixtures los reemplazan [VALIDAR con TI · V35]. |
| 3 | ¿Las aserciones revisan el efecto en todo el sistema, no solo la pantalla? | Sí | Solicitud guardada, motivo, buzón, pendientes y correos enviados. |

##### 4.2.C.5 Prueba de rendimiento (en el documento)

| Elemento | Decisión |
| :--- | :--- |
| Requerimientos | RNF01: el 95 % de las decisiones en menos de 30 s, con la carga de RNF03 [VALIDAR · V25]. RNF03: 500 solicitudes por hora los días 14 a 16 y 29 a 31, con disponibilidad ≥ 99,5 %. |
| Perfil operacional | El mismo de 4.1.C.5 [VALIDAR · V10]. CU03 corre una vez por cada solicitud (15 % del perfil). Para llegar a 500 solicitudes por hora con esa mezcla, la carga total es 500 ÷ 0,15 ≈ 3.333 operaciones por hora. |
| Carga (CP69) | 500 evaluaciones por hora durante 1 hora, junto con el resto del perfil (≈ 2.833 operaciones más). |
| Esfuerzo (CP70) | 1.000 evaluaciones por hora (el doble), hasta ver cómo falla. |
| Colaborador lento (CP71) | 500 por hora, con centrales que tardan 8 s (menos que los 10 s de RF10). |
| Qué se mide | Tiempo de cada `evaluarSolicitud`, desde que CU02 la invoca hasta que la decisión está guardada. Se guardan los tiempos uno por uno. También el máximo, los errores y las solicitudes perdidas o evaluadas dos veces. |
| Percentil 95 | Se ordenan los n tiempos y se toma el de la posición ⌈0,95 × n⌉. Con 500 evaluaciones, es el número 475. |
| Con qué se compara | 30 s (RNF01). Nunca el promedio. |
| Disponibilidad | 99,5 % no se puede medir en una prueba de una hora: se mide en la operación de la beta [VALIDAR con TI · V28]. |
| Ambiente | Copia del ambiente de la nube corporativa (RNF06), con los servicios de listas, centrales y correo en sus ambientes de pruebas [VALIDAR con TI · V35]. |

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP69 | Carga de quincena | RNF01, RNF03 | 500 evaluaciones/h + resto del perfil, 1 h | Percentil 95 < 30 s; 500 decididas; 0 perdidas | Rendimiento · carga |
| CP70 | Esfuerzo al doble | RNF03 | 1.000 evaluaciones/h | Falla suave: más lento, ninguna solicitud perdida ni evaluada dos veces. Criterio del equipo [VALIDAR con TI · V26] | Rendimiento · esfuerzo |
| CP71 | Carga con centrales lentas | RNF01, RF10 | 500/h; centrales tardan 8 s | Percentil 95 < 30 s; ninguna solicitud pasa a revisión manual (8 s < 10 s) | Rendimiento · carga |

##### 4.2.C.6 Prueba de usuario (en el documento)

| Tipo | Quién y dónde | Para qué |
| :--- | :--- | :--- |
| Alfa | Analista de riesgo con el equipo, una semana, revisando las decisiones automáticas de solicitudes de prueba [VALIDAR con gerencia de riesgo · V27] | Que cada decisión tenga un motivo comprensible y conforme a la política |
| Beta | Clientes reales de tiendas aliadas que reciben su decisión, durante un mes [VALIDAR con gerencia comercial · V27] | Que el mensaje llegue y no revele las listas |
| Aceptación | Gerencia de riesgo, cumplimiento y gerencia comercial | Decidir si se acepta CU03 |

**Las seis etapas de la aceptación**

| Etapa | En CU03 |
| :--- | :--- |
| 1. Criterios | CP72 a CP74, más CP69 (RNF01), acordados antes de probar [VALIDAR · V27]. |
| 2. Planear | Alfa de una semana con el analista; beta de un mes en tiendas aliadas. |
| 3. Derivar pruebas | Muestra de decisiones (CP72), revisión de mensajes (CP73) y conteo de notificaciones (CP74). |
| 4. Ejecutar | Con la versión beta y los servicios externos de pruebas o reales, según autorice TI. |
| 5. Negociar | RF04 y RF18 no se negocian (regulador y cumplimiento). El texto de los mensajes y los reintentos de correo sí. |
| 6. Aceptar o rechazar | Decisión formal de riesgo, cumplimiento y comercial. |

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP72 | Todo rechazo tiene un motivo completo | RF11 | Muestra de los rechazos de la alfa, revisada por el analista de riesgo | Cada rechazo tiene fecha, hora y regla (0 excepciones) | Usuario · alfa |
| CP73 | Ningún mensaje revela las listas | RF18 | Todos los mensajes de rechazo enviados en la beta | 0 mensajes mencionan las listas restrictivas | Usuario · beta |
| CP74 | Las decisiones llegan al cliente | RF03 | Decisiones de la beta | El porcentaje de decisiones notificadas en la app y por correo lo fija comercial [VALIDAR con gerencia comercial · V27] | Usuario · beta |

**Lista de chequeo de rendimiento y aceptación (Sesión 07)**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿La carga sigue un perfil operacional, con su fuente o su `[VALIDAR]`? | Sí | Perfil de 4.1.C.5 (V10); 3.333 operaciones por hora. |
| 2 | ¿Hay prueba de carga y prueba de esfuerzo? | Sí | CP69, CP71 y CP70. |
| 3 | ¿Se reporta la medida que pide el RNF? | Sí | Percentil 95 (RNF01). La disponibilidad se mide aparte (V28). |
| 4 | ¿El ambiente se parece al real? | Parcial | Depende de los ambientes de pruebas de los proveedores (V35). |
| 5 | ¿Los criterios de aceptación se acordaron antes de probar? | No todavía | Escritos antes de probar, sin confirmar (V27). |
| 6 | ¿Prueban usuarios reales en su entorno? | Sí | Analista en la alfa; clientes en la beta. |

##### 4.2.C.7 Prueba del camino (`tests/camino/test_cu03_camino.py`)

Operación: `Evaluacion.decidir(enListas, respondieron, puntaje, minimo)`, la que reúne RF04, RF10 y RF23. El pseudocódigo es de diseño [SUPUESTO]: se recalcula con el código real.

```text
1   si enListas:
2       devolver "Rechazada"
3   si no respondieron:
4       devolver "En revisión manual"
5   si puntaje >= minimo:
6       devolver "Aprobada"
7   devolver "Rechazada"
8   fin
```

Grafo de flujo (archivo, no se incluye como figura): `diagramas/CU03_grafo_decidir.png`. Nodos predicado: 1, 3 y 5. No hay condiciones compuestas. Atención: si riesgo confirma que el rango 0–1000 se revisa dentro de `decidir` y no en ConsultorCentrales (RF24), la condición «puntaje < 0 o puntaje > 1000» es compuesta y suma dos nodos predicado (V(G) = 6).

| Forma | Cálculo |
| :--- | :--- |
| Aristas y nodos | 10 aristas (1-2, 1-3, 2-8, 3-4, 3-5, 4-8, 5-6, 5-7, 6-8, 7-8) y 8 nodos: 10 − 8 + 2 = **4** |
| Nodos predicado | 3 + 1 = **4** |
| Regiones | 3 cerradas + la exterior = **4** |

| Camino | Nodos | Arista nueva | CP | Datos (mínimo 600) | Salida esperada y fuente |
| :--- | :--- | :--- | :-- | :--- | :--- |
| C1 | 1-2-8 | 1→2 | CP75 | En listas; respondieron; puntaje 800 | «Rechazada» (RF04) |
| C2 | 1-3-4-8 | 3→4 | CP76 | Sin listas; no respondieron | «En revisión manual» (RF10) |
| C3 | 1-3-5-6-8 | 5→6 | CP41 | Sin listas; respondieron; 800 | «Aprobada» (RF23) |
| C4 | 1-3-5-7-8 | 5→7 | CP42 | Sin listas; respondieron; 450 | «Rechazada» (RF23) |

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP75 | Camino C1: aparece en listas | RF04 | `decidir(True, True, 800, 600)` | «Rechazada» | Camino |
| CP76 | Camino C2: centrales sin respuesta | RF10 | `decidir(False, False, None, 600)` | «En revisión manual» | Camino |

C3 y C4 no se duplican: CP41 y CP42 ya los recorren sobre la misma operación y al mismo nivel (unidad). Lo que el grafo destapó: el orden de las decisiones da prioridad a las listas sobre RF10 [VALIDAR con cumplimiento · V18], y el signo `>=` del nodo 5 decide el borde [VALIDAR con gerencia de riesgo · V14].

**Lista de chequeo de la prueba del camino**

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Cada condición simple es su propio nodo predicado? | Sí | Tres `si` simples. |
| 2 | ¿V(G) da lo mismo calculada de dos formas? | Sí | 4 por las tres formas. |
| 3 | ¿Hay tantos caminos como V(G) y cada uno trae una arista nueva? | Sí | C1 a C4. |
| 4 | ¿Cada camino tiene datos concretos que lo fuerzan? | Sí | Columna «Datos». |
| 5 | ¿La salida esperada de cada caso sale del requerimiento? | Sí | RF04, RF10 y RF23. |
| 6 | ¿La cobertura de ramas medida es completa? | No verificable | Sin código todavía. |

#### 4.2.D Fila de la matriz de trazabilidad

| Requerimiento | Paso de CU03 | Diseño | Diagrama | Casos de prueba |
| :--- | :--- | :--- | :--- | :--- |
| RF04 | 1, 1a | ConsultorListas.consultar, Evaluacion.decidir | CU03_DSD_evaluarSolicitud, CU03_DCD | CP36, CP57, CP58, CP59, CP62, CP75, CP78 |
| RF02 | 2 | ConsultorCentrales.consultar, Solicitud.documentoCliente | CU03_DSD_evaluarSolicitud, CU03_DCD | CP45, CP46, CP48, CP49, CP54, CP55, CP57, CP61 |
| RF10 | 2a | ConsultorCentrales.consultar, Evaluacion.decidir | CU03_DSD_evaluarSolicitud | CP37, CP38, CP51, CP52, CP63, CP71, CP76, CP78 |
| RF24 | 2b | ConsultorCentrales.consultar | CU03_DSD_evaluarSolicitud | CP47, CP50, CP53, CP64 |
| RF23 | 3, 3a | Evaluacion.decidir, Solicitud.registrarDecision | CU03_DSD_evaluarSolicitud, CU03_DCD | CP34, CP35, CP41, CP42, CP43, CP44, CP45, CP46, CP54, CP61, CP65, CP78 |
| RF11 | 1a, 3a | Solicitud.registrarDecision, MotivoRechazo | CU03_DSD_evaluarSolicitud, CU03_DCD | CP35, CP62, CP65, CP72, CP78 |
| RF18 | 1a | MotivoRechazo.soloCumplimiento, mensaje general de Evaluacion | CU03_DSD_evaluarSolicitud, CU03_DCD | CP36, CP62, CP73, CP78 |
| RF03 | 4 | Notificador.notificarDecision | CU03_DSD_evaluarSolicitud, CU03_DCD | CP40, CP61, CP65, CP67, CP74, CP78 |
| RF25 | 4a | Notificador.notificarDecision | CU03_DSD_evaluarSolicitud | CP39, CP56, CP66, CP78 |
| RNF01 | Requerimiento especial | ControladorEvaluarSolicitud.evaluarSolicitud | CU03_DSD_evaluarSolicitud | CP69, CP71, CP78 |
| RNF03 | Requerimiento especial | Todo el componente | — | CP60, CP69, CP70 |
| RNF07 | Requerimiento especial | Sistema completo | — | CP79 |

#### 4.2.E Listas de chequeo diligenciadas

Lista del caso de prueba aplicada a CP34–CP76:

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | ¿Tiene identificador y una frase que dice qué se prueba? | Sí | Columnas «CP» y «Propósito»; docstrings. |
| 2 | ¿Cita el requerimiento o caso de uso del que sale? | Sí | Columna «Origen». CP68 cita el caso de uso porque ningún requerimiento lo cubre. |
| 3 | ¿Las entradas son valores concretos? | Sí, con una salvedad | Puntajes, documentos y fechas concretos. El mínimo 600 es un valor de prueba (S09). |
| 4 | ¿La salida esperada sale del requerimiento y se escribió antes de ejecutar? | Sí | Columna «Origen»; no hay código. |
| 5 | ¿Se puede decir sin discutir si pasa o falla? | No en todos | Los huecos CP52, CP58 (en parte), CP67 y CP68. CP43 depende de V14. |
| 6 | ¿Las dudas del requerimiento quedaron marcadas `[VALIDAR]`? | Sí | V14 a V24 y V27. |

#### 4.2.F Riesgos y huecos que ningún requerimiento cubre

| ID | Hueco o riesgo | Impacto | Responsable |
| :-- | :--- | :--- | :--- |
| H03-1 | No hay caso de uso para la decisión del analista ni para el escalamiento de RF20 | Las solicitudes en revisión manual quedan sin flujo definido | Gerencia de riesgo y docente · V13 |
| H03-2 | Servicio de listas caído (CP58) | Riesgo regulatorio si se aprueba sin consultar | Cumplimiento · V20 |
| H03-3 | Respuesta tardía de las centrales (CP52) | Una solicitud en revisión manual podría cambiar sola | Gerencia de riesgo · V19 |
| H03-4 | Cliente sin correo (CP67) | RF03 no se puede cumplir para ese cliente | Gerencia comercial · V21 |
| H03-5 | Reevaluar una solicitud ya decidida (CP68) | Una decisión podría cambiar o duplicarse | Gerencia de riesgo · V22 |
| H03-6 | Visibilidad del motivo de rechazo por puntaje | El asesor podría ver motivos reservados | Cumplimiento · V23 |
| H03-7 | No hay puntaje mínimo de aprobación en los insumos | RF23 no es verificable con un valor del negocio | Gerencia de riesgo · V14 |
| H03-8 | RF02 dice «calcular», pero el diseño obtiene el puntaje de las centrales | Puede faltar un cálculo propio | Gerencia de riesgo · V38 |

#### 4.2.G `[VALIDAR]` y [SUPUESTO] de CU03

V13 a V28, V31, V35, V36 y V38 · S05, S08, S09, S10, S11 y S12. El detalle está en la sección 7.

## 5. Matriz de trazabilidad y matriz de comprobación

La matriz se arma con las filas D de cada caso de uso (4.1.D y 4.2.D). `trazabilidad/verificar.py --generar` la reescribe en `trazabilidad/matriz.md` y `trazabilidad/matriz.csv`, y comprueba que coincida con las tablas de casos de prueba.

### 5.1 Matriz de trazabilidad

| Requerimiento | CU | Paso | Diseño | Diagrama | Casos de prueba |
| :-- | :-- | :--- | :--- | :--- | :--- |
| RF01 | CU01 | 4, 4a, 4b | Cliente.validarIdentidad, ValidadorIdentidad.validar | CU01_DSD_autorizarDatos, CU01_DCD | CP02, CP03, CP06, CP07, CP09, CP10, CP11, CP12, CP13, CP15, CP18, CP21, CP22, CP30, CP31, CP33, CP77 |
| RNF02 | CU01 | 2, 3, 5, 3a | Cliente.autorizarTratamiento, AutorizacionDatos | CU01_DSD_autorizarDatos, CU01_DCD | CP01, CP08, CP18, CP20, CP27, CP29, CP33, CP77 |
| RF22 | CU01 | 2, 2a | RegistroClientes.existe, RegistroClientes.guardar | CU01_DSD_registrarDatos, CU01_DSD_autorizarDatos, CU01_DCD | CP04, CP05, CP14, CP19, CP24, CP32, CP77 |
| RNF04 | CU01 | Requerimiento especial | (todo CU01 en la app) | — | CP26, CP77 |
| RNF07 | CU01 | Requerimiento especial | Sistema completo (propiedad emergente) | — | CP79 |
| RNF07 | CU03 | Requerimiento especial | Sistema completo | — | CP79 |
| RNF10 | CU01 | Requerimiento especial | ControladorRegistrarCliente.autorizarDatos | CU01_DSD_autorizarDatos | CP23, CP24, CP77 |
| RF04 | CU03 | 1, 1a | ConsultorListas.consultar, Evaluacion.decidir | CU03_DSD_evaluarSolicitud, CU03_DCD | CP36, CP57, CP58, CP59, CP62, CP75, CP78 |
| RF02 | CU03 | 2 | ConsultorCentrales.consultar, Solicitud.documentoCliente | CU03_DSD_evaluarSolicitud, CU03_DCD | CP45, CP46, CP48, CP49, CP54, CP55, CP57, CP61 |
| RF10 | CU03 | 2a | ConsultorCentrales.consultar, Evaluacion.decidir | CU03_DSD_evaluarSolicitud | CP37, CP38, CP51, CP52, CP63, CP71, CP76, CP78 |
| RF23 | CU03 | 3, 3a | Evaluacion.decidir, Solicitud.registrarDecision | CU03_DSD_evaluarSolicitud, CU03_DCD | CP34, CP35, CP41, CP42, CP43, CP44, CP45, CP46, CP54, CP61, CP65, CP78 |
| RF11 | CU03 | 1a, 3a | Solicitud.registrarDecision, MotivoRechazo | CU03_DSD_evaluarSolicitud, CU03_DCD | CP35, CP62, CP65, CP72, CP78 |
| RF18 | CU03 | 1a | MotivoRechazo.soloCumplimiento, mensaje general de Evaluacion | CU03_DSD_evaluarSolicitud, CU03_DCD | CP36, CP62, CP73, CP78 |
| RF03 | CU03 | 4 | Notificador.notificarDecision | CU03_DSD_evaluarSolicitud, CU03_DCD | CP40, CP61, CP65, CP67, CP74, CP78 |
| RF24 | CU03 | 2b | ConsultorCentrales.consultar | CU03_DSD_evaluarSolicitud | CP47, CP50, CP53, CP64 |
| RF25 | CU03 | 4a | Notificador.notificarDecision | CU03_DSD_evaluarSolicitud | CP39, CP56, CP66, CP78 |
| RNF01 | CU03 | Requerimiento especial | ControladorEvaluarSolicitud.evaluarSolicitud | CU03_DSD_evaluarSolicitud | CP69, CP71, CP78 |
| RNF03 | CU03 | Requerimiento especial | Todo el componente | — | CP60, CP69, CP70 |

### 5.2 Matriz de comprobación (cuántos CP de cada tipo cubren cada requerimiento)

Columnas: Uni. unidad · Par. partición · Lím. límite · Lin. lineamiento · Com. componente · Sis. sistema · Cam. camino · Ren. rendimiento · Usu. usuario · Ver. versión · Hue. huecos.

| Req. | Uni. | Par. | Lím. | Lin. | Com. | Sis. | Cam. | Ren. | Usu. | Ver. | Hue. |
| :-- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| RF01 | 2 | 4 | 0 | 1 | 3 | 3 | 3 | 0 | 0 | 1 | 1 |
| RNF02 | 1 | 1 | 0 | 0 | 0 | 2 | 2 | 0 | 1 | 1 | 0 |
| RF22 | 2 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 0 |
| RNF04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| RNF07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| RNF10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 |
| RF04 | 1 | 0 | 0 | 0 | 3 | 1 | 1 | 0 | 0 | 1 | 1 |
| RF02 | 0 | 0 | 4 | 0 | 3 | 1 | 0 | 0 | 0 | 0 | 0 |
| RF10 | 2 | 0 | 0 | 0 | 2 | 1 | 1 | 1 | 0 | 1 | 1 |
| RF23 | 2 | 2 | 4 | 0 | 1 | 2 | 0 | 0 | 0 | 1 | 0 |
| RF11 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 1 | 1 | 0 |
| RF18 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 |
| RF03 | 1 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 1 | 1 | 1 |
| RF24 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| RF25 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 |
| RNF01 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 | 1 | 0 |
| RNF03 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 2 | 0 | 0 | 0 |

## 6. Prueba de versiones

La prueba de versiones la hace un equipo que no programó, sobre una versión congelada. Sus casos salen de los requerimientos y de escenarios creíbles, y termina en una decisión: se entrega o no. En este alcance se escriben los escenarios y el criterio antes de probar. No hay versión que probar todavía (fase 3).

### 6.1 Escenario de CU01 (CP77)

Jhon Fredy tiene 41 años y vende arepas en un puesto de Dosquebradas. Usa un celular con Android 9 y casi no revisa su correo. Quiere registrarse para pedir un crédito antes de la temporada.

| Momento de la historia | Requerimiento | Qué se debe observar |
| :--- | :--- | :--- |
| Escribe sus datos y, al ver la autorización de datos, la rechaza porque desconfía | RNF02 | No queda registrado y sus datos no llegan al servicio de validación |
| Vuelve a empezar y esta vez autoriza | RNF02 | La autorización queda con fecha y hora |
| El servicio valida su identidad | RF01 | Queda registrado con identidad validada |
| Su hermano intenta registrarse por error con el número de documento de Jhon Fredy | RF22 | Se le informa que el cliente ya existe; sigue habiendo un solo registro |
| Todo ocurre en su celular Android 9 | RNF04 | Ningún paso falla por la versión |
| Desde que autoriza hasta que lo informan pasan pocos segundos | RNF10 | El tiempo queda dentro del umbral propuesto (se mide en CP23) |

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP77 | Escenario de registro de Jhon Fredy | RF01, RNF02, RF22, RNF04, RNF10 | La historia anterior, en la versión congelada | Cada «qué se debe observar» se cumple | Versión · escenario |

### 6.2 Escenario de CU03 (CP78)

Jhon Fredy, ya registrado, pide $1.200.000 (CU02). Ese día las centrales tardan 8 s y el proveedor de correo está caído.

| Momento de la historia | Requerimiento | Qué se debe observar |
| :--- | :--- | :--- |
| La solicitud pasa a evaluación y no aparece en listas | RF04 | Se consultan las centrales |
| Las centrales responden en 8 s, antes de los 10 s | RF10 | La solicitud no pasa a revisión manual |
| El puntaje es 610 y el mínimo de prueba es 600 | RF23 | Queda «Aprobada» [VALIDAR el mínimo · V14] |
| La decisión llega en menos de 30 s | RNF01 | Tiempo observado < 30 s (el percentil se mide en CP69) |
| El correo no se puede enviar | RF25, RF03 | La decisión queda guardada, llega al buzón de la app y el correo queda pendiente |
| Su vecina Rosa, que aparece en listas, pide un crédito el mismo día | RF04, RF11, RF18 | Rosa recibe un rechazo general; el motivo real queda con fecha, hora y regla, solo para cumplimiento |

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP78 | Escenario de evaluación de Jhon Fredy y Rosa | RF04, RF10, RF23, RNF01, RF25, RF03, RF11, RF18 | La historia anterior | Cada «qué se debe observar» se cumple | Versión · escenario |

Lo que el escenario destapa: el reenvío del correo pendiente ocurre otro día y no tiene caso de uso ni plazo (V16). Además, si Jhon Fredy no hubiera tenido correo, RF03 no se podría cumplir (V21).

### 6.3 Propiedad emergente RNF07 (CP79)

| CP | Propósito | Origen | Entradas | Salida esperada | Tipo |
| :-- | :--- | :--- | :--- | :--- | :--- |
| CP79 | Seguridad de los datos personales en la versión integrada | RNF07 | Inspección de la configuración de cifrado (tránsito y reposo) y de los roles; una consulta de prueba al registro de un cliente | Datos cifrados; solo roles autorizados acceden; la consulta queda registrada con usuario, fecha y hora [VALIDAR con cumplimiento y TI · V33] | Versión · inspección |

**Hallazgo.** El diseño de CU01 y CU03 no tiene una clase que registre cada consulta, como exige RNF07. Es una propiedad del sistema completo: hay que diseñarla aparte (por ejemplo, una bitácora de accesos) antes de construir. Si no, CP79 fallará [VALIDAR con cumplimiento y TI · V33].

### 6.4 Criterio de entrega, acordado antes de probar

Propuesta del equipo [VALIDAR con gerencia comercial, gerencia de riesgo y cumplimiento · V37]. La versión de CU01 y CU03 se entrega solo si se cumplen las seis condiciones:

1. Ningún caso de prueba de unidad, componente o sistema de un requerimiento Must termina con una falla abierta.
2. Cada requerimiento del catálogo (sección 3) tiene al menos un caso ejecutado y aprobado en la matriz.
3. Cada hueco (CP11, CP16, CP52, CP58, CP67 y CP68) tiene una respuesta escrita del responsable, y su prueba se completó con esa respuesta.
4. CP69: percentil 95 de la decisión < 30 s en el ambiente de pruebas.
5. CP77 y CP78 sin observaciones que impidan la entrega.
6. Las pruebas de `tests/` no cambiaron desde su primer commit: `git diff <commit inicial> -- tests/` está vacío.

**Decisión hoy: no se puede decidir.** No hay código. Además, las condiciones 3 y 6 dependen de respuestas y de un repositorio que todavía no existen.

### 6.5 Lista de chequeo de la prueba de versiones (preguntas 4 a 6)

| # | Pregunta | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 4 | ¿Cada requerimiento tiene al menos una prueba en la matriz? | Sí | Sección 5.1; lo comprueba `trazabilidad/verificar.py` (regla b). |
| 5 | ¿Se prueba también lo que el requerimiento prohíbe? | Sí | CP08 y CP20 (no tratar datos sin autorización), CP21 (no registrar sin validar), CP62 y CP73 (no revelar las listas), CP58 (no aprobar sin consultar listas). |
| 6 | ¿Hay un escenario creíble y un criterio previo para decidir la entrega? | Sí, sin confirmar | CP77, CP78 y la sección 6.4. El criterio espera confirmación (V37). |

## 7. Registro de `[VALIDAR]` y `[SUPUESTO]`

### 7.1 `[VALIDAR]`

| ID | Qué falta | Con quién | Qué cambia si la respuesta es otra |
| :-- | :--- | :--- | :--- |
| V01 | Si se acepta entregar 2 casos de uso en vez de los 4 de la rúbrica | Docente | Hay que especificar y probar CU02 y CU04 (o Desembolsar) con el mismo método |
| V02 | Si RF01 («antes de registrar la solicitud») aplica al registro del cliente (CU01) | Oficial de cumplimiento | La validación pasaría a CU02 y CU01 solo guardaría datos |
| V03 | Qué datos pide el registro y qué evidencia usa la validación de identidad (¿la foto de CU02?) | Oficial de cumplimiento | Cambian los parámetros de `registrarDatos` y el contrato del servicio |
| V04 | Si la validación de identidad y las listas son servicios externos, y cuáles | Oficial de cumplimiento y TI | Los adaptadores y los simulados cambian de contrato |
| V05 | Qué hacer si el servicio de validación no responde | Oficial de cumplimiento | Puede nacer un estado «pendiente de validación» persistente y un reintento |
| V06 | Si la unicidad es por número o por tipo y número de documento | Oficial de cumplimiento | Cambian RF22, `existe` y CP04, CP05, CP14 y CP19 |
| V07 | Formato y obligatoriedad del número de documento | Oficial de cumplimiento | CP11 recibe salida esperada; posibles RF nuevos de formato |
| V08 | Si el correo es obligatorio en el registro | Gerencia comercial | CP16 recibe salida esperada; afecta RF03 |
| V09 | Cifra y medición de RNF10 (30 s, percentil 95) | TI y gerencia comercial | Cambia el umbral de CP23 |
| V10 | Perfil operacional y frecuencia de registros | Gerencia comercial | Cambian las cuentas de CP23, CP24, CP69 y CP70 |
| V11 | Criterios de aceptación y plan alfa/beta de CU01 (8 de 10, duración) | Gerencia comercial | Cambian CP25 y la etapa 2 |
| V12 | Fuente de RNF04 y cuántos dispositivos Android 9 entran en la beta | TI | Cambia CP26 |
| V13 | Actor principal de CU03 y caso de uso de la decisión del analista (RF20) | Docente | CU03 se reescribe con el analista como actor principal y se agrega el caso de uso de la revisión manual |
| V14 | Puntaje mínimo de aprobación y si el borde (igual al mínimo) aprueba | Gerencia de riesgo | Cambian las entradas de CP41 a CP46 y la salida de CP43 |
| V15 | Si un puntaje fuera de 0 a 1000 va a revisión manual (RF24) | Gerencia de riesgo | Cambian CP47, CP50, CP53 y CP64 |
| V16 | Plazo y número de reintentos del correo pendiente (RF25) | Gerencia comercial | Nace un caso de uso de reenvío |
| V17 | Los 10 s de RF10 | TI | Cambian CP37 y CP71 |
| V18 | Prioridad de las listas sobre las centrales sin respuesta | Oficial de cumplimiento | Cambia el orden de `decidir` y CP59 |
| V19 | Efecto de una respuesta tardía de las centrales (y si `registrarDecision` rechaza otra transición) | Gerencia de riesgo | CP52 recibe salida esperada |
| V20 | Qué hacer si el servicio de listas no responde | Oficial de cumplimiento | CP58 recibe salida esperada; posible estado nuevo |
| V21 | Cómo notificar a un cliente sin correo (RF03) | Gerencia comercial | CP67 recibe salida esperada; RF03 puede cambiar a app y SMS |
| V22 | Qué pasa al reevaluar una solicitud ya decidida | Gerencia de riesgo | CP68 recibe salida esperada |
| V23 | Si el motivo de un rechazo por puntaje es reservado | Oficial de cumplimiento | Cambian `soloCumplimiento` y CP35 |
| V24 | Canal del aviso de revisión manual (RF10) | Gerencia comercial | Cambian CP51 y CP63 |
| V25 | Condición de carga de RNF01 | Gerencia comercial | Cambia CP69 |
| V26 | Criterio de «falla suave» en esfuerzo | TI | Cambian CP24 y CP70 |
| V27 | Criterios de aceptación y plan alfa/beta de CU03 | Gerencia de riesgo, cumplimiento y gerencia comercial | Cambian CP72 a CP74 |
| V28 | Cómo medir la disponibilidad ≥ 99,5 % de RNF03 | TI | Se agrega un caso de operación |
| V29 | Fuente original de RF18 | Oficial de cumplimiento | Se completa la trazabilidad de RF18 |
| V30 | Renumeración de los IDs propios del Catálogo del equipo (RF22–RF28, RNF10–RNF12) al incorporar CU04 | Equipo (Angel Gabriel Burbano y Juan José Gálvez) | La tabla de conciliación (3.2) se amplía |
| V31 | Si en la lista de chequeo del Controlador se cuentan las llamadas a persistencia y reloj | Docente | La pregunta 3 pasa a «Sí» o hay que rediseñar `autorizarDatos` y `evaluarSolicitud` |
| V32 | Si el controlador puede crear `Cliente` (criterio 4 de Larman) | Docente | Si no, se agrega otro creador para `Cliente` |
| V33 | Cómo se verifica RNF07 y quién diseña la bitácora de consultas | Oficial de cumplimiento y TI | Se agrega una clase al diseño y se completa CP79 |
| V34 | Prioridad MoSCoW y estabilidad de cada requerimiento | Gerencia comercial | Cambian la sección 3 y el criterio de entrega |
| V35 | Contratos reales y ambientes de pruebas de los proveedores externos | TI | Cambian los simulados de `tests/simulados.py` y las fixtures |
| V36 | Que `evaluarSolicitud` la invoque CU02 y no un actor; alinear el mensaje 1.1.2 de `autorizarYEnviar` | Docente | Cambian el DSS de CU03 y el diseño de CU02 |
| V37 | Criterio de entrega de la versión | Gerencia comercial, gerencia de riesgo y cumplimiento | Cambia la sección 6.4 |
| V38 | Si la app calcula algo del puntaje (RF02 dice «calcular») | Gerencia de riesgo | Aparece una operación de cálculo y sus pruebas |

### 7.2 [SUPUESTO]

| ID | Supuesto | Por qué se tomó | Qué cambia si es falso |
| :-- | :--- | :--- | :--- |
| S01 | Texto de CU01 derivado de RF01, RNF02 y la precondición de CU02 | Los insumos no traen CU01 | Se reescribe el capítulo 4.1 |
| S02 | Datos del registro: tipo y número de documento, nombre, celular y correo | Mínimo para identificar y notificar | V03 |
| S03 | El diseño acepta correo nulo hasta que se decida V08 | No bloquear el registro de clientes sin correo | CP16 |
| S04 | La autorización va antes de la validación | RNF02: no se tratan datos sin autorización | El orden de los pasos 3 y 4 |
| S05 | La validación de identidad y las listas son servicios externos con los contratos de 4.1.B.7 y 4.2.B.7 | Es lo habitual en KYC y SARLAFT; ningún insumo lo dice | V04 y V35 |
| S06 | Si el servicio de validación no responde, el registro termina sin guardar | Es lo que permite RF01 | V05 |
| S07 | Una respuesta desconocida del servicio cuenta como no validada | RF01 exige identidad validada | CP09 y CP13 se mantienen; cambia el mensaje |
| S08 | CU03 es una subfunción incluida por CU02, con el cliente como actor principal | Prueba del EBP y RNF01 | V13 |
| S09 | Puntaje mínimo de prueba: 600 | No existe en los insumos | V14 |
| S10 | Mensajes al cliente: buzón de la app más correo; el mismo mensaje general para todo rechazo | RF03 y RF18 | V21 y V24 |
| S11 | Perfil operacional de quincena (55/25/15/5 %) y registro ≤ 100 por hora | El curso lo propone como supuesto | V10 |
| S12 | Nombres de los estados del cliente | El curso no los define | Cambian los literales en las pruebas |
| S13 | `registrarDecision` solo cambia una solicitud «En evaluación» | Proteger decisiones ya tomadas | V19 y V22 |
| S14 | Evaluacion, los consultores y el notificador se arman al iniciar la aplicación | No se crean en ningún caso de uso | Habría que asignarles un creador |

## 8. Verificación

Se ejecutó en el espacio de trabajo del agente (Python 3, pytest 9.1.1), el 3 de diciembre de 2026.

### 8.1 Resultados

| Verificación | Resultado |
| :--- | :--- |
| `python -m py_compile` sobre todos los `.py` de `tests/`, `trazabilidad/` y `diagramas/` | Compilan sin errores. |
| `pytest -q` (desde `tests/`) | 65 pruebas recolectadas: 53 fallan y 12 terminan en error de preparación. Las 65 por **ModuleNotFoundError: microcreditos**: 53 dentro de la prueba y 12 en la fixture `sistema` (pruebas del sistema). Ninguna falla por un error de la prueba misma. Es el rojo esperado. |
| `python trazabilidad/verificar.py` | «sin hallazgos» en las reglas a) a f). Se comprobó que el script sí detecta fallas: con tres errores sembrados a propósito en una copia (un mensaje renombrado, un requerimiento inexistente y un `[VALIDAR]` sin responsable), reportó los seis hallazgos que correspondían. |
| Diagramas | Se abrieron los PNG de los 7 DSS/DSD, los 2 DCD y los 2 grafos: son legibles y sus mensajes coinciden con las tablas (regla e de `verificar.py`). Los `.drawio` son XML válido. El de `CU03_DSD_evaluarSolicitud` se mostró además con el servidor MCP de draw.io. Los demás `.drawio` no se abrieron en draw.io. |
| Lo que no se pudo verificar | La cobertura de ramas (no hay código). La exportación PNG de los `.drawio`: el entorno no permitió ejecutar draw.io; los PNG salen de Mermaid. La revisión humana (Anexo A). |

### 8.2 Autorrevisión contra las reglas de la sección 1 del contexto

La sección 1 del contexto tiene **29 reglas** (1.1: 5; 1.2: 6; 1.3: 8; 1.4: 7; 1.5: 3).

| # | Regla (resumida) | Resultado | Evidencia |
| :-: | :--- | :--- | :--- |
| 1 | La IA propone; el ingeniero revisa | **No verificable** | Ninguna persona ha revisado todavía (Anexo A). |
| 2 | La IA no es una fuente | Cumple | Ningún dato generado entra como fuente. Las historias de 6.1 y 6.2 son escenarios de prueba, no hallazgos de campo. |
| 3 | No inventar normas, cifras ni hechos | Cumple | Cada cifra nueva lleva su marca: 600 (S09, V14), 30 s de RNF10 (V09), 8 de 10 (V11), 100 por hora (S11), perfil (V10). Ley 1581 y SARLAFT vienen del catálogo. |
| 4 | No afirmar «cero datos inventados» ni «100 % trazable» | Cumple | El documento dice «sin hallazgos en sus seis reglas», no «100 % trazable». |
| 5 | No declarar «aprobado», «definitivo» ni «contractual» | Cumple | Portada: «Borrador para revisión del equipo». |
| 6 | Funcional frente a calidad de servicio; métrica, umbral y condición | **Parcial** | RNF01, RNF03 y RNF10 tienen las tres partes. RNF07 (texto del curso) no tiene métrica: se verifica por inspección (CP79, V33). |
| 7 | Las cifras que nadie dijo, marcadas | Cumple | Ver la regla 3. |
| 8 | Numeración por prefijo y en orden de aparición | Cumple | `verificar.py` regla a): RF22–RF25, RNF10, CP01–CP79, V01–V38 y S01–S14 sin saltos; CP en orden. |
| 9 | Fuente trazable con código de técnica (ENT, PROT, OBS, R) | **No cumple** | RF22–RF25 tienen como fuente «hallazgo de diseño», y RF18 y RNF04 «fuente por confirmar». Corrección: elicitarlos con su interesado (V06, V14 a V16, V29 y V12) y poner el código de la técnica. |
| 10 | Un hallazgo ya cubierto no crea otro requerimiento | Cumple | El aviso de revisión manual reutiliza RF10; RF24 y RF25 cubren situaciones que ningún RF trataba. |
| 11 | Requerimiento ≠ diseño | Cumple | RF22–RF25 no mencionan pantallas, botones ni tecnología. |
| 12 | Actor principal = quien usa el sistema | Cumple, con duda | CU01: cliente. CU03: cliente (ver la justificación de 4.2.A y V13). |
| 13 | Actor de apoyo = servicio externo; un componente interno no es actor | Cumple | Servicio de validación, listas, centrales y proveedor de correo. Evaluacion no es actor. |
| 14 | Prueba del EBP | Cumple | La revisión manual (RF20) y el reenvío del correo quedaron fuera, como otros casos de uso. |
| 15 | Estilo esencial y de caja negra | Cumple | Ningún paso nombra botones ni pantallas. |
| 16 | Una extensión debe ser detectable por el sistema | Cumple | 2a, 3a, 4a, 4b (CU01) y 1a, 2a, 2b, 3a, 4a (CU03) son respuestas que el sistema recibe. |
| 17 | Ningún mensaje ni extensión sin paso que lo respalde | Cumple | Las tablas de mensajes nombran el paso; `verificar.py` regla e). |
| 18 | Una extensión no repite el flujo principal | Cumple | Cada extensión cambia el resultado. |
| 19 | Un acta registra lo que dijo cada área | No aplica | No hubo reuniones. |
| 20 | Listas de chequeo oficiales con sus preguntas exactas | Cumple, con salvedad | Las de la Unidad 4 se copiaron de las guías. La del Controlador sale del contexto (6.4), que es de segunda mano: hay que cotejarla con la diapositiva 23 de U3 S05. |
| 21 | Contestar con evidencia; un «todo Sí» es alerta | Cumple | Cada respuesta cita un elemento. Hay «No cumple», «Parcial», «No aplica» y «No verificable». |
| 22 | El diagrama refleja los requerimientos declarados | Cumple | `verificar.py` reglas d) y e). |
| 23 | Consistencia de nombres | Cumple | `:App de microcréditos` en los DSS. Cada diagrama tiene `.mmd`, `.png`, `.svg` y `.drawio` con el mismo nombre. |
| 24 | Los comentarios `%%` no se dibujan | Cumple | No se usa `%%`; lo que debe verse va en el texto o en notas. |
| 25 | Las guardas cubren todos los casos y no se cruzan | Cumple | Se corrigió durante la revisión: las guardas de `autorizarDatos` se cruzaban («sin registro en curso» y «acepta = falso»). Ahora son excluyentes (4.1.B.5). |
| 26 | Semántica de `after()` | No aplica | No hay diagramas de estados en este alcance. |
| 27 | Un documento para el cliente no mezcla referencias académicas | Cumple en las tablas de requerimientos | Las referencias al curso están en el Anexo B. El documento es un entregable académico, así que nombra al docente como responsable de algunos `[VALIDAR]`. |
| 28 | No copiar la salida esperada del código | Cumple | No existe código: todas las salidas salen de los requerimientos. |
| 29 | Resumen ejecutivo, MoSCoW, estabilidad, criterio de verificación y `[VALIDAR]` con responsable | Cumple | Sección 1, sección 3 (MoSCoW propuesta, V34) y registro de la sección 7. |

## 9. Construcción con agente: prompts (paso 4 de la rúbrica)

La rúbrica evalúa la construcción con agente por tres cosas: «prompts, plan aprobado y correcciones». Esta sección deja escritos los dos prompts antes de construir. Todavía no se han ejecutado: el plan aprobado y las correcciones se registran en 9.5 cuando se corran.

### 9.1 Orden de uso

| Paso | Prompt | Modo del agente | Resultado | Condición para seguir |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Prompt 1: pruebas | Plan (auditoría) y luego Build | `tests/` auditado y verificado contra un esqueleto que lanza `NotImplementedError` | El equipo revisa la auditoría y hace el commit de `tests/` (regla de oro: después no se tocan) |
| 2 | Prompt 2: construcción | Plan; el equipo aprueba el plan; luego Build | `microcreditos/`, `demo/`, `evidencia/` y Anexo A actualizado | Cada falla de una prueba se documenta; no se cambia la prueba sin aprobación |

### 9.2 Prompt 1: pruebas antes del código

```text
[ROL]
Actúa como ingeniero de software sénior especializado en pruebas. Trabajas en el trabajo final de IS714 (UTP) para Angel Gabriel Burbano y Juan José Gálvez, sobre CU01 (Registrar cliente) y CU03 (Evaluar solicitud). Español de Colombia, tono formal. Tienes ejecución de código: úsala y reporta resultados reales.

[INSUMOS]
`Documento_Formal.md` es la fuente de verdad: requerimientos, DSD/DCD, nombres de clases y métodos, casos CP con su salida esperada. `contexto_IS714_trabajo_final.md` complementa. Si existe `tests/`, es un borrador previo.

[TAREA]
Entregar los archivos pytest de los dos casos de uso, completos y verificados, sin escribir código de producción.

- Si `tests/` ya existe, audítalo primero contra el Documento: CP sin prueba, pruebas sin CP, redundancias, firmas que no coinciden con el DCD, oráculos tomados del código en vez del requerimiento. Corrige o completa solo lo que falle; no reescribas lo correcto.
- Si no existe, genéralo.
- Carpetas: `tests/unidad/`, `particiones/`, `componente/`, `sistema/`, `camino/` y `conftest.py`. Rendimiento y usuario quedan en el Documento; el script de rendimiento es opcional.
- Antes de escribir, entrega el informe de auditoría y la lista de cambios (modo Plan) y espera mi aprobación.

[REGLAS DE LAS PRUEBAS]
1. El oráculo sale del requerimiento citado, nunca de lo que haría el código. Cada prueba tiene docstring con CP##, requerimiento y fuente.
2. Un comportamiento por función, `test_<clase>_<comportamiento>`; parametriza las particiones y los límites.
3. `Decimal` para dinero. Ninguna prueba depende del reloj ni del orden: la fecha entra como parámetro.
4. Se simula solo lo externo (servicio de validación de identidad, servicio de listas restrictivas, centrales de riesgo y proveedor de correo). Dentro del componente todo es real.
5. Las pruebas de sistema pasan por el controlador, no por la pantalla, e incluyen lo que el requerimiento prohíbe.
6. Sin lógica de producción dentro de las pruebas ni funciones auxiliares que calculen la respuesta esperada.
7. Si el requerimiento tiene un hueco, la prueba va con `pytest.mark.skip(reason="[VALIDAR con X]")`, nunca con una expectativa inventada. En CU03 todo lo marcado [SUPUESTO] en el Documento lo sigue estando en la prueba.

[VERIFICACIÓN (ejecútala y reporta resultados)]
1. `python -m py_compile` sobre todos los `.py`.
2. Script de chequeo estático (AST): toda función `test_` tiene al menos una aserción o `pytest.raises`; cada CP del Documento aparece exactamente una vez; ningún CP en las pruebas que no esté en el Documento; ninguna llamada a `datetime.now`, `time`, `random` ni red sin inyectar.
3. Esqueleto desechable fuera de `tests/` (`_esqueleto/microcreditos/`) con las clases y métodos del Documento, con las firmas exactas, que lanzan `NotImplementedError`. Corre `pytest -q` contra él. Resultado válido: todas las pruebas fallan por `NotImplementedError` o están omitidas con motivo documentado. Resultado inválido: cualquier prueba que pase, o que falle por ImportError, TypeError, fixture, parametrización o sintaxis. Reporta el conteo por causa y corrige hasta que no haya inválidos.
4. Tabla `CP → archivo::función → requerimiento → estado`.
No afirmes que las pruebas son "correctas" en sentido final: en esta fase solo se demuestra que son ejecutables, trazables y que fallan por la razón correcta. Su sensibilidad real se mide en el paso 2 con mutación.

[FORMATO DE RESPUESTA FINAL]
1. Archivos creados o modificados, con ruta. 2. Resultados de cada verificación, con los números reales. 3. Inconsistencias halladas entre el Documento y las pruebas, y qué se decidió. 4. CP en [VALIDAR] u omitidos. 5. Lo que no verificaste. Sin frases de ánimo ni ofertas de más trabajo.
```

### 9.3 Prompt 2: construcción del paquete `microcreditos`

```text
[ROL]
Actúa como ingeniero de software sénior. Implementas el paquete `microcreditos` del trabajo final de IS714 (UTP) para CU01 (Registrar cliente) y CU03 (Evaluar solicitud). Español de Colombia. Tienes ejecución de código: úsala y reporta resultados reales.

[INSUMOS]
`Documento_Formal.md` (requerimientos, DSD/DCD, controlador y colaboradores, [SUPUESTO] y [VALIDAR]) y `tests/` (aprobado, solo lectura).

[TAREA]
Implementar los dos casos de uso siguiendo el diseño del Documento: controlador del tipo elegido, colaboradores y patrones GRASP tal como aparecen en el DCD y los DSD. Hazlos funcionar y demuestra cómo las pruebas se aplican a cada caso de uso.
Orden: CU01 completo (código, pruebas, demo, evidencia) y después CU03.
Antes de escribir código, entrega el plan de implementación por caso de uso (modo Plan) y espera mi aprobación; el plan aprobado se guarda en `evidencia/`.

[REGLAS]
1. No modifiques `tests/`. Si una prueba parece incorrecta, detén ese punto, documéntalo citando el requerimiento, propón la corrección y espera mi aprobación. No ajustes el código para esquivarla.
2. Nada de valores esperados escritos en el código para pasar una prueba. La lógica sale del requerimiento.
3. No inventes reglas. Lo que el Documento marca [SUPUESTO] o [VALIDAR] se conserva marcado en un comentario junto al código que lo usa.
4. `Decimal` para dinero. Reloj y fecha inyectados. Lo externo (servicio de validación de identidad, servicio de listas restrictivas, centrales de riesgo y proveedor de correo) detrás de interfaces, con implementaciones simuladas solo en `demo/` y en las pruebas.
5. Lo mínimo que cumple los requerimientos: sin abstracciones ni funciones que ninguna prueba ni requerimiento pida.

[VERIFICACIÓN Y EVIDENCIA (ejecútala por cada CU y reporta resultados reales)]
1. `pytest -v` por carpeta (unidad, particiones, componente, sistema, camino); guarda los logs en `evidencia/`.
2. Tabla `CP → archivo::función → requerimiento → resultado (pasa / falla / omitida)`, por caso de uso. Para cada fallo, el diagnóstico: error de código, de prueba o hueco del requerimiento.
3. Cobertura de líneas y de ramas (`pytest --cov=microcreditos --cov-branch`) por clase; justifica lo no cubierto.
4. Complejidad ciclomática real de la operación de la prueba de camino (por ejemplo con `radon cc`) frente al V(G) documentado. Si difiere, dilo y propón actualizar el Documento.
5. Prueba de mutación: `mutmut` o, si no está disponible, al menos 5 mutantes manuales por CU (cambiar `<` por `<=`, quitar una validación, invertir una condición, alterar un redondeo). Reporta cuáles sobreviven: cada uno señala una prueba débil.
6. Demos ejecutables `demo/cu01.py` y `demo/cu03.py`: corren, a través del controlador, el escenario principal y cada extensión, con salida legible en consola, y muestran qué CP cubre cada paso.
7. Actualiza el Anexo A del Documento: qué generó el agente, qué se corrigió, qué sigue pendiente de revisión humana.
Si algo se omite o no se pudo ejecutar, dilo.

[ENTREGABLES]
`microcreditos/`, `demo/`, `evidencia/` y el Anexo A actualizado.

[FORMATO DE RESPUESTA FINAL]
1. Qué implementaste, con rutas. 2. Resultados de cada verificación, con los números reales. 3. Pruebas que no pasan, con diagnóstico. 4. Mutantes sobrevivientes y qué prueba hay que reforzar. 5. [SUPUESTO] aplicados y [VALIDAR] que siguen abiertos. 6. Lo que no está hecho: pruebas reales de rendimiento y de usuario. Con [VALIDAR] abiertos no afirmes "aprobado", "completo" ni "conforme a la norma". Sin frases de ánimo ni ofertas de más trabajo.
```

### 9.4 Cambios hechos a los prompts recibidos

| # | Texto recibido | Texto en este documento | Por qué |
| :-: | :--- | :--- | :--- |
| 1 | «CU01 (Crear solicitud) y CU03 (Desembolsar)» | «CU01 (Registrar cliente) y CU03 (Evaluar solicitud)» | El alcance acordado es CU01 Registrar cliente y CU03 Evaluar solicitud, con los IDs del curso. Con los nombres originales, el agente construiría casos de uso que el Documento no especifica. |
| 2 | Externos: «centrales de riesgo, SMS, pasarela de desembolso» | «servicio de validación de identidad, servicio de listas restrictivas, centrales de riesgo y proveedor de correo» | Son los servicios externos de CU01 y CU03 en el DCD. En estos dos casos de uso no hay SMS ni pasarela de desembolso. |
| 3 | (no estaba) | Prompt 1: entregar la auditoría y la lista de cambios en modo Plan, y esperar aprobación | La rúbrica pide «plan aprobado» |
| 4 | (no estaba) | Prompt 2: entregar el plan de implementación en modo Plan, esperar aprobación y guardarlo en `evidencia/` | La rúbrica pide «plan aprobado» |
| 5 | Prompt 1, regla 7: huecos con `pytest.mark.skip` | Sin cambio | Hoy las pruebas de hueco (CP11, CP16, CP52, CP58, CP67 y CP68) fallan con `pytest.fail` y llevan la marca `hueco`. Al correr el prompt 1 pasarán a estar omitidas: dejan de verse en rojo, pero el motivo queda escrito. Es una decisión del equipo. |
| 6 | Prompt 2, verificación 5: «alterar un redondeo» | Sin cambio | Es un ejemplo. CU01 y CU03 no redondean dinero, así que ese mutante no aplica; el agente debe elegir otros. |

### 9.5 Registro para la evidencia de construcción (se llena al ejecutar)

| Fecha | Prompt | Qué propuso el agente (plan) | Quién lo aprobó | Correcciones pedidas | Commit |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Pendiente | Prompt 1 | | | | |
| Pendiente | Prompt 2 · CU01 | | | | |
| Pendiente | Prompt 2 · CU03 | | | | |

## Anexo A. Evidencia del uso de IA

Formato de evidencia del equipo: prompt utilizado, resultado obtenido, observaciones y trazabilidad.

| Artefacto | Qué generó el agente (Claude) | Qué revisó una persona | Qué se corrigió durante la generación | Qué sigue pendiente |
| :--- | :--- | :--- | :--- | :--- |
| Lectura de insumos | Lectura completa de la carpeta y del material de la Unidad 4 | — | Se detectaron dos errores del contexto: la sección 7.2 decía que rendimiento, usuario y camino no tenían lista oficial (sí la tienen, Sesiones 07 y 08), y CU05 y CU06 son del curso, no del equipo | El equipo debe corregir el contexto |
| Alcance e IDs | Preguntas de bloqueo | Julián eligió CU01 Registrar cliente y CU03 Evaluar solicitud, con los IDs del curso | El prompt llamaba CU01 a Crear solicitud y CU03 a Desembolsar, en contradicción con su propia regla 4. Se preguntó en lugar de asumir | V01 (rúbrica de 4 casos de uso) |
| Catálogo (sección 3) | Selección de requerimientos del curso y 5 nuevos (RF22–RF25, RNF10) | **Pendiente** | — | Revisar cada `[VALIDAR]` con su responsable |
| CU01 y CU03 (A) | Texto mínimo de los dos casos de uso | **Pendiente** | El actor principal de CU03 se razonó con la prueba del EBP en vez de copiarlo del contexto | V13 |
| Diseño GRASP (B) | Controladores, tablas, DSS, DSD y DCD | **Pendiente** | Un mensaje del DSS de CU01 se renombró para que coincidiera con el DSD (`consultar`). La pregunta 3 de la lista del Controlador se respondió «No cumple», en vez de forzar un «Sí» | V31 y V32 |
| Pruebas (C) | 79 casos: 65 se ejecutan con pytest; CP23–CP27, CP69–CP74 y CP77–CP79 se ejecutan en la fase de validación según el documento | **Pendiente** | Se quitaron casos repetidos: las particiones de CU01 se movieron a `Cliente.validarIdentidad`, y en el camino de CU03, C3 y C4 se asignaron a CP41 y CP42 | Revisar cada salida esperada contra su requerimiento antes del commit de `tests/` |
| Verificación | `py_compile`, `pytest`, `verificar.py` y autorrevisión (sección 8) | **Pendiente** | Ver la sección 8 | — |
| Auditoría de `tests/` (prompt 1, sección 9.2), 3 de diciembre de 2026 | Huecos CP11, CP16, CP52, CP67 y CP68 pasados de `pytest.fail` a `pytest.mark.skip` con `[VALIDAR]` (conservan la marca `hueco`); 24 funciones renombradas a `test_<clase>_…`; «Fuente» en 38 docstrings; marcas [SUPUESTO] de CU03 en cada prueba; precondición de la prueba de sistema de CU03 movida de la fixture al cuerpo; `trazabilidad/chequeo_ast.py` y `trazabilidad/estado_pruebas.md`. Verificado contra un esqueleto que lanza `NotImplementedError`: 60 fallas por esa causa y 5 omitidas, 0 inválidas | **Pendiente** | CP59 decía «orden confirmado» (V18 sigue abierto). CP58 dejó de ser hueco puro: afirma solo «no queda Aprobada» (garantías mínimas de CU03, RF04). Las 94 aserciones no cambiaron. Se aplicó sin el paso de plan aprobado de 9.2 | Revisar el diff de `tests/`, registrar la aprobación en 9.5 y hacer el commit. Actualizar §2.3, §8.1 y la fila 5 de 9.4, que todavía describen los huecos con `pytest.fail` |
| Paquete `microcreditos` (prompt 2, sección 9.3), 3 de diciembre de 2026 | `microcreditos/clientes.py` (CU01) y `microcreditos/evaluacion.py` (CU03) según los contratos de 4.1.B.7 y 4.2.B.7, con cada [SUPUESTO] y [VALIDAR] en un comentario junto al código que lo usa; `pytest.ini` para importar el paquete sin tocar `tests/` | **Pendiente** | Ninguna prueba falló en la primera ejecución: no hubo correcciones de código por fallas. `tests/` no se modificó (sha256 idéntico antes y después). El prompt recibido no pedía el plan aprobado de 9.3; no se generó plan previo | Revisión del código por el equipo; los `[VALIDAR]` que cambian lógica: V05, V06, V14, V15, V17, V18, V19, V20, V21, V22, V23 y V24 |
| Demos y evidencia (prompt 2) | `demo/cu01.py`, `demo/cu03.py` y `evidencia/` (logs de `pytest -v` por carpeta y por CU, cobertura por clase, `radon cc`, `mutmut`, mutantes manuales, `resultados_cp.md`) | **Pendiente** | La configuración de `mutmut` se corrigió dos veces (formato de la lista de pruebas y copia de `clientes.py` para CU03). `mutmut` no muta constantes de módulo, así que se agregaron 12 mutantes manuales | Decidir si se refuerzan las pruebas débiles que mostró la mutación (ver `evidencia/`); requiere aprobación porque `tests/` es de solo lectura |

**Revisión humana.** Ninguna parte de este documento ha sido revisada todavía por Angel Gabriel Burbano ni por Juan José Gálvez. Antes de entregar, cada uno debe revisar los capítulos del caso de uso que le corresponda y firmar aquí qué cambió.

**Prompt utilizado.** El prompt completo que recibió el agente está en `LEEME.md`, sección «Prompt utilizado».

## Anexo B. Referencias del curso

| Referencia | Para qué se usó |
| :--- | :--- |
| IS714, Unidad 2: catálogo de requerimientos (Sesiones 01 a 06), CU02 completo (Sesiones 04 y 05), estados de la solicitud (Sesión 09) | Textos de RF y RNF, precondición de CU02 y nombres de estados |
| IS714, Unidad 3: Talleres 13 (Experto y Creador) y 14 (Controlador) del equipo | Convenciones de DSD y DCD, lista de chequeo del Controlador e incoherencias que no se deben repetir |
| IS714, Unidad 4, Sesión 01 | Partes del caso de prueba, oráculo y lista de chequeo del caso de prueba |
| IS714, Unidad 4, Sesión 02 | Prueba de unidad, objetos simulados, la fecha como parámetro y su lista de chequeo |
| IS714, Unidad 4, Sesión 03 | Particiones (reglas de Pressman), valores límite, lineamientos y su lista de chequeo |
| IS714, Unidad 4, Sesión 04 | Componente de evaluación, tipos de interfaz, errores, lineamientos y su lista de chequeo. El ejemplo del curso (CP17–CP22 del curso) sirvió de molde para CP51–CP59 |
| IS714, Unidad 4, Sesiones 05 y 06 | Prueba del sistema por el controlador, matriz de trazabilidad, escenario y criterio de entrega, y su lista de chequeo |
| IS714, Unidad 4, Sesión 07 | Perfil operacional, carga, esfuerzo, percentil, alfa, beta, las seis etapas de aceptación y su lista de chequeo |
| IS714, Unidad 4, Sesión 08 | Prueba del camino, V(G) y `Evaluacion.decidir` (V(G) = 4) |
| Rúbrica del trabajo final (imagen entregada por el equipo) | Alcance y pesos |
| SOM11 · PRE01 · LAR04 · WAS24 · KEN97 · GOR06 | Bibliografía del programa citada en las sesiones |
| Ley 1581 de 2012 | Fuente de RNF02 |

Numeración de casos de prueba: el material del curso reutiliza números en distintas sesiones (por ejemplo, CP17, CP23 y CP35). Este documento numera de CP01 a CP79 en su propio orden de aparición, así que sus números no coinciden con los del material del curso.
