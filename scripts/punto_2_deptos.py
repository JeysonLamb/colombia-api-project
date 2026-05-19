from core.api_client import obtener_informacion_departamentos

def ejecutar_punto_2():
    print("=======================================")
    print("        PUNTO 2: DEPARTAMENTOS         ")
    print("========================================")
    
    departamentos = obtener_informacion_departamentos()
    
    if departamentos:
        print(f"Se encontraron {len(departamentos)} departamentos:\n")
        print("-" * 50)
        for depto in departamentos:
            nombre = depto.get("name", "N/A")
            descripcion = depto.get("description", "N/A")
            capital = depto.get("capital", "N/A")

            print(f"📍 Nombre: {nombre}")
            print(f"🏙️ Capital: {capital}")
            print(f"📝 Descripción: {descripcion}")
            print("-" * 50)
    else:
        print("No se pudo obtener la información de los departamentos.")

if __name__ == "__main__":
    ejecutar_punto_2()