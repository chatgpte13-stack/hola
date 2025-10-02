from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

users_db = {
    1: {"id": 1, "username": "admin", "password": "admin123"},
    2: {"id": 2, "username": "maria", "password": "maria2024"},
    3: {"id": 3, "username": "juan", "password": "password123"},
    4: {"id": 4, "username": "carlos", "password": "carlos456"},
    5: {"id": 5, "username": "ana", "password": "ana789"},
    6: {"id": 6, "username": "pedro", "password": "pedro2024"},
    7: {"id": 7, "username": "lucia", "password": "lucia123"},
    8: {"id": 8, "username": "diego", "password": "diego456"},
    9: {"id": 9, "username": "sofia", "password": "sofia789"},
    10: {"id": 10, "username": "miguel", "password": "miguel2024"},
    11: {"id": 11, "username": "laura", "password": "laura123"},
    12: {"id": 12, "username": "roberto", "password": "roberto456"},
    13: {"id": 13, "username": "carmen", "password": "carmen789"},
    14: {"id": 14, "username": "javier", "password": "javier2024"},
    15: {"id": 15, "username": "elena", "password": "elena123"},
    16: {"id": 16, "username": "fernando", "password": "fernando456"},
    17: {"id": 17, "username": "patricia", "password": "patricia789"},
    18: {"id": 18, "username": "ricardo", "password": "ricardo2024"},
    19: {"id": 19, "username": "monica", "password": "monica123"},
    20: {"id": 20, "username": "alberto", "password": "alberto456"},
}
   

user_id_counter = 21  # Empezar desde 21 porque ya hay 20 usuarios

login_stats = {
    "total_attempts": 0,
    "successful": 0,
    "failed": 0
}

# Modelos
class UserCreate(BaseModel):
    username: str
    password: str

class User(BaseModel):
    id: int
    username: str

class LoginRequest(BaseModel):
    username: str
    password: str

# Endpoints CRUD
@app.post("/users")
def create_user(user: UserCreate):
    global user_id_counter
    
    # Verificar si el usuario ya existe
    for u in users_db.values():
        if u["username"] == user.username:
            raise HTTPException(status_code=400, detail="Usuario ya existe")
    
    new_user = {
        "id": user_id_counter,
        "username": user.username,
        "password": user.password,
        "email": f"{user.username}@example.com"
    }
    users_db[user_id_counter] = new_user
    user_id_counter += 1
    
    return {"id": new_user["id"], "username": new_user["username"]}

@app.get("/users")
def list_users():
    return [{"id": u["id"], "username": u["username"]} for u in users_db.values()]

@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    user = users_db[user_id]
    return {"id": user["id"], "username": user["username"]}

@app.put("/users/{user_id}")
def update_user(user_id: int, username: str):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    users_db[user_id]["username"] = username
    return {"id": user_id, "username": username}

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    del users_db[user_id]
    return {"message": "Usuario eliminado"}

@app.post("/login")
def login(credentials: LoginRequest):
    login_stats["total_attempts"] += 1
    
    for user in users_db.values():
        if user["username"] == credentials.username and user["password"] == credentials.password:
            login_stats["successful"] += 1
            return {"message": "Login exitoso", "username": credentials.username}
    
    login_stats["failed"] += 1
    raise HTTPException(status_code=401, detail="Login fallido")

@app.get("/stats/login-attempts")
def get_login_stats():
    return {
        "total_attempts": login_stats["total_attempts"],
        "successful": login_stats["successful"],
        "failed": login_stats["failed"],
        "success_rate": f"{(login_stats['successful'] / login_stats['total_attempts'] * 100):.2f}%" if login_stats["total_attempts"] > 0 else "0%"
    }

@app.delete("/stats/login-attempts")
def reset_login_stats():
    login_stats["total_attempts"] = 0
    login_stats["successful"] = 0
    login_stats["failed"] = 0
    return {"message": "Estadísticas reseteadas"}

# Ejecutar con: python main.py
if __name__ == "__main__":
    import uvicorn
    print("=" * 50)
    print("API DE USUARIOS - LABORATORIO DE SEGURIDAD")
    print("=" * 50)
    print("\nUsuarios pre-cargados:")
    for user in users_db.values():
        print(f"  - Usuario: {user['username']}, Password: {user['password']}")
    print("\n" + "=" * 50)
    print("Iniciando servidor en http://127.0.0.1:8000")
    print("Documentación: http://127.0.0.1:8000/docs")
    print("=" * 50 + "\n")
    uvicorn.run(app, host="127.0.0.1", port=8000)
