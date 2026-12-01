# modulos — App Flask

Servidor web mínimo con Flask que responde `Hello, World!` en la raíz.

## Estructura

```
modulos/
├── hello.py
└── requirements.txt
```

## Requisitos

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Correr el servidor

```bash
flask --app hello run
```

Abre `http://127.0.0.1:5000/` en el navegador.

## Dependencias principales

| Paquete    | Versión |
|------------|---------|
| Flask      | 3.1.3   |
| Werkzeug   | 3.1.9   |
| Jinja2     | 3.1.6   |
