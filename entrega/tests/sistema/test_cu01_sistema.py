"""CU01 Registrar cliente · Prueba del sistema (CP18 a CP22).

Un caso por escenario del caso de uso, a través de ControladorRegistrarCliente (no de la
pantalla), con todas las clases reales y el servicio externo en su ambiente de pruebas
(fixture `servicio_validacion`). Todas son de regresión; CP18 es de humo.
"""
import pytest

from simulados import FECHA_HORA

pytestmark = pytest.mark.regresion

DATOS = ("CC", "1088000001", "Ana Gómez", "3001234567", "ana@correo.co")


@pytest.fixture
def sistema(servicio_validacion, reloj):
    from microcreditos.clientes import ControladorRegistrarCliente, RegistroClientes, ValidadorIdentidad
    clientes = RegistroClientes()
    controlador = ControladorRegistrarCliente(clientes, ValidadorIdentidad(servicio_validacion), reloj)
    return controlador, clientes, servicio_validacion


@pytest.mark.humo
def test_controladorRegistrarCliente_escenario_principal(sistema):
    """CP18 · RF01, RNF02 · Fuente: Documento_Formal §4.1.C.4 · CU01 escenario principal (pasos 1 a 6).
    El cliente queda registrado, con identidad validada y autorización fechada."""
    controlador, clientes, servicio = sistema

    r1 = controlador.registrarDatos(*DATOS)
    r2 = controlador.autorizarDatos(True)

    assert r1.resultado == "AUTORIZACION_REQUERIDA"
    assert r2.resultado == "REGISTRADO"
    cliente = clientes.buscar("1088000001")
    assert cliente.estado == "Identidad validada"
    assert cliente.autorizacion.fechaHora == FECHA_HORA
    assert len(servicio.llamadas) == 1


def test_controladorRegistrarCliente_documento_ya_registrado(sistema):
    """CP19 · RF22 · Fuente: Documento_Formal §4.1.C.4 · CU01 extensión 2a.
    Un segundo registro con el mismo documento se informa como existente y no consulta el servicio."""
    controlador, clientes, servicio = sistema
    controlador.registrarDatos(*DATOS)
    controlador.autorizarDatos(True)

    respuesta = controlador.registrarDatos("CC", "1088000001", "Otra Persona", "3009999999", "otra@correo.co")

    assert respuesta.resultado == "YA_REGISTRADO"
    assert len(servicio.llamadas) == 1
    assert clientes.cantidad() == 1


def test_controladorRegistrarCliente_sin_autorizacion_no_trata_datos(sistema):
    """CP20 · RNF02 · Fuente: Documento_Formal §4.1.C.4 · CU01 extensión 3a (lo que el requerimiento prohíbe).
    Si el cliente no autoriza, sus datos no van al servicio y no se registra."""
    controlador, clientes, servicio = sistema

    controlador.registrarDatos(*DATOS)
    respuesta = controlador.autorizarDatos(False)

    assert respuesta.resultado == "SIN_AUTORIZACION"
    assert servicio.llamadas == []
    assert clientes.cantidad() == 0


def test_controladorRegistrarCliente_identidad_no_validada(servicio_validacion, sistema):
    """CP21 · RF01 · Fuente: Documento_Formal §4.1.C.4 · CU01 extensión 4a (lo que el requerimiento prohíbe: registrar sin identidad validada)."""
    controlador, clientes, _ = sistema
    servicio_validacion.respuesta = "NO_VALIDADA"

    controlador.registrarDatos(*DATOS)
    respuesta = controlador.autorizarDatos(True)

    assert respuesta.resultado == "IDENTIDAD_NO_VALIDADA"
    assert clientes.existe("1088000001") is False


def test_controladorRegistrarCliente_servicio_sin_respuesta(servicio_validacion, sistema):
    """CP22 · RF01 · Fuente: Documento_Formal §4.1.C.4 · CU01 extensión 4b.
    Sin respuesta del servicio no se registra. El mensaje y lo que sigue después son un hueco
    [VALIDAR con cumplimiento · V05]; aquí solo se afirma lo que RF01 exige."""
    controlador, clientes, _ = sistema
    servicio_validacion.falla = True

    controlador.registrarDatos(*DATOS)
    respuesta = controlador.autorizarDatos(True)

    assert respuesta.resultado != "REGISTRADO"
    assert clientes.existe("1088000001") is False
