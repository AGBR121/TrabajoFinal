"""CU01 Registrar cliente · Particiones y valores límite (CP06 a CP11) sobre Cliente.validarIdentidad.

Condiciones (sección 4.1.C.2): tiene autorización (sí o no) · respuesta del servicio en el
conjunto {VALIDADA, NO_VALIDADA} o fuera de él · el servicio responde o no.
RF01, RNF02 y RF22 no tienen valores numéricos: no hay límites numéricos que probar.
"""
from datetime import datetime

import pytest

from simulados import ServicioValidacionSimulado

MOMENTO = datetime(2027, 3, 15, 10, 30, 0)


def _cliente_autorizado():
    from microcreditos.clientes import Cliente
    cliente = Cliente("CC", "1088000001", "Ana Gómez", "3001234567", "ana@correo.co")
    cliente.autorizarTratamiento(MOMENTO)
    return cliente


CASOS = [
    # respuesta del servicio, estado esperado
    ("VALIDADA", "Identidad validada"),        # CP06 · P1 válida (RF01)
    ("NO_VALIDADA", "Identidad no validada"),  # CP07 · P2 inválida: no validada (RF01)
]


@pytest.mark.parametrize("respuesta, esperado", CASOS, ids=["CP06", "CP07"])
def test_cliente_validarIdentidad_segun_respuesta(respuesta, esperado):
    """CP06 y CP07 · RF01 · Fuente: oficial de cumplimiento.
    Con autorización, el estado del cliente sigue a la respuesta del servicio."""
    from microcreditos.clientes import ValidadorIdentidad

    cliente = _cliente_autorizado()
    cliente.validarIdentidad(ValidadorIdentidad(ServicioValidacionSimulado(respuesta=respuesta)))

    assert cliente.estado == esperado


def test_cliente_validarIdentidad_sin_autorizacion_no_consulta():
    """CP08 · RNF02 · Fuente: Ley 1581 de 2012.
    P3 inválida (sin autorización): no se validan datos sin autorización y el servicio no se consulta."""
    from microcreditos.clientes import Cliente, ValidacionSinAutorizacion, ValidadorIdentidad

    servicio = ServicioValidacionSimulado()
    cliente = Cliente("CC", "1088000001", "Ana Gómez", "3001234567", "ana@correo.co")

    with pytest.raises(ValidacionSinAutorizacion):
        cliente.validarIdentidad(ValidadorIdentidad(servicio))
    assert servicio.llamadas == []


def test_cliente_validarIdentidad_respuesta_desconocida_no_valida():
    """CP09 · RF01 · Fuente: oficial de cumplimiento.
    P4 inválida (respuesta fuera del conjunto, por ejemplo «OK»): la identidad no queda validada."""
    from microcreditos.clientes import ValidadorIdentidad

    cliente = _cliente_autorizado()
    cliente.validarIdentidad(ValidadorIdentidad(ServicioValidacionSimulado(respuesta="OK")))

    assert cliente.estado != "Identidad validada"


def test_cliente_validarIdentidad_sin_respuesta_queda_pendiente():
    """CP10 · RF01 · Fuente: CU01 extensión 4b.
    P5 inválida (el servicio no responde): se informa ServicioNoDisponible y la identidad no queda validada."""
    from microcreditos.clientes import ServicioNoDisponible, ValidadorIdentidad

    cliente = _cliente_autorizado()

    with pytest.raises(ServicioNoDisponible):
        cliente.validarIdentidad(ValidadorIdentidad(ServicioValidacionSimulado(falla=True)))
    assert cliente.estado == "Pendiente de validación"


@pytest.mark.hueco
@pytest.mark.skip(reason="HUECO CP11: formato y obligatoriedad del número de documento sin definir "
                         "[VALIDAR con cumplimiento · V07]")
def test_cliente_documento_vacio_hueco():
    """CP11 · RF01 · Fuente: lineamiento «entrada vacía». HUECO.
    Ningún requerimiento dice si un número de documento vacío se acepta ni con qué mensaje.
    Entrada: Cliente("CC", "", "Ana Gómez", "3001234567", "ana@correo.co"). Sin salida esperada."""
