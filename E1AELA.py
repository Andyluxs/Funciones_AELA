import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("ANDERSON ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLUE)

def greet():
    """Función que muestra el saluco ¡Hola amiga! por pantalla."""
    print('¡Hola amiga!')
    return

greet()















