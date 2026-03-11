import time

TEST = True #prueba de testeo

if TEST: #sin el == porque ya es booleano
    pomodoroFocus = 10
    pomodoroDescanso = 5
    pomodoroDescansoL = 7

    focus5217 = 5
    descanso5217 = 2

    ultradianFocus = 5
    ultradianDescanso = 2
else:
    pomodoroFocus = 25 * 60
    pomodoroDescanso = 5 * 60
    pomodoroDescansoL = 15 * 60

    focus5217 = 52 * 60
    descanso5217 = 17 * 60

    ultradianFocus = 90 * 60
    ultradianDescanso = 20 * 60

def cronometro(tiempo):#Funcion base que controla como se maneja el tiempo
    while tiempo > 0:
        tiempo -= 1
        minutos = tiempo // 60 #uso de division exacta y resto para mostrar el tiempo en MM:SS
        segundos = tiempo % 60#la division se hace en cada iteracion, por eso cambia
        print(f"{minutos:02}:{segundos:02}", end='\r') #\r es para sobreescribir la linea
        time.sleep(1) 
    print("Hecho")#una vez sale del while, se finaliza

def modos(nombre, focus, descanso, sesiones, descanso_largo=None): #funcion general que abarca todos los modos posibles, con el modo de descanso largo opcional
    for sesion in range(1, sesiones+1): #dado que en range se empieza desde 0, el +1 es para que se comprenda visualmente lo que se ve
        print(f"sesion {sesion}/{sesiones}")
        cronometro(focus)
        if sesion  == sesiones: #primero se trata el caso del final, o el caso limite
            print(f"{nombre} Completado")
        else:
            if descanso_largo is not None and sesion % 4 == 0: #de nuevo, el caso raro, se hace todo el filtro para que el caso solo ocurra cuando se requiera, no se pone la de si no es en el final, porque esa condicion ya existe
                cronometro(descanso_largo)
            else:
                cronometro(descanso)
#UI
inicio = input("¿Deseas Iniciar el cronometro? [y/n]: ").lower()


if inicio == "y":


    seleccion = input("Puedes seleccionar uno de los modos a continuacion:\nPomodoro[p]\n52/17 Rule[r]\nUltradian Rhytm[u]\nCronometro Libre[l]\nSelección: ").lower()


    if seleccion == "p":
        sesiones = int(input("Indica el numero de sesiones deseadas: "))
        modos("Pomodoro", pomodoroFocus, pomodoroDescanso, sesiones, pomodoroDescansoL) #aqui es donde se especifican las condiciones de cada modo

    elif seleccion == "r":
        sesiones = int(input("Indica el numero de sesiones deseadas: "))
        modos("52/17 Rule", focus5217, descanso5217, sesiones)
    
    elif seleccion == "u":
        sesiones = int(input("Indica el numero de sesiones deseadas: "))
        modos("Ultradian Rhytm", ultradianFocus, ultradianDescanso, sesiones)
    
    elif seleccion == "l":
        minutos = int(input("Indica los minutos que deseas: "))
        cronometro(minutos * 60)


elif inicio == "n":
    print("No se iniciara el Cronometro")
else:
    print("Inserte un caracter Válido")