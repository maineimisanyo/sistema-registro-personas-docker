from pathlib import Path

# Carpetas base del proyecto
carpetas = [
    "models",   
    "views",
    "controllers",
    "database"
]

# Crear carpetas si no existen
for carpeta in carpetas:
    Path(carpeta).mkdir(exist_ok=True)

# Crear archivos base
Path("main.py").touch()   # Archivo principal
Path("requirements.txt").touch() # Archivo de dependencias

# Archivos dentro de cada carpeta
Path("models/persona.py").touch() # Modelo de datos
Path("views/persona_view.py").touch() # Vista de datos
Path("controllers/persona_controller.py").touch() # Controlador de datos
Path("database/db.py").touch() # Archivo de conexión a la base de datos

print("Estructura creada con éxito.")
