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
Path("main.py").touch()
Path("requirements.txt").touch()

# Archivos dentro de cada carpeta
Path("models/persona.py").touch()
Path("views/persona_view.py").touch()
Path("controllers/persona_controller.py").touch()
Path("database/db.py").touch()

print("Estructura creada con éxito.")
