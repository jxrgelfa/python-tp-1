from fastapi import FastAPI, Body, Path, Query

app = FastAPI()

app.title = "TP 1 - Python CRUD"

usuarios = [
    {
    "id": 1,
    "email":"l.fernandez@itecriocuarto.org.ar",
    "contrasena": "12345678",
    "admin": True,
    "activo": True
    },
    {
    "id": 2,
    "email":"tacitadeplataca@hotmail.com",
    "contrasena": "maracay123",
    "admin": False,
    "activo": True
    },
    {
    "id": 3,
    "email":"jorgitolfa@gmail.com",
    "contrasena": "vzla2000",
    "admin": False,
    "activo": False
    }
]

#1. Get general usuarios
@app.get("/usuarios")
async def obtener_usuarios():
    return usuarios

#2. Get by ID
@app.get("/usuarios/{id}")
async def obtener_usuario(id: int):
    for usuario in usuarios:
        if usuario["id"] == id:
            return usuario
    return{"Status":"Not Found"}

#3. POST
@app.post("/usuarios")
async def add_user(
    id: int = Body(gt=0, example=10), 
    email: str = Body(min_lenght=5, example="usuario@gmail.com"), 
    contrasena: str = Body(min_length=5, example="clave1234"), 
    admin: bool = Body(default=False),
    activo: bool = Body(default=True)
):
    new_user = {
        "id": id,
        "email": email,
        "contrasena": contrasena,
        "admin": admin,
        "activo": activo

    }

    usuarios.append(new_user)
    return usuarios


#4. PUT
@app.put("/usuarios/{id}")
async def edit_user(
    id: int = Path(gt=0, example=10, description = "ID a colocar"),
    email: str = Body(min_length=5, example="usuario@gmail.com"),
    contrasena: str = Body(min_length=5, example="clave1234"),
    admin: bool = Body(default=False),

):
    for usuario in usuarios:
        if usuario["id"] == id:
            usuario["email"] = email
            usuario["contrasena"] = contrasena
            usuario["admin"] = admin
            

            return {"Mensaje":"Usuario Actualizado", "Usuario": usuario}
    return {"error":"User not found"}


#5. Delete
@app.delete("/usuarios/{id}")
async def delete_user(
    id: int,
    logico: bool = Query(description="True si es borrado logico")
):
    for usuario in usuarios:
        if usuario["id"] == id:
            if logico:
                usuario["activo"] = False
                return {"Status":"Borrado logico exitoso", "usuario": usuario}
            else: 
                usuarios.remove(usuario)
                return {"Status":"Borrado fisico exitoso", "lista_actual": usuarios}
    return {"Status":"Not found"}





