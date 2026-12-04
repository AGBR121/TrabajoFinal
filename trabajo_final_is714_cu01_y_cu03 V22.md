# IS714 · Ingeniería del Software I

**Universidad Tecnológica de Pereira · Facultad de Ingenierías**  
**Trabajo Final · Plataforma Transaccional de Microcréditos**  
**Docente:** Alejandro Ospina Mejía  
**Estudiantes:** Angel Gabriel Burbano & Juan José Gálvez  
**Alcance:** CU01 (Registrar cliente) y CU03 (Evaluar solicitud) · **Versión:** 2.1 (Consolidada con Evidencia Real de Pruebas)

---

## 1. Especificación y Diseño GRASP

**Contexto del Subsistema:** Flujo de vinculación y decisión algorítmica de la plataforma transaccional de microcréditos. Este entregable consolida la especificación funcional y no funcional verificable de **CU01 (Registrar cliente)** y **CU03 (Evaluar solicitud)**, trazada estrictamente al Catálogo Maestro de Requerimientos, junto con su diseño orientado a objetos bajo los cinco patrones GRASP.

### 1.1 Especificación Formal de CU01: Registrar Cliente

| Componente del Caso de Uso | Especificación Consolidada |
| :--- | :--- |
| **Identificador y Nivel** | **CU01** — Registrar cliente · Nivel Objetivo de Usuario (Proceso Elemental de Negocio - EBP). |
| **Actor Principal** | Cliente solicitante. |
| **Actores de Apoyo** | Centrales de riesgo / servicio de validación de identidad (KYC). |
| **Precondiciones** | 1. El solicitante no cuenta con un registro activo previo para su número de documento. 2. El solicitante dispone de la aplicación móvil en un dispositivo compatible (`RNF04`). |
| **Garantías de Éxito (Postcondiciones)** | 1. Se crea y persiste un único registro `Cliente` vinculado a su `AutorizacionDatos` con marca temporal (`fechaHora`) conforme a la Ley 1581 de 2012 (`RNF02`). 2. La identidad queda validada mediante cotejo contra fuentes oficiales (`RF01`). 3. El cliente queda habilitado para iniciar CU02 (Solicitar crédito). |
| **Garantías Mínimas (En Fallo)** | 1. **Sin persistencia sin autorización:** si el solicitante rechaza el tratamiento de datos (`autorizarDatos(False)`), no se almacena ningún dato personal (`RNF02`). 2. **Bloqueo ante suplantación o duplicado:** si falla la validación de identidad (`RF01`) o el documento ya está registrado, el alta se rechaza sin alterar `RegistroClientes`. |

**Escenario Principal de Éxito (CU01)**

1. El cliente solicitante ingresa sus datos básicos (`tipoDocumento`, `numeroDocumento`, `nombre`, `celular`, `correo`) mediante `registrarDatos(...)`.
2. El sistema verifica que el número de documento no exista previamente en `RegistroClientes`, comprueba la consistencia de los datos y ejecuta la validación de identidad contra el servicio KYC (`RF01`).
3. El sistema presenta el resumen de autorización para tratamiento de datos personales en máximo 3 líneas con enlace a la política completa (`RF14`).
4. El cliente acepta expresamente el tratamiento de datos mediante `autorizarDatos(True)`.
5. El sistema registra la instancia `AutorizacionDatos` con la `fechaHora` del `Reloj`, persiste el `Cliente` en `RegistroClientes` con cifrado conforme a `RNF07` y retorna `RespuestaRegistro` confirmando la vinculación.

**Extensiones y Caminos Alternativos (CU01)**

* **1a · Datos incompletos o inválidos:** El sistema rechaza el registro, indica el campo inválido y no almacena información (`RespuestaRegistro` de rechazo).
* **2a · Documento ya registrado:** Si `RegistroClientes.existe(numeroDocumento)` es verdadero, el sistema bloquea el alta duplicada e informa al solicitante.
* **2b · Fallo en validación KYC (`RF01`):** Si `ValidadorIdentidad.validar(...)` rechaza el documento o no responde, el sistema bloquea el registro y no persiste al cliente `[VALIDAR con arquitectura de integraciones política de reintento ante caída de KYC]`.
* **4a · Rechazo de autorización de datos (`RF14` / `RNF02`):** Si el cliente invoca `autorizarDatos(False)`, el sistema cancela el proceso, descarta `clienteEnRegistro` y no persiste ningún dato personal.

---

### 1.2 Especificación Formal de CU03: Evaluar Solicitud

| Componente del Caso de Uso | Especificación Consolidada |
| :--- | :--- |
| **Identificador y Nivel** | **CU03** — Evaluar solicitud · Nivel Objetivo de Usuario (Proceso Elemental de Negocio - EBP). |
| **Actor Principal** | Asesor comercial / Sistema (disparador automático tras radicación de solicitud). |
| **Actores de Apoyo** | Burós / Centrales de riesgo, Servicio de Listas Restrictivas (SARLAFT / OFAC / ONU) y Servicio de Notificación (App móvil y correo electrónico). |
| **Precondiciones** | 1. Existe una `Solicitud` registrada en `RegistroSolicitudes` asociada a un `Cliente` válido. 2. Los servicios externos (listas restrictivas, centrales de riesgo y notificador) están configurados con sus parámetros vigentes. |
| **Garantías de Éxito (Postcondiciones)** | 1. La `Solicitud` actualiza su `estado` final (`Aprobada`, `Rechazada` o `Revision_Manual`) junto con el `puntaje` obtenido (`RF02`). 2. En caso de rechazo, se registra de forma inmutable el `MotivoRechazo` con regla, marca temporal y bandera `soloCumplimiento` (`RF11`). 3. Se despacha la notificación del dictamen por app móvil y correo electrónico (`RF03`). |
| **Garantías Mínimas (En Fallo)** | 1. **Tolerancia a timeout de centrales (`RF10`):** si las centrales superan 10 segundos sin respuesta, la solicitud nunca se aprueba automáticamente; pasa a `Revision_Manual`. 2. **Resiliencia en notificación:** si falla el envío de correo, la decisión persiste en `Solicitud`, el aviso queda en buzón de app y en cola de `pendientes`. 3. **Segregación legal:** un rechazo por listas restrictivas (`RF04`) marca `soloCumplimiento = True` para resguardar la causa restringida (`RNF07`). |

**Escenario Principal de Éxito (CU03)**

1. El disparador (Sistema o Asesor comercial) invoca `evaluarSolicitud(numeroSolicitud)`.
2. El sistema recupera la `Solicitud` desde `RegistroSolicitudes` y obtiene la `fechaHora` actual desde `Reloj`.
3. `Evaluacion` consulta listas restrictivas (`ConsultorListas.consultar(documento)`) para verificar ausencia de coincidencias vinculantes (`RF04`).
4. `Evaluacion` consulta centrales de riesgo (`ConsultorCentrales.consultar(documento)`) con tiempo máximo de 10 s (`RF10`) y obtiene el puntaje de riesgo en escala de 0 a 1000 (`RF02`).
5. `Evaluacion.decidir(...)` compara el puntaje contra `puntajeMinimo` `[VALIDAR con gerencia de riesgos; valor de prueba: 600]` y determina aprobación.
6. `Solicitud.registrarDecision(...)` actualiza el estado y el puntaje; `RegistroSolicitudes.guardar(solicitud)` persiste el cambio y `Notificador.notificarDecision(...)` informa al cliente en app y correo (`RF03`) en menos de 30 segundos (`RNF01`).

**Extensiones y Caminos Alternativos (CU03)**

* **2a · Solicitud inexistente:** Si `RegistroSolicitudes.buscar(numeroSolicitud)` no encuentra el registro, el controlador rechaza la operación de forma controlada sin alterar estado.
* **3a · Coincidencia en listas restrictivas (`RF04` / `RF11`):** El sistema rechaza automáticamente la solicitud, omite aprobación crediticia, crea `MotivoRechazo` inmutable con `soloCumplimiento = True` y notifica rechazo genérico sin exponer la causal reservada.
* **4a · Timeout o indisponibilidad de centrales (`RF10`):** Si la consulta supera 10 segundos continuos sin respuesta, la solicitud se traslada a estado `Revision_Manual` para gestión en la cola del asesor (`RF05`).
* **5a · Puntaje inferior al umbral mínimo (`RF02` / `RF11`):** Si el puntaje es menor que `puntajeMinimo`, la solicitud pasa a `Rechazada` y registra `MotivoRechazo` inmutable con la regla aplicada (`soloCumplimiento = False`).
* **6a · Fallo de correo o cliente sin correo (`RF03`):** La decisión permanece guardada, se publica en `buzonApp` y se registra en `pendientes` para reintento `[VALIDAR con gerencia comercial obligatoriedad del correo en CU01]`.

