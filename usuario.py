# esta clase representa a los usuarios de mi app
class Usuario:
    def __init__(self, nombre, correo, contrasenia):
        print("-----se creo un nuevo usuario------")
        self.nombre = nombre
        self.correo = correo
        self.contrasenia = contrasenia
#nos va a indicar si el usuario tiene una sesion activa
        self.sesion = False

    def iniciar_sesion(self):
        print("Iniciando sesion")

    def cerrar_sesion(self):
        print("Cerrando sesion")

usuario_alfonso = Usuario("alfonso", "alfonso@gmail.com", "123456")
