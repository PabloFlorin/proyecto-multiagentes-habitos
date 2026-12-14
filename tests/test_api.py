import pathlib
from fastapi.testclient import TestClient
from app.main import app
from app.agentes.coordinador import Coordinador
from app.modelos.estudiante import DatosEstudiante, DatosExtraidos

cliente = TestClient(app)

perfil = {
    "edad": 21, "nivel_estudios": 2, "horas_uso_diario": 2,
    "horas_extra_fin_semana": 1, "horas_sueno": 8, "calidad_sueno": 4,
    "uso_nocturno": False, "comparacion_social": 1
}


def sin_base_de_datos(monkeypatch):
    # asi los tests no dependen de que Postgres este levantado
    def fallo(tema=None):
        raise Exception("sin base de datos")
    monkeypatch.setattr("app.agentes.investigador.obtener_informacion", fallo)
    monkeypatch.setattr("app.agentes.investigador.ruta_cache", pathlib.Path("no_existe.json"))


def analizar(**cambios):
    return Coordinador().analizar(DatosEstudiante(**dict(perfil, **cambios)))


def llm_falso(monkeypatch, resultado):
    monkeypatch.setattr("app.main.extraer_datos", lambda texto: resultado)


def test_validacion_rechaza_sueno_imposible():
    try:
        DatosEstudiante(**dict(perfil, horas_sueno=30))
        assert False
    except ValueError:
        pass


def test_validacion_rechaza_suma_mayor_de_24():
    try:
        DatosEstudiante(**dict(perfil, horas_sueno=20, horas_uso_diario=10))
        assert False
    except ValueError:
        pass


def test_via_rapida_con_poco_sueno(monkeypatch):
    sin_base_de_datos(monkeypatch)
    r = analizar(horas_sueno=4.5)
    assert r["ruta"] == "rapida"
    assert r["referencias"] == []
    assert r["reglas_activadas"][0]["id"] == "R1"


def test_via_completa_con_varios_factores(monkeypatch):
    sin_base_de_datos(monkeypatch)
    r = analizar(horas_sueno=6, uso_nocturno=True, horas_uso_diario=5)
    assert r["ruta"] == "completa"
    assert r["origen_referencias"] == "cache local"
    assert len(r["simulaciones"]) >= 3


def test_perfil_sin_riesgo(monkeypatch):
    sin_base_de_datos(monkeypatch)
    assert analizar()["ruta"] == "sin_riesgo"


def test_texto_no_relevante(monkeypatch):
    llm_falso(monkeypatch, {"relevante": False, "motivo": "saludo"})
    r = cliente.post("/estudiantes/analizar-texto", json={"texto": "Buenos dias, que buen dia"}).json()
    assert r["estado"] == "no_relevante"
    assert "nota_estimada" not in r


def test_faltan_datos(monkeypatch):
    datos = DatosExtraidos(edad=21, nivel_estudios=2, horas_sueno=5)
    llm_falso(monkeypatch, {"relevante": True, "datos": datos, "valores_interpretados": []})
    r = cliente.post("/estudiantes/analizar-texto", json={"texto": "Tengo 21 anos y duermo 5 horas"}).json()
    assert r["estado"] == "faltan_datos"
    assert "horas_uso_diario" in r["campos_pendientes"]
    assert r["mensaje"].startswith("Faltan datos")


def test_datos_completos(monkeypatch):
    sin_base_de_datos(monkeypatch)
    datos = DatosExtraidos(**perfil)
    llm_falso(monkeypatch, {"relevante": True, "datos": datos, "valores_interpretados": []})
    r = cliente.post("/estudiantes/analizar-texto", json={"texto": "texto con todos los datos"}).json()
    assert r["estado"] == "completado"
    assert r["resultado"]["ruta"] == "sin_riesgo"


def test_extractor_descarta_valores_fuera_de_rango():
    from app.llm.extractor import limpiar_datos
    datos = limpiar_datos({"edad": 1, "horas_sueno": 30, "calidad_sueno": 4})
    assert datos["edad"] is None
    assert datos["horas_sueno"] is None
    assert datos["calidad_sueno"] == 4