---

### 1.3 Catálogo Consolidado de Requisitos de CU01 y CU03 (Fiel al Catálogo Maestro)

#### Requisitos Funcionales (RF)

| ID | Caso de Uso | Enunciado Técnico Contractual (Catálogo Maestro) | MoSCoW / Estabilidad | Criterio Objetivo de Verificación |
| :--- | :--- | :--- | :--- | :--- |
| **RF01** | CU01 | El sistema debe validar la identidad del cliente mediante cotejo biométrico y validación de cédula contra bases de datos oficiales (KYC). | Must / Estable | Simular ingreso de documento falso; el sistema debe bloquear el registro. |
| **RF14** | CU01 | La autorización para tratamiento de datos personales debe presentarse resumida en no más de 3 líneas con enlace a la política completa. | Must / Estable | Verificar en interfaz cliente que el texto principal no exceda 3 líneas legibles. |
| **RF02** | CU03 | El sistema debe calcular un puntaje de riesgo crediticio de 0 a 1000 puntos a partir de variables socioeconómicas y centrales de riesgo `[VALIDAR con gerencia de riesgos]`. | Must / Volátil | Correr lote de perfiles de prueba y validar concordancia del score algorítmico y umbral mínimo `[VALIDAR umbral 600]`. |
| **RF03** | CU03 | El sistema debe notificar la decisión de aprobación o rechazo del crédito a través de la aplicación móvil y mediante correo electrónico. | Must / Estable | Verificar despacho automático de notificación en app y correo tras la emisión del dictamen. |
| **RF04** | CU03 / CU05 | El sistema debe rechazar automáticamente la solicitud si el solicitante figura con coincidencias vigentes en listas restrictivas vinculantes. | Must / Estable | Inyectar cédula ficticia en lista de prueba; confirmar rechazo fulminante. |
| **RF05** | CU03 | El sistema debe consolidar y presentar las solicitudes pendientes asignadas a un asesor comercial en una sola pantalla de gestión. | Should / Estable | Iniciar sesión como asesor y validar consolidación de solicitudes en cola (incluidas las de `Revision_Manual`). |
| **RF10** | CU03 | Si la consulta a centrales de riesgo supera los 10 segundos continuos sin respuesta, la solicitud debe trasladarse a revisión manual `[VALIDAR con arquitectura de integraciones]`. | Should / Estable | Simular timeout de API externa ($> 10\text{ s}$); validar cambio a cola de revisión manual. |
| **RF11** | CU03 | El sistema debe registrar de forma inmutable el motivo específico y la causa de negocio que originó cada rechazo de solicitud. | Must / Estable | Auditar registros de rechazo; confirmar persistencia inmutable de `regla`, `fechaHora` y `soloCumplimiento`. |

#### Requisitos No Funcionales (RNF) y de Proyecto (RP)

| ID | Caso de Uso | Categoría SWEBOK | Declaración Contractual y Umbral Objetivo (Catálogo Maestro) |
| :--- | :--- | :--- | :--- |
| **RNF01** | CU03 | Rendimiento (Tiempo) | El $95\%$ de las solicitudes de microcrédito deben evaluarse y resolverse algorítmicamente en $< 30\text{ s}$ continuos `[VALIDAR con gerencia de riesgos]`. |
| **RNF02** | CU01 | Legal / Regulatorio | Todos los datos personales y crediticios deben tratarse en estricto cumplimiento de la **Ley Estatutaria 1581 de 2012** de Colombia `[VALIDAR con oficial de cumplimiento]`. |
| **RNF03** | CU03 | Capacidad / Escalabilidad | La plataforma debe soportar una concurrencia mínima de $500\text{ solicitudes/h}$ durante días de quincena sin degradación `[VALIDAR con dirección de TI]`. |
| **RNF04** | CU01 | Portabilidad / Compatibilidad | La aplicación cliente debe operar en dispositivos **Android 8.0 o superior**, con al menos **2 GB de RAM** y consumo continuo $\le 120\text{ MB}$ `[VALIDAR con arquitectura móvil y producto]`. |
| **RNF07** | CU01 / CU03 | Seguridad / Confidencialidad | La información confidencial debe cifrarse en reposo (**AES-256**) y en tránsito (**TLS 1.3**), con acceso restringido por roles y registro de auditoría `[VALIDAR con seguridad de la información]`. |
| **RNF08** | CU01 | Eficiencia de Recursos | La captura de fotografías del documento de identidad y soporte de ingresos debe comprimirse automáticamente a un tamaño $\le 300\text{ KB}$ `[VALIDAR con UX / TI]`. |
| **RP01** | CU03 | Requerimiento de Proyecto | Todo cambio al motor algorítmico de scoring debe superar la suite de pruebas unitarias y de regresión antes de desplegarse a producción `[VALIDAR con líder técnico / QA]`. |

---

### 1.4 Diseño Orientado a Objetos con Patrones GRASP

Ambos controladores carecen de atributos de negocio en su compartimento de atributos (regla del Controlador GRASP): exponen exclusivamente operaciones del sistema y mantienen sus colaboradores y estado conversacional mediante asociaciones UML.

#### Tabla de Delegación — CU01 (`ControladorRegistrarCliente`)

| Acción del Controlador | En quién delega | Patrón GRASP |
| :--- | :--- | :--- |
| `registrarDatos(tipoDocumento, numeroDocumento, nombre, celular, correo)` | 1. `RegistroClientes.existe(numeroDocumento)` para impedir duplicados. 2. Crea instancia en curso `Cliente` (`clienteEnRegistro`) y delega `Cliente.validarIdentidad(validador)` $\rightarrow$ `ValidadorIdentidad.validar(...)` (`RF01`). 3. Retorna `RespuestaRegistro`. | Controlador + Experto en Información + Bajo Acoplamiento |
| `autorizarDatos(acepta)` | 1. Obtiene `Reloj.ahora()`. 2. Si `acepta=True`, delega en `Cliente.autorizarTratamiento(fechaHora)` $\rightarrow$ crea `AutorizacionDatos.create(fechaHora)` (`RNF02`), persiste con `RegistroClientes.guardar(cliente)` y retorna `RespuestaRegistro`. 3. Si `acepta=False`, descarta `clienteEnRegistro` sin persistir. | Controlador + Creador + Alta Cohesión |

#### Tabla de Delegación — CU03 (`ControladorEvaluarSolicitud`)

| Acción del Controlador | En quién delega | Patrón GRASP |
| :--- | :--- | :--- |
| `evaluarSolicitud(numeroSolicitud)` | 1. `RegistroSolicitudes.buscar(numeroSolicitud)` y `Reloj.ahora()`. 2. `Evaluacion.evaluar(solicitud, fechaHora)` consulta `ConsultorListas.consultar(documento)` (`RF04`), `ConsultorCentrales.consultar(documento)` (`RF02`, `RF10`) y aplica `Evaluacion.decidir(...)`. 3. `Solicitud.registrarDecision(...)` actualiza estado y, en rechazo, crea `MotivoRechazo.create(...)` (`RF11`). 4. `RegistroSolicitudes.guardar(solicitud)` y `Notificador.notificarDecision(...)` (`RF03`). | Controlador + Experto en Información + Creador + Bajo Acoplamiento + Alta Cohesión |

#### Diagramas de Clases de Diseño (DCD) con Patrones GRASP

![Diagrama de Clases de Diseño (DCD) de CU01: Patrón Controlador en Registrar Cliente](CU01_DCD_GRASP.drawio.png)

*Figura 1: Diagrama de Clases de Diseño (DCD) de CU01 (`CU01_DCD_GRASP.drawio.png`). `ControladorRegistrarCliente` mantiene vacío su compartimento de atributos, coordina `RegistroClientes`, `ValidadorIdentidad`, `Reloj` y `RespuestaRegistro`, y delega en `Cliente` la validación de identidad y la creación 1:0..1 de `AutorizacionDatos`.*

![Diagrama de Clases de Diseño (DCD) de CU03: Patrón Controlador en Evaluar Solicitud](CU03_DCD_GRASP.drawio.png)

*Figura 2: Diagrama de Clases de Diseño (DCD) de CU03 (`CU03_DCD_GRASP.drawio.png`). `ControladorEvaluarSolicitud` mantiene vacío su compartimento de atributos, delega la decisión crediticia en `Evaluacion` (desacoplada de `ConsultorListas`, `ConsultorCentrales` y `Notificador`) y en `Solicitud` la actualización de estado y creación de `MotivoRechazo`.*

