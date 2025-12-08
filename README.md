# Proyecto Final -- Django

Aplicación web desarrollada en Python utilizando el framework Django.\
Incluye sistema de usuarios, manejo de perfiles, creación y
administración de páginas estilo blog, búsqueda, CRUD completo y
mensajería entre usuarios.

## Tecnologías utilizadas

-   Python 3\
-   Django\
-   HTML / CSS\
-   Bootstrap (opcional si se usa)
-   CKEditor para texto enriquecido

## Estructura principal del proyecto

-   **accounts/** -- Registro, login, logout, perfiles y edición de
    perfiles\
-   **pages/** -- Modelo principal tipo blog (Page), CRUD completo,
    vista About\
-   **instrumentos/** -- Sección de productos con búsquedas y
    comparaciones\
-   **clientes/** -- Administración básica de clientes\
-   **messenger/** -- Sistema de mensajería entre usuarios\
-   **tienda_instrumentos/** -- Configuración principal del proyecto

## Requisitos previos

-   Python 3.10+\
-   pip\
-   virtualenv (recomendado)

## Instalación y ejecución

### 1. Clonar el repositorio

``` bash
git clone <URL-del-repo>
cd <carpeta-del-proyecto>
```

### 2. Crear y activar entorno virtual

``` bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
# .venv\Scripts\activate  # Windows
```

### 3. Instalar dependencias

``` bash
pip install -r requirements.txt
```

### 4. Aplicar migraciones

``` bash
python manage.py migrate
```

### 5. Cargar datos iniciales (About Me)

``` bash
python manage.py loaddata pages/fixtures/initial_pages.json
```

### 6. Crear superusuario (opcional)

``` bash
python manage.py createsuperuser
```

### 7. Ejecutar el servidor

``` bash
python manage.py runserver
```

## Funcionalidades principales

### Sistema de usuarios

-   Registro con username, email y password\
-   Login y logout\
-   Perfiles con avatar, biografía, cumpleaños y links\
-   Edición del perfil y cambio de contraseña

### Sección Pages (blog)

-   Listado de páginas\
-   Detalle\
-   Crear, editar y borrar páginas\
-   Vista About accesible desde el navbar\
-   Editor CKEditor\
-   Imágenes por página\
-   Mensaje cuando no existan páginas

### App Messenger

-   Envío y recepción de mensajes\
-   Bandeja\
-   Crear nuevo mensaje

## Importante

Este proyecto **no incluye la base de datos (`db.sqlite3`)** ni archivos
multimedia.\
Asegurarse de incluir en `.gitignore`:

    db.sqlite3
    __pycache__/
    media/

## Autor

Proyecto final desarrollado por **Javier Peirone** Curso Python --
Coderhouse
