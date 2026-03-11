import time

# Cronometro base, controla todo el sistema.
def cronometro(x): #funcion de retroceso del tiempo

    while x > 0:
        x -= 1
        minutos = x // 60 #se hacen calculos separados para mostrar adecuadamente, en este caso, se hace la division // exacta de los s totales para los minutos, el % es para el resto de la division, osea, los s que sobran. La division se sigue haciendo en tiempo real cada que cambia el s inicial, para calcular correctamente.
        segundos = x % 60
        print(f"{minutos}:{segundos:02}", end='\r')#la \r es          para volver a la linea incial y sobrescribir lo que habia en esta
        time.sleep(1)#tiempo de espera

    if x == 0:
        print("Terminado")

# Sistema de funciones para el Pomodoro
def pomodoroSesion(): # Esta funcion mide cuanto debe durar una sesion de pomodoro (focus) usando la funcion de cronometro
    cronometro(25 * 60)

def descansoCorto(): #Descanso corto y descanso largo son para los descansos, tambien se hacen usando como base cronometro()
    cronometro(5 * 60)

def descansoLargo():
    cronometro(15 * 60)

#Funcion Completa del pomodoro usando las otras funciones base
def Pomodoro(y):
    for i in range(1, y+1): # inicia un ciclo de 1 al numero indicado (+1 porque for empieza de cero)
        print(f"sesion #{i}") #imprime el numero de sesion en el que estamos
        pomodoroSesion() #siepre inicia un sesion de pomodoro
        if i == y: #PRIMERO SE SESGA EL CASO ESPECIAL, ES DECIR, CUANDO DEBERIA NO HABER DESCANSO, aqui se sesga el caso de que sea la ultima sesion (el y sin el + 1 es para indicar que sea en la ultima, es decir, literal 0)
            '''
            aunque de hecho, eso se debe a que, con el +1, si es 5 ira hasta el 5, sin el +1, ira hasta 4, porque cuenta desde 0
            ahora bien, si dejo la condicion con el +1 va a contar la ultima tambien con el descanso, basicamente hay que adelantarse y que solo
            haga descanso hasta la penultima
            '''
            print("Hecho")
        else: #En caso de que no sea la ultima sesion, si debe haber descanso
            if i % 4 == 0 and i != y: # se ponen las condiciones para el descanso largo, para que sea cada 4 y mientras no sea la ultima sesion
                descansoLargo()
            else: #sino cumple ninguna de las condiciones NI ES LA ULTIMA entonces decanso normal
                descansoCorto()

# Sistema de funiones para el 52/17
def tiempoFocus1():
    cronometro(52 * 60)

def tiempoDescanso1():
    cronometro(17 * 60)
# 52/17 completo

def timer52_17(y): 
    for i in range(1, y + 1):
        print(f"sesion {i}/{y}")
        tiempoFocus1()
        if i == y:
            print("completado")
        else:
            tiempoDescanso1()

#Sistema de funciones para el Ultradian 90/20
def tiempoFocusUl():
    cronometro(9)

def tiempoDescansoUl():
    cronometro(2)
#Ultradian Completo
def Ultradian(y): 
    for i in range(1, y + 1):
        print(f"sesion {i}/{y}")
        tiempoFocusUl()
        if i == y:
            print("completado")
        else:
            tiempoDescansoUl()

y= input("Iniciar cronometro? [y][n]: ")# pregunta para el st


if y == "y" or y == "Y": #condicion de inicio o finalizacion del st


    selec = input("Selecciona el modo: Pomodoro[x] 52/17[j] Ultradian[d] Libre[v]: ")


    if selec == "x" or selec == "X":
        sesiones = int(input("Indica el numero de sesiones que quieres: "))
        Pomodoro(sesiones)

    elif selec == "j" or selec == "J":
        sesiones = int(input("Indica el numero de sesiones que quieres: "))
        timer52_17(sesiones)
        
    elif selec == "d" or selec == "D":
        sesiones = int(input("Indica el numero de sesiones que quieres: "))
        Ultradian(sesiones)


    elif selec == "v" or selec == "V":
        t = int(input("Inidica el tiempo(min): "))
        cronometro(t * 60)


elif y == "n" or y == "N":
    print("No se iniciara Cronometro")
else:#prevencion basica de errorres
    print("Inserte un caracter Valido")