#### Lista de Chequeo del Patrón Controlador GRASP (CU01 y CU03)

| # | Pregunta de Comprobación | Estado | Evidencia en el Diseño |
| :-: | :--- | :---: | :--- |
| 1 | ¿El controlador recibe los eventos del sistema sin pertenecer a la capa de interfaz gráfica (UI)? | Cumple | `ControladorRegistrarCliente` y `ControladorEvaluarSolicitud` reciben operaciones del sistema (`registrarDatos`, `autorizarDatos`, `evaluarSolicitud`) sin referencias a pantallas ni botones. |
| 2 | ¿Se eligió y justificó el tipo de controlador (de caso de uso vs. fachada)? | Cumple | Se eligió controlador de caso de uso en ambos casos por cohesión y para evitar un controlador fachada hinchado que mezcle vinculación (CU01) con scoring (CU03). |
| 3 | ¿El compartimento de atributos del controlador está vacío en el DCD? | Cumple | En `CU01_DCD_GRASP.drawio.png` y `CU03_DCD_GRASP.drawio.png` el compartimento de atributos está vacío; los colaboradores se modelan mediante asociaciones con rol en cursiva y cardinalidad externa. |
| 4 | ¿El controlador delega el trabajo de negocio a los expertos en información en lugar de ejecutarlo? | Cumple | `Cliente` valida identidad y crea `AutorizacionDatos`; `Evaluacion` ejecuta `decidir(...)`; `Solicitud` registra decisión y crea `MotivoRechazo`. |
| 5 | ¿Se mantiene bajo acoplamiento y alta cohesión frente a servicios externos? | Cumple | `ValidadorIdentidad`, `ConsultorListas`, `ConsultorCentrales`, `Notificador` y `Reloj` están aislados como colaboradores inyectables. |
| 6 | ¿El diseño evita controladores hinchados con demasiadas operaciones no relacionadas? | Cumple | `ControladorRegistrarCliente` expone 2 operaciones; `ControladorEvaluarSolicitud` expone 1 operación. |

---

## 2. Pruebas antes de Construir

Todas las pruebas se diseñaron y congelaron en `tests/` antes de implementar el paquete `microcreditos`, derivando cada oráculo directamente de los requisitos del Catálogo Maestro.

### 2.1 Particiones de Equivalencia y Valores Límite (Caja Negra)

| Caso de Uso | Condición / Entrada | Tipo | Particiones Válidas e Inválidas | Valores Límite y Casos |
| :--- | :--- | :--- | :--- | :--- |
| **CU01** | `numeroDocumento` y duplicidad (`RF01`) | Conjunto / Cadena | **Válida:** documento no registrado con formato válido. **Inválida 1:** cadena vacía (hueco `CP11`). **Inválida 2:** documento ya existente en `RegistroClientes`. | Vacío `""` (omitida por `[VALIDAR]`), duplicado exacto (`test_cu01_particiones.py`, `test_cu01_unidad.py`). |
| **CU01** | Validación KYC (`RF01`) | Booleano / Servicio | **Válida:** `ValidadorIdentidad.validar` confirma identidad (`CP06`). **Inválida:** identidad no validada (`CP07`), respuesta desconocida o servicio caído. | Respuesta válida, inválida, desconocida y sin respuesta (`test_cu01_particiones.py`). |
| **CU01** | `autorizarDatos(acepta)` (`RF14`, `RNF02`) | Sí / No | **Válida:** `acepta = True` con `clienteEnRegistro` activo. **Inválida 1:** `acepta = False`. **Inválida 2:** invocar `autorizarDatos` sin registro en curso. | `True`, `False`, secuencia omitida (`test_cu01_unidad.py`, `test_cu01_componente.py`, `test_cu01_sistema.py`). |
| **CU03** | `puntaje` crediticio (`RF02`) | Rango entero $[0, 1000]$ | **Válida aprobación:** $\text{puntajeMinimo} \le \text{puntaje} \le 1000$. **Válida rechazo:** $0 \le \text{puntaje} < \text{puntajeMinimo}$. **Inválida:** $< 0$ o $> 1000$. | `-1` (`CP47`), `0` (`CP45`/`CP48`), `599` (`CP41`), `600` (`CP42`), `601` (`CP43`), `1000` (`CP46`/`CP49`), `1001` (`CP50`). |
| **CU03** | Tiempo de respuesta centrales (`RF10`) | Rango temporal (s) | **Válida:** $t \le 10\text{ s}$ con respuesta. **Inválida / Timeout:** $t > 10\text{ s}$ o sin respuesta (`respondieron = False`). | Límite exacto `10 s` y timeout sin respuesta (`test_cu03_unidad.py`, `test_cu03_componente.py`). |
| **CU03** | Listas restrictivas (`RF04`, `RF11`) | Sí / No | **Válida paso:** `enListas = False`. **Rechazo vinculante:** `enListas = True` (prevalece incluso con puntaje alto o centrales caídas). | `enListas=True` con centrales caídas $\rightarrow$ rechazo con `soloCumplimiento=True`. |

### 2.2 Resumen de Suites de Pruebas Congeladas (Unidad, Componentes y Sistema)

| Nivel de Prueba | Archivos en `tests/` | Clases Reales vs. Simuladas (`simulados.py`) | Comportamientos y Fronteras Verificados |
| :--- | :--- | :--- | :--- |
| **Unidad y Particiones** | `test_cu01_unidad.py`, `test_cu01_particiones.py`, `test_cu03_unidad.py`, `test_cu03_particiones.py` | Clases de dominio puras (`Cliente`, `AutorizacionDatos`, `RegistroClientes`, `Solicitud`, `MotivoRechazo`, `Evaluacion`, `RegistroSolicitudes`). | Creación de `AutorizacionDatos` con marca temporal, prevención de duplicados, bordes de puntaje (`CP41`–`CP50`), precedencia de listas sobre puntaje, inmutabilidad y bandera `soloCumplimiento` de `MotivoRechazo`. |
| **Componentes (Interfaces)** | `test_cu01_componente.py`, `test_cu03_componente.py` | Controladores y dominio reales; servicios externos simulados (`ValidadorIdentidad`, `ConsultorListas`, `ConsultorCentrales`, `Notificador`, `Reloj`). | Paso de mensajes hacia KYC en CU01 (datos correctos, respuesta desconocida, registros intercalados, servicio caído); consulta a listas y timeout $> 10\text{ s}$ de centrales en CU03 (`RF10`); resiliencia de `Notificador` cuando falla el correo y ráfaga de 500 evaluaciones. |
| **Sistema (Punta a Punta)** | `test_cu01_sistema.py`, `test_cu03_sistema.py` | Flujo completo vía `ControladorRegistrarCliente` y `ControladorEvaluarSolicitud` sin UI. | Escenarios principales y extensiones completas: alta exitosa con autorización, rechazo de autorización sin persistencia, documento duplicado, KYC caído; aprobación automática, rechazo por listas (`soloCumplimiento=True`), rechazo por puntaje bajo, puntaje fuera de rango y `Revision_Manual` por timeout. |

### 2.3 Matriz de Trazabilidad Bidireccional (Requisitos $\leftrightarrow$ Pruebas)

