"""Chequeo estático (AST) de tests/ contra el Documento. Uso: python trazabilidad/chequeo_ast.py

Reglas:
  A. Toda función test_ tiene un assert o un pytest.raises, o está omitida con
     pytest.mark.skip(reason="...[VALIDAR con X...") (hueco, regla 7).
  B. Cada CP automatizable del Documento aparece en exactamente una función test_
     (primera parte del docstring o ids de parametrize). Ningún CP de tests/ falta en el Documento.
  C. Ninguna llamada a datetime.now/today/utcnow ni import de time, random o red.
  D. Docstring: primera línea «CPnn · requerimiento · Fuente: ...».
  E. Nombre test_<clase>_<comportamiento> con <clase> del DCD (4.1.B.6 y 4.2.B.6).
  F. Sin literales float (el dinero va en Decimal).
Sale con código 1 si hay hallazgos.
"""
import ast
import glob
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC = os.path.join(BASE, "Documento_Formal.md")
TIPOS_DOC = ("Rendimiento", "Usuario", "Versión")  # quedan en el Documento, sin pytest
CLASES_DCD = {"cliente", "autorizacionDatos", "registroClientes", "validadorIdentidad", "reloj",
              "respuestaRegistro", "controladorRegistrarCliente", "solicitud", "motivoRechazo",
              "evaluacion", "consultorListas", "consultorCentrales", "notificador",
              "registroSolicitudes", "controladorEvaluarSolicitud"}
PROHIBIDOS_IMPORT = {"time", "random", "socket", "requests", "urllib", "http", "httpx"}
PROHIBIDOS_LLAMADA = {"now", "today", "utcnow"}


def cps_documento():
    cps = {}
    for linea in open(DOC, encoding="utf-8"):
        m = re.match(r"\| (CP\d{2}) \|", linea)
        if m:
            cps.setdefault(m.group(1), linea.rstrip(" |\n").split("|")[-1].strip())
    return {cp for cp, tipo in cps.items() if not tipo.startswith(TIPOS_DOC)}, set(cps)


def cps_de_funcion(fn):
    ids = set()
    doc = ast.get_docstring(fn) or ""
    cabeza = doc.splitlines()[0].split("·")[0] if doc else ""
    rango = re.match(r"(CP\d{2}) a (CP\d{2})", cabeza)
    if rango:
        a, b = (int(x[2:]) for x in rango.groups())
        ids |= {f"CP{n:02d}" for n in range(a, b + 1)}
    else:
        ids |= set(re.findall(r"CP\d{2}", cabeza))
    for dec in fn.decorator_list:
        for kw in getattr(dec, "keywords", []):
            if kw.arg == "ids" and isinstance(kw.value, (ast.List, ast.Tuple)):
                ids |= {e.value for e in kw.value.elts if isinstance(e, ast.Constant)}
    return ids


def skip_validar(fn):
    for dec in fn.decorator_list:
        if isinstance(dec, ast.Call) and ast.unparse(dec.func).endswith("mark.skip"):
            for kw in dec.keywords:
                if kw.arg == "reason" and "[VALIDAR con" in str(getattr(kw.value, "value", "")):
                    return True
    return False


def tiene_oraculo(fn):
    for n in ast.walk(fn):
        if isinstance(n, ast.Assert):
            return True
        if isinstance(n, ast.Call) and ast.unparse(n.func).endswith("pytest.raises"):
            return True
    return False


def main():
    automatizables, todos = cps_documento()
    hallazgos, donde = [], {}
    rutas = sorted(glob.glob(os.path.join(BASE, "tests", "**", "*.py"), recursive=True))
    for ruta in rutas:
        rel = os.path.relpath(ruta, BASE)
        arbol = ast.parse(open(ruta, encoding="utf-8").read())
        for n in ast.walk(arbol):
            if isinstance(n, (ast.Import, ast.ImportFrom)):
                mods = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or ""]
                for m in mods:
                    if m.split(".")[0] in PROHIBIDOS_IMPORT:
                        hallazgos.append(f"C {rel}:{n.lineno} importa {m}")
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in PROHIBIDOS_LLAMADA:
                hallazgos.append(f"C {rel}:{n.lineno} llama {ast.unparse(n.func)}()")
            if isinstance(n, ast.Constant) and isinstance(n.value, float):
                hallazgos.append(f"F {rel}:{n.lineno} literal float {n.value}")
        for fn in [n for n in ast.walk(arbol) if isinstance(n, ast.FunctionDef) and n.name.startswith("test_")]:
            lugar = f"{rel}::{fn.name}"
            if not (tiene_oraculo(fn) or skip_validar(fn)):
                hallazgos.append(f"A {lugar}: sin assert/pytest.raises ni skip [VALIDAR]")
            doc = ast.get_docstring(fn) or ""
            primera = doc.splitlines()[0] if doc else ""
            if not (re.match(r"CP\d{2}", primera) and primera.count("·") >= 2 and "Fuente" in primera):
                hallazgos.append(f"D {lugar}: docstring sin «CP · requerimiento · Fuente»")
            if fn.name.split("_")[1] not in CLASES_DCD:
                hallazgos.append(f"E {lugar}: «{fn.name.split('_')[1]}» no es una clase del DCD")
            for cp in cps_de_funcion(fn):
                donde.setdefault(cp, []).append(lugar)
    for cp in sorted(automatizables):
        n = len(donde.get(cp, []))
        if n != 1:
            hallazgos.append(f"B {cp} aparece en {n} funciones: {donde.get(cp, [])}")
    for cp in sorted(set(donde) - todos):
        hallazgos.append(f"B {cp} está en tests/ y no en el Documento")
    for cp in sorted(set(donde) & (todos - automatizables)):
        hallazgos.append(f"B {cp} es de rendimiento/usuario/versión y tiene prueba pytest")
    funcs = sum(len(v) for v in donde.values())
    print(f"Archivos: {len(rutas)} · CP automatizables en el Documento: {len(automatizables)} · "
          f"CP con prueba: {len(donde)} · pares CP-función: {funcs}")
    print("\n".join(hallazgos) if hallazgos else "Sin hallazgos (reglas A a F).")
    return 1 if hallazgos else 0


if __name__ == "__main__":
    sys.exit(main())
