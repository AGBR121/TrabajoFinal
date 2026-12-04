"""CU03 Evaluar solicitud · Prueba de componente (CP51 a CP60).

Componente «Evaluación»: Evaluacion, ConsultorListas, ConsultorCentrales, Notificador y la
Solicitud que se evalúa (reales). Interfaz hacia afuera: evaluar(solicitud, fechaHora).
Solo se simulan el servicio de listas, las centrales y el proveedor de correo.
Puntaje mínimo de prueba: 600 [SUPUESTO · S09] [VALIDAR con gerencia de riesgo · V14].
"""
import contextlib
from decimal import Decimal

import pytest

from simulados import FECHA_HORA, CentralesSimuladas, ProveedorCorreoSimulado, ServicioListasSimulado

MINIMO = 600


def _cliente(correo="luis@correo.co"):
    from microcreditos.clientes import Cliente
    return Cliente("CC", "1088000002", "Luis Pérez", "3007654321", correo)


def _solicitud(numero="S-0001", cliente="por defecto"):
    from microcreditos.evaluacion import Solicitud
    return Solicitud(numero, _cliente() if cliente == "por defecto" else cliente, Decimal("1200000"))


def _componente(listas=None, centrales=None, correo=None):
    from microcreditos.evaluacion import ConsultorCentrales, ConsultorListas, Evaluacion, Notificador
    notificador = Notificador(correo or ProveedorCorreoSimulado())
    evaluacion = Evaluacion(ConsultorListas(listas or ServicioListasSimulado()),
                            ConsultorCentrales(centrales or CentralesSimuladas()),
                            notificador, MINIMO)
    return evaluacion, notificador


def test_evaluacion_centrales_sin_respuesta_van_a_revision_manual():
    """CP51 · RF10 · Fuente: Documento_Formal §4.2.C.3 · Lineamiento 5 (hacer fallar al llamado): las centrales no responden en 10 s. [SUPUESTO · S10: canal y texto del mensaje]
    La solicitud queda «En revisión manual» y el cliente recibe un aviso."""
    evaluacion, notificador = _componente(centrales=CentralesSimuladas(falla=True))
    solicitud = _solicitud()

    evaluacion.evaluar(solicitud, FECHA_HORA)

    assert solicitud.estado == "En revisión manual"
    assert "S-0001" in [numero for numero, _ in notificador.buzonApp]


@pytest.mark.hueco
@pytest.mark.skip(reason="HUECO CP52: ¿una respuesta tardía de las centrales cambia una solicitud en revisión "
                         "manual? [VALIDAR con gerencia de riesgo · V19]")
def test_evaluacion_respuesta_tardia_de_centrales_hueco():
    """CP52 · RF10 · Fuente: Documento_Formal §4.2.C.3 · Temporización (lineamiento 4): la respuesta de las centrales llega cuando la
    solicitud ya está «En revisión manual». HUECO.
    Entrada: solicitud en revisión manual (centrales sin respuesta) y luego llega un puntaje 800.
    El diseño propone TransicionInvalida [SUPUESTO · S13]; no es salida esperada mientras V19 esté abierto."""


def test_evaluacion_puntaje_fuera_de_rango_va_a_revision_manual():
    """CP53 · RF24 · Fuente: Documento_Formal §4.2.C.3 · Mala comprensión (lineamiento 1, extremo): las centrales devuelven 1001."""
    evaluacion, _ = _componente(centrales=CentralesSimuladas(puntaje=1001))
    solicitud = _solicitud()

    evaluacion.evaluar(solicitud, FECHA_HORA)

    assert solicitud.estado == "En revisión manual"


def test_evaluacion_puntaje_1000_se_decide():
    """CP54 · RF02, RF23 · Fuente: Documento_Formal §4.2.C.3 · Lineamiento 1 (extremo válido): las centrales devuelven 1000. [SUPUESTO · S09: mínimo 600]"""
    evaluacion, _ = _componente(centrales=CentralesSimuladas(puntaje=1000))
    solicitud = _solicitud()

    decision = evaluacion.evaluar(solicitud, FECHA_HORA)

    assert decision == "Aprobada"
    assert solicitud.estado == "Aprobada"


