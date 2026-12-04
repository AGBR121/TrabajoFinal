# Paquete de contexto · IS714 Ingeniería del Software I (UTP) · Trabajo final

**Equipo:** Angel Gabriel Burbano y Juan José Gálvez
**Docente:** Mg. Alejandro Ospina Mejía · Universidad Tecnológica de Pereira, Facultad de Ingenierías
**Caso guía:** app de microcréditos, flujo «Solicitud de crédito» (Registro/KYC → Solicitud → Scoring → Decisión → Desembolso)
**Herramienta de IA del curso:** OpenCode (modo Plan = analiza y propone; modo Build = escribe archivos)
**Fecha de este paquete:** diciembre de 2026
**Fecha de entrega del trabajo final:** [VALIDAR con el docente]

---

## 0. Cómo leer este documento

Este paquete reúne todo lo que el equipo ha trabajado y lo que el docente ha exigido. Cada dato tiene un nivel de confianza:

| Marca | Significado |
| :--- | :--- |
| **[CURSO]** | Sale de las guías o presentaciones del curso, leídas directamente. Es la fuente de verdad. |
| **[EQUIPO]** | Lo produjo el equipo en un taller o entregable. Puede tener errores (se listan en la sección 9). |
| **[2ª MANO]** | Lo conozco por un resumen o por un entregable del equipo, no por el material original del curso. Verificar. |
| **[VALIDAR con X]** | Dato que nadie dijo y que debe confirmarse con X antes de darse por cierto. Es la marca del curso. |
| **[SUPUESTO]** | Decisión tomada para poder avanzar; debe decirse explícitamente. |

**Regla madre del curso:** *nada de lo que no esté en los insumos debe darse por asumido sin decirlo explícitamente.*

---

## 1. Reglas aprendidas (retroalimentación del docente y revisiones)

Esta sección es la más importante. Cada punto costó nota o fue observado por el docente.

### 1.1 Sobre la IA
1. **La IA propone; el ingeniero revisa y responde.** El docente calificó con 3,8 un entregable porque «el trabajo del ingeniero es revisar lo que sale y aquí faltó». Todo lo que genere un agente debe revisarse contra los insumos.
2. **La IA no es una fuente.** Un entrevistado o un acuerdo simulado es plausible, no verdadero. Nada generado por IA entra a la matriz de trazabilidad como fuente.
3. **Nunca inventar normas, cifras ni hechos de campo.** Si no sale de un insumo, se marca [VALIDAR] o [SUPUESTO]. Ejemplos de inventos que se detectaron: «Circular Externa 014 de 2024», «24 horas exactas», un código QR, correo alternativo, «gaveta de tirillas», «descuadres recurrentes», «caso frecuente de billetes grandes».
4. **No afirmar «cero datos inventados» ni «100 % trazable»** mientras haya marcas [VALIDAR] abiertas o huecos de trazabilidad.
5. **No declarar «Aprobado», «Definitiva» ni «Contractual»** un documento con [VALIDAR] pendientes.

### 1.2 Sobre requerimientos
6. **Funcional = lo que el sistema hace. Calidad de servicio = qué tan bien lo hace**, y siempre con **métrica + umbral + condición** (C2). Una frase puede esconder las dos (ej. «todo debe quedar registrado por si nos auditan» → un RF de registrar + un RNF del tiempo de recuperación): se separan.
7. **Las cifras que nadie dijo van marcadas [VALIDAR con el interesado]**, incluso si se proponen para hacer medible el requerimiento. Se dice que las propuso el equipo.
8. **Numeración:** cada prefijo lleva su propio consecutivo (RF01, RF02, RNF01, RNF02, RP01). Los IDs se asignan **en el orden en que aparecen** en el caso de uso (no puede aparecer RF21 antes que RF17). No reutilizar IDs del catálogo del curso para otra cosa.
9. **Cada requerimiento lleva su fuente trazable** con el código de la técnica de elicitación: ENT, PROT, OBS, R.
10. **Un hallazgo ya cubierto por un requerimiento existente no crea uno nuevo:** se agrega la fuente.
11. **Requerimiento ≠ diseño.** Un RF no menciona pantallas, botones, tablas ni tecnología («presentar en la interfaz de la terminal» es lenguaje de diseño).

### 1.3 Sobre casos de uso
12. **Actor principal = quien usa el sistema** (en CU04, la cajera de la tienda aliada), no el cliente que está en el mostrador. El cliente es **interesado / actor fuera de escena**.
13. **Actor de apoyo = quien presta un servicio al sistema** (centrales de riesgo, servicio de SMS). Un componente interno (motor de scoring, base de datos) **no es actor**. «Sistema» no puede ser actor principal.
14. **Prueba del EBP (una sola sentada):** lo que ocurre otro día (la conciliación del día siguiente) es **otro caso de uso**.
15. **Estilo esencial y de caja negra:** cada paso empieza por el actor; intención, no interfaz («el cliente elige monto y plazo», no «toca el botón verde»); sin botones, pantallas ni tablas.
16. **Una extensión debe ser algo que el sistema puede detectar o resolver.** «La cajera digitó tarde» no es extensión: el sistema no puede saberlo (queda como riesgo/pendiente).
17. **No agregar mensajes ni extensiones que ningún paso del texto respalde** (se detectaron «confirmación de envío digital» y «operación cancelada» sin paso de origen).
18. **Una extensión no repite el flujo principal.** Si el paso 6 ya entrega el comprobante digital, la extensión «sin impresora» no aporta nada.
19. **Un acta registra lo que dijo cada área, sin reformularlo.** El acuerdo es una *propuesta* hasta que los asistentes lo confirmen.

