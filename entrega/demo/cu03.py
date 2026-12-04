"""Demo de CU03 Evaluar solicitud: escenario principal y extensiones, a través de ControladorEvaluarSolicitud.

Uso (desde la carpeta entrega):  python demo/cu03.py
Listas, centrales, correo y reloj son simulados (solo en demo/ y en las pruebas).
Puntaje mínimo de demostración: 600 [SUPUESTO · S09] [VALIDAR con gerencia de riesgo · V14].
"""
import os
import sys
from datetime import datetime
from decimal import Decimal

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from microcreditos.clientes import Cliente  # noqa: E402
from microcreditos.evaluacion import (ConsultorCentrales, ConsultorListas, ControladorEvaluarSolicitud,  # noqa: E402
                                      Evaluacion, Notificador, RegistroSolicitudes, Solicitud)

MINIMO = 600


class ListasDemo:
    def __init__(self, enListas=False):
        self.enListas = enListas

    def consultar(self, documento):
        return self.enListas


class CentralesDemo:
    def __init__(self, puntaje=800, cae=False):
        self.puntaje, self.cae, self.consultas = puntaje, cae, 0

    def consultar(self, documento, timeout):
        self.consultas += 1
        if self.cae:
            raise TimeoutError(f"sin respuesta en {timeout} s")
        return self.puntaje


class CorreoDemo:
    def __init__(self, cae=False):
        self.cae, self.enviados = cae, []

    def enviar(self, correo, texto):
        if self.cae:
            raise ConnectionError("proveedor de correo caído")
        self.enviados.append((correo, texto))


class RelojDemo:
    def ahora(self):
        return datetime(2027, 3, 15, 10, 30, 0)


def correr(titulo, cps, listas=None, centrales=None, correo=None):
    listas, centrales, correo = listas or ListasDemo(), centrales or CentralesDemo(), correo or CorreoDemo()
    notificador = Notificador(correo)
    evaluacion = Evaluacion(ConsultorListas(listas), ConsultorCentrales(centrales), notificador, MINIMO)
    solicitudes = RegistroSolicitudes()
    cliente = Cliente("CC", "1088000002", "Luis Pérez", "3007654321", "luis@correo.co")
    solicitudes.guardar(Solicitud("S-0001", cliente, Decimal("1200000")))  # como la deja CU02
    controlador = ControladorEvaluarSolicitud(solicitudes, evaluacion, RelojDemo())

    print(f"\n=== {titulo}  [{cps}]")
    decision = controlador.evaluarSolicitud("S-0001")
    s = solicitudes.buscar("S-0001")
    print(f"  evaluarSolicitud('S-0001') → {decision} · puntaje guardado: {s.puntaje} · "
          f"consultas a centrales: {centrales.consultas}")
    if s.motivoRechazo:
        m = s.motivoRechazo
        print(f"  Motivo: regla {m.regla}, {m.fechaHora}, solo cumplimiento: {m.soloCumplimiento}")
    print(f"  Buzón de la app: {notificador.buzonApp}")
    print(f"  Correos enviados: {correo.enviados} · pendientes de reenvío: {notificador.pendientes}")


def main():
    correr("Escenario principal: aprobada", "CP61", centrales=CentralesDemo(800))
    correr("Extensión 1a: aparece en listas restrictivas (RF04, RF11, RF18)", "CP62, CP75", listas=ListasDemo(True))
    correr("Extensión 2a: centrales sin respuesta en 10 s (RF10)", "CP63, CP51", centrales=CentralesDemo(cae=True))
    correr("Extensión 2b: puntaje fuera de 0 a 1000 (RF24)", "CP64, CP53", centrales=CentralesDemo(-1))
    correr("Extensión 3a: puntaje menor que el mínimo (RF23, RF11)", "CP65, CP42", centrales=CentralesDemo(450))
    correr("Extensión 4a: correo caído (RF25)", "CP66, CP56", correo=CorreoDemo(cae=True))


if __name__ == "__main__":
    main()
