import requests

# La app debe estar corriendo con: flask --app hello run
# (desde la carpeta modulos)
r = requests.get("http://127.0.0.1:5000/")

print("Status:", r.status_code)
print("Respuesta:", r.text)
