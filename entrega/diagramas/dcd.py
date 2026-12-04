"""Genera cada DCD en dos formatos desde una sola especificación:
- {CU}_DCD.drawio con la notación del curso: controlador sin atributos, roles en cursiva,
  dependencias punteadas con flecha abierta, multiplicidades fuera de la clase y sin signos
  de visibilidad.
- {CU}_DCD.mmd (Mermaid), del que se renderizan el .png y el .svg.
Uso: python dcd.py
"""
import html

# clase: (columna, fila_y, atributos, operaciones)
CU01 = {
    "clases": {
        "ControladorRegistrarCliente": (0, 40, [], [
            "registrarDatos(tipoDocumento, numeroDocumento, nombre, celular, correo): RespuestaRegistro",
            "autorizarDatos(acepta): RespuestaRegistro"]),
        "RespuestaRegistro": (0, 330, ["resultado", "mensaje"], []),
        "RegistroClientes": (1, 40, [], [
            "existe(numeroDocumento): bool", "guardar(cliente)",
            "buscar(numeroDocumento): Cliente", "cantidad(): int"]),
        "Reloj": (1, 330, [], ["ahora(): datetime"]),
        "Cliente": (2, 40, ["tipoDocumento", "numeroDocumento", "nombre", "celular", "correo", "estado"], [
            "autorizarTratamiento(fechaHora)", "validarIdentidad(validador): str", "tieneAutorizacion(): bool"]),
        "ValidadorIdentidad": (2, 420, [], ["validar(tipoDocumento, numeroDocumento, nombre): str"]),
        "AutorizacionDatos": (3, 40, ["fechaHora"], []),
    },
    # (origen, destino, rol, multiplicidad) ; rol None = dependencia
    "relaciones": [
        ("ControladorRegistrarCliente", "RegistroClientes", "clientes", "1"),
        ("ControladorRegistrarCliente", "ValidadorIdentidad", "validador", "1"),
        ("ControladorRegistrarCliente", "Reloj", "reloj", "1"),
        ("ControladorRegistrarCliente", "Cliente", "clienteEnRegistro", "0..1"),
        ("RegistroClientes", "Cliente", "registrados", "0..*"),
        ("Cliente", "AutorizacionDatos", "autorizacion", "0..1"),
        ("Cliente", "ValidadorIdentidad", None, None),
        ("ControladorRegistrarCliente", "RespuestaRegistro", None, None),
    ],
}

CU03 = {
    "clases": {
        "ControladorEvaluarSolicitud": (0, 40, [], ["evaluarSolicitud(numeroSolicitud): str"]),
        "Reloj": (0, 250, [], ["ahora(): datetime"]),
        "RegistroSolicitudes": (0, 420, [], ["buscar(numeroSolicitud): Solicitud", "guardar(solicitud)"]),
        "Evaluacion": (1, 40, ["puntajeMinimo"], [
            "evaluar(solicitud, fechaHora): str",
            "decidir(enListas, respondieron, puntaje, minimo): str"]),
        "ConsultorListas": (1, 300, [], ["consultar(documento): bool"]),
        "ConsultorCentrales": (1, 460, ["tiempoMaximoSegundos"], ["consultar(documento): int"]),
        "Notificador": (1, 640, ["buzonApp", "pendientes"], ["notificarDecision(numeroSolicitud, cliente, mensaje)"]),
        "Solicitud": (2, 40, ["numero", "monto", "estado", "puntaje"], [
            "documentoCliente(): str", "registrarDecision(decision, fechaHora, regla, puntaje)"]),
        "MotivoRechazo": (3, 40, ["regla", "fechaHora", "soloCumplimiento"], []),
        "Cliente": (2, 330, ["numeroDocumento", "correo"], []),
    },
    "relaciones": [
        ("ControladorEvaluarSolicitud", "RegistroSolicitudes", "solicitudes", "1"),
        ("ControladorEvaluarSolicitud", "Evaluacion", "evaluacion", "1"),
        ("ControladorEvaluarSolicitud", "Reloj", "reloj", "1"),
        ("RegistroSolicitudes", "Solicitud", "registradas", "0..*"),
        ("Evaluacion", "ConsultorListas", "consultorListas", "1"),
        ("Evaluacion", "ConsultorCentrales", "consultorCentrales", "1"),
        ("Evaluacion", "Notificador", "notificador", "1"),
        ("Solicitud", "Cliente", "solicitante", "1"),
        ("Solicitud", "MotivoRechazo", "motivoRechazo", "0..1"),
        ("Evaluacion", "Solicitud", None, None),
        ("Notificador", "Cliente", None, None),
    ],
}

CLASE = ("swimlane;fontStyle=1;align=center;verticalAlign=top;childLayout=stackLayout;horizontal=1;"
         "startSize=26;horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=0;"
         "marginBottom=0;html=1;fillColor=#EEF4FF;strokeColor=#9DB8F2;fontSize=13;")
