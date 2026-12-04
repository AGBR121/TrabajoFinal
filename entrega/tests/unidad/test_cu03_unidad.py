"""CU03 Evaluar solicitud · Pruebas de unidad (CP34 a CP40)."""
from decimal import Decimal

import pytest

from simulados import FECHA_HORA, CentralesSimuladas, ProveedorCorreoSimulado


def _solicitud():
    from microcreditos.clientes import Cliente
    from microcreditos.evaluacion import Solicitud
    cliente = Cliente("CC", "1088000002", "Luis Pérez", "3007654321", "luis@correo.co")
    return Solicitud("S-0001", cliente, Decimal("1200000"))


def test_solicitud_registrarDecision_aprobada():
    """CP34 · RF23 · Fuente: gerencia de riesgo [VALIDAR · V14].
    Registrar «Aprobada» deja ese estado, guarda el puntaje y no crea motivo de rechazo."""
    solicitud = _solicitud()

    solicitud.registrarDecision("Aprobada", FECHA_HORA, puntaje=800)

    assert solicitud.estado == "Aprobada"
    assert solicitud.puntaje == 800
    assert solicitud.motivoRechazo is None


def test_solicitud_registrarDecision_rechazo_guarda_motivo_fecha_y_regla():
    """CP35 · RF11, RF23 · Fuente: ENT02.
    Un rechazo por puntaje guarda su motivo con la fecha, la hora y la regla aplicada."""
    solicitud = _solicitud()

    solicitud.registrarDecision("Rechazada", FECHA_HORA, regla="RF23", puntaje=450)

    assert solicitud.estado == "Rechazada"
    assert solicitud.motivoRechazo.regla == "RF23"
    assert solicitud.motivoRechazo.fechaHora == FECHA_HORA


def test_solicitud_rechazo_por_listas_es_solo_para_cumplimiento():
    """CP36 · RF18, RF04 · Fuente: cumplimiento.
    El motivo de un rechazo por listas restrictivas queda marcado solo para cumplimiento."""
    solicitud = _solicitud()

    solicitud.registrarDecision("Rechazada", FECHA_HORA, regla="RF04")

    assert solicitud.motivoRechazo.soloCumplimiento is True


def test_consultorCentrales_consulta_con_limite_de_10_segundos():
    """CP37 · RF10 · Fuente: ENT02 [VALIDAR los 10 s con TI · V17].
    La consulta a las centrales se hace con un tiempo máximo de 10 s."""
    from microcreditos.evaluacion import ConsultorCentrales

    centrales = CentralesSimuladas(puntaje=800)
    ConsultorCentrales(centrales).consultar("1088000002")

    assert centrales.llamadas == [("1088000002", 10)]


def test_consultorCentrales_sin_respuesta_lanza_tiempoAgotado():
    """CP38 · RF10 · Fuente: ENT02.
    Si las centrales no responden a tiempo, el consultor informa TiempoAgotado."""
    from microcreditos.evaluacion import ConsultorCentrales, TiempoAgotado

    with pytest.raises(TiempoAgotado):
        ConsultorCentrales(CentralesSimuladas(falla=True)).consultar("1088000002")


def test_notificador_correo_caido_queda_pendiente():
    """CP39 · RF25 · Fuente: CU03 extensión 4a [VALIDAR con gerencia comercial · V16].
    Si el proveedor de correo falla, la notificación queda pendiente y no se lanza el error."""
    from microcreditos.clientes import Cliente
    from microcreditos.evaluacion import Notificador

    notificador = Notificador(ProveedorCorreoSimulado(falla=True))
    cliente = Cliente("CC", "1088000002", "Luis Pérez", "3007654321", "luis@correo.co")

    notificador.notificarDecision("S-0001", cliente, "Su solicitud fue aprobada")

    assert notificador.pendientes == ["S-0001"]


def test_notificador_entrega_en_app_y_por_correo():
    """CP40 · RF03 · Fuente: gerencia comercial.
    La notificación queda en el buzón de la app y se envía al correo del cliente."""
    from microcreditos.clientes import Cliente
    from microcreditos.evaluacion import Notificador

    proveedor = ProveedorCorreoSimulado()
    notificador = Notificador(proveedor)
    cliente = Cliente("CC", "1088000002", "Luis Pérez", "3007654321", "luis@correo.co")

    notificador.notificarDecision("S-0001", cliente, "Su solicitud fue aprobada")

    assert ("S-0001", "Su solicitud fue aprobada") in notificador.buzonApp
    assert proveedor.enviados == [("luis@correo.co", "Su solicitud fue aprobada")]
