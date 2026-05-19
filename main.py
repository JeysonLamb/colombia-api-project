from scripts.punto_1_info import ejecutar_punto_1
from scripts.punto_2_deptos import ejecutar_punto_2 
from scripts.punto_3_regiones import ejecutar_punto_3
from scripts.punto_4_turismo import ejecutar_punto_4

def mostrar_menu():
    print("Menú de opciones:")
    print("1. Información general de Colombia")
    print("2. Información de los departamentos de Colombia")
    print("3. Información de las regiones de Colombia")
    print("4. Información de las atracciones turísticas de Colombia")
    print("5. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-5): ")

        if opcion == "1":
            ejecutar_punto_1()
        elif opcion == "2":
            ejecutar_punto_2()
        elif opcion == "3":
            ejecutar_punto_3()
        elif opcion == "4":
            ejecutar_punto_4()
        elif opcion == "5":
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, selecciona una opción del 1 al 5.")

if __name__ == "__main__":
    main()