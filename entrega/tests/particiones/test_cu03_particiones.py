"""CU03 Evaluar solicitud · Particiones y valores límite (CP41 a CP50).

Puntaje mínimo de prueba: 600 [SUPUESTO · S09] [VALIDAR con gerencia de riesgo · V14].
Las particiones booleanas «está en listas» y «las centrales no respondieron» ya las cubren
CP75 y CP76 (camino) sobre la misma operación: no se repiten aquí.
"""
import pytest

from simulados import CentralesSimuladas

MINIMO = 600

CASOS_UMBRAL = [
    # puntaje, decisión esperada                       (sin listas, centrales respondieron)
    (800, "Aprobada"),    # CP41 · partición «≥ mínimo», valor típico
    (450, "Rechazada"),   # CP42 · partición «< mínimo», valor típico
    (600, "Aprobada"),    # CP43 · borde: valor exacto del mínimo (RF23 «igual o mayor») [VALIDAR · V14]
    (599, "Rechazada"),   # CP44 · borde: valor anterior
]

CASOS_EXTREMOS = [
    (0, "Rechazada"),     # CP45 · extremo inferior del rango de RF02
    (1000, "Aprobada"),   # CP46 · extremo superior del rango de RF02
]


@pytest.mark.parametrize("puntaje, esperado", CASOS_UMBRAL, ids=["CP41", "CP42", "CP43", "CP44"])
def test_evaluacion_decidir_segun_puntaje_minimo(puntaje, esperado):
    """CP41 a CP44 · RF23 · Fuente: gerencia de riesgo [VALIDAR · V14]. [SUPUESTO · S09: mínimo 600]
    Sin listas y con respuesta de las centrales, la decisión depende del puntaje frente al mínimo."""
    from microcreditos.evaluacion import Evaluacion

    evaluacion = Evaluacion(None, None, None, MINIMO)

    assert evaluacion.decidir(False, True, puntaje, MINIMO) == esperado


@pytest.mark.parametrize("puntaje, esperado", CASOS_EXTREMOS, ids=["CP45", "CP46"])
def test_evaluacion_decidir_en_los_extremos_del_rango(puntaje, esperado):
    """CP45 y CP46 · RF02, RF23 · Fuente: gerente de riesgo. [SUPUESTO · S09: mínimo 600]
    Los extremos 0 y 1000 del rango de RF02 se deciden con la misma regla de RF23."""
    from microcreditos.evaluacion import Evaluacion

    evaluacion = Evaluacion(None, None, None, MINIMO)

    assert evaluacion.decidir(False, True, puntaje, MINIMO) == esperado


@pytest.mark.parametrize("puntaje", [0, 1000], ids=["CP48", "CP49"])
def test_consultorCentrales_acepta_puntajes_del_rango(puntaje):
    """CP48 y CP49 · RF02 · Fuente: gerente de riesgo.
    Los bordes del rango (0 y 1000) se entregan tal como llegan."""
    from microcreditos.evaluacion import ConsultorCentrales

    assert ConsultorCentrales(CentralesSimuladas(puntaje=puntaje)).consultar("1088000002") == puntaje


@pytest.mark.parametrize("puntaje", [-1, 1001], ids=["CP47", "CP50"])
def test_consultorCentrales_rechaza_puntajes_fuera_de_rango(puntaje):
    """CP47 y CP50 · RF24 · Fuente: CU03 extensión 2b [VALIDAR con gerencia de riesgo · V15].
    Un puntaje justo por debajo de 0 o justo por encima de 1000 no se usa: PuntajeFueraDeRango."""
    from microcreditos.evaluacion import ConsultorCentrales, PuntajeFueraDeRango

    with pytest.raises(PuntajeFueraDeRango):
        ConsultorCentrales(CentralesSimuladas(puntaje=puntaje)).consultar("1088000002")
