from colorama import Fore

qtd_litros = int(input("Digite o nível de água do reservatório (digite em litros): "))


def definir_alerta(qtd_litros):
    if qtd_litros <= 20:
        return Fore.RED + "Nível muito baixo (CRÍTICO!)"
    elif qtd_litros <= 40:
        return Fore.YELLOW + "Nível baixo"
    elif qtd_litros <= 70:
        return Fore.GREEN + "Nível médio"
    elif qtd_litros <= 90:
        return Fore.CYAN + "Nível alto"
    else:
        return Fore.BLUE + "Nível muito alto (ALERTA!)"

alerta = definir_alerta(qtd_litros)
print(alerta)



