# actividad_edad.py

import time
import datetime

# ============================================================
# 🥚 EASTER EGG — Solo para ojos curiosos...
#    Si estás leyendo esto en lugar de estudiar,
#    técnicamente ESTO también es estudiar. 😏
#    Bienvenido, colega del try/except y el Stack Overflow.
# ============================================================

_EASTER_EGGS = {
    42: {
        "msg": "La respuesta a la vida, el universo y... ¿por qué Python usa indentación?",
        "arte": [
            "  ╔══════════════════════════════════════════╗",
            "  ║  🌌  LA RESPUESTA ES: 42  🌌              ║",
            "  ║  (Pero el profe igual te pide el proceso) ║",
            "  ╚══════════════════════════════════════════╝",
        ]
    },
    0: {
        "msg": "¡0 años! Como tu primer proyecto en Python: lleno de potencial y bugs.",
        "arte": [
            "  👶  Edad = 0  →  Como un script recién creado",
            "  📄  Estado: Sin errores... todavía.",
            "  🐍  Iniciando intérprete de vida...",
        ]
    },
    18: {
        "msg": "18 años. Oficialmente mayor de edad y oficialmente sin excusas para no aprender git.",
        "arte": [
            "  🎂  Achievement: Mayor de edad",
            "  📌  Tarea pendiente: Aprender git de una vez",
            "  ☕  Combustible recomendado: café",
        ]
    },
    22: {
        "msg": "22 años. La edad en que uno trabaja, estudia y aun así encuentra tiempo para debuggear a las 2am.",
        "arte": [
            "  🌙  22 años — Modo noche activado",
            "  💻  Estado: Trabajando + Estudiando + Viviendo",
            "  🐛  Bug actual: El de siempre. Lo vas a encontrar.",
        ]
    },
    30: {
        "msg": "30 años. La edad en que uno empieza a escribir comentarios en el código... por fin.",
        "arte": [
            "  🧑‍💻  30 años → Senior en progreso",
            "  📝  Hábito nuevo: Comentar el código",
            "  🏆  Ya no le preguntas a mamá qué comer. Sí le preguntas a Stack Overflow.",
        ]
    },
    99: {
        "msg": "¡99 años programando! Seguramente conociste Python antes que Guido van Rossum.",
        "arte": [
            "  🧓  MODO LEGACY ACTIVADO",
            "  📟  Experiencia: Pascal → C → Java → Python",
            "  🏅  Achievement: 'Sobrevivió 99 semestres de programación'",
        ]
    },
    404: {
        "msg": "ERROR 404: Edad no encontrada. Clásico. Ya lo conoces bien, ¿verdad?",
        "arte": [
            "  ╔══════════════════════════╗",
            "  ║   ERROR 404              ║",
            "  ║   Edad no encontrada     ║",
            "  ║   (Como tu tarea a veces)║",
            "  ╚══════════════════════════╝",
        ]
    },
    666: {
        "msg": "¡666! La edad que uno siente cuando el profe dice 'entrégalo para mañana'.",
        "arte": [
            "  🔥  ALERTA: ENTREGA MAÑANA DETECTADA  🔥",
            "  📁  Abriendo VSCode... Chrome... Stack Overflow...",
            "  ☕  Activando modo: 'Café infinito y fe en uno mismo'",
        ]
    },
}

_CONTADOR_INTENTOS = [0]


def _mostrar_easter_egg(edad: int) -> bool:
    if edad in _EASTER_EGGS:
        egg = _EASTER_EGGS[edad]
        print()
        print("  ✨ ¡Momento especial! ✨")
        for linea in egg["arte"]:
            print(linea)
            time.sleep(0.07)
        print(f"  💬 {egg['msg']}")
        print()
        return True
    return False


def _chiste_del_dia() -> str:
    chistes = [
        "¿Por qué el programador dejó su trabajo? Porque no le daban arrays... perdón, aumentos. 🙃",
        "Un estudiante le dice a otro: 'No entiendo los bucles.' El otro responde: 'No entiendo los bucles.' 🔁",
        "Mi código funciona y no sé por qué. Mi código no funciona y tampoco sé por qué. 🤷",
        "El profesor: 'Comenta tu código.' Yo: '# esto hace cosas importantes'. ✍️",
        "Stack Overflow me crio. Python me enseñó. El café me sostiene. ☕",
        "Fase 1: No entiendo nada. Fase 2: Algo entiendo. Fase 3: Funciona y no toqué nada. 🎉",
        "Estudiar programación trabajando es como correr una maratón mientras estudias para la maratón. 🏃",
    ]
    return chistes[datetime.date.today().day % len(chistes)]


