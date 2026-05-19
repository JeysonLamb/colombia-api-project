from core.api_client import obtener_regiones

def ejecutar_punto_3():
    print("========================================")
    print("          PUNTO 3: REGIONES             ")
    print("========================================")
    
    regiones = obtener_regiones()
    
    if regiones is not None:
        print(f"Se encontraron {len(regiones)} regiones:\n")
        print("-" * 50)
        for region in regiones: 
            nombre = region.get("name", "N/A")
            descripcion = region.get("description", "Esta región no cuenta con descripción.")

            print(f"🗺️ Región: {nombre}")
            print(f"📝 Descripción: {descripcion}")
            print("-" * 50)
    else:    
        print("No se pudo obtener la información de las regiones.")

if __name__ == "__main__":
    ejecutar_punto_3()