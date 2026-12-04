"""Simulados de los servicios EXTERNOS y del reloj, compartidos por todas las pruebas.

Regla de las pruebas: solo se simula lo que está fuera del sistema (el servicio de
validación de identidad, el servicio de listas restrictivas, las centrales de riesgo
y el proveedor de correo) y la hora. Las clases de `microcreditos` siempre son reales.
Cada simulado guarda en `llamadas` lo que recibió, para poder revisar el uso de la
interfaz. Los contratos de los servicios son supuestos [VALIDAR con TI · V35].

En la prueba del sistema, estos mismos simulados hacen las veces del ambiente de
pruebas de cada proveedor. Cuando ese ambiente exista, se cambian las fixtures
marcadas «ambiente de pruebas» sin tocar las pruebas.
"""
import pytest

from simulados import (FECHA_HORA, CentralesSimuladas, ProveedorCorreoSimulado, RelojFijo,
                       ServicioListasSimulado, ServicioValidacionSimulado)


def pytest_configure(config):
    config.addinivalue_line("markers", "humo: prueba de humo (flujo crítico)")
    config.addinivalue_line("markers", "regresion: se ejecuta en cada cambio")
    config.addinivalue_line("markers", "hueco: ningún requerimiento decide la salida esperada; ver el registro de la sección 7")


@pytest.fixture
def reloj():
    return RelojFijo(FECHA_HORA)


@pytest.fixture
def servicio_validacion():
    """Ambiente de pruebas del servicio de validación de identidad."""
    return ServicioValidacionSimulado()


@pytest.fixture
def servicio_listas():
    """Ambiente de pruebas del servicio de listas restrictivas."""
    return ServicioListasSimulado()


@pytest.fixture
def centrales():
    """Ambiente de pruebas de las centrales de riesgo."""
    return CentralesSimuladas()


@pytest.fixture
def proveedor_correo():
    """Ambiente de pruebas del proveedor de correo."""
    return ProveedorCorreoSimulado()
