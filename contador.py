from datetime import datetime
import os

ARQUIVO = "contador.txt"

def salvar_data ():
    hoje = datetime.now().strftime("%Y-%m-%d")

    with open(ARQUIVO, "w") as arquivo:
        arquivo.write(hoje)

def ler_data():
    with open(ARQUIVO,"r") as arquivo:
        return arquivo.read()

if not os.path.exists(ARQUIVO):
    salvar_data()

def dias_sem_vicio():
    data = ler_data()

    inicio = datetime.strptime(data, "%Y-%m-%d")

    hoje = datetime.now()

    dias = (hoje - inicio).days

    return dias

print("=" * 30)
print("CONTADOR DE DIAS")
print("=" * 30)

print(f"\nVocê está há {dias_sem_vicio()} dias sem o vício.\n")

print("1 - Reiniciar contador")
print("2 - Sair")

opcao = input ("\nEscolha: ")

if opcao == "1":
    salvar_data()
    print("\nContador reinciado.")
 
