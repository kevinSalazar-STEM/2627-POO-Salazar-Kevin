class Jugador:

    def __init__(self, nombre, equipo, vida, municion):
        self.nombre = nombre
        self.equipo = equipo
        self.vida = vida
        self.municion = municion

    def recibir_daño(self, daño):
        self.vida = self.vida - daño

    def disparar(self):
        self.municion = self.municion - 1
        print("\n--- DISPARO ---")
        print(self.nombre, "realizó un disparo.")
        print("Munición restante:", self.municion)

jugador1 = Jugador("GIGN", "CT", 100, 30)
jugador2 = Jugador("Elite Crew", "T", 100, 30)

print("========== ESTADO INICIAL ==========")
print(jugador1.nombre, "| Equipo:", jugador1.equipo)
print("Vida:", jugador1.vida)
print("Munición:", jugador1.municion)

print("\n========== COMBATE ==========")

jugador1.recibir_daño(30)
print("GIGN recibió 30 puntos de daño.")
print("Vida restante:", jugador1.vida)

jugador1.recibir_daño(20)
print("GIGN recibió 20 puntos de daño.")
print("Vida restante:", jugador1.vida)

jugador1.disparar()

print("\n=========== ESTADO DEL ENEMIGO ==========")
print(jugador2.nombre, "| Equipo:", jugador2.equipo)
print("Vida:", jugador2.vida)
print("Munición:", jugador2.municion)