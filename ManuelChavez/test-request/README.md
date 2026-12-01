# test-request

Envía una petición HTTP GET a la app Flask en `../modulos` e imprime el código de estado y el cuerpo de la respuesta.

## Estructura

```
test-request/
└── solicitud.py
```

## Requisitos

El servidor Flask en `../modulos` debe estar corriendo antes de ejecutar este script. Instala sus dependencias e inícialo:

```bash
cd ../modulos
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app hello run
```

## Correr el script

Abre una segunda terminal, activa el mismo entorno virtual y ejecuta:

```bash
source ../modulos/.venv/bin/activate
python solicitud.py
```

## Salida esperada

```
Status: 200
Respuesta: <p>Hello, World!</p>
```
