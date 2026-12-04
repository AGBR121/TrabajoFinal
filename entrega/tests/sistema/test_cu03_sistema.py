"""CU03 Evaluar solicitud · Prueba del sistema (CP61 a CP68).

Un caso por escenario de CU03, a través de ControladorEvaluarSolicitud (lo invoca CU02, no una
pantalla [SUPUESTO · S08] [VALIDAR con el docente · V36]), con todas las clases reales y los
servicios externos en su ambiente de pruebas (fixtures). Todas son de regresión; CP61 es de humo.
Puntaje mínimo de prueba: 600 [SUPUESTO · S09] [VALIDAR · V14].

La fixture `sistema` solo arma los objetos. La precondición (S-0001 guardada «como la dejaría
CU02») se ejecuta dentro de cada prueba, para que una falla de RegistroSolicitudes se vea como
falla de la prueba y no como error de preparación.
"""
from decimal import Decimal

import pytest

from simulados import FECHA_HORA

pytestmark = pytest.mark.regresion
MINIMO = 600


@pytest.fixture
def sistema(servicio_listas, centrales, proveedor_correo, reloj):
    from microcreditos.clientes import Cliente
    from microcreditos.evaluacion import (ConsultorCentrales, ConsultorListas, ControladorEvaluarSolicitud,
                                          Evaluacion, Notificador, RegistroSolicitudes, Solicitud)
    notificador = Notificador(proveedor_correo)
    evaluacion = Evaluacion(ConsultorListas(servicio_listas), ConsultorCentrales(centrales), notificador, MINIMO)
    solicitudes = RegistroSolicitudes()
    cliente = Cliente("CC", "1088000002", "Luis Pérez", "3007654321", "luis@correo.co")
    solicitud = Solicitud("S-0001", cliente, Decimal("1200000"))
    controlador = ControladorEvaluarSolicitud(solicitudes, evaluacion, reloj)
    return controlador, solicitudes, notificador, solicitud


def _mensaje_app(notificador, numero):
    return [m for n, m in notificador.buzonApp if n == numero]


@pytest.mark.humo
def test_controladorEvaluarSolicitud_escenario_principal(sistema, proveedor_correo):
    """CP61 · RF02, RF23, RF03 · Fuente: Documento_Formal §4.2.C.4 · CU03 escenario principal (pasos 1 a 4), puntaje 800. [SUPUESTO · S09: mínimo 600]"""
    controlador, solicitudes, notificador, solicitud = sistema
    solicitudes.guardar(solicitud)   # precondición: viene de CU02

    decision = controlador.evaluarSolicitud("S-0001")

    assert decision == "Aprobada"
    guardada = solicitudes.buscar("S-0001")
    assert guardada.estado == "Aprobada" and guardada.puntaje == 800
    assert len(_mensaje_app(notificador, "S-0001")) == 1
    assert proveedor_correo.enviados[0][0] == "luis@correo.co"


def test_controladorEvaluarSolicitud_en_listas_restrictivas(sistema, servicio_listas, proveedor_correo):
    """CP62 · RF04, RF11, RF18 · Fuente: Documento_Formal §4.2.C.4 · CU03 extensión 1a, incluido lo que RF18 prohíbe (revelar el motivo). [SUPUESTO · S10: canal y texto del mensaje]"""
    controlador, solicitudes, notificador, solicitud = sistema
    solicitudes.guardar(solicitud)
    servicio_listas.enListas = True

    controlador.evaluarSolicitud("S-0001")

    motivo = solicitudes.buscar("S-0001").motivoRechazo
    assert solicitudes.buscar("S-0001").estado == "Rechazada"
    assert (motivo.regla, motivo.fechaHora, motivo.soloCumplimiento) == ("RF04", FECHA_HORA, True)
    textos = _mensaje_app(notificador, "S-0001") + [t for _, t in proveedor_correo.enviados]
    assert textos and all(p not in t.lower() for t in textos for p in ("lista", "restrictiv", "sarlaft"))


