import pyfiglet
from colorama import init, Fore, Back, Style
init()

titulo = pyfiglet.figlet_format("ANDERSON ")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)

print(Fore.BLUE)

def invoice(amount, vat=21):
    """Función de aplica el IVA a una factura.
    Parametros
    amount: Es la cantidad sin IVA
    vat: Es el porcentaje de IVA
    Devuelve el total de la factura una vez aplicado el IVA.
    """
    return amount + amount*vat/100

print(invoice(1000,10))
print(invoice(1000))













