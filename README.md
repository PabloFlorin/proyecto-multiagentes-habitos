### Configuración inicial (solo la primera vez)

1. Crea un archivo `.env` en la raíz del proyecto con las credenciales de la base de datos:
   ```env
   DB_HOST=localhost
   DB_PORT=5432
   DB_NAME=postgres
   DB_USER=postgres
   DB_PASSWORD=1234
   ```

2. Crea el entorno virtual e instala las dependencias de Python en PowerShell:
   ```powershell
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

### Arrancar el modelo de lenguaje local (Ollama)

Abre la aplicación Ollama en el equipo (si no la abres desde el icono de escritorio, puedes lanzar `ollama serve`) y verifica que el modelo está descargado en PowerShell:
```powershell
ollama pull llama3.2:3b
ollama list
```

### Levantar la base de datos PostgreSQL en Docker

Con Docker Desktop abierto, crea e inicia el contenedor de PostgreSQL:

#### Primera vez (crea y arranca el contenedor) en PowerShell:
```powershell
docker run -p 5432:5432 --name postgres-habitos -e POSTGRES_PASSWORD=1234 -d postgres
```

#### Siguientes veces (cuando el contenedor ya está creado):
```powershell
docker start postgres-habitos
```

#### Comprobar que está activo:
```powershell
docker ps
```

### Arrancar la API (FastAPI + Uvicorn)

Desde la carpeta raíz del proyecto, activa el entorno virtual y levanta el servidor desde PowerShell:
```powershell
venv\Scripts\activate
uvicorn app.main:app 
```

### Probar el sistema y apagar servicios

#### Interfaz interactiva (Swagger UI):
Abre en el navegador `[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)` y prueba el endpoint `POST /estudiantes/analizar-texto`.

#### Apagar al terminar:
Pulsa `Ctrl + C` en la terminal de Uvicorn para detener la API y ejecuta:
```powershell
docker stop postgres-habitos
```