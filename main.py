from pathlib import Path
import json

CARPETA = Path(__file__).parent #poniendolo asi tengo posibilidad de mas archivos jsnon

ruta_libros = CARPETA / "libros.json"
  
def agregar_libro():
    with open(ruta_libros, "r") as archivo: #abro archivo
        libros = json.load(archivo)
        while True:    
            Nombre = str(input("Ingrese el nombre del libro"))
                
            if not Nombre:
                print("El nombre no puede estar vacío.")
            elif len(Nombre) < 2:
                print("El nombre es demasiado corto.")
            else:
                break
                
            
        libros.append({
             "nombre": Nombre
        })
        try:
            Cantidad_Disponible = int(input("Ingrese la cantidad disponible: "))
            if Cantidad_Disponible <= 0:
                print("La cantidad no puede ser negativa o 0") 
            
        
        except ValueError:
            print("ingrese un valor valido.")
        
            
    with open(ruta_libros, "w") as archivo: #guardo y cierro archivo
        json.dump(libros, archivo, indent=2)
        
    return
        
        
def mostrar_libros():

    with open(ruta_libros, "r") as archivo:
        datos = json.load(archivo)
        
    for libro in datos:
        print(libro["nombre"])
        print(libro["cantidad"])
    
    return
        

        
        

def buscar_libro():
    with open(ruta_libros, "r") as archivo:
        datos = json.load(archivo)
        
    libro_deseado = str(input("Ingrese el nombre del libro que queres: "))
    
    for libro in datos:
        if libro_deseado == libro["nombre"]:
            print(libro["nombre"])
            print(libro["cantidad"])
    

 
def prestar_libro():
    print("HOLA")

def devolver_libro():
    print("HOLA")


def eliminar_libro():
    print("HOLA")

def salir():
    print("HOLA")


def inicio():
    while True:
        print("=== BIBLIOTECA===a\n")
        
        print("1. Agregar Libro")
        print("2. Mostrar Libros")
        print("3. Buscar libros")
        print("4. Prestar Libros")
        print("5. Devolver LIbros")
        print("6. Eliminar Libro")
        print("7. Salir")
        
        try:
            opcion = int(input("Ingrese una opcion: "))
            if opcion not in [1, 2, 3, 4, 5, 6, 7]:
                print("Elegi una opcion valida.")
                
        except ValueError:
            print("ingresa un valor valido")

        if opcion == 1:
            agregar_libro()
        elif opcion == 2:
            mostrar_libros()
        elif opcion == 3:
            buscar_libro()
        elif opcion == 4:
            prestar_libro()
        elif opcion == 5:
            devolver_libro()
        elif opcion == 6:
            eliminar_libro()
        elif opcion == 7:
            print("Saliendo. . .")
            exit()

inicio()