### 1.4 Sobre diagramas y listas de chequeo
20. **Usar la lista de chequeo oficial del curso**, con sus preguntas exactas. Se detectó una lista «oficial» con preguntas alteradas.
21. **Contestar con evidencia.** 35 «CUMPLE» y ningún «NO CUMPLE» en un documento es una señal de alerta, no de calidad. Cada respuesta cita el elemento del modelo que la sostiene.
22. **El diagrama debe reflejar los requerimientos que el documento dice haber descubierto** (hubo estados y transiciones declarados en tablas que no aparecían en el diagrama).
23. **Consistencia de nombres** entre diagramas, tablas y archivos (`:Sistema` vs `:App de microcréditos`; `.mmd` vs `.drawio`).
24. **Los comentarios `%%` de Mermaid no se dibujan en el PNG.** Si el paso debe verse, va en el texto del mensaje.
25. **Cada guarda cubre todos los casos** y las guardas de una decisión no se cruzan.
26. **Semántica UML de `after()`:** una transición propia (autotransición) reinicia el reloj del estado; una `after(3 días)` autotransición puede impedir que `after(7 días)` se cumpla. Usar transición interna o subestado.

### 1.5 Sobre el documento
27. **Un documento para el cliente no mezcla** referencias académicas (talleres, sesiones, «docente evaluador»), presupuesto o infraestructura inventada con la especificación.
28. **No copiar la salida esperada del código.** Sale del requerimiento (oráculo).
29. **Resumen ejecutivo al inicio, matriz de requerimientos con prioridad (MoSCoW), estabilidad (estable/volátil) y criterio de verificación;** cada [VALIDAR] con responsable.

---

## 2. Flujo y casos de uso del caso guía

### 2.1 Casos de uso del curso [CURSO]
| ID | Caso de uso | Observación |
| :-- | :--- | :--- |
| CU01 | Registrar cliente | Unidad 2 |
| CU02 | Solicitar crédito (en U4 se llama «Crear solicitud») | Escrito completo en U2, Sesiones 04-05 |
| CU03 | Evaluar solicitud | Actor: analista de riesgo (revisión manual, RF10, RF20) |
| CU04 | Pagar cuota | Versión de referencia del docente (sección 3) |
| (sin ID) | Desembolsar | **No tiene caso de uso formal en los insumos.** Se conoce: Solicitud crea Crédito y Crédito crea Cuotas (U3, Sesión 02); estados de la solicitud (U2, Sesión 09). Todo lo demás es [SUPUESTO]/[VALIDAR con tesorería]. |

**Trabajo final:** los cuatro casos de uso son **Crear solicitud (CU02), Evaluar solicitud (CU03), Desembolsar y Pagar cuota (CU04)**.

### 2.2 CU02 Solicitar crédito, formato completo [CURSO, U2 Sesiones 04-05]
- **Actor principal:** Cliente solicitante. **Apoyo:** asesor comercial (cuando diligencia por el cliente), centrales de riesgo, servicio de SMS.
- **Interesados:** Cliente (solicitar rápido sin perder lo escrito); Comercial (más solicitudes completas); Riesgo (datos completos y veraces); Cumplimiento (autorización y trazabilidad).
- **Precondiciones:** cliente registrado e identidad validada (CU01, RF01).
- **Garantías de éxito:** solicitud guardada «enviada» con monto, plazo, autorización y quién la diligenció; se inicia CU03.
- **Escenario principal:** 1. El cliente inicia una solicitud. 2. El sistema muestra el simulador. 3. El cliente elige monto y plazo. 4. El sistema muestra cuota y total a pagar (RF12) dentro del límite (RF07). 5. El cliente confirma y registra su ingreso y la foto del documento. 6. El sistema presenta la autorización de datos (RF14). 7. El cliente autoriza y envía. 8. El sistema registra la solicitud «enviada» e inicia CU03.
- **Extensiones:** 1a crédito activo pagado en menos del 80 % → informa que no puede (RF09) y termina · 4a monto supera el límite → muestra el máximo (RF07) y vuelve al paso 3 · 5a se pierde la conexión → conserva lo diligenciado (RNF09) y retoma · 5b falta un documento → «pendiente de documentos» (RF15) · 7a lo diligenció un asesor → envía código al celular del cliente y registra qué asesor (RF16, acta R01).
- **Especiales:** RNF09, RNF04, RNF08. **Frecuencia:** hasta 500 solicitudes por hora en quincena (RNF03).

---

## 3. CU04 Pagar cuota

### 3.1 Versión de referencia del docente [CURSO, U2 Sesión 07 y U4 Sesión 05]
**Es la versión que manda**, aunque la del equipo sea distinta.

| Sección | Contenido |
| :--- | :--- |
| Actor principal | Cajera de la tienda aliada (es quien usa el sistema) |
| Actores de apoyo | Servicio de SMS (envía el comprobante digital) |
| Interesados | Cliente, gerencia comercial, tesorería y cobranza (R02) |
| Paso 1 | La cajera identifica al cliente. |
| Paso 2 | El sistema muestra el valor exacto de la cuota pendiente y su fecha límite. |
| Paso 3 | La cajera ingresa el valor recibido. |
| Paso 4 | El sistema verifica que el valor cubra la cuota. |
| Paso 5 | El sistema registra el pago «en verificación» y lo muestra en «Mi crédito». |
| Paso 6 | El sistema suspende el recordatorio de mora (RF06) de esa cuota. |
| Paso 7 | El sistema entrega el comprobante. |

