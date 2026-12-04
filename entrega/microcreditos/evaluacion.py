"""CU03 Evaluar solicitud. Diseño: Documento_Formal §4.2.B (DSD de evaluarSolicitud, DCD 4.2.B.5).

Contrato que esperan las pruebas: §4.2.B.7. CU03 es una subfunción que invoca CU02, no un actor desde
una pantalla [SUPUESTO · S08] [VALIDAR con el docente · V13, V36].
"""
from .clientes import Reloj  # noqa: F401  (el mismo Reloj de CU01; DCD 4.2.B.5)

EN_EVALUACION = "En evaluación"
APROBADA = "Aprobada"
RECHAZADA = "Rechazada"
EN_REVISION_MANUAL = "En revisión manual"

# Mensajes al cliente [SUPUESTO · S10]: los textos exactos los define gerencia comercial.
# Todo rechazo usa el mismo mensaje general, así nunca revela las listas (RF18).
MENSAJES = {
    APROBADA: "Su solicitud de crédito fue aprobada.",
    RECHAZADA: "Su solicitud de crédito no fue aprobada.",
    # Canal del aviso de RF10: el mismo de la decisión [SUPUESTO · S10] [VALIDAR con gerencia comercial · V24].
    EN_REVISION_MANUAL: "Su solicitud quedó en revisión; le avisaremos la decisión.",
}


class TiempoAgotado(Exception):
    """RF10: las centrales no respondieron en el tiempo máximo."""


class PuntajeFueraDeRango(Exception):
    """RF24: puntaje fuera de 0 a 1000."""


class SolicitudIncompleta(Exception):
    """RF02: el puntaje solo se obtiene para solicitudes completas."""


class ServicioListasNoDisponible(Exception):
    """El servicio de listas restrictivas no respondió [VALIDAR con cumplimiento · V20]."""


class TransicionInvalida(Exception):
    """registrarDecision sobre una solicitud que ya no está «En evaluación» [SUPUESTO · S13]."""


class MotivoRechazo:
    def __init__(self, regla, fechaHora, soloCumplimiento):
        self.regla = regla
        self.fechaHora = fechaHora
        self.soloCumplimiento = soloCumplimiento


class Solicitud:
    """Experta en su estado; Creador de MotivoRechazo (§4.2.B.3)."""

    def __init__(self, numero, cliente, monto):
        self.numero = numero
        self.solicitante = cliente
        self.monto = monto  # Decimal; CU03 solo lo transporta
        self.estado = EN_EVALUACION
        self.puntaje = None
        self.motivoRechazo = None

    def documentoCliente(self):
        if self.solicitante is None:
            raise SolicitudIncompleta(self.numero)
        return self.solicitante.numeroDocumento

    def registrarDecision(self, decision, fechaHora, regla=None, puntaje=None):
        # Solo se decide una solicitud «En evaluación» [SUPUESTO · S13] [VALIDAR con gerencia de riesgo · V19, V22].
        if self.estado != EN_EVALUACION:
            raise TransicionInvalida(f"{self.numero}: {self.estado} → {decision}")
        self.estado = decision
        self.puntaje = puntaje
        if decision == RECHAZADA:  # RF11: motivo con fecha, hora y regla
            # RF18: el motivo por listas (RF04) es solo para cumplimiento.
            # Si el motivo por puntaje también es reservado está abierto [VALIDAR con cumplimiento · V23].
            self.motivoRechazo = MotivoRechazo(regla, fechaHora, soloCumplimiento=(regla == "RF04"))


class ConsultorListas:
    """Adaptador del servicio de listas restrictivas [SUPUESTO · S05] [VALIDAR con TI · V35]."""

    def __init__(self, servicio):
        self.servicio = servicio

    def consultar(self, documento):
        try:
            return self.servicio.consultar(documento)
        except (TimeoutError, ConnectionError) as error:
            raise ServicioListasNoDisponible() from error