def _es_primo(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def solicitar_edad():
    _CONTADOR_INTENTOS[0] += 1

    # 🥚 Easter egg: persistencia estudiantil
    if _CONTADOR_INTENTOS[0] == 5:
        print()
        print("  🏅 ¡LOGRO DESBLOQUEADO: 'Espíritu Estudiantil'!")
        print("  5 intentos y no te rendiste. Eso se llama debugging, no fracaso. 💪")
        print()

    while True:
        try:
            entrada = input("Por favor, ingresa tu edad: ")

            lower = entrada.strip().lower()

            # 🥚 Easter egg: palabras clave secretas
            if lower in ("profe", "profesor", "examen", "parcial"):
                print()
                print("  😰 ¡Modo pánico académico activado!")
                print("  📖  Abriendo apuntes... buscando en Drive... rezando...")
                print("  💡  Tip: Siempre estudia el último tema. Siempre cae.")
                print()
                continue

            if lower in ("trabajo", "jefe", "reunión", "reunion"):
                print()
                print("  😅  Ah sí, el otro trabajo... ese que paga mientras estudias.")
                print("  ⚡  Modo multitarea: ON")
                print("  ☕  Nivel de café requerido: ALTO")
                print()
                continue

            if lower == "chiste":
                print(f"\n  🎭 Chiste del día:\n  {_chiste_del_dia()}\n")
                continue

            if lower in ("help", "ayuda", "?"):
                print()
                print("  🔍 Comandos secretos disponibles:")
                print("     chiste    → Chiste de programación del día")
                print("     profe     → Modo pánico académico 😰")
                print("     trabajo   → Modo multitarea ⚡")
                print("     (También prueba edades especiales...)")
                print()
                continue

            edad = int(entrada)

            if edad < 0:
                print("Error: La edad no puede ser negativa.")
                if edad < -10:
                    print("  (Las deudas de sueño sí pueden ser negativas, pero no la edad. 😅)")
                continue

            if edad > 120:
                print("Error: Edad fuera de un rango válido.")
                if edad == 404:
                    _mostrar_easter_egg(404)
                elif edad == 666:
                    _mostrar_easter_egg(666)
                else:
                    print("  (Ni con todo el café del mundo se vive tanto. 😂)")
                continue

            # 🥚 Verificar easter eggs numéricos
            _mostrar_easter_egg(edad)

            print(f"Edad ingresada correctamente: {edad} años")
            return edad

        except ValueError:
            print("Error: Debes ingresar un número entero válido para la edad.")
            print("  (Un int, como dice el profe. No un str, no un float. Un int.) 🐍")
        except TypeError:
            print("Error: Tipo de dato no válido.")
        except KeyboardInterrupt:
            # 🥚 Easter egg para Ctrl+C
            print()
            print("\n  🚪 Ctrl+C... ¿Cerrando el programa como cierras el IDE cuando el profe se acerca?")
            print("  💡  Escribe 'chiste' si necesitas un respiro.")
            print("  (Ctrl+C de nuevo para salir de verdad.)\n")


# ============================================================
# 🥚 EASTER EGG FINAL: Si tu edad es número primo,
#    eres oficialmente "indivisible" — como el tiempo
#    que le dedicas a este curso trabajando y estudiando.
# ============================================================

if __name__ == "__main__":
    print()
    print("=" * 48)
    print("  🐍 Sistema de Verificación de Edad v1.0")
    print("  💡 Tip: hay secretos esperando ser descubiertos")
    print("=" * 48)
    print()

    resultado = solicitar_edad()

    if _es_primo(resultado):
        print()
        print(f"  🔢 ¡{resultado} es un número PRIMO!")
        print("  Indivisible, como el esfuerzo de quien trabaja y estudia al mismo tiempo. 🎖️")

    print()
    print("  ¡Hasta pronto! Sigue adelante — el código que hoy no entiendes,")
    print("  mañana lo vas a explicar tú. 🚀")
    print()
