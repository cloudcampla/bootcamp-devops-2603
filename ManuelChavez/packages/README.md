# packages — Utilidades HTTP

Paquete `utils` con una función para clasificar códigos de respuesta HTTP, y un script `main.py` que la prueba.

## Estructura

```
packages/
├── main.py
└── utils/
    ├── __init__.py
    └── red.py
```

## Función `es_exitoso`

```python
# utils/red.py
def es_exitoso(codigo: int) -> bool:
    """Devuelve True si el código HTTP indica éxito (2xx o 3xx)."""
    return 200 <= codigo < 400
```

## Correr el script

```bash
python3 main.py
```

**Salida esperada:**

```
200 OK
301 OK
404 FALLA
503 FALLA
```

Los códigos 2xx y 3xx se consideran exitosos; 4xx y 5xx son fallos.
