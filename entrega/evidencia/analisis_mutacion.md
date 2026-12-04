# Análisis de mutación (3 de diciembre de 2026)

Herramientas: `mutmut` 3.10 (solo muta dentro de funciones) y 12 mutantes manuales (`mutantes_manuales.py`).
«Alterar un redondeo» no aplica: CU01 y CU03 no redondean dinero (Documento §9.4, fila 6).

## CU01 · `microcreditos/clientes.py`

`mutmut`: 140 mutantes, 102 muertos, 38 sobrevivientes. Manuales: 6, 5 muertos, 1 sobreviviente.

| Grupo | Mutantes | Lectura | Prueba a reforzar |
| :--- | :-: | :--- | :--- |
| Textos de `mensaje` (cambiar, poner en mayúsculas o en `None`) | 29 | El Documento no define los textos de CU01; ninguna prueba los mira. No es debilidad mientras no haya requerimiento | Ninguna hasta que exista el texto |
| Código `SERVICIO_NO_DISPONIBLE` alterado (`autorizarDatos` 17, 21, 22) | 3 | CP22 y CP30 solo afirman «distinto de REGISTRADO» por diseño (V05) | CP22 o CP30, cuando cumplimiento responda V05 |
| No descartar `clienteEnRegistro` (`autorizarDatos` 3; también el manual) | 1 + 1 manual | Ninguna prueba llama `autorizarDatos` dos veces | Agregar: después de un registro terminado, un segundo `autorizarDatos` lanza `SinRegistroEnCurso` (§4.1.B.5: «en todos los finales el controlador descarta al cliente») |
| Celular o correo en `None` al crear el cliente (`registrarDatos` 15 y 16) | 2 | CP18 no revisa los datos guardados a través del controlador | CP18: afirmar que `buscar` devuelve los cinco datos tal como entraron (como CP02 en unidad) |
| `validar` devuelve otro código para «no validada» (15 y 16) | 2 | `Cliente` trata todo lo que no es VALIDADA igual; no hay prueba de unidad del valor que devuelve `ValidadorIdentidad.validar` (§4.1.B.7) | Prueba de unidad de `ValidadorIdentidad`: «OK» y «NO_VALIDADA» devuelven «NO_VALIDADA» (S07) |
| Argumento de `DocumentoDuplicado` en `None` (`guardar` 2) | 1 | Equivalente: el argumento no tiene contrato | — |

## CU03 · `microcreditos/evaluacion.py`

`mutmut`: 114 mutantes, 107 muertos, 7 sobrevivientes. Manuales: 6, 6 muertos (incluye el mensaje que revela las listas, que `mutmut` no genera).

| Mutante | Lectura | Prueba a reforzar |
| :--- | :--- | :--- |
| `Solicitud.__init__`: `puntaje = ""` | El contrato dice «nace sin puntaje» y ninguna prueba lo mira | Prueba de unidad: una solicitud nueva está «En evaluación», sin puntaje y sin motivo |
| `Solicitud.__init__`: `monto = None` | CU03 solo transporta el monto; ningún requerimiento de CU03 lo usa | Ninguna en CU03 (sí en CU02 o CU04) |
| `evaluar`: `respondieron = None` en vez de `False` | Equivalente (ambos son falsos) | — |
| `evaluar`: regla «RF23» también cuando no es rechazo | Equivalente: `registrarDecision` solo usa la regla si la decisión es «Rechazada» | — |
| Argumentos de `SolicitudIncompleta`, `TransicionInvalida` y `PuntajeFueraDeRango` en `None` | Equivalentes: el argumento no tiene contrato | — |

## Lo que la mutación no puede decir

- `TransicionInvalida` (S13) no la ejercita ninguna prueba activa: CP52 y CP68 están omitidas (V19, V22).
- Una prueba con oráculo parcial (CP22, CP30, CP58) mata menos mutantes por diseño.
- Ninguna de las pruebas a reforzar se agregó: `tests/` es de solo lectura y requiere aprobación.