| ID Req. | Caso de Uso | Descripción Resumida | Suites / Niveles que lo Verifican | Estado |
| :--- | :--- | :--- | :--- | :--- |
| **RF01** | CU01 | Validación de identidad contra KYC y bloqueo de documento inválido | `test_cu01_unidad.py`, `test_cu01_particiones.py`, `test_cu01_componente.py`, `test_cu01_sistema.py` | Verificado (PASA) |
| **RF14** | CU01 | Autorización de tratamiento de datos (resumen $\le 3$ líneas y consentimiento expreso) | `test_cu01_unidad.py`, `test_cu01_sistema.py` (+ inspección UI en Criterio 3) | Verificado (PASA) |
| **RF02** | CU03 | Puntaje de riesgo crediticio $[0, 1000]$ y decisión contra umbral mínimo | `test_cu03_unidad.py`, `test_cu03_particiones.py`, `test_cu03_sistema.py` | Verificado (PASA) |
| **RF03** | CU03 | Notificación automática del dictamen por app móvil y correo | `test_cu03_unidad.py`, `test_cu03_componente.py`, `test_cu03_sistema.py` | Verificado (PASA; `CP67` omitida por `[VALIDAR]`) |
| **RF04** | CU03 | Rechazo automático fulminante por coincidencia en listas restrictivas | `test_cu03_unidad.py`, `test_cu03_componente.py`, `test_cu03_sistema.py`, `test_cu03_camino.py` | Verificado (PASA) |
| **RF05** | CU03 | Consolidación de solicitudes en cola de revisión del asesor | `test_cu03_sistema.py` (`Revision_Manual` + prueba de aceptación) | Parcial / Aceptación |
| **RF10** | CU03 | Traslado a `Revision_Manual` si centrales superan $10\text{ s}$ sin respuesta | `test_cu03_unidad.py`, `test_cu03_componente.py`, `test_cu03_sistema.py`, `test_cu03_camino.py` | Verificado (PASA; `CP52` omitida por `[VALIDAR]`) |
| **RF11** | CU03 | Registro inmutable del motivo de rechazo (`regla`, `fechaHora`, `soloCumplimiento`) | `test_cu03_unidad.py`, `test_cu03_sistema.py` | Verificado (PASA) |
| **RNF01** | CU03 | Resolución algorítmica de $95\%$ de solicitudes en $< 30\text{ s}$ | `PR01`, `PR02` (Carga y Esfuerzo $p_{95}$) | Planificado (Sección 3.1) |
| **RNF02** | CU01 | Cumplimiento Ley 1581 (sin persistencia ante `acepta=False` y huella `fechaHora`) | `test_cu01_unidad.py`, `test_cu01_sistema.py`, `test_cu01_camino.py` | Verificado (PASA) |
| **RNF03** | CU03 | Concurrencia mínima de $500\text{ solicitudes/h}$ en quincena | `PR01`, `PR02` + prueba de componente de 500 evaluaciones | Parcial / Carga |
| **RNF04** | CU01 | Operación en Android 8.0+, 2 GB RAM, consumo $\le 120\text{ MB}$ | `PA01` / Prueba Beta móvil | Planificado (Sección 3.2) |
| **RNF07** | CU01 / CU03 | Cifrado AES-256 / TLS 1.3, control por rol y auditoría (`soloCumplimiento`) | `test_cu03_unidad.py`, `test_cu03_sistema.py` + auditoría de seguridad | Parcial / Seguridad |
| **RNF08** | CU01 | Compresión automática de fotos $\le 300\text{ KB}$ | `PA01` / Prueba de aceptación móvil | Planificado (Sección 3.2) |
| **RP01** | CU03 | Ejecución obligatoria de suite unitaria y regresión ante cambios en scoring | Suite `pytest` completa (`60 passed, 5 skipped`) | Verificado (PASA) |

### 2.4 Listas de Chequeo de Pruebas (Unidad, Particiones, Componentes y Sistema)

#### Lista de Chequeo — Pruebas de Unidad

| # | Pregunta de Comprobación | Estado | Evidencia |
| :-: | :--- | :---: | :--- |
| 1 | ¿Cada prueba verifica un único comportamiento con estructura preparación–llamada–aserción? | Cumple | Las 12 pruebas en `test_cu01_unidad.py` y `test_cu03_unidad.py` siguen el patrón `test_<clase>_<comportamiento>` con aserciones directas. |
| 2 | ¿El oráculo de cada prueba se deriva del requerimiento y no del código? | Cumple | Cada función documenta el requerimiento (`RF01`, `RF02`, `RF03`, `RF04`, `RF10`, `RF11`, `RNF02`) antes de implementar `microcreditos/`. |
| 3 | ¿La fecha/reloj entra como parámetro sin depender del reloj del sistema? | Cumple | Se inyecta un reloj fijo desde `conftest.py` / `simulados.py`; ninguna prueba llama a `datetime.now()`. |
| 4 | ¿Se simulan únicamente los colaboradores externos? | Cumple | Solo KYC, listas, centrales y correo se simulan en `simulados.py`; las clases de dominio son reales. |

#### Lista de Chequeo — Particiones de Equivalencia y Valores Límite

| # | Pregunta de Comprobación | Estado | Evidencia |
| :-: | :--- | :---: | :--- |
| 1 | ¿Se identificaron particiones válidas e inválidas sin redundancia? | Cumple | Las 16 pruebas de `test_cu01_particiones.py` y `test_cu03_particiones.py` cubren cada partición una sola vez mediante parametrización. |
| 2 | ¿Se probaron los valores límite exactos y adyacentes? | Cumple | En CU03 se prueban `-1`, `0`, `599`, `600`, `601`, `1000` y `1001` (`CP41`–`CP50`). |
| 3 | ¿Cada caso inválido evalúa una sola partición inválida a la vez? | Cumple | Cada caso parametrizado aísla una única condición inválida para evitar enmascaramiento de defectos. |
| 4 | ¿Los huecos del requerimiento se marcaron como omitidos con `[VALIDAR]` en vez de inventar expectativas? | Cumple | `test_cliente_documento_vacio_hueco` (`CP11`) está marcada con `pytest.mark.skip` y responsable `[VALIDAR con cumplimiento]`. |

#### Lista de Chequeo — Pruebas de Componentes

| # | Pregunta de Comprobación | Estado | Evidencia |
| :-: | :--- | :---: | :--- |
| 1 | ¿Dentro del componente todas las clases son reales y solo lo externo es simulado? | Cumple | Controladores, registros y entidades de dominio son reales; solo los 4 servicios externos son simulados. |
| 2 | ¿Se prueban errores de interfaz (mal uso, mala comprensión y temporización/concurrencia)? | Cumple | Se prueban autorización sin registro en curso, solicitud sin cliente, registros intercalados, timeout de centrales y ráfaga de 500 evaluaciones. |
| 3 | ¿Existe al menos un caso que haga fallar o tardar a un colaborador externo? | Cumple | Se inyectan caídas de KYC, listas, centrales y correo en `test_cu01_componente.py` y `test_cu03_componente.py`. |
| 4 | ¿Las aserciones verifican el efecto en todas las clases involucradas? | Cumple | Se comprueba estado en `RegistroClientes`/`RegistroSolicitudes`, `Solicitud`, `MotivoRechazo` y `Notificador` (`buzonApp` y `pendientes`). |

#### Lista de Chequeo — Pruebas de Sistema

| # | Pregunta de Comprobación | Estado | Evidencia |
| :-: | :--- | :---: | :--- |
| 1 | ¿Todas las pruebas pasan por el controlador y no por la interfaz gráfica? | Cumple | Las 13 pruebas de `test_cu01_sistema.py` y `test_cu03_sistema.py` invocan únicamente `ControladorRegistrarCliente` y `ControladorEvaluarSolicitud`. |
| 2 | ¿Se cubre el escenario principal y cada extensión documentada? | Cumple | Se prueban flujo principal, duplicado, sin autorización, KYC fallido/caído, listas, timeout, puntaje bajo, puntaje fuera de rango y correo caído. |
| 3 | ¿Se verifican explícitamente las prohibiciones del requerimiento? | Cumple | Se verifica que sin autorización no se persiste el cliente (`RNF02`) y que con listas restrictivas nunca se aprueba (`RF04`). |
| 4 | ¿Los escenarios con huecos abiertos quedan documentados sin inventar reglas? | Cumple | `CP67` (cliente sin correo) y `CP68` (reevaluar solicitud ya decidida) quedan omitidas con `[VALIDAR]`. |

---

## 3. Rendimiento, Usuario y Prueba del Camino

### 3.1 Plan de Carga, Esfuerzo y Medición por Percentiles (`RNF01`, `RNF03`)

#### Perfil Operacional en Hora Pico de Quincena `[VALIDAR con dirección de TI y gerencia de riesgos]`

| Operación de la Plataforma | Carga Base / h | % Mezcla | Escenario `PR01` (Carga) | Requisito Asociado |
| :--- | :---: | :---: | :---: | :--- |
| Evaluar solicitud de microcrédito (**CU03**) | 500 | 50 % | 500 eval/h | `RNF01` ($p_{95} < 30\text{ s}$) · `RNF03` |
| Registrar nuevo cliente (**CU01**) | 250 | 25 % | 250 reg/h | `RF01` · `RNF02` |
| Solicitar crédito y consultas de estado | 250 | 25 % | 250 ops/h | Tráfico concurrente compartido |
| **Total Mezcla Operacional** | **1.000** | **100 %** | **1.000 ops/h** | Proporción base $500 / 0.50 = 1.000$ |

#### Escenarios de Carga y Esfuerzo (`PR01` y `PR02`)