CONTROL = CLASE.replace("#EEF4FF", "#FEF3C7").replace("#9DB8F2", "#E8C36A")
FILA = ("text;strokeColor=none;fillColor=none;align=left;verticalAlign=top;spacingLeft=4;spacingRight=4;"
        "overflow=hidden;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;html=1;fontSize=12;")
SEP = "line;strokeWidth=1;fillColor=none;align=left;verticalAlign=middle;spacingTop=-1;spacingLeft=3;spacingRight=3;rotatable=0;labelPosition=right;points=[];portConstraint=eastwest;"
ASOC = "endArrow=open;endSize=12;html=1;edgeStyle=orthogonalEdgeStyle;rounded=0;strokeColor=#5A626E;"
DEP = ASOC + "dashed=1;"
ETQ = "edgeLabel;resizable=0;html=1;fontSize=12;"
ANCHO, COL = 330, 400


def drawio(spec):
    out = ['<mxfile host="dcd.py"><diagram name="DCD"><mxGraphModel adaptiveColors="auto"><root>',
           '<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
    for nombre, (col, y, attrs, ops) in spec["clases"].items():
        alto = 26 + 22 * len(attrs) + 8 + 22 * len(ops)
        estilo = CONTROL if nombre.startswith("Controlador") else CLASE
        out.append(f'<mxCell id="{nombre}" value="{nombre}" style="{estilo}" vertex="1" parent="1">'
                   f'<mxGeometry x="{40 + col * COL}" y="{y}" width="{ANCHO}" height="{alto}" as="geometry"/></mxCell>')
        yy = 26
        for i, a in enumerate(attrs):
            out.append(f'<mxCell id="{nombre}_a{i}" value="{html.escape(a)}" style="{FILA}" vertex="1" parent="{nombre}">'
                       f'<mxGeometry y="{yy}" width="{ANCHO}" height="22" as="geometry"/></mxCell>')
            yy += 22
        out.append(f'<mxCell id="{nombre}_sep" style="{SEP}" vertex="1" parent="{nombre}">'
                   f'<mxGeometry y="{yy}" width="{ANCHO}" height="8" as="geometry"/></mxCell>')
        yy += 8
        for i, o in enumerate(ops):
            out.append(f'<mxCell id="{nombre}_o{i}" value="{html.escape(o)}" style="{FILA}" vertex="1" parent="{nombre}">'
                       f'<mxGeometry y="{yy}" width="{ANCHO}" height="22" as="geometry"/></mxCell>')
            yy += 22
    for i, (a, b, rol, mult) in enumerate(spec["relaciones"]):
        eid = f"r{i}"
        out.append(f'<mxCell id="{eid}" value="" style="{ASOC if rol else DEP}" edge="1" parent="1" source="{a}" target="{b}">'
                   f'<mxGeometry relative="1" as="geometry"/></mxCell>')
        if rol:
            out.append(f'<mxCell id="{eid}_rol" value="&lt;i&gt;{rol}&lt;/i&gt;" style="{ETQ}align=right;verticalAlign=bottom;" '
                       f'vertex="1" connectable="0" parent="{eid}"><mxGeometry x="0.6" relative="1" as="geometry">'
                       f'<mxPoint x="-6" y="-6" as="offset"/></mxGeometry></mxCell>')
            out.append(f'<mxCell id="{eid}_mult" value="{mult}" style="{ETQ}align=right;verticalAlign=top;" '
                       f'vertex="1" connectable="0" parent="{eid}"><mxGeometry x="0.9" relative="1" as="geometry">'
                       f'<mxPoint x="-6" y="6" as="offset"/></mxGeometry></mxCell>')
    out.append("</root></mxGraphModel></diagram></mxfile>")
    return "\n".join(out)


def mermaid(spec):
    out = ["classDiagram", "  direction LR"]
    for nombre, (_, _, attrs, ops) in spec["clases"].items():
        out.append(f"  class {nombre} {{")
        out += [f"    {a}" for a in attrs]
        for o in ops:
            firma, _, ret = o.partition("): ")
            out.append(f"    {firma})" + (f" {ret}" if ret else "") if ret else f"    {o}")
        out.append("  }")
    for a, b, rol, mult in spec["relaciones"]:
        out.append(f'  {a} --> "{mult}" {b} : {rol}' if rol else f"  {a} ..> {b}")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    for cu, spec in (("CU01", CU01), ("CU03", CU03)):
        open(f"{cu}_DCD.drawio", "w", encoding="utf-8").write(drawio(spec))
        open(f"{cu}_DCD.mmd", "w", encoding="utf-8").write(mermaid(spec))
        print("generado", cu)