| Extensión | Qué pasa |
| :--- | :--- |
| 2a | El cliente paga varias cuotas: por cada cuota pendiente que quiera pagar, la cajera la selecciona y el sistema suma el total (sigue en el paso 3). |
| 4a | El valor recibido es menor que la cuota: el sistema informa el faltante y la cajera cancela el pago (termina sin registrar el pago). |
| 7a | La tienda no tiene impresora: el sistema envía el comprobante digital por SMS al celular del cliente (y termina). |

### 3.2 Fuentes de CU04 [CURSO]
- **OBS02** (cajera de una tienda aliada en Pereira, 2 horas, 7 pagos): (1) 3 de 7 clientes no sabían el valor exacto de su cuota y la cajera llamó a la línea de servicio; (2) anota cada pago en un cuaderno y lo digita al cierre del día; (3) un cliente pagó dos cuotas juntas y la cajera no supo registrarlo; (4) dos clientes pidieron comprobante impreso y no hay impresora; (5) en la entrevista dijo «todo lo registro al momento».
- **R02** (tesorería, gerencia comercial y cobranza): Comercial: el pago debe verse en «Mi crédito» de inmediato. Tesorería: la tienda aliada concilia al día siguiente; antes no se puede confirmar. Cobranza: si el pago no se ve, el cliente recibe el recordatorio de mora (RF06) aunque ya pagó.
- **Acuerdo propuesto del equipo [EQUIPO]:** el pago se muestra de inmediato «en verificación» y pasa a «confirmado» solo cuando la tienda concilie; mientras tanto no se envía recordatorio de mora. Condición propuesta: la tienda registra el pago en el momento. Pendiente de confirmación.

### 3.3 Versión del equipo (v5) y sus pendientes [EQUIPO]
La v5 del equipo (Entregable_CU04_Corregidov5) tuvo estas observaciones del docente y de revisiones, **todavía abiertas**:
- Falta la extensión del paso 4 «valor menor que la cuota» con comportamiento propio (la referencia del docente ya la trae: informa el faltante y la cajera cancela).
- La extensión «3a: digitó al cierre del día» no es extensión (regla 16).
- Los IDs nuevos deben ir en orden de aparición.
- El actor principal es la cajera; el cliente es interesado.

---

## 4. Catálogo de requerimientos

### 4.1 Catálogo del curso [CURSO] (IDs verificados contra las guías)
| ID | Enunciado | Fuente |
| :-- | :--- | :--- |
| RF01 | Validar la identidad del solicitante antes de registrar la solicitud (KYC). | Oficial de cumplimiento |
| RF02 | Calcular un puntaje de riesgo entre 0 y 1000 para cada solicitud completa. | Gerente de riesgo |
| RF03 | Notificar la decisión en la app y por correo. | Gerencia comercial · CU03 |
| RF04 | Consultar listas restrictivas (SARLAFT) y rechazar automáticamente a quien aparezca, registrando el motivo. | Regulador |
| RF05 | Mostrar al asesor, en una sola pantalla, sus solicitudes pendientes, de la más antigua a la más reciente. | Asesor |
| RF06 | A los 3 días de atraso de una cuota: recordatorio por SMS y en la app; a los 7 días sin pago: repetirlo y asignar el caso a cobranza. | Jefe de cobranza |
| RF07 | Limitar el monto solicitable a 3 veces el ingreso mensual, sin superar $2.000.000. | ENT02 |
| RF08 | Para clientes con un crédito anterior pagado sin mora, el límite es 4 veces el ingreso, con el mismo tope. | ENT02 |
| RF09 | Rechazar una solicitud nueva si el cliente tiene un crédito activo pagado en menos del 80 %. | ENT02 |
| RF10 | Si la consulta a las centrales no responde en 10 s, la solicitud queda «en revisión manual» y se avisa al cliente [VALIDAR los 10 s con TI]. | ENT02 |
| RF11 | Registrar el motivo de cada rechazo, con fecha, hora y regla aplicada. | ENT02 |
| RF12 | Mostrar el total a pagar con la misma jerarquía visual que la cuota, antes del botón «Solicitar». | PROT01 |
| RF13 | Junto a cada tasa, explicación en lenguaje sencillo y su equivalente en pesos. | PROT01 |
| RF14 | Presentar la autorización de datos resumida en máximo 3 líneas con enlace al texto completo [VALIDAR con cumplimiento]. | PROT01 |
| RF15 | Guardar una solicitud incompleta «pendiente de documentos», retomarla desde el último paso y recordar al cliente a los 2 días [VALIDAR]. | OBS01 |
| RF16 | Cuando un asesor diligencia por el cliente, exigir un código enviado al celular registrado del cliente y registrar qué asesor la diligenció [VALIDAR con cumplimiento]. | R01 |
| RF17 | El código de autorización vence a los 10 minutos [VALIDAR con cumplimiento]. | U2 Sesión 07 |
| RF18 | Si la persona aparece en listas restrictivas, informar al cliente un rechazo general sin revelar el motivo; el motivo real queda registrado solo para cumplimiento. | U2 Sesión 08 [2ª MANO] |
| RF19 | La solicitud pendiente de documentos vence a los 15 días [VALIDAR]. | U2 Sesión 09 |
| RF20 | Si el analista no decide una solicitud en revisión manual en 1 día hábil, se escala. | U2 Sesión 10 |
| RF21 | El motivo real de un rechazo puede consultarlo solo cumplimiento (el asesor o el analista no pueden). | U4 Sesión 05 [2ª MANO] |
| RNF01 | El 95 % de las decisiones se entrega en menos de 30 segundos. | Gerencia comercial |
| RNF02 | Autorización expresa para tratar datos (Ley 1581 de 2012). | Ley |
| RNF03 | Procesar 500 solicitudes por hora entre los días 14 a 16 y 29 a 31 de cada mes con disponibilidad ≥ 99,5 %. | Gerencia comercial |
| RNF04 | La app móvil funciona en Android 9 o superior. | — |
| RNF05 | «Mi crédito» carga en 3 segundos o menos en el 95 % de las consultas con conexión 4G. | Cliente (encuesta) |
| RNF06 | Desplegarse en la cuenta corporativa de AWS ya contratada. | Gerente de TI |
| RNF07 | Datos personales cifrados en tránsito y reposo; solo roles autorizados; cada consulta queda registrada con usuario, fecha y hora (**propiedad emergente**). | Cumplimiento; Ley |
| RNF08 | La foto del documento se comprime a 300 KB o menos antes de enviarse [VALIDAR con TI que siga legible para el KYC]. | PROT01 |
| RNF09 | Lo diligenciado se guarda en el celular tras cada paso y se conserva sin conexión al menos 24 horas [VALIDAR]. | OBS01 |
| RP01 | La primera versión debe estar en producción en 4 meses. | — |
| RP02 | El costo del desarrollo de la primera versión no supera $300.000.000. | Gerente general |