| ID | Tipo de Prueba | Carga Aplicada y Duración | Criterio Objetivo de Aprobación (Percentil 95) |
| :--- | :--- | :--- | :--- |
| **PR01** | Prueba de Carga (Máximo esperado en quincena) | $500\text{ evaluaciones/h}$ (CU03) + $250\text{ registros/h}$ (CU01) dentro de $1.000\text{ ops/h}$ durante **60 min**. | $p_{95} < 30.0\text{ s}$ en CU03 (`RNF01`); $0$ registros persistidos sin autorización (`RNF02`); $0$ aprobaciones erróneas ante timeout $> 10\text{ s}$ (`RF10`). |
| **PR02** | Prueba de Esfuerzo (Sobrecarga controlada) | $1.000\text{ evaluaciones/h}$ ($2.000\text{ ops/h}$ totales) + inyección de latencia $> 10\text{ s}$ en $15\%$ de llamadas a centrales. | Degradación controlada sin caída del servicio; solicitudes afectadas pasan limpiamente a `Revision_Manual` sin pérdida de `MotivoRechazo` ni duplicados en `RegistroClientes`. |

*Regla de medición por percentil:* Todas las decisiones de `RNF01` se toman ordenando los tiempos de respuesta y tomando el valor en la posición $\lceil 0.95 \times n \rceil$ (percentil 95), nunca por promedio aritmético.

#### Lista de Chequeo — Pruebas de Rendimiento

| # | Pregunta de Comprobación | Estado | Evidencia |
| :-: | :--- | :---: | :--- |
| 1 | ¿Se definió un perfil operacional con mezcla porcentual de operaciones? | Cumple | Tabla de perfil operacional en hora pico de quincena (`50 %` CU03, `25 %` CU01, `25 %` otras) marcada `[VALIDAR]` por ser supuesto operativo. |
| 2 | ¿Se diferencian la prueba de carga (`PR01`) y la prueba de esfuerzo (`PR02`)? | Cumple | `PR01` evalúa la carga máxima esperada (`1.000 ops/h`); `PR02` duplica la carga (`2.000 ops/h`) con inyección de latencia en centrales. |
| 3 | ¿El criterio de aceptación usa percentiles en lugar de promedio simple? | Cumple | Se exige $p_{95} < 30.0\text{ s}$ alineado con `RNF01`. |
| 4 | ¿Se declara con honestidad que las pruebas de carga reales aún no se han ejecutado? | Cumple | Documentado como pendiente de ejecución en ambiente de pruebas de carga (JMeter/Locust). |

---

### 3.2 Pruebas de Usuario: Alfa, Beta y Criterios de Aceptación (`RF14`, `RNF02`, `RNF04`, `RNF08`)

| Modalidad | Participantes y Entorno | Alcance Cubierto | Objetivo de Validación |
| :--- | :--- | :--- | :--- |
| **Prueba Alfa** | 5 usuarios piloto + 2 asesores comerciales + equipo técnico (1 semana). | Registro completo en CU01 (aceptando y rechazando `RF14`), compresión de fotos (`RNF08`) y revisión en bandeja de `Revision_Manual` (`RF05`). | Detectar fricciones de legibilidad en el aviso de 3 líneas y mensajes de error de KYC/evaluación. |
| **Prueba Beta** | 30 solicitantes reales con teléfonos Android 8.0+ / 2 GB RAM en red 4G y 3 asesores (1 quincena). | Operación real en días de quincena, validación KYC, evaluación automática y recepción de notificaciones app/correo (`RF03`). | Confirmar estabilidad móvil ($\le 120\text{ MB}$ RAM), compresión $\le 300\text{ KB}$ y claridad del dictamen. |
| **Aceptación** | Gerencia de Riesgos, Oficial de Cumplimiento, Comercial y TI. | Verificación formal de `PA01`, `PA02` y `PA03` sobre datos de cierre. | Emitir acta formal de aprobación o listado de bloqueantes. |

#### Criterios de Aceptación Medibles (`PA01` – `PA03`)

| ID | Criterio de Aceptación | Métrica y Umbral Acordado Previamente | Responsable de Firma |
| :--- | :--- | :--- | :--- |
| **PA01** | Compatibilidad móvil y eficiencia en CU01 (`RNF04`, `RNF08`, `RF14`) | $100\%$ de dispositivos Android 8.0+ / 2 GB RAM operan con consumo continuo $\le 120\text{ MB}$, comprimen documentos a $\le 300\text{ KB}$ y muestran el aviso de datos en $\le 3$ líneas. | Arquitectura Móvil y UX |
| **PA02** | Cumplimiento legal y exactitud de decisión (`RNF02`, `RF04`, `RF11`) | $0$ registros persistidos sin `AutorizacionDatos`; $100\%$ de coincidencias en listas rechazadas con `soloCumplimiento = True`; $100\%$ de rechazos con `MotivoRechazo` inmutable. | Oficial de Cumplimiento y Riesgos |
| **PA03** | Oportunidad de evaluación y resiliencia (`RNF01`, `RF10`, `RF03`) | $\ge 95\%$ de evaluaciones concluyen en $< 30\text{ s}$; $100\%$ de timeouts $> 10\text{ s}$ se trasladan a `Revision_Manual` visibles al asesor (`RF05`) con notificación generada. | Gerencia de Riesgos y Dirección de TI |

*Proceso de Aceptación en 6 etapas:* (1) Acordar criterios `PA01`–`PA03`; (2) Planear cohorte piloto y dispositivos Android 2 GB; (3) Derivar casos de aceptación desde cada criterio; (4) Ejecutar capturando métricas de memoria, peso de imagen, latencia y logs; (5) Negociar hallazgos no bloqueantes (cualquier falla en `PA02` bloquea paso a producción); (6) Firmar acta de aceptación o rechazo.

#### Lista de Chequeo — Pruebas de Usuario

| # | Pregunta de Comprobación | Estado | Evidencia |
| :-: | :--- | :---: | :--- |
| 1 | ¿Se distinguen claramente Alfa, Beta y Aceptación con sus participantes y entornos? | Cumple | Tabla de modalidades diferencia usuarios piloto internos (Alfa), 30 solicitantes reales en 4G (Beta) y áreas de negocio (Aceptación). |
| 2 | ¿Los criterios de aceptación son medibles y acordados antes de probar? | Cumple | `PA01`, `PA02` y `PA03` definen umbrales numéricos explícitos y responsables de firma. |
| 3 | ¿Se cubren las 6 etapas del proceso formal de aceptación? | Cumple | Se detallan las etapas 1 a 6, incluyendo la regla bloqueante de `PA02`. |

---

### 3.3 Prueba del Camino Básico (Caja Blanca)

Se aplica prueba de caja blanca con separación estricta de decisiones simples (un predicado por nodo) sobre los métodos de mayor complejidad lógica de cada caso de uso, verificados en `test_cu01_camino.py` y `test_cu03_camino.py`.

#### CU01 — `ControladorRegistrarCliente.AutorizarDatos()`

* **Decisiones simples en `autorizarDatos(acepta)` ($V(G) = 6$, 5 predicados simples en la implementación real):**
  1. `P1`: ¿Existe registro en curso (`clienteEnRegistro`)? $\rightarrow$ `C1` (sin registro en curso).
  2. `P2`: ¿`acepta` es verdadero? $\rightarrow$ `C2` (no acepta, sin persistencia `RNF02`).
  3. `P3`: ¿`ValidadorIdentidad` responde? $\rightarrow$ `C3` (servicio no disponible).
  4. `P4`: ¿Identidad validada? $\rightarrow$ `C4` (identidad no validada `RF01`).
  5. `P5`: ¿Documento duplicado al guardar? $\rightarrow$ `C5` (documento duplicado al guardar) / `C6` (cliente registrado con éxito).

#### CU03 — `Evaluacion.Decidir(EnListas, Respondieron, Puntaje, Minimo)`

* **Cálculo de Complejidad Ciclomática:** 3 predicados simples (`enListas`, `not respondieron`, `puntaje >= minimo`) $\rightarrow$ $V(G) = P + 1 = 4$ (4 regiones, 4 caminos básicos independientes).

