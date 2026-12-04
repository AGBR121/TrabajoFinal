"""Mutantes manuales dirigidos (complementan mutmut, que no muta constantes de módulo).

Uso (desde la carpeta entrega):  python evidencia/mutantes_manuales.py
Cada mutante cambia una sola cosa en una copia temporal de microcreditos/ y corre las pruebas del CU.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MUTANTES = {
    "CU01": ("clientes.py", [
        ("Invertir condición: no acepta → acepta", "if not acepta:", "if acepta:"),
        ("Quitar validación RNF02 en validarIdentidad", "if not self.tieneAutorizacion():", "if False:"),
        ("Mala comprensión: todo lo que no sea NO_VALIDADA valida", 'if respuesta == "VALIDADA"', 'if respuesta != "NO_VALIDADA"'),
        ("Quitar verificación RF22 en registrarDatos", "if self.clientes.existe(numeroDocumento):", "if False:"),
        ("Cambiar literal de estado [S12]", 'PENDIENTE = "Pendiente de validación"', 'PENDIENTE = "Pendiente"'),
        ("No descartar el cliente en registro", "        self.clienteEnRegistro = None  # en todos", "        pass  # en todos"),
    ]),
    "CU03": ("evaluacion.py", [
        ("Cambiar >= por > en el mínimo (RF23)", "if puntaje >= minimo:", "if puntaje > minimo:"),
        ("Cambiar <= por < en el borde inferior (RF02)", "if not 0 <= puntaje <= 1000:", "if not 0 < puntaje <= 1000:"),
        ("Invertir condición: consultar centrales solo si está en listas", "if not enListas:  # extensión 1a", "if enListas:  # extensión 1a"),
        ("Quitar validación de rango (RF24)", "if not 0 <= puntaje <= 1000:", "if False:"),
        ("Mensaje de rechazo que revela las listas (RF18)", '"Su solicitud de crédito no fue aprobada."',
         '"Su solicitud no fue aprobada por aparecer en listas restrictivas."'),
        ("Motivo reservado para la regla equivocada (RF18)", 'soloCumplimiento=(regla == "RF04")', 'soloCumplimiento=(regla == "RF23")'),
    ]),
}
# «Alterar un redondeo» no aplica: CU01 y CU03 no redondean dinero (Documento §9.4, fila 6).


def correr(cu, archivo, original, nuevo):
    with tempfile.TemporaryDirectory() as tmp:
        for d in ("microcreditos", "tests"):
            shutil.copytree(os.path.join(BASE, d), os.path.join(tmp, d))
        shutil.copy(os.path.join(BASE, "pytest.ini"), tmp)
        ruta = os.path.join(tmp, "microcreditos", archivo)
        fuente = open(ruta, encoding="utf-8").read()
        assert fuente.count(original) == 1, f"el texto a mutar no es único: {original}"
        open(ruta, "w", encoding="utf-8").write(fuente.replace(original, nuevo))
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-rf",
                            *sorted(__import__("glob").glob(f"tests/*/test_{cu.lower()}_*.py", root_dir=tmp))],
                           cwd=tmp, capture_output=True, text=True)
        fallidas = re.findall(r"FAILED (\S+)", r.stdout)
        return fallidas


def main():
    for cu, (archivo, lista) in MUTANTES.items():
        print(f"\n== {cu} ({archivo})")
        for nombre, original, nuevo in lista:
            fallidas = correr(cu, archivo, original, nuevo)
            estado = f"MUERTO por {len(fallidas)} prueba(s)" if fallidas else "SOBREVIVE"
            print(f"- {nombre}: {estado}")
            for f in fallidas:
                print(f"    {f.split('::', 1)[1]}")


if __name__ == "__main__":
    main()
