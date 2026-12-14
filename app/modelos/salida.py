from pydantic import BaseModel


class Regla(BaseModel):
    id: str
    si: str
    entonces: str


class Simulacion(BaseModel):
    cambio: str
    nota_nueva: float
    diferencia: float


class RespuestaAnalisis(BaseModel):
    ruta: str
    motivo_ruta: str
    nota_estimada: float
    origen_referencias: str | None = None
    referencias: list[dict] = []
    reglas_activadas: list[Regla]
    simulaciones: list[Simulacion]
    mensaje: str
