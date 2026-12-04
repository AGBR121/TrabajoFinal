"""Comprueba la trazabilidad del Documento_Formal.md contra diagramas y pruebas.

Uso (desde la carpeta entrega/):
    python trazabilidad/verificar.py            # imprime hallazgos o «sin hallazgos»
    python trazabilidad/verificar.py --generar  # además escribe matriz.md y matriz.csv

Reglas:
 a) sin IDs duplicados ni saltos (requerimientos nuevos, CP y registro V/S); CP en orden de aparición
 b) cada RF/RNF del catálogo aparece en un paso de caso de uso y en al menos un CP
 c) cada CP cita requerimientos que existen; las pruebas pytest coinciden con el Documento
 d) cada operación de un DSD está en el DCD y en la tabla de colaboradores
 e) cada mensaje de las tablas está en su diagrama y al revés; DCD igual en tabla, .mmd y .drawio
 f) ningún [VALIDAR] sin responsable
"""
import csv
import glob
import html
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC = os.path.join(BASE, "Documento_Formal.md")
DIAG = os.path.join(BASE, "diagramas")
REQ = re.compile(r"\b(RNF\d{2}|RF\d{2}|RP\d{2})\b")
CPID = re.compile(r"\bCP(\d{2})\b")
hallazgos = []


def tablas(texto):
    """Devuelve (figura_previa, cabecera, filas) por cada tabla markdown."""
    out, figura, actual = [], None, None
    for linea in texto.splitlines():
        m = re.search(r"(?:Figura|Archivo) `diagramas/([\w]+)\.png`", linea)
        if m:
            figura = m.group(1)
        if linea.startswith("|"):
            celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
            if actual is None:
                actual = (figura, celdas, [])
            elif not set("".join(celdas)) <= set(":- "):
                actual[2].append(celdas)
        elif actual is not None:
            out.append(actual)
            actual = None
    if actual:
        out.append(actual)
    return out


def consecutivos(ids, prefijo, desde=1):
    nums = sorted(int(i[len(prefijo):]) for i in ids)
    esperado = list(range(desde, desde + len(nums)))
    if nums != esperado:
        hallazgos.append(f"(a) {prefijo}: hay saltos o duplicados: {nums}")


