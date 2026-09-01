/* Faltaria mirar como gestionar  los tiempos, cuando duermes tambien tiene luego mas hambre
tambien hay que comentar todo */

import time
import random

class Tamagotchi:
    def __init__(self, nombre):
        self.nombre = nombre
        self.hambre = 10
        self.felicidad = 10
        self.sueno = 10
        self.nivel = 1
        self.tiempo_vivo = 0

    def mostrar_estado(self):
        print(f"\n🐱 {self.nombre} — Nivel {self.nivel}")
        print(f"Hambre:     {self.hambre}/10")
        print(f"Felicidad:  {self.felicidad}/10")
        print(f"Sueño:      {self.sueno}/10")

    def comer(self):
        self.hambre = min(10, self.hambre + 3)
        print("🍗 El gatito ha comido.")

    def jugar(self):
        self.felicidad = min(10, self.felicidad + 3)
        self.hambre = max(0, self.hambre - 1)
        print("🎮 Has jugado con el gatito.")

    def dormir(self):
        self.sueno = min(10, self.sueno + 4)
        print("😴 El gatito ha dormido.")

    def degradar(self):
        # Baja todas las barras cada 10 minutos simulados
        self.hambre = max(0, self.hambre - 1)
        self.felicidad = max(0, self.felicidad - 1)
        self.sueno = max(0, self.sueno - 1)

        # Baja una barra aleatoria cada 5 minutos simulados
        barra = random.choice(["hambre", "felicidad", "sueno"])
        setattr(self, barra, max(0, getattr(self, barra) - 1))

    def comprobar_nivel(self):
        if self.hambre > 7 and self.felicidad > 7 and self.sueno > 7:
            self.nivel += 1
            print(f"✨ ¡{self.nombre} ha subido al nivel {self.nivel}!")

def main():
    gato = Tamagotchi("Mochi")

    while True:
        gato.mostrar_estado()
        print("\nAcciones:")
        print("1. Dar de comer")
        print("2. Jugar")
        print("3. Dormir")
        print("4. Esperar (simular tiempo)")

        opcion = input("Elige una acción: ")

        if opcion == "1":
            gato.comer()
        elif opcion == "2":
            gato.jugar()
        elif opcion == "3":
            gato.dormir()
        elif opcion == "4":
            print("⏳ Pasan 5 minutos...")
            gato.degradar()
        else:
            print("Opción no válida.")

        gato.comprobar_nivel()

        time.sleep(1)

if __name__ == "__main__":
    main()