*Los textos de RF01-RF06, RNF01-RNF07, RP01 y RP02 son los de la Sesión 01 de la Unidad 2. RF07-RF16, RNF08 y RNF09 vienen de los talleres de elicitación de las Sesiones 02 a 05. RF17-RF21 se verificaron en las guías de U4; su texto exacto completo debe confirmarse con las sesiones originales de U2.*

### 4.2 Catálogo Maestro del equipo [EQUIPO] y colisiones de IDs
El equipo entregó un «Anexo Técnico Contractual» con **RF01-RF28, RNF01-RNF12, RP01 y 6 casos de uso (CU01-CU06)**. Sus RF01-RF14 y RF16 coinciden en lo esencial con el curso, pero **desde RF17 los IDs significan otra cosa**:

| ID | En el curso | En el Catálogo del equipo | Problema |
| :-- | :--- | :--- | :--- |
| RF15 | Guardar incompleta, recordar a 2 días | «hasta 5 días hábiles antes de expirar» | Cifra distinta, sin [VALIDAR] |
| RF17 | Código vence a 10 min | Consultar cuota y fecha límite | Colisión |
| RF18 | Rechazo general por listas | Verificar cobertura / faltante / varias cuotas | Colisión |
| RF19 | Vence a 15 días sin documentos | Pago «en verificación» | Colisión |
| RF20 | Analista decide en 1 día hábil | Comprobante impreso y digital | Colisión |
| RF21 | Consulta del motivo solo cumplimiento | Cliente con saldo 0 o bloqueado | Colisión |
| RF22 a RF28 | no existen | medios de pago, contingencia SMS, vueltas, reversión 48 h, cartera castigada 90 d, alerta 24 h, bloqueo concurrente | Solo del equipo; cifras inventadas |
| RNF10-RNF12 | RNF10 es el primero libre | propagación ≤10 s; idempotencia 60 s; sincronización ≤5 s | RNF10 y RNF12 se solapan; cifras inventadas |
| RP01 | Producción en 4 meses | Pruebas antes de desplegar el scoring | Colisión |

**Decisión por defecto para el trabajo final [SUPUESTO]:** el catálogo del curso (4.1) es la base de IDs. Los requerimientos propios del equipo para CU04 se renumeran a partir del último ID libre y se documenta una **tabla de conciliación** (ID del curso, ID del Catálogo del equipo, ID final). Confirmar con el equipo.

---

## 5. Unidad 2 · Requerimientos (resumen operativo) [CURSO]

- **SWEBOK v4.0, KA Requerimientos.** Un requerimiento es (1) lo que necesita un usuario, (2) lo que exige un contrato o norma, o (3) su documentación.
- **Clasificación en 3 preguntas, en orden:** ¿restringe el producto o el proyecto? → si es de producto: ¿funcional, restricción tecnológica o restricción de calidad de servicio? → ¿lo cumple solo el software o el sistema completo? Si la frase no dice su categoría, se decide cuál esconde.
- **C1 (propiedades emergentes):** ninguna parte las garantiza sola (RNF07). **C2:** toda calidad de servicio lleva métrica + umbral + condición.
- **7 atributos de calidad:** correcto, no ambiguo, completo, consistente, verificable, trazable, priorizado y factible.
- **Atributos de cada requerimiento:** ID, enunciado, categoría, fuente, prioridad MoSCoW, estabilidad (estable/volátil), criterio de verificación.
- **Elicitación:** entrevistas (ENT02 → RF07-RF11), prototipos (PROT01 → RF12-RF14, RNF08), encuestas y muestreo (n₀ = Z²·p·q/e²; N finito: n = n₀/(1+n₀/N)), observación (OBS01 → RF15, RF16, RNF09), reuniones/JAD con acta (R01, R02), casos de uso (Larman).
- **Hallazgo → requerimiento:** regla de negocio, excepción, caso de error, queja o deseo.
- **Casos de uso (Larman):** objetivo completo del actor; actor principal, de apoyo y fuera de escena; formatos breve, informal y completo; extensiones atadas a su paso; pruebas de tamaño (jefe, EBP).
- **Diagramas de la unidad:** DSS (sistema como caja negra, loop/alt/opt, 7 preguntas de chequeo), comunicación, estados, actividades (carriles, bifurcación y unión), clases del dominio.
- **Modelo de dominio del equipo para pagos [EQUIPO]:** 6 clases: Cliente, Crédito, Cuota, Pago, TiendaAliada, Cajera. **Comprobante** se descartó como clase.

---

