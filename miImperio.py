from abc import ABCMeta, abstractmethod

class Ubicacion:
    ENDOR = "Endor"
    CUMULO = "Cúmulo Raimos"
    NEBULOSA = "Nebulosa Kaliida"

class ClaseNave:
    EJECUTOR = "Ejecutor"
    ECLIPSE = "Eclipse"
    SOBERANO = "Soberano"

class Combate:
    def __init__(self, id_combate, clave):
        self.id_combate = id_combate
        self.clave = clave

class Vehiculo:
    def __init__(self, nombre):
        self.nombre = nombre

class Nave(Combate, Vehiculo, metaclass=ABCMeta):
    def __init__(self, id_combate, clave, nombre, catalogo):
        Combate.__init__(self, id_combate, clave)
        Vehiculo.__init__(self, nombre)
        self.catalogo = catalogo 

    @abstractmethod
    def informacion(self):
        pass

class Estacion_Espacial(Nave):
    def __init__(self, id_combate, clave, nombre, catalogo, tripulacion, pasaje, ubicacion):
        super().__init__(id_combate, clave, nombre, catalogo)
        self.tripulacion = tripulacion
        self.pasaje = pasaje
        self.ubicacion = ubicacion

    def informacion(self):
        print(f"Estación Espacial: {self.nombre}")

class Nave_Estelar(Nave):
    def __init__(self, id_combate, clave, nombre, catalogo, tripulacion, pasaje, clase):
        super().__init__(id_combate, clave, nombre, catalogo)
        self.tripulacion = tripulacion
        self.pasaje = pasaje
        self.clase = clase

    def informacion(self):
        print(f"Nave Estelar de clase: {self.clase}")

class Caza_Estelar(Nave):
    def __init__(self, id_combate, clave, nombre, catalogo, dotacion):
        super().__init__(id_combate, clave, nombre, catalogo)
        self.dotacion = dotacion

    def informacion(self):
        print(f"Caza Estelar: {self.nombre}")

class Repuesto:
    def __init__(self, nombre, proveedor, cantidad, precio):
        self.nombre = nombre
        self.proveedor = proveedor
        self.__cantidad = cantidad
        self.precio = precio

    def get_cantidad(self):
        return self.__cantidad

    def set_cantidad(self, cant):
        self.__cantidad = cant

class Almacen:
    def __init__(self, nombre, localizacion):
        self.nombre = nombre
        self.localizacion = localizacion
        self.repuestos = []

    def añadir_repuesto(self, repuesto):
        self.repuestos.append(repuesto)

class Usuario(metaclass=ABCMeta):
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def rol(self):
        pass

class Comandante(Usuario):
    def rol(self):
        print(f"Rol: Comandante ({self.nombre})")

    def consultar_repuesto(self, almacen):
        print(f"Catálogo: {almacen.nombre}")
        for r in almacen.repuestos:
            print(f"{r.nombre} (Quedan: {r.get_cantidad()})")

    def adquirir_repuesto(self, almacen, nombre_rep):
        print(f"Comandante {self.nombre} quiere: {nombre_rep}")
        encontrado = False
        
        for r in almacen.repuestos:
            if r.nombre == nombre_rep:
                encontrado = True
                if r.get_cantidad() > 0:
                    r.set_cantidad(r.get_cantidad() - 1)
                    print("Adquirido con éxito.")
                else:
                    print(f"No hay stock de {nombre_rep}")
        
        if not encontrado:
            print(f"El repuesto {nombre_rep} no existe en el almacén.")

class Operario(Usuario):
    def rol(self):
        print(f"Rol: Operario ({self.nombre})")

    def mantener_stock(self, repuesto, cantidad):
        print(f"Operario {self.nombre} ha actualizado el stock de {repuesto.nombre} a {cantidad}.")
        repuesto.set_cantidad(cantidad)

class Miimperio:
    def __init__(self):
        self.almacenes = []
        self.usuarios = []
        self.naves = []

    def añadir_almacen(self, almacen):
        self.almacenes.append(almacen)

    def añadir_usuario(self, usuario):
        self.usuarios.append(usuario)

    def añadir_nave(self, nave):
        self.naves.append(nave)

    def iniciar(self):
        print("Iniciando el Sistema Milmperio...\n")
        
        # Simulación de la lógica principal (sin forzar errores, porque no hay excepciones)
        almacen_endor = Almacen("Base A", "Endor")
        motor = Repuesto("Motor", "Pedro", 1, 500.0)
        almacen_endor.añadir_repuesto(motor)
        self.añadir_almacen(almacen_endor)
        
        Paco = Comandante("Paco")
        Paco.rol()
        self.añadir_usuario(Paco)
        
        Paco.adquirir_repuesto(self.almacenes[0], "Motor") 
        Paco.adquirir_repuesto(self.almacenes[0], "Motor") 
        Paco.adquirir_repuesto(self.almacenes[0], "Láser") 

if __name__ == "__main__":
    milmperio = Miimperio()
    milmperio.iniciar()