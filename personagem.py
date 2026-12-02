# personagem.py - Criação e evolução do personagem
# Parte da Pessoa A

from itens import Inventario, buscar_item

# Atributos iniciais de cada classe
CLASSES = {
    "guerreiro": {"vida": 120, "ataque": 10, "defesa": 6,
                  "descricao": "Muita vida e defesa. Bom para iniciantes."},
    "mago":      {"vida": 80,  "ataque": 15, "defesa": 2,
                  "descricao": "Ataque muito forte, mas é frágil."},
    "arqueiro":  {"vida": 100, "ataque": 12, "defesa": 4,
                  "descricao": "Equilibrado em tudo."},
}

# Quanto cada atributo aumenta ao subir de nível
BONUS_POR_NIVEL = {
    "guerreiro": {"vida": 20, "ataque": 2, "defesa": 3},
    "mago":      {"vida": 10, "ataque": 4, "defesa": 1},
    "arqueiro":  {"vida": 15, "ataque": 3, "defesa": 2},
}


def escolher_classe():
    """Mostra as classes e pede para o jogador escolher uma.
    Repete até receber uma opção válida."""
    nomes = list(CLASSES.keys())

    print()
    print("Escolha sua classe:")
    for i, nome in enumerate(nomes, start=1):
        c = CLASSES[nome]
        print(f"  [{i}] {nome.capitalize():<10} Vida {c['vida']:>3} | "
              f"Ataque {c['ataque']:>2} | Defesa {c['defesa']}  -  {c['descricao']}")

    while True:
        escolha = input("> ").strip()
        if escolha in ["1", "2", "3"]:
            return nomes[int(escolha) - 1]
        print("Opção inválida! Digite 1, 2 ou 3.")


def criar_personagem():
    """Pergunta o nome e a classe e devolve o dicionário do jogador.
    O inventário (e o ouro) usam a classe Inventario do itens.py."""
    print("=" * 40)
    print("        CRIAÇÃO DE PERSONAGEM")
    print("=" * 40)

    nome = input("Qual é o seu nome, aventureiro? ").strip()
    while nome == "":
        nome = input("Digite um nome: ").strip()

    classe = escolher_classe()
    atributos = CLASSES[classe]

    inventario = Inventario(ouro=50)
    inventario.adicionar("pocao_vida", 2)

    jogador = {
        "nome": nome,
        "classe": classe,
        "vida": atributos["vida"],
        "vida_max": atributos["vida"],
        "ataque": atributos["ataque"],
        "defesa": atributos["defesa"],
        "nivel": 1,
        "xp": 0,
        "inventario": inventario,  # o ouro fica em jogador["inventario"].ouro
        "arma": None,              # id do item equipado (ou None)
        "armadura": None,
    }

    print()
    print(f"Bem-vindo, {nome} o {classe}!")
    return jogador


def xp_necessario(nivel):
    """XP total que precisa juntar para passar do nível atual.
    Nível 1 -> 50, nível 2 -> 100, nível 3 -> 150..."""
    return nivel * 50


def nome_equipado(item_id):
    """Nome do item equipado, ou "nenhuma" se não tiver nada."""
    if item_id is None:
        return "nenhuma"
    item = buscar_item(item_id)
    return f"{item.nome} (+{item.valor})"


def mostrar_status(jogador):
    """Mostra todas as informações do jogador."""
    inv = jogador["inventario"]
    print()
    print("-" * 40)
    print(f"  {jogador['nome']} - {jogador['classe'].capitalize()} nível {jogador['nivel']}")
    print("-" * 40)
    print(f"  Vida:     {jogador['vida']}/{jogador['vida_max']}")
    print(f"  Ataque:   {jogador['ataque']}")
    print(f"  Defesa:   {jogador['defesa']}")
    print(f"  XP:       {jogador['xp']}/{xp_necessario(jogador['nivel'])}")
    print(f"  Ouro:     {inv.ouro}")
    print(f"  Arma:     {nome_equipado(jogador['arma'])}")
    print(f"  Armadura: {nome_equipado(jogador['armadura'])}")
    print(f"  Itens:    {inv.total_itens()}/{inv.capacidade}")
    print("-" * 40)


def subir_nivel(jogador):
    """Aumenta o nível e os atributos de acordo com a classe.
    A vida é recuperada por completo."""
    bonus = BONUS_POR_NIVEL[jogador["classe"]]

    jogador["nivel"] = jogador["nivel"] + 1
    jogador["vida_max"] = jogador["vida_max"] + bonus["vida"]
    jogador["ataque"] = jogador["ataque"] + bonus["ataque"]
    jogador["defesa"] = jogador["defesa"] + bonus["defesa"]
    jogador["vida"] = jogador["vida_max"]

    print()
    print("*" * 40)
    print(f"   SUBIU PARA O NÍVEL {jogador['nivel']}!")
    print(f"   Vida máx +{bonus['vida']}  |  Ataque +{bonus['ataque']}  |  Defesa +{bonus['defesa']}")
    print("   Sua vida foi totalmente recuperada!")
    print("*" * 40)


