# Taller 81 · CRUD de tareas con autenticación

Aplicación Django desarrollada a partir de las instrucciones de Taller.Ejercicio81.pptx.
Incluye registro, inicio y cierre de sesión, tareas privadas por usuario, gestión de
pendientes y completadas, prioridad, panel administrativo y estilos Bootstrap.

## 1. Ejecutar en Windows 10/11 desde cero

Instala Python 3.12 y abre la carpeta DJANG-CRUD-AUTH en Visual Studio Code.
Abre una terminal PowerShell en la carpeta donde está manage.py.

1. `py -3.12 -m venv .venv`  
   Crea un entorno virtual para el proyecto.

2. `.venv\Scripts\python.exe -m pip install -r requirements.txt`  
   Instala Django y las dependencias sin tener que activar el entorno.

3. `.venv\Scripts\python.exe manage.py migrate`  
   Crea db.sqlite3 y aplica las migraciones incluidas.

4. `.venv\Scripts\python.exe manage.py runserver`  
   Inicia la aplicación. Abre http://127.0.0.1:8000/ y elige **Crear cuenta**.
   Detén el servidor con Ctrl+C.

5. `.venv\Scripts\python.exe manage.py createsuperuser`  
   Paso opcional. Desde otra terminal, crea un administrador para revisar
   usuarios y tareas en http://127.0.0.1:8000/admin/.

Después de la primera instalación basta con volver a ejecutar el comando del paso 4.

## 2. Publicar con GitHub y Render

1. Crea un repositorio vacío en GitHub y copia su URL HTTPS.
   Dentro de DJANG-CRUD-AUTH, ejecuta los siguientes comandos. Reemplaza
   USUARIO por tu cuenta y DJANG-CRUD-AUTH por el nombre real del repositorio.

   ```powershell
   git init -b main
   git add .
   git commit -m "Implementar CRUD de tareas con autenticación en Django"
   git remote add origin https://github.com/USUARIO/DJANG-CRUD-AUTH.git
   git push -u origin main
   ```

2. En Render, crea una base **Postgres**. Elige región y plan según tu
   cuenta. Copia su **Internal Database URL** desde el panel de la base.
3. Crea un **Web Service**, conecta el repositorio y selecciona rama
   **main**, runtime **Python** y la misma región de la base. Deja vacío
   **Root Directory** si manage.py está en la raíz del repositorio.
4. Configura los siguientes valores:

   | Opción | Valor |
   | --- | --- |
   | Build Command | `bash build.sh` |
   | Start Command | `python -m gunicorn djangocrud.wsgi:application --bind 0.0.0.0:$PORT` |
   | Health Check Path | `/` |
   | Variable `PYTHON_VERSION` | `3.12.12` |
   | Variable `DATABASE_URL` | Internal Database URL de tu Postgres |
   | Variable `SECRET_KEY` | Clave aleatoria larga, guardada en Render |

   Puedes generar la clave en tu terminal local con
   `.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(64))"`.
   Pégala únicamente en la variable de Render. El servicio proporciona
   RENDER y RENDER_EXTERNAL_HOSTNAME automáticamente.

5. Despliega. Comprueba en los eventos de Render que las migraciones se
   aplicaron y abre la URL HTTPS asignada. Registra una cuenta de prueba.
   Las cuentas y tareas creadas en SQLite son independientes de las de Render.

Referencia: [Desplegar una aplicación Django en Render](https://render.com/docs/deploy-django).

## 3. Demostración y evidencias

1. Registra una primera cuenta. Crea «Preparar exposición» con descripción
   y marca Importante. Verifica que aparece en Pendientes.
2. Abre la tarea, cámbiale el título y guarda. Luego pulsa Completar.
   Verifica que aparece en Completadas con fecha y desaparece de Pendientes.
3. Copia la URL del detalle, cierra sesión y registra otra cuenta.
   Comprueba que su lista está vacía y que el detalle de la primera cuenta
   devuelve 404.
4. Vuelve a la primera cuenta y elimina la tarea desde el detalle.
   Comprueba que desaparece de Completadas. En Render, captura la URL HTTPS
   y el resultado de una prueba del CRUD.

## 4. Archivos para explicar en la defensa

- `tasks/models.py` define Task y la relación de muchas tareas a un usuario.
- `tasks/forms.py` valida el título, la descripción y la prioridad. La vista
  asigna el propietario a partir de la sesión.
- `tasks/views.py` controla el CRUD y restringe cada consulta al usuario
  autenticado. Completar guarda la fecha y las listas consultan ese campo.
- `tasks/templates/tasks/` contiene las pantallas y la plantilla base.
- `djangocrud/settings.py` selecciona SQLite local y PostgreSQL en producción.
- `build.sh` instala dependencias, reúne archivos estáticos y aplica migraciones.
