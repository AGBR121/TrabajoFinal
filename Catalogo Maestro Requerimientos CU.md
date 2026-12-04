

## Página 1
Anexo Técnico Contractual: Catálogo Maestro de Casos de Uso,
Requerimientos y Matriz de Trazabilidad (RTM)
Proyecto: Plataforma Transaccional de Microcréditos (IS714 · UTP)
Elaborado por: Angel Gabriel Burbano y Juan José Gálvez
Fecha: Octubre de 2026
## Versión: 1.0
- Catálogo Consolidado de Casos de Uso del Proyecto
1.1 Casos de Uso Macro del Sistema General de Microcréditos
El sistema general de microcréditos se estructura en torno a seis casos de uso fundamentales que abarcan el ciclo de vida
crediticio:
## Código
Nombre del Caso
de Uso
Actor PrincipalActores de ApoyoObjetivo del Actor en el Negocio
CU01Registrar clienteCliente solicitanteCentrales de riesgo
## (KYC)
Vincular formalmente al usuario en la plataforma
validando identidad y consentimiento de datos.
CU02Solicitar créditoCliente solicitanteMotor de scoringIngresar monto, plazo y datos socioeconómicos para
postular a un microcrédito.
CU03Evaluar solicitudAsesor comercial /
## Sistema
Burós de créditoEjecutar el motor de decisión algorítmico y determinar
viabilidad financiera.
CU04Pagar cuota en
tienda aliada
Cajera de tienda
aliada
Servicio de SMSRegistrar el recaudo presencial en efectivo, emitir
comprobante y suspender mora.
CU05Consultar listas
restrictivas
Oficial de
cumplimiento /
## Sistema
Listas SARLAFT /
## OFAC / ONU
Verificar antecedentes penales, lavado de activos y
bloqueo preventivo obligatorio.
CU06Diligenciar por el
cliente
Asesor comercialCliente (código
## OTP)
Asistir a usuarios con barreras digitales mediante un
flujo guiado y autorizado por token.
1.2 Casos de Uso Específicos del Subsistema de Pagos y Cobranza (Frontera Sesión 06)
Para delimitar formalmente la frontera exterior del subsistema transaccional de pagos y cobranza modelado en la Sesión 06, se
catalogan los casos de uso específicos del subsistema, diferenciando los canales alternativos y las subfunciones canónicas
factorizadas mediante relaciones <<include>> y <<extend>>:
## Código
Nombre del Caso
de Uso
## Naturaleza / Relación
## UML
## Actor Principal /
## Disparador
Actores de
## Apoyo
Objetivo del Actor / Justificación
de Ingeniería
CU07Pagar cuota por
pasarela PSE
Caso de uso base
(Digital)
Cliente deudorPasarela PSE /
## ACH
Permitir la autogestión de pagos
digitales mediante débito bancario
en línea.
CU08Consultar estado
del crédito
Caso de uso base
(Consulta)
Cliente deudor—Consultar de forma segura saldo
adeudado, cuotas vigentes y
fechas límites de pago.
CU09Enviar
recordatorio de
cuota atrasada
Caso de uso base
(Batch temporal)
El tiempo (Cron 00:00 h)Servicio de
## SMS
(Gateway)
Disparar notificaciones diarias de
mora a deudores con obligaciones
vencidas (RF06).
CU10Gestionar
cobranza
prejudicial
Caso de uso base
(Gestión)
Jefe de cobranzaServicio de
SMS / Burós
Ejecutar el protocolo
administrativo de recuperación
sobre obligaciones en mora crítica.

## Página 2
## Código
Nombre del Caso
de Uso
## Naturaleza / Relación
## UML
## Actor Principal /
## Disparador
Actores de
## Apoyo
Objetivo del Actor / Justificación
de Ingeniería
CU11Imputar pago a
crédito
## Subfunción
compartida
## <<include>>
## Invocado
obligatoriamente por
CU04 y CU07
## Motor
contable
Regla común incondicional de
amortización: distribución a
intereses corrientes, mora y capital.
CU12Calcular y notificar
devuelta
Extensión condicional
## <<extend>>
## Invocado
condicionalmente por
## CU04
Terminal física
de caja
Cálculo y presentación de vueltas
al detectar la guarda [efectivo
> cuota] (Ext. 4b / RF24).

## Página 3
- Catálogo Maestro de Requerimientos Funcionales (RF01 al RF28)
Todos los requerimientos funcionales del proyecto se encuentran rigurosamente numerados en un único universo secuencial,
indicando su fuente, taller de descubrimiento, prioridad MoSCoW, estabilidad y criterio objetivo de verificación:
## ID
Enunciado Técnico Contractual del
## Requerimiento
Fuente / TallerMoSCoWEstabilidad
Criterio Objetivo de
## Verificación
RF01El sistema debe validar la identidad del cliente
mediante cotejo biométrico y validación de
cédula contra bases de datos oficiales (KYC).
## Catálogo Base
(Sesión 01 / 06)
MustEstableSimular ingreso de
documento falso; el sistema
debe bloquear el registro.
RF02El sistema debe calcular un puntaje de riesgo
crediticio de 0 a 1000 puntos a partir de variables
socioeconómicas y centrales de riesgo [VALIDAR
con gerencia de riesgos].
## Catálogo Base
(Sesión 01 / 06)
MustVolátilCorrer lote de 100 perfiles de
prueba y validar
concordancia del score
algorítmico.
RF03El sistema debe notificar la decisión de
aprobación o rechazo del crédito a través de la
aplicación móvil y mediante correo electrónico.
## Catálogo Base
(Sesión 01 / 06)
MustEstableVerificar despacho
automático de notificación
tras la emisión del dictamen.
RF04El sistema debe rechazar automáticamente la
solicitud si el solicitante figura con coincidencias
vigentes en listas restrictivas vinculantes.
## Catálogo Base
(Sesión 01 / 06)
MustEstableInyectar cédula ficticia en lista
de prueba; confirmar rechazo
fulminante.
RF05El sistema debe consolidar y presentar las
solicitudes pendientes asignadas a un asesor
comercial en una sola pantalla de gestión.
## Catálogo Base
(Sesión 01 / 06)
ShouldEstableIniciar sesión como asesor y
validar consolidación de
solicitudes en cola.
RF06El sistema debe enviar un recordatorio
automático por SMS y app al acumular 3 días de
atraso, y reasignar a cobranza a los 7 días
continuos [VALIDAR con cobranzas].
## Catálogo Base
(Sesión 01 / 06)
MustEstableSimular avance del reloj a 3 y
7 días; verificar disparo de
alertas.
RF07El sistema debe restringir el cupo de crédito a un
máximo de 3 veces el ingreso mensual del cliente,
con un tope no superior a 2.000.000 COP
[VALIDAR con gerencia de riesgos].
## Catálogo Base
(Sesión 01 / 06)
MustEstableIntentar solicitar monto
superior a 3x ingreso o
superior a 2.000.000 COP; el
sistema debe truncar el valor.
RF08El sistema debe permitir ampliar el cupo a 4 veces
el ingreso para clientes que registren historial de
pago impecable en créditos anteriores [VALIDAR
con gerencia de riesgos].
## Catálogo Base
(Sesión 01 / 06)
CouldVolátilValidar perfil con créditos
saldados a tiempo; confirmar
aumento del cupo.
RF09El sistema no debe autorizar un nuevo crédito si el
cliente ya cuenta con uno activo, salvo que haya
cancelado al menos el 80% de su capital
[VALIDAR con políticas de crédito].
## Catálogo Base
(Sesión 01 / 06)
MustEstableSolicitar crédito con deuda al
50%; validar rechazo por
crédito simultáneo.
RF10Si la consulta a centrales de riesgo supera los 10
segundos continuos sin respuesta, la solicitud
debe trasladarse a revisión manual [VALIDAR
con arquitectura de integraciones].
## Catálogo Base
(Sesión 01 / 06)
ShouldEstableSimular timeout de API
externa; validar cambio a cola
de revisión manual.
RF11El sistema debe registrar de forma inmutable el
motivo específico y la causa de negocio que
originó cada rechazo de solicitud.
## Catálogo Base
(Sesión 01 / 06)
MustEstableAuditar tabla de logs;
confirmar campo de causa
técnica en cada rechazo.
RF12El sistema debe presentar el valor total a pagar
(capital + intereses + cargos) con la misma
visibilidad tipográfica que la cuota mensual.
## Catálogo Base
(Sesión 01 / 06)
MustEstableInspección visual en pantalla;
verificar contraste y tamaño
de fuente idéntico.
RF13El sistema debe desglosar y explicar
detalladamente cada tasa aplicada, indicando su
porcentaje y su valor equivalente en pesos
colombianos.
## Catálogo Base
(Sesión 01 / 06)
MustEstableValidar en pantalla y pagaré
el desglose de intereses y
cargos en pesos.

## Página 4
## ID
Enunciado Técnico Contractual del
## Requerimiento
Fuente / TallerMoSCoWEstabilidad
Criterio Objetivo de
## Verificación
RF14La autorización para tratamiento de datos
personales debe presentarse resumida en no más
de 3 líneas con enlace a la política completa.
## Catálogo Base
(Sesión 01 / 06)
MustEstableVerificar en interfaz cliente
que el texto principal no
exceda 3 líneas legibles.
RF15El sistema debe permitir almacenar solicitudes
incompletas con estado «pendiente de
documentos» hasta por 5 días hábiles antes de
expirar [VALIDAR con operaciones].
## Catálogo Base
(Sesión 01 / 06)
ShouldEstableAbandonar flujo en carga de
fotos; reanudar sesión y
comprobar persistencia.
RF16Cuando el asesor diligencie por el cliente, el
sistema debe exigir que el titular confirme y
autorice la transacción mediante un código
dinámico.
## Catálogo Base
(Sesión 01 / 06)
MustEstableIntentar radicar sin código
OTP del cliente; el sistema
debe bloquear el pase.
RF17Antes de registrar el cobro, el sistema debe
consultar y presentar en pantalla el valor exacto
de la cuota pendiente y su fecha límite de pago
[VALIDAR con operaciones].
Taller 10 (OBS02
## Hallazgo 1)
MustEstableDigitar cédula en terminal;
confirmar visualización
inmediata del saldo y fecha.
RF18El sistema debe verificar que el valor recibido
cubra la totalidad de la cuota; si es menor, debe
rechazar por faltante. Debe admitir cuotas
acumuladas [VALIDAR con contabilidad].
Taller 10 (OBS02
y Paso 4)
MustEstableIngresar monto menor;
validar bloqueo. Seleccionar 2
cuotas; validar totalización.
RF19Todo pago en tienda aliada debe registrarse de
inmediato con estado «en verificación», difiriendo
la confirmación contable a la conciliación
[VALIDAR con gerencia comercial].
Taller 10 (Acta
## R02)
MustEstableConfirmar pago en terminal;
validar estado «en
verificación» en base de
datos.
RF20El sistema debe emitir comprobante de pago
impreso y proveer alternativa digital descargable
o por SMS en puntos sin impresora [VALIDAR
con servicio al cliente].
Taller 10 (OBS02
## Hallazgo 4)
ShouldMediaEjecutar recaudo en terminal
sin impresora; validar
generación de recibo digital.
RF21Al identificar al cliente, el sistema debe validar su
estado; si no registra deuda (saldo = 0 COP),
si la cuota se encuentra en estado Cartera
Castigada (RF26), o si el cliente figura en Listas
Restrictivas (RF04), debe finalizar sin cobrar
[VALIDAR con auditoría].
Taller 11 (DSS
## Paso 1)
MustEstableConsultar un cliente con
saldo en cero y un cliente en
estado de cartera castigada;
comprobar el bloqueo
automático de los campos de
cobro.
RF22El sistema debe parametrizar y admitir los medios
de pago autorizados en puntos aliados (efectivo,
datáfonos o QR), registrando el tipo utilizado
[VALIDAR con seguridad informática y
operaciones].
Taller 11 (DSS
## Paso 3)
MustVolátilSeleccionar medio de pago
en terminal; comprobar
persistencia del campo.
RF23Si el despacho por SMS falla o se interrumpe la
red, el sistema debe proveer alternativa inmediata
de entrega (pantalla o correo) [VALIDAR con
servicio al cliente].
Taller 11 (DSS
## Paso 7)
ShouldMediaSimular fallo de red celular;
validar despliegue inmediato
en pantalla.
RF24El sistema debe calcular y presentar en la interfaz
de la terminal el valor del cambio (vueltas) cuando
el efectivo recibido exceda el total adeudado
[VALIDAR con operaciones].
## Taller 12
(Comunicación)
MustEstableIngresar billete superior al
saldo; comprobar cálculo
exacto de la devuelta.
RF25Si la conciliación bancaria no se confirma o es
rechazada tras 48 horas, el sistema debe revertir
la cuota a mora y reactivar SMS de cobro
[VALIDAR con tesorería].
Taller 12 (Estados
de Cuota)
MustEstableSimular lote bancario
rechazado tras 48h; validar
reversión a estado atrasada.
RF26Si una cuota en cobranza acumula más de 90 días
de mora continua sin acuerdo, el sistema debe
trasladar la deuda a cartera castigada [VALIDAR
con gerencia de riesgos].
Taller 12 (Estados
de Cuota)
MustEstableSimular 90 días de impago
continuo; validar pase
automático a cartera
castigada.

## Página 5
## ID
Enunciado Técnico Contractual del
## Requerimiento
Fuente / TallerMoSCoWEstabilidad
Criterio Objetivo de
## Verificación
RF27Si Tesorería no concilia un lote en 24 horas hábiles
posteriores al cierre, el sistema debe emitir una
alerta operativa a la gerencia financiera
[VALIDAR con tesorería].
## Taller 12
(Actividades)
ShouldEstableSimular 24h hábiles sin acción
en Tesorería; validar
despacho de alerta interna.
RF28El sistema debe alertar a la cajera y rechazar la
transacción si la cuota seleccionada ya registra un
pago en proceso o aplicado [VALIDAR con
arquitectura].
## Sesión 11
(Dominio /
## RNF11)
MustEstableSimular dos pagos
concurrentes a la misma
cuota; comprobar rechazo del
segundo.

## Página 6
- Catálogo Maestro de Requerimientos No Funcionales (RNF) y de Proyecto (RP)
IDDeclaración Contractual de Calidad / Proyecto
## Categoría
## SWEBOK
## Fuente
## Oficial
Métrica y Criterio Objetivo de
## Aceptación
RNF01El 95% de las solicitudes de microcrédito deben
evaluarse y resolverse algorítmicamente en menos de
30 segundos continuos [VALIDAR con gerencia
de riesgos].
## Rendimiento
(Tiempo)
## Catálogo
Base (Sesión
## 01 / 06)
Medir marcas de tiempo entre
envío y dictamen en lote de 500
solicitudes.
RNF02Todos los datos personales y crediticios deben
tratarse en estricto cumplimiento de la Ley
Estatutaria 1581 de 2012 de Colombia [VALIDAR
con oficial de cumplimiento].
## Legal /
## Regulatorio
## Catálogo
Base (Sesión
## 01 / 06)
Auditoría jurídica; validar
consentimiento expreso previo a
cualquier almacenamiento.
RNF03La plataforma debe soportar una concurrencia
mínima de 500 solicitudes de crédito por hora
durante los días de quincena sin degradación
[VALIDAR con dirección de TI].
## Capacidad /
## Escalabilidad
## Catálogo
Base (Sesión
## 01 / 06)
Prueba de carga con JMeter
simulando 500 peticiones
concurrentes por 60 min.
RNF04La aplicación cliente para solicitantes debe funcionar
correctamente en dispositivos móviles con sistema
operativo Android 8.0 o superior, contar con
terminales de al menos 2 GB de RAM y asegurar un
consumo de memoria continuo ≤ 120 MB [VALIDAR
con arquitectura móvil y producto].
## Portabilidad /
## Compatibilidad
## Catálogo
Base (Sesión
## 01 / 06)
Pruebas de compatibilidad y
monitoreo de estrés en laboratorio
sobre dispositivos físicos de 2 GB
de RAM; validar que el consumo
continuo no exceda los 120 MB.
RNF05La pantalla «Mi crédito» debe cargar y presentar el
saldo y estado de obligaciones en menos de 3
segundos en el 95% de las consultas [VALIDAR con
gerencia comercial].
## Rendimiento
(Latencia)
## Catálogo
Base (Sesión
## 01 / 06)
Medición de tiempo de
renderizado bajo conexión 4G
estándar en 200 consultas.
RNF06La infraestructura central del sistema debe
desplegarse en la nube AWS de la fintech,
cumpliendo estándares de alta disponibilidad
[VALIDAR con infraestructura Cloud].
## Restricción
## Tecnológica
## Catálogo
Base (Sesión
## 01 / 06)
Auditoría de infraestructura en
consola AWS; validar arquitectura
multi-AZ.
RNF07La información confidencial debe cifrarse en reposo
(AES-256) y en tránsito (TLS 1.3), con acceso
restringido por roles y registro de auditoría
[VALIDAR con seguridad de la
información].
## Seguridad /
## Confidencialidad
## Catálogo
Base (Sesión
## 01 / 06)
Análisis estático de código y
prueba de penetración contra
puertos y bases de datos.
RNF08La captura de fotografías del documento de
identidad y soporte de ingresos debe comprimirse
automáticamente a un tamaño ≤ 300 KB [VALIDAR
con UX / TI].
Eficiencia de
## Recursos
## Catálogo
Base (Sesión
## 01 / 06)
Cargar lote de fotos de 5 MB;
validar que la imagen persistida no
supere 300 KB.
RNF09La aplicación cliente debe mantener en caché local
los formularios diligenciados para no perder
información si se interrumpe la conexión [VALIDAR
con arquitectura móvil].
Tolerancia a FallosCatálogo
Base (Sesión
## 01 / 06)
Desconectar Wi-Fi durante el
llenado de solicitud; comprobar
persistencia local.
RNF10La propagación del pago en tienda aliada a la
pantalla «Mi crédito» debe completarse en ≤ 10 s en
al menos el 95% de las transacciones [VALIDAR con
gerencia comercial].
Oportunidad de
## Datos
## Taller 10
(Acta R02)
Medir latencia entre confirmación
en terminal y actualización en
teléfono móvil.
RNF11El sistema debe garantizar idempotencia
transaccional (cero pagos duplicados) ante reintentos
de la cajera en una ventana de 60 s y conciliar lotes
en ≤ 4 horas hábiles [VALIDAR con tesorería].
## Fiabilidad /
## Idempotencia
## Sesión 11
(Tesorería)
Ejecutar 10 intentos repetidos de
confirmación en taquilla; confirmar
1 solo abono.
RNF12El estado visible de la cuota recaudada debe
actualizarse en la aplicación en un tiempo máximo de
5 segundos en el 98% de los casos y uptime ≥ 99.5%
[VALIDAR con dirección de TI].
## Rendimiento
(Sincronización)
## Sesión 11
(Encuesta
## Cliente)
Medir tiempo entre persistencia en
base de datos y push notification
al cliente.

## Página 7
IDDeclaración Contractual de Calidad / Proyecto
## Categoría
## SWEBOK
## Fuente
## Oficial
Métrica y Criterio Objetivo de
## Aceptación
RP01Todo cambio al motor algorítmico de scoring debe
superar la suite de pruebas unitarias y de regresión
antes de desplegarse a producción [VALIDAR con
líder técnico / QA].
Requerimiento de
## Proyecto
## Taller 9
(Líder
## Técnico)
Auditar pipeline de integración
continua (CI/CD); verificar bloqueo
ante fallas.

## Página 8
- Matriz de Trazabilidad de Requerimientos (RTM)
La siguiente matriz vincula de forma bidireccional los objetivos de negocio (Casos de Uso) con los requerimientos funcionales,
no funcionales y de proyecto que los materializan:
Caso de Uso
(Objetivo)
## Requerimientos Funcionales Trazados
Requerimientos No Funcionales y
## Proyecto Trazados
CU01: Registrar
cliente
RF01 (KYC biométrico), RF14 (Habeas data en 3 líneas).RNF02 (Ley 1581), RNF04 (Android
8.0+ / ≤ 120 MB), RNF07 (Cifrado AES-
256), RNF08 (Foto ≤ 300 KB).
CU02: Solicitar
crédito
RF07 (Límites 3x), RF08 (Cupo 4x), RF09 (Un solo crédito),
RF12 (Total visible), RF13 (Tasa en pesos), RF15 (Guardar
borrador).
RNF03 (500 req/h), RNF05 (Carga en
≤ 3 s), RNF06 (Nube AWS), RNF09
(Caché sin conexión).
CU03: Evaluar
solicitud
RF02 (Scoring 0 a 1000), RF03 (Notificación decisión), RF05
(Pantalla asesor), RF10 (Timeout 10s), RF11 (Motivo de rechazo).
RNF01 (Decisión en ≤ 30 s), RNF07
(Acceso por rol y auditoría inmutable).
CU04: Pagar cuota
(Presencial)
RF06 (Suspensión mora), RF17 (Consulta saldo), RF18
(Cobertura mínima / faltante / múltiples cuotas), RF19 (Estado «en
verificación»), RF20 (Comprobante físico/digital), RF21 (Saldo=0),
RF22 (Medios de pago), RF23 (Contingencia SMS), RF24
(Vueltas efectivo), RF25 (Reversión 48h), RF26 (Cartera castigada
90d), RF27 (Alerta 24h), RF28 (Bloqueo concurrente).
RNF04 (Android 8.0+ / ≤ 120 MB en
app), RNF05 (Consulta saldo en app),
RNF10 (Propagación ≤ 10 s), RNF11
(Idempotencia estricta), RNF12
(Latencia de sincronización ≤ 5 s).
CU05: Consultar
listas
RF04 (Rechazo automático en listas SARLAFT / OFAC), RF11
(Registro inmutable del causal).
RNF01 (Evaluación ágil ≤ 30 s),
RNF07 (Cifrado y auditoría legal).
CU06: Diligenciar por
cliente
RF05 (Bandeja del asesor), RF16 (Autorización cliente con código
OTP dinámico).
RNF02 (Tratamiento de datos
personales), RNF07 (Trazabilidad y
registro de credenciales del asesor).
CU07: Pagar cuota
por pasarela PSE
RF17 (Consulta cuotas), RF18 (Monto cuota), RF19 (Estado «en
verificación»), RF20 (Comprobante digital), RF21 (Saldo=0),
RF28 (Bloqueo concurrente taquilla vs. digital).
RNF07 (Cifrado credenciales y token
sesión), RNF10 (Reflejo en app ≤ 10 s),
RNF11 (Idempotencia estricta contra
cobro doble bancario).
CU08: Consultar
estado del crédito
RF12 (Total adeudado visible), RF17 (Detalle de cuotas y fechas),
RF21 (Estado cancelado / paz y salvo).
RNF05 (Carga consulta ≤ 3 s en red
móvil), RNF07 (Acceso por rol
exclusivo al titular), RNF09 (Caché
local sin conexión).
CU09: Enviar
recordatorio de
cuota atrasada
RF06 (Disparo batch automático a las 00:00 h), RF27 (Alerta
preventiva 24 h antes), RF23 (SMS con enlace de recaudo).
RNF01 / RNF03 (Capacidad de envío
masivo sin degradar el backend),
RNF07 (Auditoría inmutable de logs
de despacho).
CU10: Gestionar
cobranza prejudicial
RF26 (Transición a cobranza con mora > 90 días), RF06
(Reactivación de cobro de mora), RF11 (Bitácora de negociación
inmutable).
RNF02 (Límites legales de contacto
Ley Habeas Data), RNF07 (Acceso
exclusivo por rol al Jefe de Cobranza).
CU11: Imputar pago
a crédito
## (<<include>>)
RF06 (Suspensión inmediata de mora e imputación), RF18
(Aplicación prioritaria a la cuota más antigua), RF21 (Extinción de
deuda), RF25 (Reversión a 'Anulado' tras 48 h).
RNF10 (Consistencia transaccional
ACID en base de datos), RNF11
(Idempotencia contable de
amortización).
CU12: Calcular y
notificar devuelta
## (<<extend>>)
RF24 (Cálculo automático de vueltas cuando efectivo > cuota),
RF20 (Presentación visual en pantalla de taquilla).
RNF12 (Cálculo instantáneo local ≤
500 ms sin dependencias de red
externa).