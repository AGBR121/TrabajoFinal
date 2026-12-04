"""CU01 Registrar cliente · Pruebas de unidad (CP01 a CP05).

Cada prueba importa `microcreditos` dentro de su cuerpo para que falle sola
(ModuleNotFoundError) mientras el paquete no exista.
"""
from datetime import datetime

import pytest


def test_cliente_autorizarTratamiento_guarda_fecha_y_hora():
    """CP01 · RNF02 · Fuente: Ley 1581 de 2012.
    La autorización de datos queda guardada con la fecha y hora en que se dio."""
    from microcreditos.clientes import Cliente

    # Preparación
    cliente = Cliente("CC", "1088000001", "Ana Gómez", "3001234567", "ana@correo.co")
    momento = datetime(2027, 3, 15, 10, 30, 0)
    # Llamada
    cliente.autorizarTratamiento(momento)
    # Aserción
    assert cliente.autorizacion.fechaHora == momento


def test_cliente_nuevo_queda_pendiente_de_validacion():
    """CP02 · RF01 · Fuente: oficial de cumplimiento.
    Un cliente recién creado no tiene identidad validada ni autorización."""
    from microcreditos.clientes import Cliente

    cliente = Cliente("CC", "1088000001", "Ana Gómez", "3001234567", "ana@correo.co")

    assert cliente.estado == "Pendiente de validación"
    assert cliente.autorizacion is None
    assert (cliente.tipoDocumento, cliente.numeroDocumento, cliente.nombre,
            cliente.celular, cliente.correo) == ("CC", "1088000001", "Ana Gómez",
                                                  "3001234567", "ana@correo.co")


def test_validadorIdentidad_sin_respuesta_lanza_servicioNoDisponible():
    """CP03 · RF01 · Fuente: CU01 extensión 4b [SUPUESTO · S06].
    Si el servicio externo no responde, el adaptador lo informa como ServicioNoDisponible
    (y no como identidad validada)."""
    from simulados import ServicioValidacionSimulado
    from microcreditos.clientes import ServicioNoDisponible, ValidadorIdentidad

    validador = ValidadorIdentidad(ServicioValidacionSimulado(falla=True))

    with pytest.raises(ServicioNoDisponible):
        validador.validar("CC", "1088000001", "Ana Gómez")


def test_registroClientes_existe_despues_de_guardar():
    """CP04 · RF22 · Fuente: CU01 paso 2.
    Un documento guardado existe; otro documento no."""
    from microcreditos.clientes import Cliente, RegistroClientes

    clientes = RegistroClientes()
    clientes.guardar(Cliente("CC", "1088000001", "Ana Gómez", "3001234567", "ana@correo.co"))

    assert clientes.existe("1088000001") is True
    assert clientes.existe("1088000002") is False


def test_registroClientes_rechaza_documento_duplicado():
    """CP05 · RF22 · Fuente: CU01 extensión 2a.
    Guardar un segundo cliente con el mismo número de documento se rechaza y no lo duplica."""
    from microcreditos.clientes import Cliente, DocumentoDuplicado, RegistroClientes

    clientes = RegistroClientes()
    clientes.guardar(Cliente("CC", "1088000001", "Ana Gómez", "3001234567", "ana@correo.co"))

    with pytest.raises(DocumentoDuplicado):
        clientes.guardar(Cliente("CC", "1088000001", "Otra Persona", "3009999999", None))
    assert clientes.cantidad() == 1
