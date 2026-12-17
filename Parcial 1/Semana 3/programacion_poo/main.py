
# Programa principal
# Gestión de mascotas utilizando POO

# Importamos la clase Mascota
from mascota import Mascota

# Creamos dos objetos de la clase Mascota
mascota1 = Mascota("Max", "Perro", 5)
mascota2 = Mascota("Michi", "Gato", 3)

# Mostramos la información de cada mascota
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()