def main(generar):
    texto = open(DOC, encoding="utf-8").read()
    ts = tablas(texto)

    # ---- catálogo
    catalogo = {}
    for _, cab, filas in ts:
        if cab[:2] == ["ID", "Enunciado"]:
            for f in filas:
                if f[0] in catalogo:
                    hallazgos.append(f"(a) {f[0]} repetido en el catálogo")
                catalogo[f[0]] = f
    nuevos_rf = [i for i in catalogo if i.startswith("RF") and int(i[2:]) >= 22]
    consecutivos(nuevos_rf, "RF", 22)
    consecutivos([i for i in catalogo if i.startswith("RNF") and int(i[3:]) >= 10], "RNF", 10)

    # ---- casos de prueba definidos (tablas cuya primera columna es CP)
    cps, orden = {}, []
    for _, cab, filas in ts:
        if cab[0] == "CP":
            col_origen = cab.index("Origen")
            col_tipo = cab.index("Tipo")
            for f in filas:
                if f[0] in cps:
                    hallazgos.append(f"(a) {f[0]} definido dos veces")
                cps[f[0]] = {"origen": set(REQ.findall(f[col_origen])), "tipo": f[col_tipo], "texto": f[col_origen]}
                orden.append(int(f[0][2:]))
    consecutivos(cps, "CP")
    if orden != sorted(orden):
        hallazgos.append(f"(a) los CP no aparecen en orden en el Documento: {orden}")

    # ---- (c) cada CP cita requerimientos existentes
    for cp, d in cps.items():
        if not d["origen"] and "CU0" not in d["texto"]:
            hallazgos.append(f"(c) {cp} no cita requerimiento ni caso de uso")
        for r in d["origen"] - set(catalogo):
            hallazgos.append(f"(c) {cp} cita {r}, que no está en el catálogo")

    # ---- matriz (tablas «Requerimiento | Paso de …»)
    matriz = {}
    for _, cab, filas in ts:
        if cab[0] == "Requerimiento" and cab[1].startswith("Paso de"):
            cu = cab[1].replace("Paso de ", "")
            for f in filas:
                matriz.setdefault(f[0], []).append({"cu": cu, "paso": f[1], "diseno": f[2], "diagrama": f[3],
                                                    "cps": sorted(set(re.findall(r"CP\d{2}", f[4])))})
    # ---- (b)
    for rid in catalogo:
        filas = matriz.get(rid)
        if not filas:
            hallazgos.append(f"(b) {rid} no está en la matriz")
            continue
        cps_rid = {c for f in filas for c in f["cps"]}
        if not cps_rid:
            hallazgos.append(f"(b) {rid} no tiene casos de prueba")
        for c in cps_rid:
            if c not in cps:
                hallazgos.append(f"(b) la matriz cita {c} para {rid}, pero ese CP no está definido")
            elif rid not in cps[c]["origen"]:
                hallazgos.append(f"(b) la matriz pone {c} en {rid}, pero el origen de {c} no cita {rid}")
        sin_matriz = {c for c, d in cps.items() if rid in d["origen"]} - cps_rid
        for c in sorted(sin_matriz):
            hallazgos.append(f"(b) {c} cita {rid} pero no aparece en su fila de la matriz")

    # ---- (c) pruebas pytest frente al Documento
    en_tests = {}
    for ruta in glob.glob(os.path.join(BASE, "tests", "*", "test_*.py")):
        fuente = open(ruta, encoding="utf-8").read()
        for doc in re.findall(r'"""(CP\d{2}.*?)"""', fuente, re.S):
            primera = doc.splitlines()[0]
            ids = re.findall(r"CP\d{2}", primera.split("·")[0])
            rango = re.match(r"(CP\d{2}) (?:a|y) (CP\d{2})", primera)
            if rango:
                a, b = (int(x[2:]) for x in rango.groups())
                ids = [f"CP{n:02d}" for n in range(a, b + 1)] if " a " in primera.split("·")[0] else ids
            reqs = set(REQ.findall(primera.split("·")[1] if "·" in primera else ""))
            for i in ids:
                en_tests.setdefault(i, set()).update(reqs)
    tipos_doc = ("Rendimiento", "Usuario", "Versión")
    for cp, d in cps.items():
        ejecutable = not d["tipo"].startswith(tipos_doc)
        if ejecutable and cp not in en_tests:
            hallazgos.append(f"(c) {cp} ({d['tipo']}) no tiene prueba en tests/")
        if cp in en_tests and en_tests[cp] != d["origen"]:
            hallazgos.append(f"(c) {cp}: la prueba cita {sorted(en_tests[cp])} y el Documento {sorted(d['origen'])}")
    for cp in set(en_tests) - set(cps):
        hallazgos.append(f"(c) {cp} está en tests/ pero no en el Documento")

    # ---- (d) y (e) diagramas
    dcd_ops = {}
    for ruta in glob.glob(os.path.join(DIAG, "*_DCD.drawio")):
        cu = os.path.basename(ruta)[:4]
        xml = html.unescape(open(ruta, encoding="utf-8").read())
        clases = set(re.findall(r'value="([A-Z]\w+)" style="swimlane', xml))
        ops = set(re.findall(r'value="(\w+)\([^"]*\)', xml))
        mmd = open(ruta.replace(".drawio", ".mmd"), encoding="utf-8").read()
        if clases != set(re.findall(r"class (\w+) \{", mmd)):
            hallazgos.append(f"(e) {cu}: las clases del DCD .drawio y .mmd no coinciden")
        if ops != set(re.findall(r"^\s+(\w+)\(", mmd, re.M)):
            hallazgos.append(f"(e) {cu}: las operaciones del DCD .drawio y .mmd no coinciden")
        dcd_ops[cu] = (clases, ops)
    for fig, cab, filas in ts:
        if cab[:3] == ["Clase", "Atributos", "Operaciones"] and fig:
            cu = fig[:4]
            clases_doc = {f[0].split(" ")[0] for f in filas}
            ops_doc = set(re.findall(r"(\w+)\(", " ".join(f[2] for f in filas)))
            if clases_doc != dcd_ops[cu][0]:
                hallazgos.append(f"(e) {cu}: clases de la tabla ≠ DCD: {sorted(clases_doc ^ dcd_ops[cu][0])}")
            if ops_doc != dcd_ops[cu][1]:
                hallazgos.append(f"(e) {cu}: operaciones de la tabla ≠ DCD: {sorted(ops_doc ^ dcd_ops[cu][1])}")
        if cab[:4] == ["N.º", "Mensaje", "Emisor", "Receptor"] and fig:
            mmd = open(os.path.join(DIAG, fig + ".mmd"), encoding="utf-8").read()
            en_mmd = set(re.findall(r":\s*((?:P\d|\d[\d.]*|2a|2b|3a|4a|4b|1a|inicio)): (.+)$", mmd, re.M))
            en_tabla = {(f[0], f[1]) for f in filas}
            for n, m in en_tabla - en_mmd:
                hallazgos.append(f"(e) {fig}: el mensaje «{n}: {m}» de la tabla no está en el diagrama")
            numerados = {(n, m) for n, m in en_mmd if re.match(r"^\d", n) or fig.endswith("DSS")}
            for n, m in numerados - en_tabla:
                hallazgos.append(f"(e) {fig}: el mensaje «{n}: {m}» del diagrama no está en la tabla")
            if "_DSD_" in fig:
                op = re.search(r"\b1: (\w+)\(", mmd).group(1)
                if op not in dcd_ops[fig[:4]][1]:
                    hallazgos.append(f"(d) {fig}: la operación {op} no está en el DCD")
                colab = [f for _, c, fs in ts if c[:2] == ["Operación del sistema", "Controlador"] for f in fs]
                if op not in {f[0] for f in colab}:
                    hallazgos.append(f"(d) {fig}: la operación {op} no está en la tabla de colaboradores")
    for ruta in glob.glob(os.path.join(DIAG, "*_DS[SD]*.mmd")):
        fig = os.path.basename(ruta)[:-4]
        if fig not in {t[0] for t in ts if t[1][:2] == ["N.º", "Mensaje"]}:
            hallazgos.append(f"(e) {fig} no tiene tabla de mensajes en el Documento")
        if not os.path.exists(ruta[:-4] + ".drawio") or not os.path.exists(ruta[:-4] + ".png"):
            hallazgos.append(f"(e) {fig}: falta el .drawio o el .png")

    # ---- (f) [VALIDAR] con responsable
    registro = {f[0]: f for _, cab, fs in ts if cab[:3] == ["ID", "Qué falta", "Con quién"] for f in fs}
    consecutivos(registro, "V")
    supuestos = {f[0] for _, cab, fs in ts if cab[:2] == ["ID", "Supuesto"] for f in fs}
    consecutivos(supuestos, "S")
    textos = [texto] + [open(p, encoding="utf-8").read() for p in glob.glob(os.path.join(BASE, "tests", "**", "*.py"), recursive=True)]
    usados_v = set()
    for t in textos:
        t = re.sub(r"```.*?```", "", t, flags=re.S)  # los prompts citados no son marcas
        t = re.sub(r"`[^`\n]*`", "", t)          # las menciones entre comillas invertidas no son marcas
        for marca in re.findall(r"\[VALIDAR[^\]]*\]", t):
            vs = re.findall(r"V\d{2}", marca)
            usados_v.update(vs)
            if " con " not in marca and not any(v in registro and registro[v][2] for v in vs):
                hallazgos.append(f"(f) marca sin responsable: {marca}")
            for v in vs:
                if v not in registro:
                    hallazgos.append(f"(f) {v} citado en {marca} no está en el registro")
    for v in sorted(set(registro) - usados_v):
        hallazgos.append(f"(f) {v} está en el registro pero ningún [VALIDAR] lo cita")

    if generar:
        escribir_matriz(catalogo, matriz, cps)
    print("\n".join(hallazgos) if hallazgos else "sin hallazgos")
    return 1 if hallazgos else 0


