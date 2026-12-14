# proyecto-multiagentes-habitos
Proyecto sobre los hábitos del uso del móvil en estudiantes para la asignatura de Sistemas Multiagentes, ESI.

Dado el perfil de un estudiante (uso del móvil, sueño...) estima su nota y propone cambios de hábitos con una simulación "what-if".

## Agentes
- **Coordinador** (`app/agentes/coordinador.py`): recibe los datos ya validados con Pydantic y decide la ruta:
  - `rapida`: valor extremo (dormir menos de 5 h o usar el móvil 8 h o más). No consulta fuentes.
  - `completa`: 2 o más factores de riesgo a la vez. Usa Investigador + Predictor + Asesor.
  - `sin_riesgo`: solo Predictor + Asesor.
- **Investigador**: scraping (requests + BeautifulSoup) guardado en Postgres. Si la BD falla usa `app/datos/referencias_cache.json`.
- **Predictor**: regresión lineal de scikit-learn entrenada con el dataset de Minería de Datos.
- **Asesor**: reglas IF-THEN (R1-R6) y simulación what-if con el mismo modelo.

## Endpoints (Swagger en `/docs`)
- `POST /estudiantes/analizar`: sistema multiagente completo.
- `POST /estudiantes/analizar-texto`: texto libre -> LLM (Groq) extrae los campos -> mismo sistema.
- `POST /estudiantes/predecir`: solo la nota.

## Ejecutar
```
python -m venv venv
venv\Scripts\activate          # en Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env         # y rellenar GROQ_API_KEY
uvicorn app.main:app --reload
```
Con Docker (API + Postgres): `docker compose up --build` y abrir http://localhost:8000/docs

Reentrenar el modelo (necesita `datos/CSV/tarjeta_datos_consolidada_H2.csv`): `python -m app.analisis.entrenar`

Tests: `python -m pytest`
