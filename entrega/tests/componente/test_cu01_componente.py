"""CU01 Registrar cliente · Prueba de componente (CP12 a CP17).

Componente «Registro de cliente»: ControladorRegistrarCliente, Cliente, AutorizacionDatos,
RegistroClientes y ValidadorIdentidad, todos reales. Interfaz hacia afuera:
registrarDatos(...) y autorizarDatos(acepta). Solo se simula el servicio externo de validación.
"""
import pytest

from simulados import RelojFijo, ServicioValidacionSimulado, FECHA_HORA

DATOS = ("CC", "1088000001", "Ana Gómez", "3001234567", "ana@correo.co")


def _componente(servicio, clientes=None):
    from microcreditos.clientes import ControladorRegistrarCliente, RegistroClientes, ValidadorIdentidad
    clientes = clientes if clientes is not None else RegistroClientes()
    controlador = ControladorRegistrarCliente(clientes, ValidadorIdentidad(servicio), RelojFijo(FECHA_HORA))
    return controlador, clientes


def test_controladorRegistrarCliente_envia_al_servicio_los_datos_correctos():
    """CP12 · RF01 · Fuente: Documento_Formal §4.1.C.3 · Mal uso de la interfaz procedimental Cliente → ValidadorIdentidad → servicio.
    El servicio recibe tipo, número y nombre en ese orden y con ese significado."""
    servicio = ServicioValidacionSimulado()
    controlador, _ = _componente(servicio)

    controlador.registrarDatos(*DATOS)
    controlador.autorizarDatos(True)

    assert servicio.llamadas == [("CC", "1088000001", "Ana Gómez")]


def test_controladorRegistrarCliente_respuesta_desconocida_no_registra():
    """CP13 · RF01 · Fuente: Documento_Formal §4.1.C.3 · Mala comprensión: el servicio responde un código que no es VALIDADA.
    El cliente no queda registrado."""
    controlador, clientes = _componente(ServicioValidacionSimulado(respuesta="OK"))

    controlador.registrarDatos(*DATOS)
    respuesta = controlador.autorizarDatos(True)

    assert respuesta.resultado != "REGISTRADO"
    assert clientes.existe("1088000001") is False


def test_controladorRegistrarCliente_registros_intercalados_no_duplican():
    """CP14 · RF22 · Fuente: Documento_Formal §4.1.C.3 · Temporización en la memoria compartida (RegistroClientes).
    Dos registros del mismo documento empiezan antes de que alguno termine: solo uno queda."""
    from microcreditos.clientes import RegistroClientes

    clientes = RegistroClientes()
    primero, _ = _componente(ServicioValidacionSimulado(), clientes)
    segundo, _ = _componente(ServicioValidacionSimulado(), clientes)

    primero.registrarDatos(*DATOS)
    segundo.registrarDatos(*DATOS)
    r1 = primero.autorizarDatos(True)
    r2 = segundo.autorizarDatos(True)

    assert r1.resultado == "REGISTRADO"
    assert r2.resultado == "YA_REGISTRADO"
    assert clientes.cantidad() == 1


def test_controladorRegistrarCliente_servicio_caido_no_guarda_nada():
    """CP15 · RF01 · Fuente: Documento_Formal §4.1.C.3 · Lineamiento 5 (hacer fallar al componente llamado).
    Si el servicio de validación no responde, ningún cliente queda guardado."""
    servicio = ServicioValidacionSimulado(falla=True)
    controlador, clientes = _componente(servicio)

    controlador.registrarDatos(*DATOS)
    respuesta = controlador.autorizarDatos(True)

    assert respuesta.resultado != "REGISTRADO"
    assert clientes.cantidad() == 0
    assert len(servicio.llamadas) == 1


@pytest.mark.hueco
@pytest.mark.skip(reason="HUECO CP16: ¿se registra un cliente sin correo? [VALIDAR con gerencia comercial · V08]")
def test_controladorRegistrarCliente_cliente_sin_correo_hueco():
    """CP16 · CU01 paso 1 · Fuente: Documento_Formal §4.1.C.3 · Lineamiento 2 (referencia nula: correo None). HUECO.
    No está decidido si el correo es obligatorio; sin correo, RF03 no podría notificar por correo.
    Entrada: registrarDatos("CC", "1088000001", "Ana Gómez", "3001234567", None) y autorizarDatos(True).
    El diseño acepta correo nulo mientras tanto [SUPUESTO · S03]. Sin salida esperada."""


def test_controladorRegistrarCliente_autorizar_sin_registro_en_curso_falla():
    """CP17 · CU01 garantías mínimas · Fuente: Documento_Formal §4.1.C.3 · Mal uso de la secuencia de operaciones.
    autorizarDatos sin un registrarDatos previo se rechaza y no guarda ni consulta nada."""
    from microcreditos.clientes import SinRegistroEnCurso

    servicio = ServicioValidacionSimulado()
    controlador, clientes = _componente(servicio)

    with pytest.raises(SinRegistroEnCurso):
        controlador.autorizarDatos(True)
    assert clientes.cantidad() == 0
    assert servicio.llamadas == []
