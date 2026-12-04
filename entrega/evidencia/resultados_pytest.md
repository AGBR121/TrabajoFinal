# Resultados de pytest

Ejecución del **2026-12-03** sobre el código de `microcreditos/` y las pruebas de `tests/`.

## Entorno y comando

| Dato | Valor |
| :--- | :--- |
| Sistema | Linux (WSL) |
| Python | 3.12.3 |
| pytest | 9.2.0 |
| pluggy | 1.7.0 |
| pytest-cov | 7.1.0 |
| Directorio | `entrega/` |
| Comando | `python3 -m pytest -v` |
| Configuración | `pytest.ini` (agrega `entrega/` al `PYTHONPATH`) |

```bash
cd entrega
python3 -m pytest -v
```

## Resumen general

| Métrica | Resultado |
| :--- | -: |
| Pruebas recolectadas | **65** |
| Pasan | **60** |
| Fallan | **0** |
| Errores | **0** |
| Omitidas | **5** |
| Tiempo total | **2.87 s** |

> Resultado final de pytest: **60 passed, 5 skipped**. No hubo fallos ni errores.

## Resultados por nivel

| Nivel | CU01 pasa | CU01 omitidas | CU03 pasa | CU03 omitidas | Total pasa | Total omitidas |
| :--- | -: | -: | -: | -: | -: | -: |
| Unidad | 5 | 0 | 7 | 0 | 12 | 0 |
| Particiones y valores límite | 5 | 1 | 10 | 0 | 15 | 1 |
| Componente | 5 | 1 | 9 | 1 | 14 | 2 |
| Sistema | 5 | 0 | 6 | 2 | 11 | 2 |
| Camino | 6 | 0 | 2 | 0 | 8 | 0 |
| **Total** | **26** | **2** | **34** | **3** | **60** | **5** |

## Detalle de las pruebas

### Unidad

| Archivo | Prueba | Resultado | Tiempo |
| :--- | :--- | :---: | -: |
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

### Particiones y valores límite

| Archivo | Prueba | Resultado | Tiempo |
| :--- | :--- | :---: | -: |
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

### Componente

| Archivo | Prueba | Resultado | Tiempo |
| :--- | :--- | :---: | -: |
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

### Sistema

| Archivo | Prueba | Resultado | Tiempo |
| :--- | :--- | :---: | -: |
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

### Camino

| Archivo | Prueba | Resultado | Tiempo |
| :--- | :--- | :---: | -: |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C1_sin_registro_en_curso` | PASA | 0.123 s |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C2_no_acepta` | PASA | 0.001 s |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C3_servicio_no_disponible` | PASA | 0.000 s |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C4_identidad_no_validada` | PASA | 0.001 s |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C5_documento_duplicado_al_guardar` | PASA | 0.001 s |
| `test_cu01_camino.py` | `test_controladorRegistrarCliente_autorizarDatos_camino_C6_registrado` | PASA | 0.000 s |
| `test_cu03_camino.py` | `test_evaluacion_decidir_camino_C1_en_listas` | PASA | 0.040 s |
| `test_cu03_camino.py` | `test_evaluacion_decidir_camino_C2_centrales_sin_respuesta` | PASA | 0.001 s |

## Pruebas omitidas

Las 5 pruebas omitidas corresponden a huecos del requerimiento. No son fallos: pytest las omite con un motivo `[VALIDAR]` documentado.

| Archivo | Prueba | Motivo de la omisión |
| :--- | :--- | :--- |
| `test_cu01_particiones.py` | `test_cliente_documento_vacio_hueco` | HUECO CP11: formato y obligatoriedad del número de documento sin definir [VALIDAR con cumplimiento · V07] |
| `test_cu01_componente.py` | `test_controladorRegistrarCliente_cliente_sin_correo_hueco` | HUECO CP16: ¿se registra un cliente sin correo? [VALIDAR con gerencia comercial · V08] |
| `test_cu03_componente.py` | `test_evaluacion_respuesta_tardia_de_centrales_hueco` | HUECO CP52: ¿una respuesta tardía de las centrales cambia una solicitud en revisión manual? [VALIDAR con gerencia de riesgo · V19] |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_cliente_sin_correo_hueco` | HUECO CP67: RF03 pide notificar por correo a un cliente que no tiene correo [VALIDAR con gerencia comercial · V21] |
| `test_cu03_sistema.py` | `test_controladorEvaluarSolicitud_reevaluar_solicitud_decidida_hueco` | HUECO CP68: ¿qué pasa si se pide evaluar una solicitud que ya tiene decisión? [VALIDAR con gerencia de riesgo · V22] |

## Cobertura

Ejecución complementaria: `python3 -m pytest --cov=microcreditos --cov-branch --cov-report=term-missing`.

| Archivo | Sentencias | Sin cubrir | Ramas | Ramas parciales | Cobertura | Líneas sin cubrir |
| :--- | -: | -: | -: | -: | -: | :--- |
| `microcreditos/__init__.py` | 0 | 0 | 0 | 0 | 100 % | — |
| `microcreditos/clientes.py` | 89 | 1 | 12 | 0 | 99 % | 108 |
| `microcreditos/evaluacion.py` | 111 | 1 | 16 | 1 | 98 % | 69 |
| **Total** | **200** | **2** | **28** | **1** | **99 %** | — |

La línea 108 de `clientes.py` es el método `Reloj.ahora()`; en pruebas y demos se reemplaza por un reloj fijo. La línea 69 de `evaluacion.py` corresponde al final de `Solicitud.registrarDecision` asociado a una transición inválida que aún no tiene prueba activa por los huecos CP52 y CP68.

## Casos de prueba sin pytest

De los 79 CP del Documento, 65 se ejecutan con pytest. Los 14 restantes son de rendimiento, usuario y versión, y se ejecutan en la fase de validación:

| Tipo | CP |
| :--- | :--- |
| Rendimiento | CP23, CP24, CP69, CP70, CP71 |
| Usuario | CP25, CP26, CP27, CP72, CP73, CP74 |
| Versión | CP77, CP78, CP79 |

## Observaciones

- Las 65 pruebas recolectadas se ejecutaron: **60 pasan y 5 se omiten**; no hay fallos ni errores.
- Las omisiones son decisiones documentadas por requerimientos sin respuesta (`[VALIDAR]`), no defectos del código.
- La cobertura total reportada es del **99 %**; las dos líneas sin cubrir están justificadas arriba.
- El detalle CP → archivo → función → requerimiento está en `trazabilidad/estado_pruebas.md` y `evidencia/resultados_cp.md`.
