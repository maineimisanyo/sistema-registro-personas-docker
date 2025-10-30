# Sistema de Registro de Personas (Dockerizado)

Este proyecto es una aplicación en Python que permite registrar, modificar, eliminar y consultar personas en una base de datos PostgreSQL. Está dockerizado para facilitar su despliegue, portabilidad y aprendizaje sobre arquitectura Modelo-Vista-Controlador (MVC), conexión a bases de datos y contenedores.

## Requisitos

- Docker instalado
- Docker Compose instalado
- Acceso al terminal o consola

## Instalación y ejecucion con Docker

### 1. Clona el repositorio
```bash
git clone https://github.com/maineimisanyo/sistema-registro-personas-docker.git
cd registro_personas_docker
```

### 2. Crea el archivo .env
Este archivo define las variables de entorno para la base de datos:
```Env
POSTGRES_DB=personas_db
POSTGRES_USER=maineimisanyo
POSTGRES_PASSWORD=db1234
```


### 3. Revisa o crea los siguientes archivos
-Dockerfile

```Dockerfile
FROM python:3.11

WORKDIR /app

COPY . /app/

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "setup_db.py", "main.py"]

```

-docker-compose.yml
Orquesta los servicios de la app y la base de datos:

```Yaml
services:
  db:
    image: postgres:15
    environment:
      - POSTGRES_DB=${POSTGRES_DB}
      - POSTGRES_USER=${POSTGRES_USER}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  app:
    build: .
    depends_on:
      - db
    environment:
      - POSTGRES_DB=${POSTGRES_DB}
      - POSTGRES_USER=${POSTGRES_USER}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD}
    volumes:
      - .:/app
    command: python setup_db.py && python main.py

volumes:
  pgdata:

```

### 4. Construye y ejecuta los contenedores
```bash
sudo docker-compose up --build
```
Esto compila la imagen de tu app, levanta la base de datos, crea la tabla personas si no existe, y lanza el sistema

### Interaccion con el sistema

Tu app usa input() para recibir opciones desde consola. Para interactuar con ella:

```bash
sudo docker-compose run app python main.py
```

### Apagar el sistema

```bash
docker-compose down
```

Detiene y elimina los contenedores 
Los datos se conservan gracias al volumen 'pgdata'

***Notas adicionales***
Si el puerto 5432 está ocupado, puedes cambiarlo en docker-compose.yml a "5433:5432" y actualizar tu código si accedes desde fuera del contenedor.

El script setup_db.py se ejecuta automáticamente al iniciar el contenedor de la app. Puedes modificarlo para agregar más tablas o datos iniciales.