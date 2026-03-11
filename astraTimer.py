import time

def cronometro(tiempo):#Funcion base que controla como se maneja el tiempo
    while tiempo > 0:
        tiempo -= 1
        minutos = tiempo // 60 #uso de division exacta y resto para mostrar el tiempo en MM:SS
        segundos = tiempo % 60#la division se hace en cada iteracion, por eso cambia
        print(f"{minutos}:{segundos:02}", end='\r') #\r es para sobreescribir la linea
        time.sleep(1) 
    print("Hecho")#una vez sale del while, se finaliza

def Pomodoro(sesiones):
    for sesion in range(1, sesiones+1):
        print(f"sesion #{sesion}")
        cronometro(5)
        if sesion  == sesiones: #primero se trata el caso del final, o el caso limite
            print("Pomodoro Completado")
        else:
            if sesion % 4 == 0 and sesion != sesiones: #de nuevo, el caso raro
                cronometro(5)
            else:
                cronometro(2)


def Ultradian_5217(sesiones): 
    for sesion in range(1, sesiones + 1): #dado que en range se empieza desde 0, el +1 es para que se comprenda visualmente lo que se ve
        print(f"sesion {sesion}/{sesiones}")
        cronometro(5)
        if sesion == sesiones:
            print("52/17 Rule completado")
        else:
            cronometro(2)

#UI
inicio = input("¿Deseas Iniciar el cronometro? [y/n]: ").lower()


if inicio == "y":


    seleccion = input("Puedes seleccionar uno de los modos a continuacion:\nPomodoro[p]\n52/17 Rule[r]\nUltradian Rhytm[u]\nCronometro Libre[l]\nSelección: ").lower()


    if seleccion == "p":
        sesiones = int(input("Indica el numero de sesiones deseadas: "))
        Pomodoro(sesiones)

    elif seleccion == "r":
        sesiones = int(input("Indica el numero de sesiones deseadas: "))
        Ultradian_5217(sesiones)
    
    elif seleccion == "u":
        sesiones = int(input("Indica el numero de sesiones deseadas: "))
        Ultradian_5217(sesiones)
    
    elif seleccion == "l":
        sesiones = int(input("Indica los minutos que deseas: "))
        cronometro(sesiones * 60)


elif inicio == "n":
    print("No se iniciara el Cronometro")
else:
    print("Inserte un caracter Válido")