def ganhar_xp(jogador, quantidade):
    """Soma XP e sobe de nível quantas vezes for preciso.
    O XP que sobrar passa para o próximo nível."""
    jogador["xp"] = jogador["xp"] + quantidade
    print(f"+{quantidade} XP")

    while jogador["xp"] >= xp_necessario(jogador["nivel"]):
        jogador["xp"] = jogador["xp"] - xp_necessario(jogador["nivel"])
        subir_nivel(jogador)


# ------------------------------------------------------------
# Itens: usar e equipar (ligação com o itens.py do colega)
# ------------------------------------------------------------

def itens_do_tipo(jogador, tipos):
    """Devolve a lista de ids dos itens do inventário que são de algum dos tipos."""
    encontrados = []
    for item_id in jogador["inventario"].itens:
        if buscar_item(item_id).tipo in tipos:
            encontrados.append(item_id)
    return encontrados


def escolher_item(jogador, tipos, titulo):
    """Mostra um menu numerado com os itens dos tipos pedidos.
    Devolve o id escolhido, ou None se não tiver itens ou se o jogador voltar."""
    opcoes = itens_do_tipo(jogador, tipos)
    if not opcoes:
        print("Você não tem itens para isso!")
        return None

    print(titulo)
    for i, item_id in enumerate(opcoes, start=1):
        item = buscar_item(item_id)
        qtd = jogador["inventario"].itens[item_id]
        print(f"  [{i}] {item.nome} x{qtd} - {item.descricao}")
    print("  [0] Voltar")

    while True:
        escolha = input("> ").strip()
        if escolha == "0":
            return None
        if escolha.isdigit() and 1 <= int(escolha) <= len(opcoes):
            return opcoes[int(escolha) - 1]
        print("Opção inválida!")


def usar_consumivel(jogador, item_id):
    """Usa um item consumível (cura a vida) e tira ele do inventário.
    Devolve True se usou e False se não deu."""
    item = buscar_item(item_id)
    if item is None or not jogador["inventario"].tem(item_id):
        print("Você não tem esse item.")
        return False
    if item.tipo != "consumivel":
        print("Esse item não pode ser usado.")
        return False
    if jogador["vida"] == jogador["vida_max"]:
        print("Sua vida já está cheia!")
        return False

    vida_antes = jogador["vida"]
    jogador["vida"] = jogador["vida"] + item.valor
    if jogador["vida"] > jogador["vida_max"]:
        jogador["vida"] = jogador["vida_max"]
    jogador["inventario"].remover(item_id)

    print(f"Você usou {item.nome} e recuperou {jogador['vida'] - vida_antes} de vida!")
    return True


def equipar(jogador, item_id):
    """Equipa uma arma (soma no ataque) ou armadura (soma na defesa).
    O item sai do inventário e o que estava equipado antes volta para ele."""
    item = buscar_item(item_id)
    inv = jogador["inventario"]
    if item is None or not inv.tem(item_id):
        print("Você não tem esse item.")
        return False

    if item.tipo == "arma":
        espaco = "arma"
        atributo = "ataque"
    elif item.tipo == "armadura":
        espaco = "armadura"
        atributo = "defesa"
    else:
        print("Esse item não pode ser equipado.")
        return False

    inv.remover(item_id)

    antigo_id = jogador[espaco]
    if antigo_id is not None:
        antigo = buscar_item(antigo_id)
        jogador[atributo] = jogador[atributo] - antigo.valor
        inv.adicionar(antigo_id)
        print(f"Você guardou {antigo.nome} no inventário.")

    jogador[espaco] = item_id
    jogador[atributo] = jogador[atributo] + item.valor
    print(f"Você equipou {item.nome}! {atributo.capitalize()} +{item.valor}")
    return True


# ------------------------------------------------------------
# Teste: rode "python personagem.py"
# ------------------------------------------------------------
if __name__ == "__main__":
    heroi = criar_personagem()
    mostrar_status(heroi)

    print("\nTestando ganho de 130 de XP (deve subir 2 níveis)...")
    ganhar_xp(heroi, 130)

    print("\nTestando equipar Adaga e depois Espada...")
    heroi["inventario"].adicionar("adaga")
    heroi["inventario"].adicionar("espada_ferro")
    equipar(heroi, "adaga")
    equipar(heroi, "espada_ferro")
    mostrar_status(heroi)
    print(heroi["inventario"].listar())
