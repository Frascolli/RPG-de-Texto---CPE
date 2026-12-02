# inimigos.py - Lista de inimigos e sorteio
# Parte da Pessoa A

import random

# "nivel_min" = a partir de qual nível do jogador esse inimigo pode aparecer
INIMIGOS = [
    {"nome": "Rato Gigante", "vida": 20, "ataque": 7,  "defesa": 1, "xp": 10, "ouro": 5,  "nivel_min": 1},
    {"nome": "Goblin",       "vida": 35, "ataque": 10, "defesa": 2, "xp": 18, "ouro": 10, "nivel_min": 1},
    {"nome": "Lobo",         "vida": 45, "ataque": 13, "defesa": 3, "xp": 25, "ouro": 8,  "nivel_min": 2},
    {"nome": "Esqueleto",    "vida": 55, "ataque": 15, "defesa": 5, "xp": 35, "ouro": 20, "nivel_min": 3},
    {"nome": "Orc",          "vida": 80, "ataque": 18, "defesa": 6, "xp": 50, "ouro": 30, "nivel_min": 4},
]

CHEFE = {"nome": "Dragão", "vida": 200, "ataque": 24, "defesa": 10, "xp": 200, "ouro": 500, "nivel_min": 5}


def copiar_inimigo(modelo):
    """Faz uma cópia do inimigo.
    Isso é importante: se a batalha mexesse no dicionário original,
    o próximo Goblin já nasceria com a vida zerada!"""
    return {
        "nome": modelo["nome"],
        "vida": modelo["vida"],
        "ataque": modelo["ataque"],
        "defesa": modelo["defesa"],
        "xp": modelo["xp"],
        "ouro": modelo["ouro"],
    }


def gerar_inimigo(nivel):
    """Sorteia um inimigo que combine com o nível do jogador."""
    possiveis = []
    for inimigo in INIMIGOS:
        if inimigo["nivel_min"] <= nivel:
            possiveis.append(inimigo)

    escolhido = random.choice(possiveis)
    return copiar_inimigo(escolhido)


def gerar_chefe():
    """Devolve o chefe final."""
    return copiar_inimigo(CHEFE)


# ------------------------------------------------------------
# Teste: rode "python inimigos.py"
# ------------------------------------------------------------
if __name__ == "__main__":
    for nivel in [1, 3, 5]:
        print(f"Nível {nivel}:")
        for _ in range(4):
            inimigo = gerar_inimigo(nivel)
            print(f"   {inimigo['nome']:<13} vida {inimigo['vida']:>3}  ataque {inimigo['ataque']}")
    print()
    print("Chefe:", gerar_chefe()["nome"])
