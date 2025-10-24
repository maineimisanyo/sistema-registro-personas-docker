# Sistema de Registro de Personas

Este proyecto es una aplicación en Python que permite registrar, modificar, eliminar y consultar personas en una base de datos PostgreSQL para aprender sobre bases de datos, modelos y conexión con Python.

## Requisitos

- Python 3.8 o superior
- PostgreSQL instalado y corriendo
- Acceso a un usuario de PostgreSQL con permisos para crear bases y tablas

## Instalación

### 1. Clona el repositorio
```bash
git clone https://github.com/tu_usuario/sistema-registro-personas.git
cd sistema-registro-personas
```

### 2. Crea y activa un entorno virtual
```bash
python3 -m venv venv
source venv/bin/activate
```

**Nota:** Si `source` no funciona, prueba cambiandolo por un '.':
```bash
. venv/bin/activate
```

### 3. Instala las dependencias
```bash
pip install -r requirements.txt
```

## Configuración de la Base de datos

### 1. Asegúrate que PostgreSQL esté corriendo
```bash
sudo service postgresql start
```

### 2. Crea el usuario y la base de datos (opcional)

Puedes hacer esto desde psql como usuario postgres:
```bash
sudo -u postgres psql
```

Luego ejecuta:
```sql
CREATE USER maineimisanyo WITH PASSWORD 'db1234';
CREATE DATABASE personas_db OWNER maineimisanyo;
```
Estos datos pueden ser modificados al gusto, solo tendrian que cambiarse en el archivo db.py, ya que deben coincidir

### 3. Configuración del usuario en el código

Este sistema usa por defecto el usuario `maineimisanyo` para conectarse a PostgreSQL.  
Si no existe en tu sistema, puedes crearlo con:

```bash
createuser -P maineimisanyo
```


### 3. Ejecuta el script de configuración
```bash
python setup_db.py
```

Este script asume que la base de datos ya se creó y se encargará de crear la tabla 'personas' si es que no existe.

## Ejecución
```bash
python main.py
```