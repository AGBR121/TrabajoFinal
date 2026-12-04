"""CU01 Registrar cliente. Diseño: Documento_Formal §4.1.B (DSD de registrarDatos y autorizarDatos, DCD 4.1.B.6).

Contrato que esperan las pruebas: §4.1.B.7.
"""
from datetime import datetime

# Estados del cliente [SUPUESTO · S12]: el curso no los define.
PENDIENTE = "Pendiente de validación"
VALIDADA = "Identidad validada"
NO_VALIDADA = "Identidad no validada"


class ValidacionSinAutorizacion(Exception):
    """RNF02: no se tratan datos personales sin autorización."""


class ServicioNoDisponible(Exception):
    """El servicio de validación de identidad no respondió (CU01 extensión 4b)."""


class DocumentoDuplicado(Exception):
    """RF22: ya hay un cliente con ese número de documento."""


class SinRegistroEnCurso(Exception):
    """autorizarDatos sin un registrarDatos previo (garantías mínimas de CU01)."""


class AutorizacionDatos:
    """Autorización de tratamiento de datos con su fecha y hora (RNF02)."""

    def __init__(self, fechaHora):
        self.fechaHora = fechaHora


class Cliente:
    """Experto en sus datos y su autorización (§4.1.B.3)."""

    def __init__(self, tipoDocumento, numeroDocumento, nombre, celular, correo):
        # Datos del registro [SUPUESTO · S02] [VALIDAR con cumplimiento · V03].
        # El correo puede ser nulo mientras no se decida si es obligatorio [SUPUESTO · S03] [VALIDAR · V08].
        self.tipoDocumento = tipoDocumento
        self.numeroDocumento = numeroDocumento
        self.nombre = nombre
        self.celular = celular
        self.correo = correo
        self.estado = PENDIENTE
        self.autorizacion = None

    def autorizarTratamiento(self, fechaHora):
        self.autorizacion = AutorizacionDatos(fechaHora)  # Creador: Cliente contiene la autorización

    def tieneAutorizacion(self):
        return self.autorizacion is not None

    def validarIdentidad(self, validador):
        # RNF02: la autorización va antes de la validación [SUPUESTO · S04].
        if not self.tieneAutorizacion():
            raise ValidacionSinAutorizacion()
        # ServicioNoDisponible se propaga sin cambiar el estado.
        resultado = validador.validar(self.tipoDocumento, self.numeroDocumento, self.nombre)
        self.estado = VALIDADA if resultado == "VALIDADA" else NO_VALIDADA
        return resultado


class RegistroClientes:
    """Alta cohesión: solo guarda y busca clientes.
    La unicidad es por número de documento [VALIDAR con cumplimiento · V06: ¿número o tipo y número?]."""

    def __init__(self):
        self._registrados = {}

    def existe(self, numeroDocumento):
        return numeroDocumento in self._registrados

    def guardar(self, cliente):
        if self.existe(cliente.numeroDocumento):
            raise DocumentoDuplicado(cliente.numeroDocumento)
        self._registrados[cliente.numeroDocumento] = cliente

    def buscar(self, numeroDocumento):
        return self._registrados.get(numeroDocumento)

    def cantidad(self):
        return len(self._registrados)


class ValidadorIdentidad:
    """Adaptador del servicio externo de validación (Bajo acoplamiento).
    Contrato del servicio supuesto [SUPUESTO · S05] [VALIDAR con TI · V35]."""

    def __init__(self, servicio):
        self.servicio = servicio

    def validar(self, tipoDocumento, numeroDocumento, nombre):
        try:
            respuesta = self.servicio.consultar(tipoDocumento, numeroDocumento, nombre)
        except (TimeoutError, ConnectionError) as error:
            raise ServicioNoDisponible() from error
        # Una respuesta distinta de VALIDADA cuenta como no validada [SUPUESTO · S07].
        return "VALIDADA" if respuesta == "VALIDADA" else "NO_VALIDADA"


class Reloj:
    """La hora entra desde fuera (Bajo acoplamiento). En las pruebas y la demo se reemplaza por un reloj fijo."""

    def ahora(self):
        return datetime.now()


class RespuestaRegistro:
    def __init__(self, resultado, mensaje):
        self.resultado = resultado
        self.mensaje = mensaje


class ControladorRegistrarCliente:
    """Controlador de caso de uso de CU01 (§4.1.B.2). No guarda datos del dominio: solo roles."""

    def __init__(self, clientes, validador, reloj):
        self.clientes = clientes
        self.validador = validador
        self.reloj = reloj
        self.clienteEnRegistro = None

    def registrarDatos(self, tipoDocumento, numeroDocumento, nombre, celular, correo):
        if self.clientes.existe(numeroDocumento):  # RF22, extensión 2a
            return RespuestaRegistro("YA_REGISTRADO", "Ya existe un cliente registrado con ese documento.")
        self.clienteEnRegistro = Cliente(tipoDocumento, numeroDocumento, nombre, celular, correo)
        return RespuestaRegistro("AUTORIZACION_REQUERIDA",
                                 "Autorice el tratamiento de sus datos personales (Ley 1581 de 2012).")

    def autorizarDatos(self, acepta):
        cliente = self.clienteEnRegistro
        if cliente is None:
            raise SinRegistroEnCurso()
        self.clienteEnRegistro = None  # en todos los finales se descarta el cliente en registro (§4.1.B.5)
        if not acepta:  # extensión 3a (RNF02): no se consulta el servicio
            return RespuestaRegistro("SIN_AUTORIZACION", "Sin su autorización no podemos registrarlo.")
        cliente.autorizarTratamiento(self.reloj.ahora())
        try:
            resultado = cliente.validarIdentidad(self.validador)
        except ServicioNoDisponible:
            # Extensión 4b: termina sin registrar [SUPUESTO · S06]. Mensaje y reintento [VALIDAR con cumplimiento · V05].
            return RespuestaRegistro("SERVICIO_NO_DISPONIBLE", "No pudimos completar el registro. Intente más tarde.")
        if resultado != "VALIDADA":  # extensión 4a (RF01)
            return RespuestaRegistro("IDENTIDAD_NO_VALIDADA", "No pudimos validar su identidad.")
        try:
            self.clientes.guardar(cliente)
        except DocumentoDuplicado:  # otro registro del mismo documento terminó antes (RF22)
            return RespuestaRegistro("YA_REGISTRADO", "Ya existe un cliente registrado con ese documento.")
        return RespuestaRegistro("REGISTRADO", "Quedó registrado.")
