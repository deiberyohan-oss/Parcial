#Desarrollar un programa en Python que simule un sistema de compra de boletas para un cine. El sistema debe permitir a los usuarios seleccionar una película, elegir la cantidad de boletas y procesar la compra. Utiliza tuplas, listas y diccionarios para organizar la información. Usar funciones y excepciones.
# Definir las películas disponibles
peliculas = {
    "John Wick": 10000,
    "Avengers End Game": 12000,
    "Deadpool": 8000,
    "Harry Potter": 15000,
    "Batman": 13000,
    "El Padrino": 18000,
    "Spiderman": 8000}

# Función para mostrar las películas disponibles
def mostrar_peliculas():    
    print("Películas disponibles:")
    for pelicula, precio in peliculas.items():
        print(f"{pelicula.title()} - ${precio} por boleta")

def calcular_total(nombre_peli, cantidad):
    if nombre_peli not in  peliculas:
        raise KeyError(f"La película '{nombre_peli}' no está en el sistema.")
    if cantidad <= 0:
        raise ValueError("La cantidad de boletas debe ser un entero positivo.")
    
    precio = peliculas[nombre_peli]
    return precio * cantidad

def procesar_compra():
    print("--- BIENVENIDO AL CINE ---") 
    mostrar_peliculas() 

    try:
        seleccion = input("\nIngrese el nombre de la película: ").strip().title()

        cant_input = input("¿Cuántas boletas desea?: ")
        cant = int(cant_input) 

        pago_total = calcular_total(seleccion, cant)
  
        recibo = (seleccion, cant, pago_total)
        print("\n" + "="*20)
        print(f"RESUMEN: {recibo[1]}x {recibo[0]}")
        print(f"TOTAL A PAGAR: ${recibo[2]}")
        print("="*20)

    except ValueError as e:
        print(f"ERROR DE DATOS: Ingrese números enteros válidos. Detalle: {e}")
    except KeyError as e:
        print(f"ERROR DE SELECCIÓN: {e}")
    except Exception as e:
        print(f"ERROR CRÍTICO NO CONTROLADO: {e}")
if __name__ == "__main__":
    procesar_compra()