## 6. Unidad 3 · Diseño con GRASP [EQUIPO, entregables Taller 13 y Taller 14]

**Los entregables de las Sesiones 01-04 y el material del docente de la Unidad 3 no están disponibles para quien lea este paquete; lo siguiente es de segunda mano.**

### 6.1 Taller 13 · Experto en Información y Creador
- **Experto sobre RF09** (no autorizar nuevo crédito si ya hay uno activo salvo con 80 % pagado). Cadena Cliente → Crédito → Cuota → Pago. Operaciones: `puedeSolicitarNuevoCredito`, `estaActivo` (VIGENTE o EN_MORA), `porcentajePagado`, `cumpleUmbralMinimoPago`, `calcularSaldo` (se calcula, no se guarda), `valorPendiente`. `Decimal` y umbral 0,80. Código: `simulacion_experto_rf09.py`, 4/4 pruebas.
- **Creador para CU04:** matriz de 4 criterios de Larman. **Cajera crea Pago**, **Pago crea Comprobante**; el canal de entrega sale de `TiendaAliada.tieneImpresora()`; en la extensión 2a se crea un solo Pago consolidado y se imputa a cada cuota con `aplicarAbono(pago, montoImputado)`. Hueco: remanentes y pagos fraccionarios [VALIDAR]. Código: `simulacion_creador_cu04.py`, 3/3 pruebas.

### 6.2 Taller 14 · Controlador
- **Tipo elegido:** controlador de caso de uso `ControladorPagarCuota` (no fachada `TerminalTiendaAliada`, que acumularía responsabilidades).
- **Operaciones del sistema del DSS → controlador → colaboradores:** Cliente, Cuota, Cajera, Pago, TiendaAliada, `RegistroPagos` (persistencia, alta cohesión), `NotificadorSMS` (bajo acoplamiento).
- **Hueco encontrado:** no existe tope de efectivo por visita (SARLAFT) [VALIDAR].
- **Entregable:** DSD (diagrama de secuencia de diseño) y DCD (clases de diseño), checklist de 6 preguntas, código `simulacion_controlador_cu04.py`.

### 6.3 Notación del DCD y del DSD que usa el curso [2ª MANO, verificar con la Unidad 3 Sesión 05]
- DSD: el mensaje `create(...)` llega a la altura exacta del participante creado; numeración 1, 1.1, 1.1.1; respuestas punteadas.
- DCD: 4 compartimientos de cuadrícula; el controlador no lleva atributos (solo roles); flechas de dependencia abiertas; nombres de rol en cursiva; cardinalidades fuera de la clase; sin signos de visibilidad.

### 6.4 Lista de chequeo del Controlador [2ª MANO, del entregable del equipo; verificar contra la diapositiva 23 de U3 Sesión 05]
1. ¿Cada operación del DSS llega al controlador?
2. ¿La interfaz está libre de reglas?
3. ¿Cada operación es una o dos llamadas?
4. ¿El controlador está libre de datos del dominio?
5. ¿El tipo de controlador (fachada o caso de uso) está justificado?
6. ¿Se cumplen los otros cuatro patrones (experto, creador, bajo acoplamiento, alta cohesión)?

### 6.5 Incoherencias detectadas entre los Talleres 13 y 14 (resolver en el trabajo final)
- `montoAprobado`: el Taller 14 lo atribuye a **Cuota**, el Taller 13 a **Crédito** (Crédito es lo correcto).
- **Comprobante:** la Unidad 2 lo descartó como clase; la Unidad 3 lo crea desde Pago.
- **Estados del Pago:** U2 usaba «En verificación / Confirmado»; U3 usa APLICADO, EN_VERIFICACION, ANULADO.
- **Canal del comprobante:** en el Taller 13 lo decide Cajera; en el 14 lo consulta el controlador.
- **Cobertura del pago:** el controlador «comprueba cobertura», que es una regla de negocio (le corresponde a un experto: Cuota o Cliente), mientras el checklist dice que está libre de reglas.
- **Hueco justificado con hechos no verificados:** menciona pólizas y normatividad SARLAFT como hechos y solo marca [VALIDAR] el monto.
- **Controlador de CU02:** en U4 aparece `ControladorSolicitarCredito` con la operación `autorizarYEnviar()`: mensajes 1.1.1 verificar documentos (RF15), 1.1.2 `create()` de la evaluación solo si los documentos están completos (fragmento `alt`), 1.2 `guardar(s)`; la respuesta lleva número y estado de la solicitud.

---

## 7. Unidad 4 · Pruebas [CURSO, guías de las Sesiones 01-08]

**Principios:** una prueba busca defectos (verificación) y demuestra que se cumple lo que el usuario necesita (validación). La **salida esperada sale del requerimiento y se escribe antes de ejecutar** (oráculo); copiar la salida del código es la trampa clásica. Cada caso cita su requerimiento o caso de uso. **Las dudas se marcan [VALIDAR].** La salida de una prueba también puede ser «esto hay que preguntarlo al interesado» (un hueco del requerimiento).

**Convención de IDs:** `CP` + número sin guion, **en orden de aparición**.

