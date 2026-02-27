
# actividad_edad.py

def solicitar_edad():
    while True:
        try:
            entrada = input("Por favor, ingresa tu edad: ")
            edad = int(entrada)

            if edad < 0:
                print("Error: La edad no puede ser negativa.")
                continue
            if edad > 120:
                print("Error: Edad fuera de un rango válido.")
                continue

            print(f"Edad ingresada correctamente: {edad} años")
            return edad

        except ValueError:
            print("Error: Debes ingresar un número entero válido para la edad.")
        except TypeError:
            print("Error: Tipo de dato no válido.")


if __name__ == "__main__":
    solicitar_edad()