def escribir_matriz(catalogo, matriz, cps):
    tipos = ["Unidad", "Partición", "Límite", "Lineamiento", "Componente", "Sistema", "Camino", "Rendimiento", "Usuario", "Versión"]
    filas = []
    for rid in catalogo:
        for f in matriz.get(rid, []):
            filas.append([rid, f["cu"], f["paso"], f["diseno"], f["diagrama"], ", ".join(f["cps"])])
    with open(os.path.join(BASE, "trazabilidad", "matriz.csv"), "w", newline="", encoding="utf-8") as g:
        w = csv.writer(g)
        w.writerow(["Requerimiento", "Caso de uso", "Paso", "Diseño", "Diagrama", "Casos de prueba"])
        w.writerows(filas)
    lineas = ["# Matriz de trazabilidad (generada por verificar.py --generar)", "",
              "| Requerimiento | CU | Paso | Diseño | Diagrama | Casos de prueba |",
              "| :-- | :-- | :--- | :--- | :--- | :--- |"]
    lineas += ["| " + " | ".join(f) + " |" for f in filas]
    lineas += ["", "## Matriz de comprobación (cuántos CP de cada tipo cubren cada requerimiento)", "",
               "Columnas: Uni. unidad · Par. partición · Lím. límite · Lin. lineamiento · Com. componente · "
               "Sis. sistema · Cam. camino · Ren. rendimiento · Usu. usuario · Ver. versión · Hue. huecos.", "",
               "| Req. | " + " | ".join(t[:3] + "." for t in tipos) + " | Hue. |", "| :-- |" + " :-: |" * (len(tipos) + 1)]
    for rid in catalogo:
        propios = [d for d in cps.values() if rid in d["origen"]]
        cuenta = [sum(1 for d in propios if d["tipo"].startswith(t)) for t in tipos]
        huecos = sum(1 for d in propios if "hueco" in d["tipo"])
        lineas.append(f"| {rid} | " + " | ".join(str(c) for c in cuenta) + f" | {huecos} |")
    open(os.path.join(BASE, "trazabilidad", "matriz.md"), "w", encoding="utf-8").write("\n".join(lineas) + "\n")


if __name__ == "__main__":
    sys.exit(main("--generar" in sys.argv))