### 7.1 Los siete niveles de prueba
| # | Prueba | Sesión | Qué es y cómo se hace |
| :-: | :--- | :-: | :--- |
| 1 | **Unidad** | S02 | Una clase u operación, con sus vecinas simuladas. pytest, estructura preparación-llamada-aserción, objetos simulados para lo externo, TDD (rojo, verde, mejorar). La operación recibe la fecha de hoy como parámetro para no depender del reloj. |
| 2 | **Particiones y valores límite** | S03 | Condiciones del requerimiento → particiones válidas e inválidas (de entrada y de salida) → límites (valor exacto y el siguiente; el anterior si es rango) → lineamientos de Sommerville (un solo valor, distintos tamaños, primero-medio-último, vacío, mensajes de error, repetir la entrada) → tabla de casos sin redundancia. **Una partición inválida por caso.** Pruebas parametrizadas. |
| 3 | **Componentes** | S04 | Un componente es un grupo de objetos con una interfaz hacia afuera (ej. Evaluación + ConsultorCentrales + Notificador, interfaz `evaluar(solicitud)`). Se clasifica cada interfaz interna (parámetros, memoria compartida, procedimental, paso de mensajes), se buscan los tres errores (mal uso, mala comprensión, temporización) y se aplican cinco lineamientos. **Dentro del recuadro todo es real; solo se simula lo externo** (centrales, proveedor de SMS). La prueba llama solo a la interfaz. «Interfaz» no es el frontend. |
| 4 | **Sistema** | S05 | Se integra todo y se prueba a través del **controlador**, no de la pantalla. Un caso por escenario del caso de uso (principal y cada alternativa). Cada mensaje del DSS es un punto de verificación. Aserciones sobre el sistema completo (estado, registro, notificación). Integración incremental descendente (stubs) o ascendente (conductor), regresión y humo. Lo externo, en su ambiente de pruebas. |
| 5 | **Rendimiento** | S07 | Perfil operacional (mezcla real de operaciones), carga (máximo esperado) y esfuerzo (más allá, hasta que falle), **percentiles** (no promedio), comparación con el umbral del RNF. |
| 6 | **Usuario** | S07 | Alfa (usuarios con el equipo), beta (usuarios en su entorno) y aceptación en seis etapas: criterios, planear, derivar pruebas, ejecutar, negociar, aceptar o rechazar. Los criterios se escriben **medibles y antes de probar**. |
| 7 | **Camino** | S08 | Caja blanca: grafo de flujo, V(G) por al menos dos fórmulas que coincidan (regiones; aristas − nodos + 2; nodos predicado + 1), un caso por camino independiente, salida esperada tomada del requerimiento, cobertura de ramas. **Una condición compuesta se dibuja como varios nodos predicado.** |

Además de los siete: **matriz de trazabilidad** (S05) y **prueba de versiones** (escenario creíble + criterio de entrega acordado antes).

### 7.2 Listas de chequeo oficiales
**Caso de prueba (S01)**
1. ¿Tiene identificador y una frase que dice qué se prueba?
2. ¿Cita el requerimiento o caso de uso del que sale?
3. ¿Las entradas son valores concretos, no «un monto alto»?
4. ¿La salida esperada sale del requerimiento y se escribió antes de ejecutar?
5. ¿Se puede decir sin discutir si pasa o falla?
6. ¿Las dudas del requerimiento quedaron marcadas [VALIDAR]?

**Prueba de unidad (S02)**
1. ¿Prueba un solo comportamiento y su nombre dice cuál?
2. ¿Se ven sus tres partes: preparación, llamada y aserción?
3. ¿La salida esperada sale del requerimiento, no del código?
4. ¿Funciona sola, sin depender de otra prueba ni del orden?
5. ¿Usa objetos simulados en lugar de servicios externos reales?
6. ¿Se ejecuta automáticamente y en segundos?

**Particiones y límites (S03)**
1. ¿Cada partición válida tiene al menos un caso?
2. ¿Cada partición inválida tiene su propio caso, una a la vez?
3. ¿Cada borde tiene un caso en el límite y otro justo encima?
4. ¿Cada salida distinta aparece en algún caso?
5. ¿Se aplicaron los lineamientos que tocan (vacíos, uno solo, último)?
6. ¿Ningún par de casos prueba lo mismo?

**Componente (S04)**
1. ¿Está claro qué clases forman el componente y cuál es su interfaz?
2. ¿Cada interfaz interna tiene al menos un caso?
3. ¿Hay casos para mal uso, mala comprensión y temporización?
4. ¿Las clases del componente son reales y solo lo externo (centrales, SMS) se simula?
5. ¿Algún caso hace fallar o tardar a un colaborador?
6. ¿Se revisa el efecto en todas las clases, no solo la respuesta?

**Sistema (1-3) y versión (4-6) (S05-S06)**
1. ¿Cada escenario del caso de uso tiene al menos un caso?
2. ¿Los componentes son reales y lo externo está en ambiente de pruebas?
3. ¿Las aserciones revisan el efecto en todo el sistema, no solo la pantalla?
4. ¿Cada requerimiento tiene al menos una prueba en la matriz?
5. ¿Se prueba también lo que el requerimiento prohíbe?
6. ¿Hay un escenario creíble y un criterio previo para decidir la entrega?

**Rendimiento, usuario y camino (S07-S08):** *los materiales que tengo no traen una lista oficial.* Si se usa una, debe decir que es del equipo. Referencia: los seis pasos del rendimiento, las seis etapas de aceptación y los cinco pasos del camino.