def test_controladorEvaluarSolicitud_centrales_sin_respuesta(sistema, centrales):
    """CP63 · RF10 · Fuente: Documento_Formal §4.2.C.4 · CU03 extensión 2a. [SUPUESTO · S10: canal y texto del mensaje]"""
    controlador, solicitudes, notificador, solicitud = sistema
    solicitudes.guardar(solicitud)
    centrales.falla = True

    decision = controlador.evaluarSolicitud("S-0001")

    assert decision == "En revisión manual"
    assert solicitudes.buscar("S-0001").estado == "En revisión manual"
    assert len(_mensaje_app(notificador, "S-0001")) == 1


def test_controladorEvaluarSolicitud_puntaje_fuera_de_rango(sistema, centrales):
    """CP64 · RF24 · Fuente: Documento_Formal §4.2.C.4 · CU03 extensión 2b (puntaje −1) [VALIDAR con gerencia de riesgo · V15]."""
    controlador, solicitudes, _, solicitud = sistema
    solicitudes.guardar(solicitud)
    centrales.puntaje = -1

    controlador.evaluarSolicitud("S-0001")

    assert solicitudes.buscar("S-0001").estado == "En revisión manual"


def test_controladorEvaluarSolicitud_puntaje_menor_que_el_minimo(sistema, centrales, proveedor_correo):
    """CP65 · RF23, RF11, RF03 · Fuente: Documento_Formal §4.2.C.4 · CU03 extensión 3a (puntaje 450). [SUPUESTO · S09: mínimo 600]"""
    controlador, solicitudes, notificador, solicitud = sistema
    solicitudes.guardar(solicitud)
    centrales.puntaje = 450

    decision = controlador.evaluarSolicitud("S-0001")

    motivo = solicitudes.buscar("S-0001").motivoRechazo
    assert decision == "Rechazada"
    assert (motivo.regla, motivo.fechaHora) == ("RF23", FECHA_HORA)
    assert len(_mensaje_app(notificador, "S-0001")) == 1 and len(proveedor_correo.enviados) == 1


def test_controladorEvaluarSolicitud_correo_caido(sistema, proveedor_correo):
    """CP66 · RF25 · Fuente: Documento_Formal §4.2.C.4 · CU03 extensión 4a. [SUPUESTO · S09: mínimo 600]"""
    controlador, solicitudes, notificador, solicitud = sistema
    solicitudes.guardar(solicitud)
    proveedor_correo.falla = True

    controlador.evaluarSolicitud("S-0001")

    assert solicitudes.buscar("S-0001").estado == "Aprobada"
    assert notificador.pendientes == ["S-0001"]


@pytest.mark.hueco
@pytest.mark.skip(reason="HUECO CP67: RF03 pide notificar por correo a un cliente que no tiene correo "
                         "[VALIDAR con gerencia comercial · V21]")
def test_controladorEvaluarSolicitud_cliente_sin_correo_hueco():
    """CP67 · RF03 · Fuente: Documento_Formal §4.2.C.4 · Combinación con CU01 (cliente registrado sin correo). HUECO.
    Entrada: S-0002 de Cliente("CC", "1088000003", "Marta Ríos", "3001112233", None), sin listas, puntaje 800.
    El canal alterno es parte del supuesto [SUPUESTO · S10]. Sin salida esperada."""


@pytest.mark.hueco
@pytest.mark.skip(reason="HUECO CP68: ¿qué pasa si se pide evaluar una solicitud que ya tiene decisión? "
                         "[VALIDAR con gerencia de riesgo · V22]")
def test_controladorEvaluarSolicitud_reevaluar_solicitud_decidida_hueco():
    """CP68 · CU03 precondición · Fuente: Documento_Formal §4.2.C.4 · Repetir la misma entrada (lineamiento). HUECO.
    Entrada: evaluarSolicitud("S-0001") dos veces. El diseño propone TransicionInvalida [SUPUESTO · S13];
    no es salida esperada mientras V22 esté abierto."""