| ID | Condición de Rama Nueva | Entrada que Fuerza el Camino | Salida Esperada (Oráculo) | Suite |
| :--- | :--- | :--- | :--- | :--- |
| **C1** | `enListas == True` (`sí`) | `enListas=True, respondieron=True, puntaje=900, minimo=600` | Decisión `Rechazada` por listas (`RF04`), `soloCumplimiento=True` (`RF11`). | `test_cu03_camino.py` |
| **C2** | `enListas == False` $\rightarrow$ `respondieron == False` (`sí`) | `enListas=False, respondieron=False, puntaje=None, minimo=600` | Decisión `Revision_Manual` por timeout de centrales (`RF10`). | `test_cu03_camino.py` |
| **C3** | `respondieron == True` $\rightarrow$ `puntaje >= minimo` (`sí`) | `enListas=False, respondieron=True, puntaje=600, minimo=600` | Decisión `Aprobada` en borde exacto (`RF02`). | `test_cu03_particiones.py` (`CP42`) |
| **C4** | `respondieron == True` $\rightarrow$ `puntaje >= minimo` (`no`) | `enListas=False, respondieron=True, puntaje=599, minimo=600` | Decisión `Rechazada` por puntaje insuficiente (`RF02`, `RF11`), `soloCumplimiento=False`. | `test_cu03_particiones.py` (`CP41`) |

#### Lista de Chequeo — Prueba del Camino Básico

| # | Pregunta de Comprobación | Estado | Evidencia |
| :-: | :--- | :---: | :--- |
| 1 | ¿Se separaron las condiciones compuestas en decisiones simples? | Cumple | Cada predicado en `autorizarDatos` y `decidir` evalúa una única condición booleana simple. |
| 2 | ¿Cada camino independiente tiene un caso de prueba ejecutable con salida esperada del requerimiento? | Cumple | Los 6 caminos de CU01 corren en `test_cu01_camino.py`; en CU03, `C1`–`C2` corren en `test_cu03_camino.py` y `C3`–`C4` en `test_cu03_particiones.py`. |
| 3 | ¿Se verificó la cobertura de ramas real sobre el código implementado? | Cumple | Reportada en la Sección 5 con `--cov-branch`: $99\%$ total (`clientes.py` $99\%$, `evaluacion.py` $98\%$). |

---

## 4. Construcción Asistida por Agente

### 4.1 Módulos Construidos en `microcreditos/`

| Módulo | Sentencias (`cov`) | Clases / Componentes Implementados | Responsabilidad GRASP y Reglas Clave |
| :--- | :---: | :--- | :--- |
| `microcreditos/__init__.py` | 0 | Re-exportación del paquete | Punto de entrada público para las suites de prueba y demos. |
| `microcreditos/clientes.py` | 89 | `ControladorRegistrarCliente`, `RegistroClientes`, `Cliente`, `AutorizacionDatos`, `RespuestaRegistro`, `Reloj` | Controlador GRASP sin atributos de negocio, validación delegada a `Cliente`/`ValidadorIdentidad` (`RF01`), creación de `AutorizacionDatos` (`RNF02`) y prevención de duplicados. |
| `microcreditos/evaluacion.py` | 111 | `ControladorEvaluarSolicitud`, `RegistroSolicitudes`, `Evaluacion`, `Solicitud`, `MotivoRechazo`, `Notificador` | Controlador GRASP, decisión en `Evaluacion` con $V(G)=4$ (`RF02`, `RF04`, `RF10`), creación inmutable de `MotivoRechazo` en `Solicitud` (`RF11`) y notificación resiliente (`RF03`). |
| `cu01.py` / `cu03.py` | — | Guiones de demostración ejecutable | Escenarios demostrativos de ejecución controlada sobre ambos controladores. |

### 4.2 Plan Técnico Aprobado y Prompts Entregados al Agente Constructor

* **Plan técnico base:** Se utilizó el archivo `plan_trabajo_final_CU01_CU03.md` como guía de planificación y reglas de calidad del trabajo final. **No fue necesario realizar correcciones al plan** antes de ejecutar la construcción de las pruebas ni la implementación de los casos de uso.
* **Flujo de trabajo y aislamiento de contexto con IA:** Una vez revisado y aprobado el `/plan` por el equipo, en esa misma sesión de Claude se solicitó la generación de los dos prompts especializados presentados a continuación (construcción de pruebas congeladas e implementación de `microcreditos/`). Posteriormente, ambos prompts fueron revisados por el equipo y ejecutados en una **sesión separada de Claude con contexto limpio**, garantizando así independencia entre la fase de planificación/especificación y la fase de construcción, y obligando al agente constructor a guiarse estrictamente por el documento formal y las pruebas congeladas.

#### Prompt 1 — Construcción y Verificación de las Pruebas Congeladas (`tests/`)

> **\[ROL\]**
> Actúa como ingeniero de software sénior especializado en pruebas. Trabajas en el trabajo final de IS714 (UTP) para Angel Gabriel Burbano y Juan José Gálvez, sobre CU01 (Registrar cliente) y CU03 (Evaluar solicitud). Español de Colombia, tono formal. Tienes ejecución de código: úsala y reporta resultados reales.
>
> **\[INSUMOS\]**
> `Documento_Formal.md` es la fuente de verdad: requerimientos, DSD/DCD, nombres de clases y métodos, casos CP con su salida esperada. `contexto_IS714_trabajo_final.md` complementa. Si existe `tests/`, es un borrador previo.
>
> **\[TAREA\]**
> Entregar los archivos pytest de los dos casos de uso, completos y verificados, sin escribir código de producción.
> - Si `tests/` ya existe, audítalo primero contra el Documento: CP sin prueba, pruebas sin CP, redundancias, firmas que no coinciden con el DCD, oráculos tomados del código en vez del requerimiento. Corrige o completa solo lo que falle; no reescribas lo correcto.
> - Si no existe, genéralo.
> - Carpetas: `tests/unidad/`, `particiones/`, `componente/`, `sistema/`, `camino/` y `conftest.py`. Rendimiento y usuario quedan en el Documento; el script de rendimiento es opcional.
> - Antes de escribir, entrega el informe de auditoría y la lista de cambios (modo Plan) y espera mi aprobación.
>
> **\[REGLAS DE LAS PRUEBAS\]**
> 1. El oráculo sale del requerimiento citado, nunca de lo que haría el código. Cada prueba tiene docstring con CP##, requerimiento y fuente.
> 2. Un comportamiento por función, `test_<clase>_<comportamiento>`; parametriza las particiones y los límites.
> 3. `Decimal` para dinero. Ninguna prueba depende del reloj ni del orden: la fecha entra como parámetro.
> 4. Se simula solo lo externo (servicio de validación de identidad, servicio de listas restrictivas, centrales de riesgo y proveedor de correo). Dentro del componente todo es real.
> 5. Las pruebas de sistema pasan por el controlador, no por la pantalla, e incluyen lo que el requerimiento prohíbe.
> 6. Sin lógica de producción dentro de las pruebas ni funciones auxiliares que calculen la respuesta esperada.
> 7. Si el requerimiento tiene un hueco, la prueba va con `pytest.mark.skip(reason="[VALIDAR con X]")`, nunca con una expectativa inventada. En CU03 todo lo marcado `[SUPUESTO]` en el Documento lo sigue estando en la prueba.
>
> **\[VERIFICACIÓN (ejecútala y reporta resultados)\]**
> 1. `python -m py_compile` sobre todos los `.py`.
> 2. Script de chequeo estático (AST): toda función `test_` tiene al menos una aserción o `pytest.raises`; cada CP del Documento aparece exactamente una vez; ningún CP en las pruebas que no esté en el Documento; ninguna llamada a `datetime.now`, `time`, `random` ni red sin inyectar.
> 3. Esqueleto desechable fuera de `tests/` (`_esqueleto/microcreditos/`) con las clases y métodos del Documento, con las firmas exactas, que lanzan `NotImplementedError`. Corre `pytest -q` contra él. Resultado válido: todas las pruebas fallan por `NotImplementedError` o están omitidas con motivo documentado. Resultado inválido: cualquier prueba que pase, o que falle por `ImportError`, `TypeError`, fixture, parametrización o sintaxis. Reporta el conteo por causa y corrige hasta que no haya inválidos.
> 4. Tabla `CP -> archivo::función -> requerimiento -> estado`.
> No afirmes que las pruebas son "correctas" en sentido final: en esta fase solo se demuestra que son ejecutables, trazables y que fallan por la razón correcta. Su sensibilidad real se mide en el paso 2 con mutación.
>
> **\[FORMATO DE RESPUESTA FINAL\]**
> 1. Archivos creados o modificados, con ruta. 2. Resultados de cada verificación, con los números reales. 3. Inconsistencias halladas entre el Documento y las pruebas, y qué se decidió. 4. CP en `[VALIDAR]` u omitidos. 5. Lo que no verificaste. Sin frases de ánimo ni ofertas de más trabajo.

#### Prompt 2 — Implementación de los Casos de Uso (`microcreditos/`)

