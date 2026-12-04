"""CU01 Registrar cliente · Prueba del camino de ControladorRegistrarCliente.autorizarDatos (CP28 a CP33).

Pseudocódigo de diseño numerado, grafo de flujo y V(G) = 6 en la sección 4.1.C.7.
Un caso por camino independiente; la salida esperada sale del requerimiento citado.
"""
import pytest

from simulados import FECHA_HORA, RelojFijo, ServicioValidacionSimulado

DATOS = ("CC", "1088000001", "Ana Gómez", "3001234567", "ana@correo.co")


def _controlador(servicio, clientes=None):
    from microcreditos.clientes import ControladorRegistrarCliente, RegistroClientes, ValidadorIdentidad
    clientes = clientes if clientes is not None else RegistroClientes()
    return ControladorRegistrarCliente(clientes, ValidadorIdentidad(servicio), RelojFijo(FECHA_HORA)), clientes


def test_controladorRegistrarCliente_autorizarDatos_camino_C1_sin_registro_en_curso():
    """CP28 · CU01 garantías mínimas · Fuente: Documento_Formal §4.1.C.7 · Camino C1: nodos 1-2-12."""
    from microcreditos.clientes import SinRegistroEnCurso

    controlador, _ = _controlador(ServicioValidacionSimulado())

    with pytest.raises(SinRegistroEnCurso):
        controlador.autorizarDatos(True)


def test_controladorRegistrarCliente_autorizarDatos_camino_C2_no_acepta():
    """CP29 · RNF02 · Fuente: Documento_Formal §4.1.C.7 · Camino C2: nodos 1-3-4-12."""
    servicio = ServicioValidacionSimulado()
    controlador, _ = _controlador(servicio)
    controlador.registrarDatos(*DATOS)

    respuesta = controlador.autorizarDatos(False)

    assert respuesta.resultado == "SIN_AUTORIZACION"
    assert servicio.llamadas == []


def test_controladorRegistrarCliente_autorizarDatos_camino_C3_servicio_no_disponible():
    """CP30 · RF01 · Fuente: Documento_Formal §4.1.C.7 · Camino C3: nodos 1-3-5-6-12. El mensaje exacto es un hueco [VALIDAR con cumplimiento · V05]."""
    controlador, clientes = _controlador(ServicioValidacionSimulado(falla=True))
    controlador.registrarDatos(*DATOS)

    respuesta = controlador.autorizarDatos(True)

    assert respuesta.resultado != "REGISTRADO"
    assert clientes.cantidad() == 0


def test_controladorRegistrarCliente_autorizarDatos_camino_C4_identidad_no_validada():
    """CP31 · RF01 · Fuente: Documento_Formal §4.1.C.7 · Camino C4: nodos 1-3-5-7-8-12."""
    controlador, clientes = _controlador(ServicioValidacionSimulado(respuesta="NO_VALIDADA"))
    controlador.registrarDatos(*DATOS)

    respuesta = controlador.autorizarDatos(True)

    assert respuesta.resultado == "IDENTIDAD_NO_VALIDADA"
    assert clientes.cantidad() == 0


def test_controladorRegistrarCliente_autorizarDatos_camino_C5_documento_duplicado_al_guardar():
    """CP32 · RF22 · Fuente: Documento_Formal §4.1.C.7 · Camino C5: nodos 1-3-5-7-9-10-12.
    Otro cliente con el mismo documento se guardó entre registrarDatos y autorizarDatos."""
    from microcreditos.clientes import Cliente

    controlador, clientes = _controlador(ServicioValidacionSimulado())
    controlador.registrarDatos(*DATOS)
    clientes.guardar(Cliente("CC", "1088000001", "Otra Persona", "3009999999", None))

    respuesta = controlador.autorizarDatos(True)

    assert respuesta.resultado == "YA_REGISTRADO"
    assert clientes.cantidad() == 1


def test_controladorRegistrarCliente_autorizarDatos_camino_C6_registrado():
    """CP33 · RF01, RNF02 · Fuente: Documento_Formal §4.1.C.7 · Camino C6: nodos 1-3-5-7-9-11-12."""
    controlador, clientes = _controlador(ServicioValidacionSimulado())
    controlador.registrarDatos(*DATOS)

    respuesta = controlador.autorizarDatos(True)

    assert respuesta.resultado == "REGISTRADO"
    assert clientes.buscar("1088000001").autorizacion.fechaHora == FECHA_HORA