### 7.3 Ejemplos del curso que sirven de molde
- **Perfil operacional (hora de quincena, supuesto [VALIDAR con comercial]):** consultar «Mi crédito» 1.100 (55 %), pagar cuota 500 (25 %), solicitar crédito 300 (15 %), otras 100 (5 %); total 2.000. Para 500 solicitudes por hora, la prueba genera 500 ÷ 0,15 ≈ 3.333 operaciones por hora. Esfuerzo: 1.000 solicitudes por hora. **Hueco:** pagar cuota y las consultas del asesor no tienen umbral escrito [VALIDAR con tesorería].
- **Percentil:** «95 % en menos de 30 s» = porcentaje que tarda menos de 30 s, no el promedio (90 de 5 s y 10 de 120 s: promedio 16,5 s, cumple solo 90 %).
- **Camino de Crear solicitud:** `respetaLimite()` con 2 decisiones (monto > 3 × ingreso; monto > $2.000.000), V(G) = 3. Casos: C1 ingreso $500.000, monto $1.600.000 → False; C2 ingreso $1.000.000, monto $2.100.000 → False; C3 ingreso $600.000, monto $1.200.000 → True.
- **Camino de Evaluar solicitud:** `decidir()` con 3 decisiones (¿listas restrictivas? ¿centrales sin respuesta? ¿puntaje ≥ mínimo?), V(G) = 4 (RF04/RF18, RF10, puntaje mínimo [VALIDAR]).
- **Desembolsar y Pagar cuota:** V(G) se cuenta en el propio código (cada `if` suma 1; un método con 4 decisiones necesita 5 casos).
- **Usuario en Crear solicitud:** alfa 3 asesores y 20 solicitudes reales una semana; beta 20 tiendas un mes; aceptación: 9 de cada 10 clientes terminan sin ayuda en menos de 10 minutos [VALIDAR con comercial], ninguna solicitud perdida.
- **Sistema, CU02 (CP23-CP27 del curso):** principal, documentos incompletos, código vencido (7a, a los 11 min), monto incorrecto, crédito activo. **CP27 falla** porque `Cliente.puedePedirOtroCredito()` pasa sus pruebas de unidad pero el controlador nunca la llama: un defecto que solo ve la prueba del sistema.
- **Escenario de doña Marta:** tendera sin correo, descubre que RF03 (correo) choca con el SMS del diseño; la versión 1.0 no se entrega.

### 7.4 Lo que el docente espera del trabajo final [CURSO, U4 Sesión 08]
**Cinco fases:** (1) Especificar los 4 casos de uso con RF, RNF y diseño GRASP; (2) **diseñar las pruebas antes de escribir código**; (3) construir con un agente que recibe caso de uso, diseño y pruebas y **no puede cambiar las pruebas**; (4) validar; (5) concluir.

**Regla de oro:** las pruebas se escriben antes y no se tocan después. Se guardan en `tests/` con un commit en Git antes de empezar. Si el agente cambia una prueba, ese resultado no cuenta.

**Qué lleva cada caso de uso:** unidad, particiones y límites, componente, sistema, su fila en la matriz, y rendimiento, usuario y camino.

| Caso de uso | Camino: decisiones y V(G) | Rendimiento | Usuario |
| :--- | :--- | :--- | :--- |
| Crear solicitud | `respetaLimite()`: 2 decisiones, V(G) = 3 | RNF03: 500 por hora | Asesor y cliente |
| Evaluar solicitud | `decidir()`: 3 decisiones, V(G) = 4 | RNF01: 95 % en menos de 30 s | Analista de riesgo |
| Desembolsar | `Solicitud.desembolsar()` (crea Crédito y Cuotas): V(G) del propio código | [VALIDAR con tesorería] | Tesorería |
| Pagar cuota | registro del pago y `Cuota.valorPendiente()`: V(G) del propio código | [VALIDAR con tesorería] | Cajera de la tienda |

**Rúbrica:** especificación 15 % · pruebas antes de construir (unidad, particiones y límites, componente, sistema y matriz) 30 % · rendimiento, usuario y camino 15 % · construcción con agente 15 % · validación 15 % · recomendaciones y conclusiones 10 %.

**Entregable final:** PDF (especificación, pruebas, construcción, validación, recomendaciones y conclusiones) + repositorio con `tests/` (escritas antes) y el código + evidencia del agente. Entrega: [VALIDAR con el docente].

**Decisiones que el grupo debe tomar:** qué agente usan y cómo separan planear de construir; quién diseña y quién revisa las pruebas de cada caso de uso; cómo demuestran que las pruebas no cambiaron; qué criterio acuerdan antes para decidir si la versión se entrega.

---

## 8. Formato de evidencia que el equipo usa en sus entregables [EQUIPO]
Documento con encabezado (título, fecha, autores), **Prompt utilizado** (en bloque de código), **Resultado obtenido** (el .md del agente), **Observaciones** (comparativas o de cumplimiento) y **Trazabilidad entre evidencias**. Los entregables de talleres se piden «solo lo que dice el entregable, sin agregados». El equipo trabaja en `.md`.

---

## 9. Defectos encontrados en los documentos del equipo (para no repetirlos)

### 9.1 Catálogo Maestro de CU y RTM (dictamen: aprobado con observaciones)
- **Actores:** CU02 lista «Motor de scoring» (componente interno) como actor de apoyo; CU03 pone «Asesor comercial / Sistema» como principal (el sistema no es actor; falta el analista de riesgo, que RF10 y RF20 requieren); «centrales de riesgo» y «burós de crédito» se usan como sinónimos.
- **Ciclo incompleto:** no hay caso de uso para Desembolso ni para la conciliación, aunque RF25 a RF27 dependen de ella; el RTM los traza a CU04, contra la prueba del EBP.
- **RF06 mal rotulado** en el RTM («Suspensión mora»): RF06 es el recordatorio. **La suspensión del recordatorio mientras el pago está «en verificación» (el acuerdo central de R02) no tiene ningún RF.**
- **Duplicados:** RNF10 y RNF12 miden lo mismo con umbrales distintos.
- **Fuentes genéricas:** «Catálogo Base (Sesión 01/06)» oculta la fuente real (ENT, PROT, OBS, R). «Estabilidad: Media» no es un valor válido.
- **El RTM no tiene** columnas de los elementos que implementan o validan cada requerimiento (diseño, pruebas, diagramas).
- **Efectivo vs medios:** CU04 habla de efectivo, RF22 de datáfonos y QR y el modelo de dominio de PSE.

