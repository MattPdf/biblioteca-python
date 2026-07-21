
class Libro:
    def __init__(self, id, nombre, cantidad, anio):
        self.id = id
        self.nombre = nombre
        self.cantidad = cantidad
        self.anio = anio
        
    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "cantidad": self.cantidad,
            "anio": self.anio
        }
    
    @classmethod
    def desde_dict(cls, datos): 
        return cls (
            datos["id"],
            datos["nombre"],
            datos["cantidad"],
            datos["anio"],
        )
        
    def prestar(self):
        if self.cantidad > 0:
            self.cantidad - 1
            return True
        return False
    
    def devolver(self):
        self.cantidad += 1

    
    #No es muy complicado, tiene 3 funciones, una para convertir los libros en diccionarios y guardarlos en el JSON
    #desde_dict que convierte los diccionarios en objetos
    #prestar y devolver que hacen justamente lo que dicen sus nombres