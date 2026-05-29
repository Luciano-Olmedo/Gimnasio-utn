from OperacionesGimnasio import *

socios = []
admin = True

while admin:
    print("-" * 50)
    print("Gimnasio UTN")
    print("1- Mostrar listado de usuarios")
    print("2- Agregar nuevo socio")
    print("3- Modificar estado de socio")
    print("4- Eliminar socio")
    print("5- Buscar socio")
    print("6- Cantidad de socios activos y suspendidos")
    print("7- Salir")
    print("-" * 50)

    opcion = int(input("Ingrese la opcion deseada: "))

    if opcion == 1:
        socios = Mostrar_socios()
        for socio in socios:
            print("Nombre:", socio["Nombre"])
            print("Plan:", socio["Plan"])
            print("Meses Pagados:", socio["Meses_pagados"])
            print("Estado:", socio["Estado"])
            print("-" * 20)
    elif opcion == 2:
        Agregar_socio()
        if Agregar_socio():
             print("Usuario agregado exitosamente!")
        else:
            print("Nombre de socio ya utilizado")
    elif opcion == 3:
        Modificar_socio()
        if Modificar_socio():
         print("Socio actualizado correctamente!")
        else:
         print("Socio no encontrado")
    elif opcion == 4:
        Eliminar_socio()
        if Eliminar_socio():
            print("Socio eliminado con éxito!")
        else:
            print("Socio no encontrado")
    elif opcion == 5:
        socios = Buscar_socio()
        if socio:
            print(socio)
        else:
            print("Socio no encontrado")
    elif opcion == 6:
        Cantidad_socios()
        activos, suspendidos = Cantidad_socios()
        print("Socios activos:", activos)
        print("Socios suspendidos:", suspendidos)
    elif opcion == 7:
        fin()
        admin = False
    else:
        print("Opcion incorrecta, reingrese una nueva opcion")
