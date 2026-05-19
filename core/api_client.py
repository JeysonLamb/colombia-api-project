import requests

BASE_URL = "https://api-colombia.com/api/v1"

def get_data(endpoint):
    """
    Funcion auxiliar genereica para hacer peticiones
    get a la api, asi evitamos repetir codigo en cada funcion especifica
    """
    url = f"{BASE_URL}/{endpoint}"
    try: 
        response = requests.get(url)
        # Verificar si la respuesta fue exitosa
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error al obtener datos de {endpoint}: {e}")
        return None
    
def obtener_informacion_general():
    return get_data("/Country/Colombia")

def obtener_informacion_departamentos():
    return get_data("/Department")

def obtener_regiones():
    return get_data("/Region")

def obtener_atracciones_turisticas():
    return get_data("/TouristicAttraction")


