from usuario import Usuario

usuario = Usuario("alfons0", "alfonso@gmail.com", "123456")

print ("Bienvenido al sistema de compras")

while True:
    print("menu de opciones")
    if usuario == None:
        print("1) Iniciar sesion")
        print("2) Crear una cuenta")
        print("0) Salir")
    elif usuario:
        print("1) Ver carrito")
        print("2) Ver productos disponibles")
        print("3) Proceder a comprar")
        print("4) Salir")
    opcion = int(input("selecciona una opcion: "))

