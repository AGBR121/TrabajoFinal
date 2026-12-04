# Resultado de las pruebas por CP (ejecución real contra microcreditos)

Generado desde el reporte JUnit de `pytest tests`. Los CP sin pytest son de rendimiento, usuario y versión: se ejecutan en la validación.

## CU01 Registrar cliente

| CP | Archivo::función | Requerimiento | Resultado |
| :-- | :--- | :--- | :--- |
| CP01 | `unidad/test_cu01_unidad.py::test_cliente_autorizarTratamiento_guarda_fecha_y_hora` | RNF02 | pasa |
| CP02 | `unidad/test_cu01_unidad.py::test_cliente_nuevo_queda_pendiente_de_validacion` | RF01 | pasa |
| CP03 | `unidad/test_cu01_unidad.py::test_validadorIdentidad_sin_respuesta_lanza_servicioNoDisponible` | RF01 (CU01 4b) | pasa |
| CP04 | `unidad/test_cu01_unidad.py::test_registroClientes_existe_despues_de_guardar` | RF22 | pasa |
| CP05 | `unidad/test_cu01_unidad.py::test_registroClientes_rechaza_documento_duplicado` | RF22 | pasa |
| CP06 | `particiones/test_cu01_particiones.py::test_cliente_validarIdentidad_segun_respuesta[CP06]` | RF01 | pasa |
| CP07 | `particiones/test_cu01_particiones.py::test_cliente_validarIdentidad_segun_respuesta[CP07]` | RF01 | pasa |
| CP08 | `particiones/test_cu01_particiones.py::test_cliente_validarIdentidad_sin_autorizacion_no_consulta` | RNF02 | pasa |
| CP09 | `particiones/test_cu01_particiones.py::test_cliente_validarIdentidad_respuesta_desconocida_no_valida` | RF01 | pasa |
| CP10 | `particiones/test_cu01_particiones.py::test_cliente_validarIdentidad_sin_respuesta_queda_pendiente` | RF01 | pasa |
| CP11 | `particiones/test_cu01_particiones.py::test_cliente_documento_vacio_hueco` | RF01 | omitida — [VALIDAR con cumplimiento · V07] |
| CP12 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_envia_al_servicio_los_datos_correctos` | RF01 | pasa |
| CP13 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_respuesta_desconocida_no_registra` | RF01 | pasa |
| CP14 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_registros_intercalados_no_duplican` | RF22 | pasa |
| CP15 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_servicio_caido_no_guarda_nada` | RF01 | pasa |
| CP16 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_cliente_sin_correo_hueco` | CU01 paso 1 | omitida — [VALIDAR con gerencia comercial · V08] |
| CP17 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_autorizar_sin_registro_en_curso_falla` | CU01 garantías mínimas | pasa |
| CP18 | `sistema/test_cu01_sistema.py::test_controladorRegistrarCliente_escenario_principal` | RF01, RNF02 | pasa |
| CP19 | `sistema/test_cu01_sistema.py::test_controladorRegistrarCliente_documento_ya_registrado` | RF22 | pasa |
| CP20 | `sistema/test_cu01_sistema.py::test_controladorRegistrarCliente_sin_autorizacion_no_trata_datos` | RNF02 | pasa |
| CP21 | `sistema/test_cu01_sistema.py::test_controladorRegistrarCliente_identidad_no_validada` | RF01 | pasa |
| CP22 | `sistema/test_cu01_sistema.py::test_controladorRegistrarCliente_servicio_sin_respuesta` | RF01 | pasa |
| CP23 | — (sin pytest por diseño) | RNF10 | no se ejecuta aquí |
| CP24 | — (sin pytest por diseño) | RNF10, RF22 | no se ejecuta aquí |
| CP25 | — (sin pytest por diseño) | CU01 | no se ejecuta aquí |
| CP26 | — (sin pytest por diseño) | RNF04 | no se ejecuta aquí |
| CP27 | — (sin pytest por diseño) | RNF02 | no se ejecuta aquí |
| CP28 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C1_sin_registro_en_curso` | CU01 garantías mínimas | pasa |
| CP29 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C2_no_acepta` | RNF02 | pasa |
| CP30 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C3_servicio_no_disponible` | RF01 | pasa |
| CP31 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C4_identidad_no_validada` | RF01 | pasa |
| CP32 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C5_documento_duplicado_al_guardar` | RF22 | pasa |
| CP33 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C6_registrado` | RF01, RNF02 | pasa |

## CU03 Evaluar solicitud

