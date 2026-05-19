from core.api_client import obtener_atracciones_turisticas

def ejecutar_punto_4():
    print("========================================")
    print("     PUNTO 4: ATRACCIONES TURÍSTICAS    ")
    print("========================================")
    
    atracciones = obtener_atracciones_turisticas()
    
    if atracciones is not None:
        print(f"Se encontraron {len(atracciones)} atracciones turísticas:\n")
        print("-" * 50)
        for atraccion in atracciones: 
            nombre = atraccion.get("name", "N/A")
            descripcion = atraccion.get("description", "N/A")
            
            # Intentamos extraer de forma segura el nombre de la ciudad anidada
            ciudad_obj = atraccion.get("city")
            ciudad_nombre = ciudad_obj.get("name", "N/A") if isinstance(ciudad_obj, dict) else "N/A"

            print(f"🏰 Atracción: {nombre}")
            print(f"🏙️ Ubicación: {ciudad_nombre}")
            print(f"📝 Descripción: {descripcion}")
            print("-" * 50)
    else:    
        print("No se pudo obtener la información de las atracciones turísticas.")

if __name__ == "__main__":
    ejecutar_punto_4()