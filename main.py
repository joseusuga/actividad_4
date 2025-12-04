from typing import Optional, List, Union
from fastapi import FastAPI, Query, Body
from pydantic import BaseModel

app = FastAPI(
    title="Actividad 4 — FastAPI + Pydantic (Validación y Request Body)",
    description=(
        "API de ejemplo para practicar modelos Pydantic (BaseModel), "
        "tipos Optional, List y Union; validación 422; y uso de Request Body. "
        "Prueba todo desde /docs."
    ),
    version="1.0.0",
)

# ==============================
# Modelos Pydantic
# ==============================

class Producto(BaseModel):
    nombre: str
    precio: float
    en_stock: bool
    tags: Optional[List[str]] = None


class Orden(BaseModel):
    cliente: str
    items: List[str]


class Respuesta(BaseModel):
    valor: Union[str, int]


class Perfil(BaseModel):
    usuario: str
    bio: Optional[str] = None
    intereses: Optional[List[str]] = None


class Calificacion(BaseModel):
    curso: str
    nota: float  # Envíala como string "4.5" y Pydantic la convertirá a float


class Config(BaseModel):
    modo: str = "produccion"
    version: float = 1.0


class Estricto(BaseModel):
    cantidad: int  # Si envías "abc", obtendrás 422


# ==============================
# Endpoints
# ==============================

@app.get("/", tags=["root"])
def root():
    return {"mensaje": "Bienvenido a la API de ejemplo (Actividad 4): Pydantic y Request Body."}


@app.post("/productos/", tags=["productos"])
def crear_producto(producto: Producto):
    return {
        "mensaje": "Producto creado correctamente.",
        "producto": producto,
    }


@app.get("/productos/buscar/", tags=["productos"])
def buscar_producto(
    nombre: str = Query(..., min_length=1, description="Nombre del producto a buscar"),
    categoria: Optional[str] = Query(None, description="Categoría opcional"),
):
    return {"nombre": nombre, "categoria": categoria}


@app.post("/orden/", tags=["orden"])
def crear_orden(orden: Orden):
    return {"total_items": len(orden.items), "cliente": orden.cliente}


@app.post("/respuesta/", tags=["tipos"])
def detectar_tipo(resp: Respuesta):
    tipo = "int" if isinstance(resp.valor, int) else "str"
    return {"tipo": tipo, "valor": resp.valor}


@app.post("/perfil/", tags=["perfil"])
def crear_perfil(perfil: Perfil):
    saludo = f"Hola, {perfil.usuario}!"
    return {
        "saludo": saludo,
        "bio": perfil.bio,
        "intereses": perfil.intereses,
    }


@app.post("/calificacion/", tags=["calificacion"])
def registrar_calificacion(c: Calificacion):
    # Pydantic convierte "4.5" (str) a 4.5 (float)
    return {
        "curso": c.curso,
        "nota": c.nota,
        "tipo_nota": type(c.nota).__name__,
    }


@app.post("/configuracion/", tags=["configuracion"])
def configurar(payload: Optional[Config] = Body(default=None)):
    """
    Permite enviar el body vacío para obtener valores por defecto.
    """
    cfg = payload or Config()
    return {"config": cfg}


@app.post("/validacion/estricta", tags=["validacion"])
def validacion_estricta(data: Estricto):
    return {"cantidad": data.cantidad}


# ==============================
# (Opcional) CORS para pruebas con frontend local
# ==============================
# Si necesitas probar desde un frontend (http://localhost:5173, etc.), descomenta esto:
# from fastapi.middleware.cors import CORSMiddleware
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # o restringe a tus orígenes
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )
