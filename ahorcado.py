import random
import os

listaPalabras = ["perro","gato","tortuga","koala","hamster",] #5 palabras
totalVidas = 5
        

def limpiarPantalla():
    os.system("cls" if os.name == "nt" else "clear")
limpiarPantalla()

def palabraAleatoria():
    global rand
    rand = (random.choice(listaPalabras))
palabraAleatoria()

def palabraOculta():
    global palabra
    global oculta
    palabra = list(rand)
    oculta = list("_" * len(palabra))
    print("\n Palabra:", oculta)
palabraOculta()


def juego():
    global totalVidas
    while totalVidas > 0 and "_" in oculta:
        letraUsuario = input("\n Ingresa una letra: ").lower()
        if letraUsuario.isalpha() and len(letraUsuario) == 1:
            if letraUsuario in palabra:
                for i, letra in enumerate(palabra):
                    if letra == letraUsuario:
                        oculta[i] = letraUsuario
                        limpiarPantalla()
                print("****************")
                print("Letra correcta")
                print("****************")
                print(oculta)
                if oculta == palabra:
                    print("****************")
                    print("Ganaste!")
                    print("****************")
            else:
                limpiarPantalla()
                totalVidas = totalVidas - 1
                print("****************")
                print("Letra incorrecta")
                print("****************")
                print(f"Vidas restantes: {totalVidas}")
                print(oculta)
                if totalVidas == 0:
                    print("****************")
                    print("Perdiste, pero intentalo nuevamente!")
                    print("****************")
        else:
            print("Eso no es una letra")
juego()