# main.py - O jogo completo
# Junta a parte da Pessoa A (personagem, inimigos, combate)
# com a parte da Pessoa B (mundo, itens, loja).
# Rode: python main.py

import random

from personagem import criar_personagem, mostrar_status, escolher_item, usar_consumivel, equipar
from inimigos import gerar_inimigo, gerar_chefe
from combate import batalha
from mundo import criar_mundo, DIRECOES
from loja import criar_loja_mercado
from itens import buscar_item

# Chance (em %) de aparecer um inimigo ao entrar em cada local.
# Locais que não estão aqui são seguros.
CHANCE_INIMIGO = {
    "floresta": 40,
    "floresta_o": 40,
    "floresta_l": 40,
    "caverna": 60,
}

LOCAL_DO_CHEFE = "caverna"


def mostrar_ajuda():
    print()
    print("Comandos:")
    print("  norte / sul / leste / oeste  (ou n, s, l, o)  - andar")
    print("  voltar    - voltar pelo caminho de onde veio (ou v)")
    print("  mapa      - ver o mapa dos lugares que você já explorou")
    print("  olhar     - descrever o lugar onde você está")
    print("  pegar     - pegar os itens do chão")
    print("  status    - ver seu personagem")
    print("  inv       - ver seu inventário")
    print("  usar      - usar um item de cura")
    print("  equipar   - equipar uma arma ou armadura")
    print("  loja      - abrir a loja (só na Loja de Pedravale)")
    print("  chefe     - enfrentar o Dragão (só na Caverna)")
    print("  ajuda     - mostrar esta lista")
    print("  sair      - fechar o jogo")


def pegar_itens(jogador, local):
    """Coloca no inventário os itens que estão no chão do local."""
    if not local.itens:
        print("Não há nada aqui para pegar.")
        return

    sobraram = []
    for item_id in local.itens:
        ok, mensagem = jogador["inventario"].adicionar(item_id)
        print(mensagem)
        if not ok:
            sobraram.append(item_id)  # inventário cheio: o item fica no chão
    local.itens = sobraram


def mostrar_itens_para_vender(jogador, loja):
    """Lista os itens do jogador com o id e o preço que a loja paga."""
    inv = jogador["inventario"]
    if not inv.itens:
        print("Você não tem itens para vender.")
        return
    print("Seus itens:")
    for item_id, qtd in inv.itens.items():
        item = buscar_item(item_id)
        print(f"  [{item_id}] {item.nome} x{qtd} - a loja paga {loja.preco_venda(item_id)} ouro")


def abrir_loja(jogador, loja):
    """Menu da loja. Usa a classe Loja do loja.py."""
    inv = jogador["inventario"]
    while True:
        print()
        print(loja.listar())
        print(f"Seu ouro: {inv.ouro}")
        print("Comandos: comprar <id> | vender <id> | itens | sair")
        print("Exemplo: comprar pocao_vida")

        partes = input("loja> ").strip().lower().split()
        if not partes:
            continue
        acao = partes[0]

        if acao == "sair":
            print("Volte sempre!")
            return
        elif acao == "itens":
            mostrar_itens_para_vender(jogador, loja)
        elif acao in ["comprar", "vender"]:
            if len(partes) < 2:
                print(f"Diga qual item. Exemplo: {acao} pocao_vida")
                continue
            if acao == "comprar":
                ok, mensagem = loja.comprar(inv, partes[1])
            else:
                ok, mensagem = loja.vender(inv, partes[1])
            print(mensagem)
        else:
            print("Comando inválido.")


def andar(jogador, mundo, direcao):
    """Move o jogador e talvez começa uma batalha."""
    ok, mensagem = mundo.mover(direcao)
    print(mensagem)
    if not ok:
        return

    if mundo.atual.id == LOCAL_DO_CHEFE:
        print("Lá no fundo, algo enorme respira... Digite 'chefe' para enfrentar o Dragão.")

    chance = CHANCE_INIMIGO.get(mundo.atual.id, 0)
    if random.randint(1, 100) <= chance:
        batalha(jogador, gerar_inimigo(jogador["nivel"]))


def main():
    print()
    print("#" * 40)
    print("       A LENDA DE PEDRAVALE")
    print("#" * 40)
    print()

    jogador = criar_personagem()
    mundo = criar_mundo()
    loja = criar_loja_mercado()

    mostrar_ajuda()
    print(mundo.descrever())

    while True:
        comando = input("\n> ").strip().lower()

        if comando == "":
            continue

        elif comando in DIRECOES or comando in ["voltar", "v"]:
            andar(jogador, mundo, comando)

        elif comando == "mapa":
            print(mundo.mapa())

        elif comando == "olhar":
            print(mundo.descrever())

        elif comando == "pegar":
            pegar_itens(jogador, mundo.atual)

        elif comando == "status":
            mostrar_status(jogador)

        elif comando in ["inv", "inventario", "inventário"]:
            print(jogador["inventario"].listar())

        elif comando == "usar":
            item_id = escolher_item(jogador, ["consumivel"], "Qual item quer usar?")
            if item_id is not None:
                usar_consumivel(jogador, item_id)

        elif comando == "equipar":
            item_id = escolher_item(jogador, ["arma", "armadura"], "Qual item quer equipar?")
            if item_id is not None:
                equipar(jogador, item_id)

        elif comando == "loja":
            if mundo.atual.tem_loja:
                abrir_loja(jogador, loja)
            else:
                print("Não há loja aqui. A Loja de Pedravale fica a leste da Vila.")

        elif comando == "chefe":
            if mundo.atual.id != LOCAL_DO_CHEFE:
                print("O Dragão está na Caverna Antiga.")
                continue
            venceu = batalha(jogador, gerar_chefe())
            if venceu:
                print()
                print("#" * 40)
                print("  VOCÊ DERROTOU O DRAGÃO!")
                print("  Pedravale está salva. FIM DE JOGO!")
                print("#" * 40)
                mostrar_status(jogador)
                break

        elif comando == "ajuda":
            mostrar_ajuda()

        elif comando == "sair":
            print("Até a próxima!")
            break

        else:
            print("Não entendi. Digite 'ajuda' para ver os comandos.")

        # Depois de qualquer ação, verifica se o jogador morreu
        if jogador["vida"] <= 0:
            print()
            print("=" * 40)
            print("              GAME OVER")
            print("=" * 40)
            mostrar_status(jogador)
            break


if __name__ == "__main__":
    main()
    # Segura a janela aberta no final (importante no .exe: sem isso ela fecha sozinha)
    input("\nAperte Enter para fechar...")
