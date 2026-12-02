# demo_parte_a.py - Demonstração da parte da Pessoa A
# Junta personagem + inimigos + combate numa "arena" simples.
# Rode: python demo_parte_a.py

from personagem import criar_personagem, mostrar_status
from inimigos import gerar_inimigo, gerar_chefe
from combate import batalha

NIVEL_PARA_CHEFE = 5

jogador = criar_personagem()
mostrar_status(jogador)

while True:
    print()
    print("=== ARENA ===")
    print("[1] Lutar   [2] Ver status   [3] Enfrentar o chefe   [4] Sair")
    escolha = input("> ").strip()

    if escolha == "1":
        inimigo = gerar_inimigo(jogador["nivel"])
        batalha(jogador, inimigo)

    elif escolha == "2":
        mostrar_status(jogador)

    elif escolha == "3":
        if jogador["nivel"] < NIVEL_PARA_CHEFE:
            print(f"Você precisa estar no nível {NIVEL_PARA_CHEFE} para enfrentar o chefe!")
            continue
        venceu = batalha(jogador, gerar_chefe())
        if venceu:
            print()
            print("#" * 40)
            print("   VOCÊ DERROTOU O DRAGÃO! FIM DE JOGO!")
            print("#" * 40)
            mostrar_status(jogador)
            break

    elif escolha == "4":
        print("Até a próxima!")
        break

    else:
        print("Opção inválida!")

    if jogador["vida"] <= 0:
        print()
        print("GAME OVER")
        mostrar_status(jogador)
        break
