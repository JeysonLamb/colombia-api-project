from core.api_client import obtener_informacion_general

def ejecutar_punto_1():
    print("========================================")
    print("      PUNTO 1: INFORMACIÓN GENERAL      ")
    print("========================================")
    
    datos = obtener_informacion_general()
    
    if datos: 
        nombre = datos.get("name", "N/A")
        descripcion = datos.get("description", "N/A")
        moneda = datos.get("currencyCode", "N/A") 

        print(f"🇨🇴 Nombre: {nombre}")
        print(f"💱 Moneda: {moneda}")
        print(f"\n📝 Descripción:\n{descripcion}")
    else:
        print("No se pudo obtener la información general de Colombia.")

if __name__ == "__main__":
    ejecutar_punto_1()