> **\[ROL\]**
> Actúa como ingeniero de software sénior. Implementas el paquete `microcreditos` del trabajo final de IS714 (UTP) para CU01 (Registrar cliente) y CU03 (Evaluar solicitud). Español de Colombia. Tienes ejecución de código: úsala y reporta resultados reales.
>
> **\[INSUMOS\]**
> `Documento_Formal.md` (requerimientos, DSD/DCD, controlador y colaboradores, `[SUPUESTO]` y `[VALIDAR]`) y `tests/` (aprobado, solo lectura).
>
> **\[TAREA\]**
> Implementar los dos casos de uso siguiendo el diseño del Documento: controlador del tipo elegido, colaboradores y patrones GRASP tal como aparecen en el DCD y los DSD. Hazlos funcionar y demuestra cómo las pruebas se aplican a cada caso de uso.
> Orden: CU01 completo (código, pruebas, demo, evidencia) y después CU03.
> Antes de escribir código, entrega el plan de implementación por caso de uso (modo Plan) y espera mi aprobación; el plan aprobado se guarda en `evidencia/`.
>
> **\[REGLAS\]**
> 1. No modifiques `tests/`. Si una prueba parece incorrecta, detén ese punto, documéntalo citando el requerimiento, propón la corrección y espera mi aprobación. No ajustes el código para esquivarla.
> 2. Nada de valores esperados escritos en el código para pasar una prueba. La lógica sale del requerimiento.
> 3. No inventes reglas. Lo que el Documento marca `[SUPUESTO]` o `[VALIDAR]` se conserva marcado en un comentario junto al código que lo usa.
> 4. `Decimal` para dinero. Reloj y fecha inyectados. Lo externo (servicio de validación de identidad, servicio de listas restrictivas, centrales de riesgo y proveedor de correo) detrás de interfaces, con implementaciones simuladas solo en `demo/` y en las pruebas.
> 5. Lo mínimo que cumple los requerimientos: sin abstracciones ni funciones que ninguna prueba ni requerimiento pida.
>
> **\[VERIFICACIÓN Y EVIDENCIA (ejecútala por cada CU y reporta resultados reales)\]**
> 1. `pytest -v` por carpeta (unidad, particiones, componente, sistema, camino); guarda los logs en `evidencia/`.
> 2. Tabla `CP -> archivo::función -> requerimiento -> resultado (pasa / falla / omitida)`, por caso de uso. Para cada fallo, el diagnóstico: error de código, de prueba o hueco del requerimiento.
> 3. Cobertura de líneas y de ramas (`pytest --cov=microcreditos --cov-branch`) por clase; justifica lo no cubierto.
> 4. Complejidad ciclomática real de la operación de la prueba de camino (por ejemplo con `radon cc`) frente al $V(G)$ documentado. Si difiere, dilo y propón actualizar el Documento.
> 5. Prueba de mutación: `mutmut` o, si no está disponible, al menos 5 mutantes manuales por CU (cambiar `<` por `<=`, quitar una validación, invertir una condición, alterar un redondeo). Reporta cuáles sobreviven: cada uno señala una prueba débil.
> 6. Demos ejecutables `demo/cu01.py` y `demo/cu03.py`: corren, a través del controlador, el escenario principal y cada extensión, con salida legible en consola, y muestran qué CP cubre cada paso.
> 7. Actualiza el Anexo A del Documento: qué generó el agente, qué se corrigió, qué sigue pendiente de revisión humana. Si algo se omite o no se pudo ejecutar, dilo.
>
> **\[ENTREGABLES\]**
> `microcreditos/`, `demo/`, `evidencia/` y el Anexo A actualizado.
>
> **\[FORMATO DE RESPUESTA FINAL\]**
> 1. Qué implementaste, con rutas. 2. Resultados de cada verificación, con los números reales. 3. Pruebas que no pasan, con diagnóstico. 4. Mutantes sobrevivientes y qué prueba hay que reforzar. 5. `[SUPUESTO]` aplicados y `[VALIDAR]` que siguen abiertos. 6. Lo que no está hecho: pruebas reales de rendimiento y de usuario. Con `[VALIDAR]` abiertos no afirmes "aprobado", "completo" ni "conforme a la norma". Sin frases de ánimo ni ofertas de más trabajo.

---

## 5. Validación sin Modificar Pruebas

### 5.1 Entorno y Resumen de Ejecución Real (`pytest`)

Ejecución realizada el **2026-12-03** sobre el código de `microcreditos/` y las pruebas congeladas en `tests/` sin modificar ningún archivo de prueba.

| Dato del Entorno | Valor | Métrica de Ejecución | Resultado |
| :--- | :--- | :--- | :---: |
| **Sistema / Python** | Linux (WSL) · Python 3.12.3 | **Pruebas recolectadas** | **65** |
| **Herramientas** | `pytest 9.2.0` · `pluggy 1.7.0` · `pytest-cov 7.1.0` | **Pasan** | **60** |
| **Directorio / Config.** | `entrega/` (`pytest.ini`) | **Fallan / Errores** | **0 / 0** |
| **Comando** | `python3 -m pytest -v` | **Omitidas (`[VALIDAR]`)** | **5** |
| **Tiempo total** | **2.87 s** | **Resultado final** | **60 passed, 5 skipped** |

#### Resultados por Nivel de Prueba

| Nivel | CU01 pasa | CU01 omitidas | CU03 pasa | CU03 omitidas | Total pasa | Total omitidas |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Unidad | 5 | 0 | 7 | 0 | 12 | 0 |
| Particiones y valores límite | 5 | 1 | 10 | 0 | 15 | 1 |
| Componente | 5 | 1 | 9 | 1 | 14 | 2 |
| Sistema | 5 | 0 | 6 | 2 | 11 | 2 |
| Camino | 6 | 0 | 2 | 0 | 8 | 0 |
| **Total** | **26** | **2** | **34** | **3** | **60** | **5** |

---

### 5.2 Detalle Completo de las 65 Pruebas Ejecutadas

#### Unidad (12 pruebas: 12 PASA)

| Archivo | Prueba | Resultado | Tiempo |
| :--- | :--- | :---: | :---: |
| `test_cu01_unidad.py` | `test_cliente_autorizarTratamiento_guarda_fecha_y_hora` | PASA | 0.001 s |
| `test_cu01_unidad.py` | `test_cliente_nuevo_queda_pendiente_de_validacion` | PASA | 0.001 s |
| `test_cu01_unidad.py` | `test_validadorIdentidad_sin_respuesta_lanza_servicioNoDisponible` | PASA | 0.001 s |
| `test_cu01_unidad.py` | `test_registroClientes_existe_despues_de_guardar` | PASA | 0.001 s |
| `test_cu01_unidad.py` | `test_registroClientes_rechaza_documento_duplicado` | PASA | 0.000 s |
| `test_cu03_unidad.py` | `test_solicitud_registrarDecision_aprobada` | PASA | 0.000 s |
| `test_cu03_unidad.py` | `test_solicitud_registrarDecision_rechazo_guarda_motivo_fecha_y_regla` | PASA | 0.001 s |
| `test_cu03_unidad.py` | `test_solicitud_rechazo_por_listas_es_solo_para_cumplimiento` | PASA | 0.001 s |
| `test_cu03_unidad.py` | `test_consultorCentrales_consulta_con_limite_de_10_segundos` | PASA | 0.000 s |
| `test_cu03_unidad.py` | `test_consultorCentrales_sin_respuesta_lanza_tiempoAgotado` | PASA | 0.001 s |
| `test_cu03_unidad.py` | `test_notificador_correo_caido_queda_pendiente` | PASA | 0.001 s |
| `test_cu03_unidad.py` | `test_notificador_entrega_en_app_y_por_correo` | PASA | 0.000 s |

#### Particiones y Valores Límite (16 pruebas: 15 PASA, 1 OMITIDA)

