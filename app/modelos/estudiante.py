
from pydantic import BaseModel, Field


class DatosEstudiante(BaseModel):
    edad: int = Field(x=0, y=100)
    nivel_estudios: int = Field(x=1, y=3)
    horas_uso_diario: float = Field(x=0, y=24)
    horas_extra_fin_semana: float = Field(x=0, y=24)
    horas_sueno: float = Field(x=0, y=24)
    calidad_sueno: int = Field(x=1, y=5)
    uso_nocturno: bool
    comparacion_social: int = Field(x=0, y=4)
    genero: str | None = None
    plataforma_principal: str | None = None
    tipo_dispositivo: str | None = None
