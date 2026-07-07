# Inventory System - PostgreSQL

Sistema de inventario desarrollado en Python utilizando PostgreSQL como sistema de gestión de base de datos.

Este proyecto corresponde a la tercera evolución de un sistema de inventario desarrollado inicialmente con almacenamiento en archivos JSON y posteriormente migrado a MySQL.

El objetivo de esta versión es aprender PostgreSQL, comprender sus diferencias frente a MySQL y adaptar una arquitectura Backend manteniendo buenas prácticas de desarrollo.

---

# Evolución del proyecto

Este sistema forma parte de una serie de proyectos donde el mismo inventario evoluciona utilizando diferentes tecnologías:

## Versión 1 - JSON

* Persistencia mediante archivo `productos.json`.
* Programación Orientada a Objetos.
* CRUD completo.
* Sin dependencia de una base de datos externa.

## Versión 2 - MySQL

* Migración desde JSON hacia una base de datos relacional.
* Uso de `mysql-connector-python`.
* Manejo de variables de entorno con `python-dotenv`.
* Separación de responsabilidades:

  * Menú principal.
  * Lógica del inventario.
  * Conexión a base de datos.

## Versión 3 - PostgreSQL (Actual)

* Migración de MySQL a PostgreSQL.
* Uso del driver `psycopg2`.
* Implementación del mismo CRUD utilizando PostgreSQL.
* Comprensión de diferencias entre motores SQL.
* Preparación del proyecto para futuras mejoras:

  * Docker.
  * API REST.
  * Pruebas automatizadas.
  * CI/CD.
  * Despliegue en la nube.

---

# Tecnologías utilizadas

## Backend

* Python 3
* Programación Orientada a Objetos (POO)

## Base de datos

* PostgreSQL 18
* pgAdmin 4

## Librerías Python

* `psycopg2-binary`
* `python-dotenv`

---

# Arquitectura del proyecto

```
inventory-system-postgresql/

│
├── app/
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   └── db.py
│   │
│   └── products/
│       ├── __init__.py
│       └── product_manager.py
│
├── .env.example
├── .gitignore
├── database.sql
├── README.md
├── requirements.txt
└── main.py
```

---

# Funcionamiento de la arquitectura

## main.py

Responsable de:

* Mostrar el menú.
* Recibir las opciones del usuario.
* Comunicarse con `ProductManager`.

No contiene lógica relacionada con la base de datos.

---

## product_manager.py

Contiene la lógica del inventario:

* Crear productos.
* Consultar productos.
* Actualizar productos.
* Eliminar productos.

Esta capa no conoce detalles de configuración de PostgreSQL.

---

## db.py

Responsable exclusivamente de crear la conexión con PostgreSQL.

Maneja:

* Host.
* Usuario.
* Contraseña.
* Base de datos.
* Puerto.

Las credenciales se cargan mediante variables de entorno.

---

# Cambios realizados desde MySQL a PostgreSQL

La migración mantuvo la arquitectura original, pero se realizaron los siguientes cambios.

---

# 1. Cambio del driver de conexión

## Antes - MySQL

Se utilizaba:

```python
import mysql.connector
```

Conexión:

```python
mysql.connector.connect()
```

---

## Ahora - PostgreSQL

Se utiliza:

```python
import psycopg2
```

Conexión:

```python
psycopg2.connect()
```

La lógica del programa no cambió, solamente cambió el controlador utilizado para comunicarse con la base de datos.

---

# 2. Cambio de variables de entorno

## MySQL

Ejemplo:

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=password
DB_NAME=inventory
```

---

## PostgreSQL

Ejemplo:

```
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=password
DB_NAME=inventory_db
```

Se agregó el puerto porque PostgreSQL utiliza normalmente:

```
5432
```

Mientras MySQL utiliza normalmente:

```
3306
```

---

# 3. Cambio del nombre de la tabla

En MySQL la tabla utilizada era:

```sql
products
```

En PostgreSQL se creó:

```sql
productos
```

La lógica del CRUD se mantuvo igual.

---

# 4. Cambio del campo ID

En PostgreSQL se utilizó:

```sql
id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY
```

Esto reemplaza el comportamiento de auto incremento utilizado en MySQL.

El ID ahora es generado automáticamente por PostgreSQL.

Ejemplo:

```
id | codigo
------------
1  | P001
2  | P002
```

El usuario nunca debe ingresar este valor.

---

# 5. Cambio del tipo de dato estado

En MySQL se manejaba como:

```
1 = Activo
0 = Inactivo
```

En PostgreSQL se utilizó:

```sql
BOOLEAN
```

Por lo tanto Python convierte:

```
1 → True

0 → False
```

Antes de enviar la información a PostgreSQL.

---

# 6. Diferencias de SQL aprendidas

Aunque la mayoría de consultas SQL son compatibles:

## Insertar

```sql
INSERT INTO productos (...)
VALUES (...);
```

## Buscar

```sql
SELECT *
FROM productos
WHERE codigo = 'P001';
```

## Actualizar

```sql
UPDATE productos
SET stock = 20
WHERE codigo = 'P001';
```

## Eliminar

```sql
DELETE FROM productos
WHERE codigo = 'P001';
```

La estructura se mantiene igual porque ambos motores utilizan SQL estándar.

---

# CRUD implementado

## Crear productos

Permite registrar:

* Código.
* Nombre.
* Descripción.
* Categoría.
* Proveedor.
* Precio compra.
* Precio venta.
* Stock.
* Stock mínimo.
* Estado.

---

## Consultar productos

Permite:

* Listar todos los productos.
* Buscar por código.

---

## Actualizar productos

Permite modificar campos individuales:

* Código.
* Nombre.
* Descripción.
* Categoría.
* Proveedor.
* Precios.
* Stock.
* Estado.

---

## Eliminar productos

Permite eliminar registros después de una confirmación del usuario.

---

# Instalación

## 1. Clonar repositorio

```bash
git clone URL_DEL_REPOSITORIO
```

---

## 2. Crear entorno virtual

```bash
python -m venv .venv
```

Activar:

Windows:

```bash
.venv\Scripts\activate
```

---

## 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 4. Configurar variables de entorno

Crear un archivo:

```
.env
```

Con:

```
DB_HOST=localhost
DB_PORT=5432
DB_USER=postgres
DB_PASSWORD=tu_password
DB_NAME=inventory_db
```

---

## 5. Crear base de datos

Ejecutar el archivo:

```
database.sql
```

desde PostgreSQL o pgAdmin.

---

## 6. Ejecutar aplicación

```bash
python main.py
```

---

# Próximas mejoras

Este proyecto continuará evolucionando agregando:

* Docker.
* Docker Compose.
* API REST con FastAPI.
* Autenticación.
* Pruebas automatizadas.
* Integración continua con GitHub Actions.
* Despliegue en la nube.

---

# Aprendizajes obtenidos

Durante esta migración se aprendió:

* Diferencias entre MySQL y PostgreSQL.
* Instalación y configuración de PostgreSQL.
* Uso de pgAdmin.
* Creación de tablas mediante SQL.
* Manejo de usuarios y conexiones.
* Uso de `psycopg2`.
* Manejo de variables de entorno.
* Migración de una aplicación Backend entre diferentes motores de base de datos.

---

Proyecto desarrollado como parte de una ruta de aprendizaje Backend y DevOps.