| Archivo | Prueba | Resultado | Tiempo |
| :--- | :--- | :---: | :---: |
| `test_cu01_particiones.py` | `test_cliente_validarIdentidad_segun_respuesta[CP06]` | PASA | 0.002 s |
| `test_cu01_particiones.py` | `test_cliente_validarIdentidad_segun_respuesta[CP07]` | PASA | 0.001 s |
| `test_cu01_particiones.py` | `test_cliente_validarIdentidad_sin_autorizacion_no_consulta` | PASA | 0.001 s |
| `test_cu01_particiones.py` | `test_cliente_validarIdentidad_respuesta_desconocida_no_valida` | PASA | 0.001 s |
| `test_cu01_particiones.py` | `test_cliente_validarIdentidad_sin_respuesta_queda_pendiente` | PASA | 0.001 s |
| `test_cu01_particiones.py` | `test_cliente_documento_vacio_hueco` | OMITIDA | 0.000 s |
| `test_cu03_particiones.py` | `test_evaluacion_decidir_segun_puntaje_minimo[CP41]` | PASA | 0.001 s |
| `test_cu03_particiones.py` | `test_evaluacion_decidir_segun_puntaje_minimo[CP42]` | PASA | 0.001 s |
| `test_cu03_particiones.py` | `test_evaluacion_decidir_segun_puntaje_minimo[CP43]` | PASA | 0.001 s |
| `test_cu03_particiones.py` | `test_evaluacion_decidir_segun_puntaje_minimo[CP44]` | PASA | 0.001 s |
| `test_cu03_particiones.py` | `test_evaluacion_decidir_en_los_extremos_del_rango[CP45]` | PASA | 0.001 s |
| `test_cu03_particiones.py` | `test_evaluacion_decidir_en_los_extremos_del_rango[CP46]` | PASA | 0.002 s |
| `test_cu03_particiones.py` | `test_consultorCentrales_acepta_puntajes_del_rango[CP48]` | PASA | 0.001 s |
| `test_cu03_particiones.py` | `test_consultorCentrales_acepta_puntajes_del_rango[CP49]` | PASA | 0.001 s |
| `test_cu03_particiones.py` | `test_consultorCentrales_rechaza_puntajes_fuera_de_rango[CP47]` | PASA | 0.001 s |
| `test_cu03_particiones.py` | `test_consultorCentrales_rechaza_puntajes_fuera_de_rango[CP50]` | PASA | 0.001 s |

#### Componente (16 pruebas: 14 PASA, 2 OMITIDAS)

| Archivo | Prueba | Resultado | Tiempo |
| :--- | :--- | :---: | :---: |
| `test_cu01_componente.py` | `test_controladorRegistrarCliente_envia_al_servicio_los_datos_correctos` | PASA | 0.001 s |
| `test_cu01_componente.py` | `test_controladorRegistrarCliente_respuesta_desconocida_no_registra` | PASA | 0.001 s |
| `test_cu01_componente.py` | `test_controladorRegistrarCliente_registros_intercalados_no_duplican` | PASA | 0.001 s |
| `test_cu01_componente.py` | `test_controladorRegistrarCliente_servicio_caido_no_guarda_nada` | PASA | 0.001 s |
| `test_cu01_componente.py` | `test_controladorRegistrarCliente_cliente_sin_correo_hueco` | OMITIDA | 0.001 s |
| `test_cu01_componente.py` | `test_controladorRegistrarCliente_autorizar_sin_registro_en_curso_falla` | PASA | 0.001 s |
| `test_cu03_componente.py` | `test_evaluacion_centrales_sin_respuesta_van_a_revision_manual` | PASA | 0.001 s |
| `test_cu03_componente.py` | `test_evaluacion_respuesta_tardia_de_centrales_hueco` | OMITIDA | 0.000 s |
| `test_cu03_componente.py` | `test_evaluacion_puntaje_fuera_de_rango_va_a_revision_manual` | PASA | 0.001 s |
| `test_cu03_componente.py` | `test_evaluacion_puntaje_1000_se_decide` | PASA | 0.001 s |
| `test_cu03_componente.py` | `test_evaluacion_solicitud_sin_cliente_no_consulta_ni_notifica` | PASA | 0.001 s |
| `test_cu03_componente.py` | `test_evaluacion_correo_caido_conserva_decision` | PASA | 0.001 s |
| `test_cu03_componente.py` | `test_evaluacion_consulta_con_el_documento_del_cliente` | PASA | 0.001 s |
| `test_cu03_componente.py` | `test_evaluacion_listas_sin_respuesta_no_aprueba` | PASA | 0.001 s |
| `test_cu03_componente.py` | `test_evaluacion_en_listas_y_centrales_caidas_rechaza` | PASA | 0.001 s |
| `test_cu03_componente.py` | `test_evaluacion_500_evaluaciones_no_pierden_notificaciones` | PASA | 0.003 s |

#### Sistema (13 pruebas: 11 PASA, 2 OMITIDAS)

| Archivo | Prueba | Resultado | Tiempo |
| :--- | :--- | :---: | :---: |
| `test_cu01_sistema.py` | `test_controladorRegistrarCliente_escenario_principal` | PASA | 0.001 s |
| `test_cu01_sistema.py` | `test_controladorRegistrarCliente_documento_ya_registrado` | PASA | 0.001 s |
| `test_cu01_sistema.py` | `test_controladorRegistrarCliente_sin_autorizacion_no_trata_datos` | PASA | 0.001 s |
| `test_cu01_sistema.py` | `test_controladorRegistrarCliente_identidad_no_validada` | PASA | 0.001 s |
| `test_cu01_sistema.py` | `test_controladorRegistrarCliente_servicio_sin_respuesta` | PASA | 0.001 s |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_escenario_principal` | PASA | 0.002 s |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_en_listas_restrictivas` | PASA | 0.001 s |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_centrales_sin_respuesta` | PASA | 0.001 s |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_puntaje_fuera_de_rango` | PASA | 0.002 s |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_puntaje_menor_que_el_minimo` | PASA | 0.002 s |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_correo_caido` | PASA | 0.001 s |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_cliente_sin_correo_hueco` | OMITIDA | 0.001 s |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_reevaluar_solicitud_decidida_hueco` | OMITIDA | 0.000 s |

#### Camino Básico (8 pruebas: 8 PASA)

| Archivo | Prueba | Resultado | Tiempo |
| :--- | :--- | :---: | :---: |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C1_sin_registro_en_curso` | PASA | 0.123 s |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C2_no_acepta` | PASA | 0.001 s |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C3_servicio_no_disponible` | PASA | 0.000 s |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C4_identidad_no_validada` | PASA | 0.001 s |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C5_documento_duplicado_al_guardar` | PASA | 0.001 s |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C6_registrado` | PASA | 0.000 s |
| `test_cu03_camino.py` | `test_evaluacion_decidir_camino_C1_en_listas` | PASA | 0.040 s |
| `test_cu03_camino.py` | `test_evaluacion_decidir_camino_C2_centrales_sin_respuesta` | PASA | 0.001 s |

---

### 5.3 Pruebas Omitidas por Huecos del Requerimiento (`[VALIDAR]`)

Las 5 pruebas omitidas no son fallos del código: corresponden a definiciones pendientes de negocio documentadas explícitamente con `pytest.mark.skip`:

| Archivo | Prueba | Motivo de la Omisión |
| :--- | :--- | :--- |
| `test_cu01_particiones.py` | `test_cliente_documento_vacio_hueco` | HUECO CP11: formato y obligatoriedad del número de documento sin definir `[VALIDAR con cumplimiento · V07]` |
| `test_cu01_componente.py` | `test_controladorRegistrarCliente_cliente_sin_correo_hueco` | HUECO CP16: ¿se registra un cliente sin correo? `[VALIDAR con gerencia comercial · V08]` |
| `test_cu03_componente.py` | `test_evaluacion_respuesta_tardia_de_centrales_hueco` | HUECO CP52: ¿una respuesta tardía de las centrales cambia una solicitud en revisión manual? `[VALIDAR con gerencia de riesgo · V19]` |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_cliente_sin_correo_hueco` | HUECO CP67: RF03 pide notificar por correo a un cliente que no tiene correo `[VALIDAR con gerencia comercial · V21]` |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_reevaluar_solicitud_decidida_hueco` | HUECO CP68: ¿qué pasa si se pide evaluar una solicitud que ya tiene decisión? `[VALIDAR con gerencia de riesgo · V22]` |

---

### 5.4 Cobertura de Sentencias y Ramas (`pytest --cov=microcreditos --cov-branch`)

| Archivo | Sentencias | Sin cubrir | Ramas | Ramas parciales | Cobertura | Líneas sin cubrir |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `microcreditos/__init__.py` | 0 | 0 | 0 | 0 | **100 %** | — |
| `microcreditos/clientes.py` | 89 | 1 | 12 | 0 | **99 %** | 108 |
| `microcreditos/evaluacion.py` | 111 | 1 | 16 | 1 | **98 %** | 69 |
| **Total** | **200** | **2** | **28** | **1** | **99 %** | — |

* **Justificación de las 2 líneas sin cubrir:**
  * `clientes.py:108`: corresponde al método `Reloj.ahora()`; en las pruebas y demos se reemplaza por un reloj fijo inyectado.
  * `evaluacion.py:69`: corresponde al cierre de `Solicitud.registrarDecision` asociado a una transición inválida que aún no tiene prueba activa debido a los huecos abiertos `CP52` y `CP68`.