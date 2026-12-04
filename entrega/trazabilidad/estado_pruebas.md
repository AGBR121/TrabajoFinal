# Estado de los CP frente al esqueleto (verificación de ejecutabilidad, no de corrección)

| CP | Archivo::función | Requerimiento (origen en el Documento) | Estado |
| :-- | :--- | :--- | :--- |
| CP01 | `unidad/test_cu01_unidad.py::test_cliente_autorizarTratamiento_guarda_fecha_y_hora` | RNF02 | Falla: NotImplementedError |
| CP02 | `unidad/test_cu01_unidad.py::test_cliente_nuevo_queda_pendiente_de_validacion` | RF01 | Falla: NotImplementedError |
| CP03 | `unidad/test_cu01_unidad.py::test_validadorIdentidad_sin_respuesta_lanza_servicioNoDisponible` | RF01 (CU01 4b) | Falla: NotImplementedError |
| CP04 | `unidad/test_cu01_unidad.py::test_registroClientes_existe_despues_de_guardar` | RF22 | Falla: NotImplementedError |
| CP05 | `unidad/test_cu01_unidad.py::test_registroClientes_rechaza_documento_duplicado` | RF22 | Falla: NotImplementedError |
| CP06 | `particiones/test_cu01_particiones.py::test_cliente_validarIdentidad_segun_respuesta[CP06]` | RF01 | Falla: NotImplementedError |
| CP07 | `particiones/test_cu01_particiones.py::test_cliente_validarIdentidad_segun_respuesta[CP07]` | RF01 | Falla: NotImplementedError |
| CP08 | `particiones/test_cu01_particiones.py::test_cliente_validarIdentidad_sin_autorizacion_no_consulta` | RNF02 | Falla: NotImplementedError |
| CP09 | `particiones/test_cu01_particiones.py::test_cliente_validarIdentidad_respuesta_desconocida_no_valida` | RF01 | Falla: NotImplementedError |
| CP10 | `particiones/test_cu01_particiones.py::test_cliente_validarIdentidad_sin_respuesta_queda_pendiente` | RF01 | Falla: NotImplementedError |
| CP11 | `particiones/test_cu01_particiones.py::test_cliente_documento_vacio_hueco` | RF01 | Omitida: [VALIDAR con cumplimiento · V07] |
| CP12 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_envia_al_servicio_los_datos_correctos` | RF01 | Falla: NotImplementedError |
| CP13 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_respuesta_desconocida_no_registra` | RF01 | Falla: NotImplementedError |
| CP14 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_registros_intercalados_no_duplican` | RF22 | Falla: NotImplementedError |
| CP15 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_servicio_caido_no_guarda_nada` | RF01 | Falla: NotImplementedError |
| CP16 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_cliente_sin_correo_hueco` | CU01 paso 1 | Omitida: [VALIDAR con gerencia comercial · V08] |
| CP17 | `componente/test_cu01_componente.py::test_controladorRegistrarCliente_autorizar_sin_registro_en_curso_falla` | CU01 garantías mínimas | Falla: NotImplementedError |
| CP18 | `sistema/test_cu01_sistema.py::test_controladorRegistrarCliente_escenario_principal` | RF01, RNF02 | Falla: NotImplementedError |
| CP19 | `sistema/test_cu01_sistema.py::test_controladorRegistrarCliente_documento_ya_registrado` | RF22 | Falla: NotImplementedError |
| CP20 | `sistema/test_cu01_sistema.py::test_controladorRegistrarCliente_sin_autorizacion_no_trata_datos` | RNF02 | Falla: NotImplementedError |
| CP21 | `sistema/test_cu01_sistema.py::test_controladorRegistrarCliente_identidad_no_validada` | RF01 | Falla: NotImplementedError |
| CP22 | `sistema/test_cu01_sistema.py::test_controladorRegistrarCliente_servicio_sin_respuesta` | RF01 | Falla: NotImplementedError |
| CP23 | — (en el Documento: Rendimiento · carga) | RNF10 | Sin pytest por diseño |
| CP24 | — (en el Documento: Rendimiento · esfuerzo) | RNF10, RF22 | Sin pytest por diseño |
| CP25 | — (en el Documento: Usuario · aceptación) | CU01 | Sin pytest por diseño |
| CP26 | — (en el Documento: Usuario · beta) | RNF04 | Sin pytest por diseño |
| CP27 | — (en el Documento: Usuario · aceptación) | RNF02 | Sin pytest por diseño |
| CP28 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C1_sin_registro_en_curso` | CU01 garantías mínimas | Falla: NotImplementedError |
| CP29 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C2_no_acepta` | RNF02 | Falla: NotImplementedError |
| CP30 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C3_servicio_no_disponible` | RF01 | Falla: NotImplementedError |
| CP31 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C4_identidad_no_validada` | RF01 | Falla: NotImplementedError |
| CP32 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C5_documento_duplicado_al_guardar` | RF22 | Falla: NotImplementedError |
| CP33 | `camino/test_cu01_camino.py::test_controladorRegistrarCliente_autorizarDatos_camino_C6_registrado` | RF01, RNF02 | Falla: NotImplementedError |
| CP34 | `unidad/test_cu03_unidad.py::test_solicitud_registrarDecision_aprobada` | RF23 | Falla: NotImplementedError |
| CP35 | `unidad/test_cu03_unidad.py::test_solicitud_registrarDecision_rechazo_guarda_motivo_fecha_y_regla` | RF11, RF23 | Falla: NotImplementedError |
| CP36 | `unidad/test_cu03_unidad.py::test_solicitud_rechazo_por_listas_es_solo_para_cumplimiento` | RF18, RF04 | Falla: NotImplementedError |
| CP37 | `unidad/test_cu03_unidad.py::test_consultorCentrales_consulta_con_limite_de_10_segundos` | RF10 | Falla: NotImplementedError |
| CP38 | `unidad/test_cu03_unidad.py::test_consultorCentrales_sin_respuesta_lanza_tiempoAgotado` | RF10 | Falla: NotImplementedError |
| CP39 | `unidad/test_cu03_unidad.py::test_notificador_correo_caido_queda_pendiente` | RF25 | Falla: NotImplementedError |
| CP40 | `unidad/test_cu03_unidad.py::test_notificador_entrega_en_app_y_por_correo` | RF03 | Falla: NotImplementedError |
| CP41 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_segun_puntaje_minimo[CP41]` | RF23 | Falla: NotImplementedError |
| CP42 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_segun_puntaje_minimo[CP42]` | RF23 | Falla: NotImplementedError |
| CP43 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_segun_puntaje_minimo[CP43]` | RF23 | Falla: NotImplementedError |
| CP44 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_segun_puntaje_minimo[CP44]` | RF23 | Falla: NotImplementedError |
| CP45 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_en_los_extremos_del_rango[CP45]` | RF02, RF23 | Falla: NotImplementedError |
| CP46 | `particiones/test_cu03_particiones.py::test_evaluacion_decidir_en_los_extremos_del_rango[CP46]` | RF02, RF23 | Falla: NotImplementedError |
| CP47 | `particiones/test_cu03_particiones.py::test_consultorCentrales_rechaza_puntajes_fuera_de_rango[CP47]` | RF24 | Falla: NotImplementedError |
| CP48 | `particiones/test_cu03_particiones.py::test_consultorCentrales_acepta_puntajes_del_rango[CP48]` | RF02 | Falla: NotImplementedError |
| CP49 | `particiones/test_cu03_particiones.py::test_consultorCentrales_acepta_puntajes_del_rango[CP49]` | RF02 | Falla: NotImplementedError |
| CP50 | `particiones/test_cu03_particiones.py::test_consultorCentrales_rechaza_puntajes_fuera_de_rango[CP50]` | RF24 | Falla: NotImplementedError |
| CP51 | `componente/test_cu03_componente.py::test_evaluacion_centrales_sin_respuesta_van_a_revision_manual` | RF10 | Falla: NotImplementedError |
| CP52 | `componente/test_cu03_componente.py::test_evaluacion_respuesta_tardia_de_centrales_hueco` | RF10 | Omitida: [VALIDAR con gerencia de riesgo · V19] |
| CP53 | `componente/test_cu03_componente.py::test_evaluacion_puntaje_fuera_de_rango_va_a_revision_manual` | RF24 | Falla: NotImplementedError |
| CP54 | `componente/test_cu03_componente.py::test_evaluacion_puntaje_1000_se_decide` | RF02, RF23 | Falla: NotImplementedError |
| CP55 | `componente/test_cu03_componente.py::test_evaluacion_solicitud_sin_cliente_no_consulta_ni_notifica` | RF02 | Falla: NotImplementedError |
| CP56 | `componente/test_cu03_componente.py::test_evaluacion_correo_caido_conserva_decision` | RF25 | Falla: NotImplementedError |
| CP57 | `componente/test_cu03_componente.py::test_evaluacion_consulta_con_el_documento_del_cliente` | RF02, RF04 | Falla: NotImplementedError |
| CP58 | `componente/test_cu03_componente.py::test_evaluacion_listas_sin_respuesta_no_aprueba` | RF04 | Falla: NotImplementedError |
| CP59 | `componente/test_cu03_componente.py::test_evaluacion_en_listas_y_centrales_caidas_rechaza` | RF04 | Falla: NotImplementedError |
| CP60 | `componente/test_cu03_componente.py::test_evaluacion_500_evaluaciones_no_pierden_notificaciones` | RNF03 | Falla: NotImplementedError |
| CP61 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_escenario_principal` | RF02, RF23, RF03 | Falla: NotImplementedError |
| CP62 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_en_listas_restrictivas` | RF04, RF11, RF18 | Falla: NotImplementedError |
| CP63 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_centrales_sin_respuesta` | RF10 | Falla: NotImplementedError |
| CP64 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_puntaje_fuera_de_rango` | RF24 | Falla: NotImplementedError |
| CP65 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_puntaje_menor_que_el_minimo` | RF23, RF11, RF03 | Falla: NotImplementedError |
| CP66 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_correo_caido` | RF25 | Falla: NotImplementedError |
| CP67 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_cliente_sin_correo_hueco` | RF03 | Omitida: [VALIDAR con gerencia comercial · V21] |
| CP68 | `sistema/test_cu03_sistema.py::test_controladorEvaluarSolicitud_reevaluar_solicitud_decidida_hueco` | CU03 (precondición) | Omitida: [VALIDAR con gerencia de riesgo · V22] |
| CP69 | — (en el Documento: Rendimiento · carga) | RNF01, RNF03 | Sin pytest por diseño |
| CP70 | — (en el Documento: Rendimiento · esfuerzo) | RNF03 | Sin pytest por diseño |
| CP71 | — (en el Documento: Rendimiento · carga) | RNF01, RF10 | Sin pytest por diseño |
| CP72 | — (en el Documento: Usuario · alfa) | RF11 | Sin pytest por diseño |
| CP73 | — (en el Documento: Usuario · beta) | RF18 | Sin pytest por diseño |
| CP74 | — (en el Documento: Usuario · beta) | RF03 | Sin pytest por diseño |
| CP75 | `camino/test_cu03_camino.py::test_evaluacion_decidir_camino_C1_en_listas` | RF04 | Falla: NotImplementedError |
| CP76 | `camino/test_cu03_camino.py::test_evaluacion_decidir_camino_C2_centrales_sin_respuesta` | RF10 | Falla: NotImplementedError |
| CP77 | — (en el Documento: Versión · escenario) | RF01, RNF02, RF22, RNF04, RNF10 | Sin pytest por diseño |
| CP78 | — (en el Documento: Versión · escenario) | RF04, RF10, RF23, RNF01, RF25, RF03, RF11, RF18 | Sin pytest por diseño |
| CP79 | — (en el Documento: Versión · inspección) | RNF07 | Sin pytest por diseño |
