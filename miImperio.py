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
        if type(id_combate) is not str:
            raise TypeError("El ID de combate debe ser texto.")
        if type(clave) is not int:
            raise TypeError("La clave debe ser un número entero.")
        self.id_combate = id_combate
        self.clave = clave

class Vehiculo:
    def __init__(self, nombre):
        if type(nombre) is not str:
            raise TypeError("El nombre del vehículo debe ser texto.")
        if not nombre.strip():
            raise ValueError("El nombre del vehículo no puede estar vacío.")
        self.nombre = nombre

class Nave(Combate, Vehiculo, metaclass=ABCMeta):
    def __init__(self, id_combate, clave, nombre, catalogo):
        Combate.__init__(self, id_combate, clave)
        Vehiculo.__init__(self, nombre)
        if type(catalogo) is not list:
            raise TypeError("El catálogo debe ser una lista.")
        self.catalogo = catalogo 

    @abstractmethod
    def informacion(self):
        pass

class Estacion_Espacial(Nave):
    def __init__(self, id_combate, clave, nombre, catalogo, tripulacion, pasaje, ubicacion):
        super().__init__(id_combate, clave, nombre, catalogo)
        if type(tripulacion) is not int:
            raise TypeError("La tripulación debe ser entero.")
        if type(pasaje) is not int:
            raise TypeError("El pasaje debe ser entero.")
        if tripulacion < 0 or pasaje < 0:
            raise ValueError("La tripulación y el pasaje no pueden ser negativos.")
            
        opciones_validas = (Ubicacion.ENDOR, Ubicacion.CUMULO, Ubicacion.NEBULOSA)
        if ubicacion not in opciones_validas:
            raise ValueError(f"Ubicación incorrecta. Debe ser una de: {opciones_validas}")
            
        self.tripulacion = tripulacion
        self.pasaje = pasaje
        self.ubicacion = ubicacion

    def informacion(self):
        print(f"Estación Espacial: {self.nombre}")

class Nave_Estelar(Nave):
    def __init__(self, id_combate, clave, nombre, catalogo, tripulacion, pasaje, clase):
        super().__init__(id_combate, clave, nombre, catalogo)
        if type(tripulacion) is not int:
            raise TypeError("La tripulación debe ser un número entero.")
        if type(pasaje) is not int:
            raise TypeError("El pasaje debe ser un número entero.")
        if tripulacion < 0 or pasaje < 0:
            raise ValueError("La tripulación y el pasaje no pueden ser negativos.")
            
        opciones_validas = (ClaseNave.EJECUTOR, ClaseNave.ECLIPSE, ClaseNave.SOBERANO)
        if clase not in opciones_validas:
            raise ValueError(f"Clase de nave incorrecta. Debe ser una de: {opciones_validas}")
            
        self.tripulacion = tripulacion
        self.pasaje = pasaje
        self.clase = clase

    def informacion(self):
        print(f"Nave Estelar de clase: {self.clase}")

class Caza_Estelar(Nave):
    def __init__(self, id_combate, clave, nombre, catalogo, dotacion):
        super().__init__(id_combate, clave, nombre, catalogo)
        if type(dotacion) is not int:
            raise TypeError("La dotación debe ser un número entero.")
        if dotacion < 0:
            raise ValueError("La dotación no puede ser negativa.")
        self.dotacion = dotacion

    def informacion(self):
        print(f"Caza Estelar: {self.nombre}")

class Repuesto:
    def __init__(self, nombre, proveedor, cantidad, precio):
        if type(nombre) is not str or type(proveedor) is not str:
            raise TypeError("Nombre y proveedor deben ser texto.")
        if type(cantidad) is not int:
            raise TypeError("La cantidad debe ser un número entero.")
        if cantidad < 0:
            raise ValueError("La cantidad inicial no puede ser negativa.")
        if type(precio) is not float:
            raise TypeError("El precio debe ser un número float.")
            
        self.nombre = nombre
        self.proveedor = proveedor
        self.__cantidad = cantidad
        self.precio = precio

    def get_cantidad(self):
        return self.__cantidad

    def set_cantidad(self, cant):
        try:
            if type(cant) is not int:
                raise TypeError("La nueva cantidad debe ser un número entero.")
            if cant < 0:
                raise ValueError("La cantidad no puede ser negativa.")
            self.__cantidad = cant
        except (TypeError, ValueError) as e:
            print(f"Error al modificar la cantidad: {e}")

class Almacen:
    def __init__(self, nombre, localizacion):
        if type(nombre) is not str:
            raise TypeError("El nombre del almacén debe ser texto.")
        self.nombre = nombre
        self.localizacion = localizacion
        self.repuestos = []

    def añadir_repuesto(self, repuesto):
        try:
            if type(repuesto) is not Repuesto:
                raise TypeError("Solo se pueden añadir repuestos.")
            self.repuestos.append(repuesto)
        except TypeError as e:
            print(f"Error al añadir repuesto: {e}")

class Usuario(metaclass=ABCMeta):
    def __init__(self, nombre):
        if type(nombre) is not str:
            raise TypeError("El nombre del usuario debe ser texto.")
        if not nombre.strip():
            raise ValueError("El nombre del usuario no puede estar vacío.")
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
        try:
            if type(almacen) is not Almacen:
                raise TypeError("No es un almacen.")
            if type(nombre_rep) is not str:
                raise TypeError("El nombre del repuesto a buscar debe ser texto.")

            encontrado = False
            for r in almacen.repuestos:
                if r.nombre == nombre_rep:
                    encontrado = True
                    if r.get_cantidad() > 0:
                        r.set_cantidad(r.get_cantidad() - 1)
                        print("Adquirido con éxito.")
                    else:
                        raise ValueError(f"No hay stock de {nombre_rep}")
            
            if not encontrado:
                raise ValueError(f"El repuesto {nombre_rep} no existe en el almacén.")
                
        except TypeError as e:
            print(f"Error: {e}")
        except ValueError as e:
            print(f"Error: {e}")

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
        if type(almacen) is not Almacen:
            raise TypeError("No es un almacen.")
        self.almacenes.append(almacen)

    def añadir_usuario(self, usuario):
        if type(usuario) is not Usuario and type(usuario) not in (Comandante, Operario):
            raise TypeError("No es un usuario válido.")
        self.usuarios.append(usuario)

    def añadir_nave(self, nave):
        if type(nave) not in (Estacion_Espacial, Nave_Estelar, Caza_Estelar):
            raise TypeError("No es un objeto Nave.")
        self.naves.append(nave)

    def iniciar(self):
        print("Pruebas:\n")
        
        try:
            # TypeError al pasar texto en vez de numeros
            rep_error = Repuesto("Tornillo", "Kuat", "cinco", 10.5)
        except (TypeError, ValueError) as e:
            print(f"Prueba 1: {e}")

        try:
            # Comprobación de la clase abstracta
            usuario_error = Usuario("Usuario")
        except TypeError as e:
            print(f"Prueba 2: {e}")
            
        try:
            # Comprobación de la enumeración
            nave_error = Estacion_Espacial("0987", 1234, "EEI", ["Tornillo"], 100, 10, "Marte")
        except ValueError as e:
            print(f"Prueba 3: {e}")

        # Creacion correcta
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