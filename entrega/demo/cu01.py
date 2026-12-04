"""Demo de CU01 Registrar cliente: escenario principal y extensiones, a través de ControladorRegistrarCliente.

Uso (desde la carpeta entrega):  python demo/cu01.py
El servicio de validación de identidad y el reloj son simulados (solo en demo/ y en las pruebas).
"""
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from microcreditos.clientes import ControladorRegistrarCliente, RegistroClientes, ValidadorIdentidad  # noqa: E402


class ServicioValidacionDemo:
    """Simulado del servicio externo de validación de identidad [SUPUESTO · S05] [VALIDAR con TI · V35]."""

    def __init__(self, respuesta="VALIDADA", cae=False):
        self.respuesta, self.cae, self.consultas = respuesta, cae, 0

    def consultar(self, tipoDocumento, numeroDocumento, nombre):
        self.consultas += 1
        if self.cae:
            raise TimeoutError("sin respuesta")
        return self.respuesta


class RelojDemo:
    def ahora(self):
        return datetime(2027, 3, 15, 10, 30, 0)


ANA = ("CC", "1088000001", "Ana Gómez", "3001234567", "ana@correo.co")


def armar(servicio, clientes=None):
    clientes = clientes if clientes is not None else RegistroClientes()
    return ControladorRegistrarCliente(clientes, ValidadorIdentidad(servicio), RelojDemo()), clientes


def escenario(titulo, cps):
    print(f"\n=== {titulo}  [{cps}]")


def mostrar(paso, respuesta):
    print(f"  {paso:<28} → {respuesta.resultado}: {respuesta.mensaje}")


def main():
    escenario("Escenario principal: registro completo", "CP18, CP33")
    servicio = ServicioValidacionDemo()
    controlador, clientes = armar(servicio)
    mostrar("registrarDatos(Ana)", controlador.registrarDatos(*ANA))
    mostrar("autorizarDatos(True)", controlador.autorizarDatos(True))
    cliente = clientes.buscar("1088000001")
    print(f"  Estado: {cliente.estado} · autorización: {cliente.autorizacion.fechaHora} · "
          f"consultas al servicio: {servicio.consultas}")

    escenario("Extensión 2a: documento ya registrado (RF22)", "CP19")
    mostrar("registrarDatos(mismo doc.)", controlador.registrarDatos("CC", "1088000001", "Otra Persona",
                                                                     "3009999999", "otra@correo.co"))
    print(f"  Clientes guardados: {clientes.cantidad()} · consultas al servicio: {servicio.consultas}")

    escenario("Extensión 3a: el cliente no autoriza (RNF02)", "CP20, CP29")
    servicio = ServicioValidacionDemo()
    controlador, clientes = armar(servicio)
    controlador.registrarDatos(*ANA)
    mostrar("autorizarDatos(False)", controlador.autorizarDatos(False))
    print(f"  Clientes guardados: {clientes.cantidad()} · consultas al servicio: {servicio.consultas}")

    escenario("Extensión 4a: identidad no validada (RF01)", "CP21, CP31")
    controlador, clientes = armar(ServicioValidacionDemo(respuesta="NO_VALIDADA"))
    controlador.registrarDatos(*ANA)
    mostrar("autorizarDatos(True)", controlador.autorizarDatos(True))
    print(f"  ¿Existe 1088000001? {clientes.existe('1088000001')}")

    escenario("Extensión 4b: el servicio no responde (RF01) · mensaje [VALIDAR · V05]", "CP22, CP30")
    controlador, clientes = armar(ServicioValidacionDemo(cae=True))
    controlador.registrarDatos(*ANA)
    mostrar("autorizarDatos(True)", controlador.autorizarDatos(True))
    print(f"  ¿Existe 1088000001? {clientes.existe('1088000001')}")


if __name__ == "__main__":
    main()
