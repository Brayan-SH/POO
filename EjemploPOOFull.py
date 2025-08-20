class Estudiante:
    def __init__(self, carnet, nombre, edad):
        self.carnet = carnet
        self.nombre = nombre
        self.edad = edad

    def mostrar_info(self):
        return f"Carnet: {self.carnet} - Nombre: {self.nombre} - Edad: {self.edad}"


class RegistroEstudiantes:
    def __init__(self):
        # Diccionario: clave = carnet, valor = Estudiante
        self.estudiantes = {}

    def agregar(self):
        try:
            carnet = input("Ingresar carnet del estudiante: ")
            if carnet in self.estudiantes:
                print("Ya existe un estudiante con ese carnet.\n")
                return

            nombre = input("Ingresar nombre del estudiante: ")
            edad = int(input("Ingresar edad del estudiante: "))

            self.estudiantes[carnet] = Estudiante(carnet, nombre, edad)
            print("Estudiante agregado.\n")
        except ValueError:
            print("Error: La edad debe ser un número entero.\n")

    def mostrar(self):
        if not self.estudiantes:
            print("No hay estudiantes registrados.\n")
            return

        print("\nLista de estudiantes:")
        # enumerate : obtiene el índice y el valor.
        # start = 1 : el índice comienza en 1.
        for index, estudiante in enumerate(self.estudiantes.values(), start = 1):
            print(f"{index}. {estudiante.mostrar_info()}")
        print()

    def eliminar(self):
        carnet_buscado = input("Ingresar el carnet del estudiante a eliminar: ")
        if carnet_buscado in self.estudiantes:
            del self.estudiantes[carnet_buscado]
            print("Estudiante eliminado.\n")
        else:
            print("Estudiante no encontrado.\n")


# Programa principal
registro = RegistroEstudiantes()

while True:
    print("------ MENÚ ------")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Eliminar estudiante por carnet")
    print("4. Salir")

    try:
        opcion = int(input("Seleccionar una opción: "))
        match opcion:
            case 1:
                registro.agregar()
            case 2:
                registro.mostrar()
            case 3:
                registro.eliminar()
            case 4:
                print("Fin del programa.")
                break
            case _:
                print("Opción no válida.\n")
    except ValueError:
        print("Error: Debes ingresar un número entero.\n")