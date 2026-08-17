from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# 1. Inicializamos la app
app = FastAPI()

# 2. Permitimos que Vue (frontend) hable con FastAPI (backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. Endpoint que recibe el nombre y responde con JSON
@app.get("/api/saludo/{nombre}")
def saludar(nombre: str):
    return {"mensaje": f"¡Hola {nombre}! Saludo procesado desde FastAPI."}