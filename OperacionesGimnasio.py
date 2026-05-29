agregados = 0
modificados = 0
eliminados = 0

lista_socios = [
    {"Nombre": "Luciano", "Plan": "Mensual", "Meses_pagados": 7, "Estado": "Activo"},
    {"Nombre": "Maru","Plan": "Trimestral","Meses_pagados": 3,"Estado": "Suspendido"}
]
def Mostrar_socios():
    return lista_socios     

def Agregar_socio():
     nombre = input("Ingrese el nombre del nuevo socio: ").capitalize()

     for socio in lista_socios:
         if socio["Nombre"] == nombre:
          return False

     plan = input("Ingrese el plan deseado(mensual,trimestral,anual): ").capitalize()
     meses = int(input("Ingrese los meses abonados: "))
     estado = input("Estado(activo o suspendido): ").capitalize()

     lista_socios.append({
            "Nombre": nombre,
            "Plan": plan,
            "Meses_pagados": meses,
            "Estado": estado
        })

     global agregados
     agregados += 1

     return True

def Modificar_socio():
    nombre = input("Ingrese el nombre del nuevo socio: ").capitalize()
    
    for socio in lista_socios:
        if socio["Nombre"] == nombre:          
            nuevo_estado=input("Ingrese el nuevo estado").capitalize()
            
            socio["Estado"]=nuevo_estado
            global modificados
            modificados += 1            
            return True        
    return False        
    
def Eliminar_socio():
    nombre = input("Ingrese el nombre del nuevo socio: ").capitalize()
    
    for socio in lista_socios:
        if socio["Nombre"] == nombre:
            lista_socios.remove(socio)
            global eliminados
            eliminados += 1
            return True
    return False
         

def Buscar_socio():  
    nombre = input("Ingrese el nombre del nuevo socio: ").capitalize()
    for socio in lista_socios:
        if socio["Nombre"] == nombre:                       
         return socio        
       
       
    return None
    

def Cantidad_socios():
    activo=0
    suspendido=0
    
    for socio in lista_socios:
        if socio["Estado"] == "Activo":
            activo+=1
        else:
            suspendido +=1
   
    return activo,suspendido    

def fin():    
    print("Fin de la sesion")
    print("Total de agregados: ", agregados)
    print("Total de modificados: ", modificados)
    print("Total de eliminados: ", eliminados)    