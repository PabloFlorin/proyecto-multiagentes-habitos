from fastapi.testclient import TestClient
from app.main import app

cliente=TestClient(app)

estudiante={
    "edad": 21, "nivel_estudios": 2, "horas_uso_diario": 2,
    "horas_extra_fin_semana": 1, "horas_sueno": 8, "calidad_sueno": 4,
    "uso_nocturno": False, "comparacion_social": 1
}


def sin_base_de_datos(monkeypatch):
    # asi los tests no dependen de que Postgres este levantado
    def fallo(tema=None):
        raise Exception("sin base de datos")
    monkeypatch.setattr("app.agentes.investigador.obtener_informacion", fallo)
    monkeypatch.setattr("app.agentes.investigador.ruta_cache", __import__("pathlib").Path("no_existe.json"))


def test_rechaza_sueno_imposible():
    datos=dict(estudiante, horas_sueno=30)
    assert cliente.post("/estudiantes/analizar", json=datos).status_code==422


def test_rechaza_valores_negativos():
    datos=dict(estudiante, horas_uso_diario=-2)
    assert cliente.post("/estudiantes/analizar", json=datos).status_code==422


def test_via_rapida_con_poco_sueno(monkeypatch):
    sin_base_de_datos(monkeypatch)
    datos=dict(estudiante, horas_sueno=4.5)
    respuesta=cliente.post("/estudiantes/analizar", json=datos).json()
    assert respuesta["ruta"]=="rapida"
    assert respuesta["referencias"]==[]   # no se ha hecho busqueda
    assert respuesta["reglas_activadas"][0]["id"]=="R1"


def test_via_completa_con_varios_factores(monkeypatch):
    sin_base_de_datos(monkeypatch)
    datos=dict(estudiante, horas_sueno=6, uso_nocturno=True, horas_uso_diario=5)
    respuesta=cliente.post("/estudiantes/analizar", json=datos).json()
    assert respuesta["ruta"]=="completa"
    assert respuesta["origen_referencias"]=="cache local"   # la BD falla y no hay cache
    assert len(respuesta["simulaciones"])>=3


def test_perfil_sin_riesgo(monkeypatch):
    sin_base_de_datos(monkeypatch)
    respuesta=cliente.post("/estudiantes/analizar", json=estudiante).json()
    assert respuesta["ruta"]=="sin_riesgo"