def test_evaluacion_solicitud_sin_cliente_no_consulta_ni_notifica():
    """CP55 · RF02 («solicitud completa») · Fuente: Documento_Formal §4.2.C.3 · Lineamiento 2 (referencia nula: sin cliente)."""
    from microcreditos.evaluacion import SolicitudIncompleta

    listas, centrales = ServicioListasSimulado(), CentralesSimuladas()
    evaluacion, notificador = _componente(listas, centrales)

    with pytest.raises(SolicitudIncompleta):
        evaluacion.evaluar(_solicitud(cliente=None), FECHA_HORA)
    assert listas.llamadas == [] and centrales.llamadas == []
    assert notificador.buzonApp == []


def test_evaluacion_correo_caido_conserva_decision():
    """CP56 · RF25 · Fuente: Documento_Formal §4.2.C.3 · Lineamiento 5: puntaje 800 y proveedor de correo caído. [SUPUESTO · S09: mínimo 600]
    La decisión queda y la notificación queda pendiente."""
    evaluacion, notificador = _componente(correo=ProveedorCorreoSimulado(falla=True))
    solicitud = _solicitud()

    evaluacion.evaluar(solicitud, FECHA_HORA)

    assert solicitud.estado == "Aprobada"
    assert notificador.pendientes == ["S-0001"]


def test_evaluacion_consulta_con_el_documento_del_cliente():
    """CP57 · RF02, RF04 · Fuente: Documento_Formal §4.2.C.3 · Mal uso: los servicios reciben el documento del cliente,
    no el número de la solicitud."""
    listas, centrales = ServicioListasSimulado(), CentralesSimuladas()
    evaluacion, _ = _componente(listas, centrales)

    evaluacion.evaluar(_solicitud(), FECHA_HORA)

    assert listas.llamadas == ["1088000002"]
    assert centrales.llamadas[0][0] == "1088000002"


@pytest.mark.hueco
def test_evaluacion_listas_sin_respuesta_no_aprueba():
    """CP58 · RF04 · Fuente: CU03 garantías mínimas («ninguna solicitud se aprueba sin consultar las listas») · Lineamiento 5.
    El servicio de listas no responde. Solo se afirma lo que RF04 exige: la solicitud no queda «Aprobada».
    Qué estado, qué aviso y si se lanza un error es un hueco [VALIDAR con cumplimiento · V20]."""
    evaluacion, _ = _componente(listas=ServicioListasSimulado(falla=True))
    solicitud = _solicitud()

    with contextlib.suppress(Exception):      # RF04 no dice si se lanza un error (V20)
        evaluacion.evaluar(solicitud, FECHA_HORA)

    assert solicitud.estado != "Aprobada"


def test_evaluacion_en_listas_y_centrales_caidas_rechaza():
    """CP59 · RF04 · Fuente: Documento_Formal §4.2.C.3 · Orden de activación (lineamiento 4): aparece en listas y las centrales no responden.
    RF04 rechaza automáticamente a quien aparezca. La prioridad de las listas sobre RF10 está sin confirmar
    [VALIDAR con cumplimiento · V18]."""
    evaluacion, _ = _componente(listas=ServicioListasSimulado(enListas=True),
                                centrales=CentralesSimuladas(falla=True))
    solicitud = _solicitud()

    evaluacion.evaluar(solicitud, FECHA_HORA)

    assert solicitud.estado == "Rechazada"


def test_evaluacion_500_evaluaciones_no_pierden_notificaciones():
    """CP60 · RNF03 · Fuente: Documento_Formal §4.2.C.3 · Lineamiento 3 (muchos más mensajes): 500 evaluaciones seguidas, [SUPUESTO · S09: mínimo 600]
    el volumen de una hora de quincena. Cada solicitud queda decidida y notificada una vez."""
    evaluacion, notificador = _componente()
    solicitudes = [_solicitud(f"S-{i:04d}") for i in range(500)]

    for solicitud in solicitudes:
        evaluacion.evaluar(solicitud, FECHA_HORA)

    assert all(s.estado == "Aprobada" for s in solicitudes)
    assert len(notificador.buzonApp) == 500
