import time
import sys
from datetime import datetime
import os

def escrever_lento(texto, velocidade=0.05):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(velocidade)
    print()

def coracao_animado(repeticoes=3):
    coracao = """
  💗💗       💗💗
💗💗💗💗   💗💗💗💗
💗💗💗💗💗💗💗💗💗💗
  💗💗💗💗💗💗💗💗
    💗💗💗💗💗💗
      💗💗💗💗
        💗💗
    """

    for _ in range(repeticoes):
        os.system("cls" if os.name == "nt" else "clear") # limpa a tela no Windows
        print(coracao)
        time.sleep(0.6)

        os.system("cls" if os.name == "nt" else "clear")
        print(coracao)

def main():
    try:
        dia_informado = input("\nQue dia é hoje? (formato DD/MM/AAAA): ")

        data_digitada = datetime.strptime(dia_informado, "%d/%m/%Y")
        data_especial = datetime.strptime("08/03/2026", "%d/%m/%Y")

        if data_digitada == data_especial:
            coracao_animado()
            escrever_lento("Hoje é um dia muito especial...")
            time.sleep(1)
            escrever_lento("Dia 08 de Março 🌷")
            time.sleep(1)
            escrever_lento("Feliz Dia da Mulher ✨")
            time.sleep(1)
            escrever_lento("Você é magia viva, intuição afiada e alma radiante 🔥💙")
            coracao_animado()

        elif data_digitada < data_especial:
            escrever_lento("Ainda não é 08 de março... mas seu dia vai chegar 💖")

        else:
            escrever_lento("Hoje não é dia 08 de março, mas todo dia é dia de valorizar você!")

    except ValueError:
        print("\n⚠ Formato inválido! Use exatamente DD/MM/AAAA (ex: 04/03/2026)")

if __name__ == "__main__":
    main()