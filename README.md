# Actividad 4 — FastAPI + Pydantic (Validación y Request Body)

API lista para correr con los endpoints solicitados en la actividad.

## 📁 Estructura

```
fastapi_actividad_4/
├─ main.py
├─ requirements.txt
└─ README.md
```

> (Opcional) Puedes agregar `.gitignore` y una carpeta `tests/` si lo deseas.

## ▶️ Cómo ejecutar

1) **Crear y activar entorno virtual (Windows PowerShell):**
```powershell
cd fastapi_actividad_4
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2) **Instalar dependencias:**
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

3) **Ejecutar el servidor:**
```powershell
uvicorn main:app --reload
```

4) **Probar en el navegador:**
- Documentación interactiva: `http://localhost:8000/docs`  
- (La URL `http://localhost:8000/docsy` del enunciado parece un *typo*; FastAPI usa `/docs` por defecto.)

---

## ✅ Endpoints implementados

### 1) `GET /`
Mensaje de bienvenida.

**Respuesta ejemplo**
```json
{ "mensaje": "Bienvenido a la API de ejemplo (Actividad 4): Pydantic y Request Body." }
```

---

### 2) `POST /productos/`
Crea un producto.

**Modelo:**  
```python
class Producto(BaseModel):
    nombre: str
    precio: float
    en_stock: bool
    tags: Optional[List[str]] = None
```

**Body ejemplo**
```json
{ "nombre": "Teclado", "precio": 99.9, "en_stock": true, "tags": ["periférico"] }
```

**Respuesta**: eco de datos válidos y confirmación.

---

### 3) `GET /productos/buscar/`
Búsqueda por *query params*.

**Parámetros**
- `nombre: str` (requerido)
- `categoria: Optional[str]` (opcional)

**Ejemplo**
`GET /productos/buscar/?nombre=monitor&categoria=oficina`

**Respuesta**
```json
{ "nombre": "monitor", "categoria": "oficina" }
```

---

### 4) `POST /orden/`
Recibe una orden.

**Modelo**
```python
class Orden(BaseModel):
    cliente: str
    items: List[str]
```

**Body ejemplo**
```json
{ "cliente": "Sofía", "items": ["A1", "B2"] }
```

**Respuesta**
```json
{ "total_items": 2, "cliente": "Sofía" }
```

---

### 5) `POST /respuesta/`
Demuestra `Union[str, int]`.

**Modelo**
```python
class Respuesta(BaseModel):
    valor: Union[str, int]
```

**Body ejemplos**
```json
{ "valor": 123 }      // → { "tipo": "int", "valor": 123 }
{ "valor": "ok" }     // → { "tipo": "str", "valor": "ok" }
```

---

### 6) `POST /perfil/`
Modelo con campos opcionales.

**Modelo**
```python
class Perfil(BaseModel):
    usuario: str
    bio: Optional[str] = None
    intereses: Optional[List[str]] = None
```

**Body ejemplo**
```json
{ "usuario": "leo", "bio": "hola" }
```

**Respuesta**: saludo y eco de opcionales si fueron enviados.

---

### 7) `POST /calificacion/`
Conversión de tipos.

**Modelo**
```python
class Calificacion(BaseModel):
    curso: str
    nota: float
}
```

**Body ejemplo**
```json
{ "curso": "Python", "nota": "4.5" }
```

**Respuesta**: `nota` queda como número `4.5` y se muestra `tipo_nota = "float"`.

---

### 8) `POST /configuracion/`
Valores por defecto (permite body vacío).

**Modelo**
```python
class Config(BaseModel):
    modo: str = "produccion"
    version: float = 1.0
```

**Body ejemplos**
- **Vacío:** `{}` ó *sin body* → retorna defaults.
- **Parcial:** `{ "modo": "dev" }`
- **Completo:** `{ "modo": "qa", "version": 2.0 }`

---

### 9) `POST /validacion/estricta`
Error esperado 422 si el tipo es inválido.

**Modelo**
```python
class Estricto(BaseModel):
    cantidad: int
```

**Body ejemplo (inválido)**
```json
{ "cantidad": "abc" }
```
**Respuesta**: HTTP **422 Unprocessable Entity** con detalle del error.

---

## 🔬 Probadores rápidos (curl)

```bash
# 1) Root
curl -s http://localhost:8000/

# 2) Producto
curl -s -X POST http://localhost:8000/productos/ \
  -H "Content-Type: application/json" \
  -d '{"nombre":"Teclado","precio":99.9,"en_stock":true,"tags":["periférico"]}'

# 3) Búsqueda
curl -s "http://localhost:8000/productos/buscar/?nombre=monitor&categoria=oficina"

# 4) Orden
curl -s -X POST http://localhost:8000/orden/ \
  -H "Content-Type: application/json" \
  -d '{"cliente":"Sofía","items":["A1","B2"]}'

# 5) Respuesta (int)
curl -s -X POST http://localhost:8000/respuesta/ \
  -H "Content-Type: application/json" \
  -d '{"valor": 123}'

# 5b) Respuesta (str)
curl -s -X POST http://localhost:8000/respuesta/ \
  -H "Content-Type: application/json" \
  -d '{"valor": "ok"}'

# 6) Perfil
curl -s -X POST http://localhost:8000/perfil/ \
  -H "Content-Type: application/json" \
  -d '{"usuario":"leo","bio":"hola"}'

# 7) Calificación
curl -s -X POST http://localhost:8000/calificacion/ \
  -H "Content-Type: application/json" \
  -d '{"curso":"Python","nota":"4.5"}'

# 8) Configuración (vacío → defaults)
curl -s -X POST http://localhost:8000/configuracion/

# 9) Validación estricta (error 422)
curl -s -X POST http://localhost:8000/validacion/estricta \
  -H "Content-Type: application/json" \
  -d '{"cantidad":"abc"}'
```

---

## 🧩 Notas

- Si requieres consumir desde un frontend en otro puerto (Vite, React, etc.), **descomenta** el bloque CORS al final de `main.py`.
- Esta API usa **Pydantic v2**, soportado por FastAPI recientes.
- Las rutas y modelos están nombrados tal y como pide el enunciado.
