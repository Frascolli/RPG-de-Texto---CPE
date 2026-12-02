# combate.py - Sistema de combate por turnos
# Parte da Pessoa A

import random

from personagem import ganhar_xp, escolher_item, usar_consumivel


def calcular_dano(ataque, defesa):
    """Dano = ataque - defesa, com uma pequena variação aleatória.
    O dano nunca é menor que 1."""
    variacao = random.randint(-2, 3)
    dano = ataque - defesa + variacao
    if dano < 1:
        dano = 1
    return dano


def foi_critico():
    """10% de chance de acerto crítico (dano em dobro)."""
    return random.randint(1, 100) <= 10


def mostrar_barra(nome, vida, vida_max):
    """Mostra uma barra de vida: Goblin     [#######-------] 15/30"""
    tamanho = 20
    if vida < 0:
        vida = 0
    cheio = int(vida / vida_max * tamanho)
    barra = "#" * cheio + "-" * (tamanho - cheio)
    print(f"{nome:<13} [{barra}] {vida}/{vida_max}")


def turno_jogador(jogador, inimigo):
    """Ataque do jogador. Tira vida do inimigo."""
    dano = calcular_dano(jogador["ataque"], inimigo["defesa"])
    if foi_critico():
        dano = dano * 2
        print("*** ACERTO CRÍTICO! ***")
    inimigo["vida"] = inimigo["vida"] - dano
    print(f"Você atacou {inimigo['nome']} e causou {dano} de dano!")


def turno_inimigo(jogador, inimigo, defendendo):
    """Ataque do inimigo. Se o jogador estiver defendendo, o dano cai pela metade."""
    dano = calcular_dano(inimigo["ataque"], jogador["defesa"])
    if defendendo:
        dano = dano // 2
        if dano < 1:
            dano = 1
        print("Você se defendeu!")
    jogador["vida"] = jogador["vida"] - dano
    print(f"{inimigo['nome']} atacou você e causou {dano} de dano!")


def batalha(jogador, inimigo):
    """Batalha completa entre o jogador e um inimigo.
    Devolve True se o jogador venceu e False se perdeu ou fugiu."""
    vida_max_inimigo = inimigo["vida"]

    print()
    print("=" * 40)
    print(f"   Um {inimigo['nome']} apareceu!")
    print("=" * 40)

    while jogador["vida"] > 0 and inimigo["vida"] > 0:
        print()
        mostrar_barra(jogador["nome"], jogador["vida"], jogador["vida_max"])
        mostrar_barra(inimigo["nome"], inimigo["vida"], vida_max_inimigo)
        print()
        print("[1] Atacar   [2] Defender   [3] Usar item   [4] Fugir")
        escolha = input("> ").strip()
        print()

        defendendo = False

        if escolha == "1":
            turno_jogador(jogador, inimigo)
        elif escolha == "2":
            defendendo = True
        elif escolha == "3":
            item_id = escolher_item(jogador, ["consumivel"], "Qual item quer usar?")
            if item_id is None:
                continue  # voltou: não gasta o turno
            if not usar_consumivel(jogador, item_id):
                continue  # não conseguiu usar: não gasta o turno
        elif escolha == "4":
            if random.randint(1, 100) <= 50:
                print("Você fugiu da batalha!")
                return False
            print("Você tentou fugir, mas não conseguiu!")
        else:
            print("Opção inválida! Digite 1, 2, 3 ou 4.")
            continue

        # Se o inimigo ainda está vivo, ele ataca
        if inimigo["vida"] > 0:
            turno_inimigo(jogador, inimigo, defendendo)

    # Fim da batalha
    print()
    if jogador["vida"] > 0:
        print(f"Você derrotou o {inimigo['nome']}!")
        print(f"Ganhou {inimigo['ouro']} de ouro.")
        jogador["inventario"].ouro = jogador["inventario"].ouro + inimigo["ouro"]
        ganhar_xp(jogador, inimigo["xp"])  # pode subir de nível aqui
        return True
    else:
        jogador["vida"] = 0
        print("Você foi derrotado...")
        return False


# ------------------------------------------------------------
# Teste: rode "python combate.py" para ver uma batalha de exemplo
# ------------------------------------------------------------
if __name__ == "__main__":
    from inimigos import gerar_inimigo
    from itens import Inventario

    inventario_teste = Inventario(ouro=50)
    inventario_teste.adicionar("pocao_vida")
    inventario_teste.adicionar("pao", 2)

    jogador_teste = {
        "nome": "Arthur",
        "classe": "guerreiro",
        "vida": 100,
        "vida_max": 100,
        "ataque": 12,
        "defesa": 5,
        "nivel": 1,
        "xp": 0,
        "inventario": inventario_teste,
        "arma": None,
        "armadura": None,
    }

    venceu = batalha(jogador_teste, gerar_inimigo(1))

    print()
    print("Resultado:", "VITÓRIA" if venceu else "DERROTA/FUGA")
    print(f"XP: {jogador_teste['xp']}  |  Ouro: {jogador_teste['inventario'].ouro}")
