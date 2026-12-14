from pydantic import BaseModel, Field, model_validator


class DatosEstudiante(BaseModel):
    edad: int = Field(ge=14, le=70)
    nivel_estudios: int = Field(ge=1, le=3)
    horas_uso_diario: float = Field(ge=0, le=24)
    horas_extra_fin_semana: float = Field(ge=0, le=24)
    horas_sueno: float = Field(ge=0, le=24)
    calidad_sueno: int = Field(ge=1, le=5)
    uso_nocturno: bool
    comparacion_social: int = Field(ge=0, le=4)
    genero: str | None = None
    plataforma_principal: str | None = None
    tipo_dispositivo: str | None = None

    # ejemplo que aparece por defecto en Swagger
    model_config = {
        "json_schema_extra": {
            "example": {
                "edad": 21,
                "nivel_estudios": 2,
                "horas_uso_diario": 4,
                "horas_extra_fin_semana": 2,
                "horas_sueno": 6.5,
                "calidad_sueno": 3,
                "uso_nocturno": True,
                "comparacion_social": 3,
                "plataforma_principal": "TikTok"
            }
        }
    }

    @model_validator(mode="after")
    def comprobar_horas(self):
        if self.horas_sueno + self.horas_uso_diario > 24:
            raise ValueError("Las horas de sueño y las de uso del móvil no pueden sumar más de 24")
        return self


class TextoEstudiante(BaseModel):
    texto: str = Field(min_length=10, max_length=1000)
    conversation_id: str | None = None


class DatosExtraidos(BaseModel):
    edad: int | None = None
    nivel_estudios: int | None = None
    horas_uso_diario: float | None = None
    horas_extra_fin_semana: float | None = None
    horas_sueno: float | None = None
    calidad_sueno: int | None = None
    uso_nocturno: bool | None = None
    comparacion_social: int | None = None
    genero: str | None = None
    plataforma_principal: str | None = None
    tipo_dispositivo: str | None = None
