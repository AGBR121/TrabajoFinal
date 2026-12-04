"""Simulados de los servicios EXTERNOS y del reloj (ver conftest.py).

Los contratos de los servicios son supuestos [SUPUESTO · S05] [VALIDAR con TI · V35]."""
from datetime import datetime


class ServicioValidacionSimulado:
    """Servicio de validación de identidad (externo). Responde un código o no responde."""

    def __init__(self, respuesta="VALIDADA", falla=False):
        self.respuesta = respuesta
        self.falla = falla
        self.llamadas = []

    def consultar(self, tipoDocumento, numeroDocumento, nombre):
        self.llamadas.append((tipoDocumento, numeroDocumento, nombre))
        if self.falla:
            raise TimeoutError("el servicio de validación no responde")
        return self.respuesta


class ServicioListasSimulado:
    """Servicio de listas restrictivas (externo)."""

    def __init__(self, enListas=False, falla=False):
        self.enListas = enListas
        self.falla = falla
        self.llamadas = []

    def consultar(self, documento):
        self.llamadas.append(documento)
        if self.falla:
            raise TimeoutError("el servicio de listas no responde")
        return self.enListas


class CentralesSimuladas:
    """Centrales de riesgo (externas): devuelven un puntaje o no responden a tiempo."""

    def __init__(self, puntaje=800, falla=False):
        self.puntaje = puntaje
        self.falla = falla
        self.llamadas = []

    def consultar(self, documento, timeout):
        self.llamadas.append((documento, timeout))
        if self.falla:
            raise TimeoutError("las centrales no respondieron a tiempo")
        return self.puntaje


class ProveedorCorreoSimulado:
    """Proveedor de correo (externo)."""

    def __init__(self, falla=False):
        self.falla = falla
        self.enviados = []

    def enviar(self, correo, texto):
        if self.falla:
            raise ConnectionError("el proveedor de correo no está disponible")
        self.enviados.append((correo, texto))


class RelojFijo:
    """La hora entra desde fuera: ninguna prueba depende del reloj de la máquina."""

    def __init__(self, fechaHora):
        self.fechaHora = fechaHora

    def ahora(self):
        return self.fechaHora


FECHA_HORA = datetime(2027, 3, 15, 10, 30, 0)
