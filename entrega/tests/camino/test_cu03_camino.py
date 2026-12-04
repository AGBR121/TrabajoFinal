"""CU03 Evaluar solicitud · Prueba del camino de Evaluacion.decidir (CP75 y CP76).

V(G) = 4 (sección 4.2.C.7). Los caminos C3 y C4 ya los recorren CP41 y CP42 (particiones)
sobre la misma operación y al mismo nivel; no se duplican. Mínimo de prueba: 600 [SUPUESTO · S09].
"""
MINIMO = 600


def test_evaluacion_decidir_camino_C1_en_listas():
    """CP75 · RF04 · Fuente: Documento_Formal §4.2.C.7 · Camino C1: nodos 1-2-8. Está en listas; centrales respondieron 800. [SUPUESTO: pseudocódigo de diseño, §4.2.C.7]"""
    from microcreditos.evaluacion import Evaluacion

    assert Evaluacion(None, None, None, MINIMO).decidir(True, True, 800, MINIMO) == "Rechazada"


def test_evaluacion_decidir_camino_C2_centrales_sin_respuesta():
    """CP76 · RF10 · Fuente: Documento_Formal §4.2.C.7 · Camino C2: nodos 1-3-4-8. No está en listas; centrales sin respuesta. [SUPUESTO: pseudocódigo de diseño, §4.2.C.7]"""
    from microcreditos.evaluacion import Evaluacion

    assert Evaluacion(None, None, None, MINIMO).decidir(False, False, None, MINIMO) == "En revisión manual"
