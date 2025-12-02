📌 Proyecto Final – Sistemas Distribuidos

Laura Vanessa Hernandez Garcia   Cod: 160004630

Jose Danie Barreto Aguilera      Cod: 160004622

Generación Distribuida de Números Primos con Microservicios, Redis y Celery

Este proyecto implementa un sistema distribuido compuesto por microservicios independientes, una cola de tareas, un worker y una base de datos, cumpliendo con todos los requisitos definidos en el enunciado del proyecto final.

El objetivo es generar números primos grandes (n dígitos) usando un modelo distribuido donde:

Un microservicio crea solicitudes

Un worker toma las tareas desde Redis

Los números generados se almacenan en una base de datos SQLite

Otros microservicios permiten consultar el estado y los resultados
///////////////////////////////////////////////////////////////////
🏗️ Arquitectura General

El sistema está formado por:

Microservicio NEW → Crea solicitudes de generación

Microservicio STATUS → Consulta cuántos primos se han generado

Microservicio RESULT → Devuelve los números primos generados

Redis → Actúa como cola de tareas

Celery Worker → Procesa las solicitudes y genera los primos

SQLite → Base de datos donde se almacenan los primos

Cada componente corre como proceso independiente, logrando una arquitectura distribuida.
///////////////////////////////////////////////////////
📁 Estructura del Proyecto

primos-distribuidos/

│

├── services/

│   ├── new_service.py

│   ├── status_service.py

│   └── result_service.py

│

├── worker/

│   └── tasks.py

│

├── db/

│   └── init_db.py

│

├── requirements.txt

└── README.md

//////////////////////////////////////////////////
🔧 Tecnologías utilizadas

Python 3.12

FastAPI (microservicios)

Redis (cola de tareas)

Celery (procesamiento distribuido)

SQLite (almacenamiento)

Uvicorn (servidor ASGI)

////////////////////////////////////////////////////////////////////

🚀 Cómo Ejecutar el Proyecto
1. Instalar dependencias
pip install -r requirements.txt

2. Inicializar la base de datos
python db/init_db.py

3. Iniciar Redis

En Windows:

Abrir redis-server.exe del zip redis, primero extraer la carpeta llamada redis
(Mantenerlo siempre encendido)

4. Iniciar los microservicios

En diferentes terminales:

New service (puerto 8000):

uvicorn services.new_service:app --reload --port 8000


Status service (puerto 8001):

uvicorn services.status_service:app --reload --port 8001


Result service (puerto 8002):

uvicorn services.result_service:app --reload --port 8002

5. Iniciar el worker Celery

Para Windows es obligatorio usar --pool=solo:

celery -A worker.tasks.celery_app worker --loglevel=info --pool=solo

///////////////////////////////////////////////////////////////////////////
🧪 Cómo Probar el Sistema
1. Crear una solicitud
En otra terminal se agrega: 
(Invoke-WebRequest -Uri "http://localhost:8000/new" -Method POST -Headers @{ "Content-Type" = "application/json" } -Body '{"quantity":3,"digits":5}').Content


Ejemplo de respuesta:

{"request_id":"req_f37f209a"}

2. Consultar el estado
curl "http://localhost:8001/status/req_f37f209a"

3. Consultar los resultados
curl "http://localhost:8002/result/req_f37f209a"

//////////////////////////////////////////////////////

🔒 Garantía de Primalidad

El worker implementa una versión determinista del algoritmo Miller-Rabin, suficiente para asegurar primalidad en números de hasta 12 dígitos o más, cumpliendo el requerimiento del proyecto.