### 9.2 Análisis y Modelado Conceptual del subsistema de pagos (dictamen: no aprobado)
- **IDs distintos para lo mismo** entre documentos (RF01-RF03, RNF01-RNF03, RF21, RF22, RNF11, RNF12).
- **Tres plazos de conciliación incompatibles:** 4 h hábiles (RNF11), 24 h hábiles (RF27), 48 h (RF25). Además RF25 revierte la cuota por *timeout* y reactiva el cobro a quien sí pagó.
- **Los modelos no implementan los requerimientos que dicen haber descubierto:** el diagrama de estados no tiene RF25 (En verificación → Atrasada) ni RF26 (cartera castigada, que no es uno de los 5 estados); el de actividades no tiene decisión de conciliación rechazada, ni SMS, ni RF24, ni RF27.
- **Evidencia inventada:** la tabla OBS02 pasó de 5 a 6 hallazgos (agregó «dinero insuficiente», «tirillas»); atribuyó a ENT02 (gerente de riesgo) una entrevista a cajeras.
- **Autotransición `after(3 días)`** en Atrasada que reinicia el reloj (regla 26).
- **Lista de chequeo del DSS alterada;** 35 de 35 «CUMPLE»; checklists de Sesiones 08 y 11 sin verificar.
- **Diagrama de comunicación** con acentos corruptos («verificaci?n»); tabla de mensajes con 8 filas frente a 12 mensajes del diagrama; tabla de 14 acciones con 15.
- **Clases:** `Cajera.nombreCliente` (copia y pega); atributos del diagrama distintos de los del diccionario; falta Lote/Conciliación; multiplicidad `Pago 0..1 → Cuota` que no soporta la reversión (RF25).
- **Gobernanza:** «Línea base aprobada / Entrega definitiva» con 31 marcas [VALIDAR] abiertas; «Cero datos inventados» frente a $450 USD, $12M COP, 120 MB, 99,5 %, artículo 632 del Estatuto Tributario sin verificar; presupuesto y microservicios en un documento de requerimientos; «Docente evaluador» en la carátula.

---

## 10. Proyecto anterior: heladería (contexto histórico, no entra al trabajo final)
- **App web de inventario** para una heladería (MVP): $5 millones COP, 3 meses, web responsive mobile-first, operación core: registro de inventario (materias primas, máquinas, instrumentos, utensilios), cumplimiento SARLAFT.
- **Requerimientos (RF-1 a RF-5):** gestión de recursos (CRUD con deshabilitación suave), consulta con panel, validación de identidad del gerente con 2FA, trazabilidad inmutable (quién, qué, cuándo, IP), alertas (stock mínimo y alteraciones). RNF: cifrado AES-256/TLS, consulta en menos de 2 s, disponibilidad 99 %.
- **Decisiones:** monolito (no microservicios) por presupuesto y plazo; metodología **cascada** para RF-4 (requisitos estables, riesgo alto, usuarios casi inexistentes); RAD para un MVP de inversionistas; espiral para un modelo de scoring.
- **Artefactos:** documento de diseño de RF-4 (tabla `audit_logs` append-only, interceptor a nivel de ORM, permisos solo SELECT/INSERT), DFD nivel 1 de RF-4 (E1, E2, procesos 1.0-4.0, almacén D1), clasificación de variables de RF-1 (umbral de stock mínimo como variable de estado faltante), bucle de retroalimentación (alerta de stock → el gerente sube el umbral → desabastecimiento), máquina de estados de un recurso (En registro, Activo, Alerta, Deshabilitado; **Deshabilitado → Activo prohibida** por SARLAFT; la revisión sugirió el estado Agotado y el terminal Descartado), y mapeo al SWEBOK (Software Configuration Management como KA pendiente).
- **Conceptos aclarados:** SARLAFT (Superintendencia Financiera) y SAGRILAFT (sector real, Superintendencia de Sociedades); RF vs RNF; requerimientos vs diseño; monolito vs microservicios; entrega vs producción; mantenimiento adaptativo (ISO/IEC 14764); prototipo = validar antes de construir; DFD como herramienta del análisis estructurado.

---

## 11. Preguntas abiertas globales
1. Fecha de entrega y peso del trabajo final: [VALIDAR con el docente].
2. Qué agente usará el equipo para construir y cómo separará Plan de Build.
3. Tope de cuota/monto, puntaje mínimo de aprobación y plazo del código: [VALIDAR con cumplimiento / riesgo].
4. Umbrales de rendimiento de pagar cuota y de Desembolsar: [VALIDAR con tesorería].
5. Texto del caso de uso **Desembolsar**: no existe en los insumos.
6. Reconciliación de IDs entre el Catálogo del curso y el Catálogo del equipo (sección 4.2).
7. Si se acepta la interpretación de «las 7 pruebas» y de «tablas de comprobación» (ver el prompt).

---

## 12. Archivos fuente (adjuntar al otro Claude si existen)
- Guías y presentaciones U2 (Sesiones 01-11), **U4 (Sesiones 01-08)**; entregables **Taller 13, Taller 14 y Sesión 05 de U3**.
- Catálogo Maestro de CU y RTM; Análisis y Modelado Conceptual del subsistema de pagos.
- CU04 v5 (`Entregable_CU04_Corregidov5.md`), DSS de CU04 (`DSS_CU04.mmd`).
- Código: `simulacion_experto_rf09.py`, `simulacion_creador_cu04.py`, `simulacion_controlador_cu04.py`.