class ConsultorCentrales:
    """Adaptador de las centrales de riesgo [SUPUESTO · S05] [VALIDAR con TI · V35]."""

    def __init__(self, central, tiempoMaximoSegundos=10):  # 10 s de RF10 [VALIDAR con TI · V17]
        self.central = central
        self.tiempoMaximoSegundos = tiempoMaximoSegundos

    def consultar(self, documento):
        try:
            puntaje = self.central.consultar(documento, timeout=self.tiempoMaximoSegundos)
        except TimeoutError as error:
            raise TiempoAgotado() from error
        if not 0 <= puntaje <= 1000:  # RF02 / RF24 [VALIDAR con gerencia de riesgo · V15]
            raise PuntajeFueraDeRango(puntaje)
        return puntaje


class Notificador:
    """Buzón de la app y correo (RF03). Si el correo falla, queda pendiente (RF25).
    Plazo y reintentos del reenvío [VALIDAR con gerencia comercial · V16].
    Cliente sin correo: hueco [VALIDAR con gerencia comercial · V21]."""

    def __init__(self, proveedorCorreo):
        self.proveedorCorreo = proveedorCorreo
        self.buzonApp = []
        self.pendientes = []

    def notificarDecision(self, numeroSolicitud, cliente, mensaje):
        self.buzonApp.append((numeroSolicitud, mensaje))
        try:
            self.proveedorCorreo.enviar(cliente.correo, mensaje)
        except (ConnectionError, TimeoutError):
            self.pendientes.append(numeroSolicitud)


class Evaluacion:
    """Experta en la decisión (§4.2.B.3). Se arma al iniciar la aplicación [SUPUESTO · S14]."""

    def __init__(self, consultorListas, consultorCentrales, notificador, puntajeMinimo):
        self.consultorListas = consultorListas
        self.consultorCentrales = consultorCentrales
        self.notificador = notificador
        # Sin valor del negocio: lo fija gerencia de riesgo [VALIDAR con gerencia de riesgo · V14].
        self.puntajeMinimo = puntajeMinimo

    def evaluar(self, solicitud, fechaHora):
        documento = solicitud.documentoCliente()  # SolicitudIncompleta antes de consultar nada
        # Si el servicio de listas no responde, ServicioListasNoDisponible se propaga y la solicitud
        # sigue «En evaluación»: nunca se aprueba sin consultar (RF04). El resto [VALIDAR con cumplimiento · V20].
        enListas = self.consultorListas.consultar(documento)
        respondieron, puntaje = True, None
        if not enListas:  # extensión 1a: quien está en listas no se consulta en las centrales
            try:
                puntaje = self.consultorCentrales.consultar(documento)
            except (TiempoAgotado, PuntajeFueraDeRango):  # 2a (RF10) y 2b (RF24): no se decide con puntaje
                respondieron = False
        decision = self.decidir(enListas, respondieron, puntaje, self.puntajeMinimo)
        regla = "RF04" if enListas else ("RF23" if decision == RECHAZADA else None)
        solicitud.registrarDecision(decision, fechaHora, regla, puntaje)
        self.notificador.notificarDecision(solicitud.numero, solicitud.solicitante, MENSAJES[decision])
        return decision

    def decidir(self, enListas, respondieron, puntaje, minimo):
        if enListas:  # RF04; prioridad sobre RF10 [VALIDAR con cumplimiento · V18]
            return RECHAZADA
        if not respondieron:  # RF10 y RF24
            return EN_REVISION_MANUAL
        if puntaje >= minimo:  # RF23 «igual o mayor» [VALIDAR con gerencia de riesgo · V14]
            return APROBADA
        return RECHAZADA


class RegistroSolicitudes:
    """Alta cohesión: solo guarda y busca solicitudes."""

    def __init__(self):
        self._registradas = {}

    def guardar(self, solicitud):
        self._registradas[solicitud.numero] = solicitud

    def buscar(self, numeroSolicitud):
        return self._registradas.get(numeroSolicitud)


class ControladorEvaluarSolicitud:
    """Controlador de caso de uso de CU03 (§4.2.B.2). Sin datos del dominio."""

    def __init__(self, solicitudes, evaluacion, reloj):
        self.solicitudes = solicitudes
        self.evaluacion = evaluacion
        self.reloj = reloj

    def evaluarSolicitud(self, numeroSolicitud):
        solicitud = self.solicitudes.buscar(numeroSolicitud)
        decision = self.evaluacion.evaluar(solicitud, self.reloj.ahora())
        self.solicitudes.guardar(solicitud)
        return decision
