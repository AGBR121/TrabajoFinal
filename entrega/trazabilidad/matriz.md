# Matriz de trazabilidad (generada por verificar.py --generar)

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

## Matriz de comprobación (cuántos CP de cada tipo cubren cada requerimiento)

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
