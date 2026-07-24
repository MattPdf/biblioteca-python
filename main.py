from pathlib import Path
from libro import Libro
import json

CARPETA = Path(__file__).parent #poniendolo asi tengo posibilidad de mas archivos json
ruta_libros = CARPETA / "libros.json"

lista_libros = []
lista_libros_dict = []



def cargar_libros():
    with open(ruta_libros, "r") as archivo:
        libros = json.load(archivo)
        
        
        for datos in libros:
            libro = datos
            lista_libros_dict.append(libro)
            
    
        for datos in libros:
            libro = Libro.desde_dict(datos)
            lista_libros.append(libro)
  
cargar_libros()
  
def agregar_libro():
    with open(ruta_libros, "r") as archivo: #abro archivo y guardo en variable
        libros = json.load(archivo)
        
    id = 0

    for valor in libros:
        if "id" in valor:
            id += 1

    
        
    while True:    
            Nombre = str(input("Ingrese el nombre del libro: "))
                
            if not Nombre:
                print("El nombre no puede estar vacío.")
            elif len(Nombre) < 2:
                print("El nombre es demasiado corto.")
            else:
                break
                
    while True:  
            try:
                Cantidad_Disponible = int(input("Ingrese la cantidad disponible: "))
                if Cantidad_Disponible <= 0:
                        print("La cantidad no puede ser negativa o 0")
                else:
                    break
            
            except ValueError:
                print("ingrese un valor valido")
                continue
                
    
    
    while True:
            try:
                anio = int(input("Ingrese el anio de creacion: "))
                if anio <= 0:
                        print("El anio no puede ser negativo o 0")
                else:
                    break
                
            except ValueError:
                print("ingrese un valor valido")
                continue
            
    libro_nuevo = Libro(id, Nombre, Cantidad_Disponible, anio)
    
    libro_dict = libro_nuevo.to_dict()
    lista_libros_dict.append(libro_dict)
        
    lista_libros.append(libro_nuevo)
    
    with open(ruta_libros, "w", encoding="utf-8") as f:
       json.dump(lista_libros_dict, f, indent=4, ensure_ascii=False)
    
        
    return
        
        
def mostrar_libros():

    with open(ruta_libros, "r") as archivo:
        datos = json.load(archivo)
        
    for libro in datos:
        print(f"El id del libro es: {libro["id"]}")
        print(f"El nombre del libro es: {libro["nombre"]}")
        print(f"La cantidad disponible es: {libro["cantidad"]}")
        print("\n ------ \n")
    
    return
        

        
        

def buscar_libro():
    with open(ruta_libros, "r") as archivo:
        datos = json.load(archivo)
        
    
    def por_nombre():
        while True:
            libro_deseado = str(input("Ingrese el nombre del libro que queres: "))
            if not libro_deseado:
                print("El nombre no puede estar vacío.")
                continue
            elif len(libro_deseado) < 2:
                print("El nombre es demasiado corto.")
                continue
            break
        
        for libro in datos:
            if libro_deseado.lower() == libro["nombre"].lower():
                encontrado = True
                print("\n -------------")
                print(f"Id unico: {libro["id"]}")
                print(f"Nombre : {libro["nombre"]}")
                print(f"Cantidad disponible: {libro["cantidad"]}")
                print("\n -------------")
                return
        
        if not encontrado:
            print("Libro no encontrado")
            return        

    
    def por_id():
        try:
            libro_id = int(input("Ingrese el Id del libro: "))
            
        except ValueError:
            print("Ingrese un valor valido.")
            
            
        for libro in datos:
            if libro_id == libro["id"]:
                encontrado = True
                print("\n -------------")
                print(f"Id unico: {libro["id"]}")
                print(f"Nombre : {libro["nombre"]}")
                print(f"Cantidad disponible: {libro["cantidad"]}")
                print("\n -------------")
                return
            
        if not encontrado:
            print("Libro no encontrado")
            return        
            
            
    while True:
        print("1. Por Nombre")
        print("2. Por Id")
        print("3. Volver al menu")
        try:
            eleccion = int(input("Ingrese el numero de la manera que te gustaria buscar el libro: "))
        except ValueError:
            print("Ingrese un valor valido.")
        if eleccion == 1:
            por_nombre()
        elif eleccion == 2:
            por_id()
        elif eleccion == 3:
            break
    
        else:
            print("Ingrese una opcion valida")
            continue
        
        
    return
    
    
    

 
def prestar_libro():
    
    #tengo que ver si puedo reutilizar el codigo sin necesidad de volver a escribirlo
    
    def por_nombre():
        with open(ruta_libros, "r") as archivo:
            datos = json.load(archivo)
                
            while True:
                libro_deseado = str(input("Ingrese el nombre del libro que queres: "))
                if not libro_deseado:
                    print("El nombre no puede estar vacío.")
                    continue
                elif len(libro_deseado) < 2:
                    print("El nombre es demasiado corto.")
                    continue
                break
            
            for libro in datos:
                if libro_deseado.lower() == libro["nombre"].lower():
                    encontrado = True
                    libro.prestar()
            
            if not encontrado:
                print("Libro no encontrado")
                return   
   
    
def devolver_libro():
    pass
    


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