| CP | Archivo::función | Requerimiento | Resultado |
| :-- | :--- | :--- | :--- |
| CP34 | `unidad/test_cu03_unidad.py::test_solicitud_registrarDecision_aprobada` | RF23 | pasa |
| CP35 | `unidad/test_cu03_unidad.py::test_solicitud_registrarDecision_rechazo_guarda_motivo_fecha_y_regla` | RF11, RF23 | pasa |
| CP36 | `unidad/test_cu03_unidad.py::test_solicitud_rechazo_por_listas_es_solo_para_cumplimiento` | RF18, RF04 | pasa |
| CP37 | `unidad/test_cu03_unidad.py::test_consultorCentrales_consulta_con_limite_de_10_segundos` | RF10 | pasa |
| CP38 | `unidad/test_cu03_unidad.py::test_consultorCentrales_sin_respuesta_lanza_tiempoAgotado` | RF10 | pasa |
| CP39 | `unidad/test_cu03_unidad.py::test_notificador_correo_caido_queda_pendiente` | RF25 | pasa |
| CP40 | `unidad/test_cu03_unidad.py::test_notificador_entrega_en_app_y_por_correo` | RF03 | pasa |
| CP41 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_segun_puntaje_minimo[CP41]` | RF23 | pasa |
| CP42 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_segun_puntaje_minimo[CP42]` | RF23 | pasa |
| CP43 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_segun_puntaje_minimo[CP43]` | RF23 | pasa |
| CP44 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_segun_puntaje_minimo[CP44]` | RF23 | pasa |
| CP45 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_en_los_extremos_del_rango[CP45]` | RF02, RF23 | pasa |
| CP46 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_en_los_extremos_del_rango[CP46]` | RF02, RF23 | pasa |
| CP47 | `particiones/test_cu03_particiones.py::test_consultorCentrales_rechaza_puntajes_fuera_de_rango[CP47]` | RF24 | pasa |
| CP48 | `particiones/test_cu03_particiones.py::test_consultorCentrales_acepta_puntajes_del_rango[CP48]` | RF02 | pasa |
| CP49 | `particiones/test_cu03_particiones.py::test_consultorCentrales_acepta_puntajes_del_rango[CP49]` | RF02 | pasa |
| CP50 | `particiones/test_cu03_particiones.py::test_consultorCentrales_rechaza_puntajes_fuera_de_rango[CP50]` | RF24 | pasa |
| CP51 | `componente/test_cu03_componente.py::test_evaluacion_centrales_sin_respuesta_van_a_revision_manual` | RF10 | pasa |
| CP52 | `componente/test_cu03_componente.py::test_evaluacion_respuesta_tardia_de_centrales_hueco` | RF10 | omitida — [VALIDAR con gerencia de riesgo · V19] |
| CP53 | `componente/test_cu03_componente.py::test_evaluacion_puntaje_fuera_de_rango_va_a_revision_manual` | RF24 | pasa |
| CP54 | `componente/test_cu03_componente.py::test_evaluacion_puntaje_1000_se_decide` | RF02, RF23 | pasa |
| CP55 | `componente/test_cu03_componente.py::test_evaluacion_solicitud_sin_cliente_no_consulta_ni_notifica` | RF02 | pasa |
| CP56 | `componente/test_cu03_componente.py::test_evaluacion_correo_caido_conserva_decision` | RF25 | pasa |
| CP57 | `componente/test_cu03_componente.py::test_evaluacion_consulta_con_el_documento_del_cliente` | RF02, RF04 | pasa |
| CP58 | `componente/test_cu03_componente.py::test_evaluacion_listas_sin_respuesta_no_aprueba` | RF04 | pasa |
| CP59 | `componente/test_cu03_componente.py::test_evaluacion_en_listas_y_centrales_caidas_rechaza` | RF04 | pasa |
| CP60 | `componente/test_cu03_componente.py::test_evaluacion_500_evaluaciones_no_pierden_notificaciones` | RNF03 | pasa |
| CP61 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_escenario_principal` | RF02, RF23, RF03 | pasa |
| CP62 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_en_listas_restrictivas` | RF04, RF11, RF18 | pasa |
| CP63 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_centrales_sin_respuesta` | RF10 | pasa |
| CP64 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_puntaje_fuera_de_rango` | RF24 | pasa |
| CP65 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_puntaje_menor_que_el_minimo` | RF23, RF11, RF03 | pasa |
| CP66 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_correo_caido` | RF25 | pasa |
| CP67 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_cliente_sin_correo_hueco` | RF03 | omitida — [VALIDAR con gerencia comercial · V21] |
| CP68 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_reevaluar_solicitud_decidida_hueco` | CU03 (precondición) | omitida — [VALIDAR con gerencia de riesgo · V22] |
| CP69 | — (sin pytest por diseño) | RNF01, RNF03 | no se ejecuta aquí |
| CP70 | — (sin pytest por diseño) | RNF03 | no se ejecuta aquí |
| CP71 | — (sin pytest por diseño) | RNF01, RF10 | no se ejecuta aquí |
| CP72 | — (sin pytest por diseño) | RF11 | no se ejecuta aquí |
| CP73 | — (sin pytest por diseño) | RF18 | no se ejecuta aquí |
| CP74 | — (sin pytest por diseño) | RF03 | no se ejecuta aquí |
| CP75 | `camino/test_cu03_camino.py::test_evaluacion_decidir_camino_C1_en_listas` | RF04 | pasa |
| CP76 | `camino/test_cu03_camino.py::test_evaluacion_decidir_camino_C2_centrales_sin_respuesta` | RF10 | pasa |

## Fuera de CU01 y CU03 por tipo

CP77 (versión CU01), CP78 (versión CU03) y CP79 (RNF07, inspección): sin pytest por diseño.
