# Hansoku
(NOTA: Aun en construccion)
Cascaron de APIS con CRUD de usuarios para partir de este codigo.

# Pasos para instalar el Sistema

# Instaladores
| Nombre                   | Instalador                                           |
|:-------------------------|:-----------------------------------------------------|
| `Compilador`             | Python3                                              |
| `IDE de programación`    | tmux , vim , Sublime Text , Atom                     |
| `FrameWorks`             | [FastAPI](https://fastapi.tiangolo.com/"FastAPI")    |
| `Motor de base de datos` | Sqlite3 , PostgreSQL , MySQL                         |

##### Paso 01: Erradicar Windows de tu vida.

Despues de haber cumplido con el paso 01, podemos pasar al paso 02.

##### Paso 02: Clonar el proyecto.

Linux:

```bash

git clone https://github.com/kayrosama/hansoku.git
cd hansoku
apt-get install -f -y python3-pip python3-venv
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt

```

##### Paso 03: ...

En el archivo model debes encontrar estas variables y comentarlas.

```bash

```

##### Paso 04: ...

Debe eliminar la base de datos creada [db.sqlite3], el archivo [users/migrations/00*.py] y posteriormente ejecutar la nueva migracion.

```bash
rm ./static/bdd/db.sqlite3

```

##### Paso 05: ...

Mientras esta aun este desarrollando el proyecto se debe crear un super usuario con credenciales faciles de recordar.  Se muestra sugerencia para crear el super usuario de aplicacion.

```bash
username: admin
email: master@kmkz.io
password: adm123

```

##### Paso 06: ...


------------

#  ありがとう

***KSM, 2024.***

