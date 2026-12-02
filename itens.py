"""
Sistema de Itens - catálogo de itens e inventário do jogador.
"""
from dataclasses import dataclass


@dataclass
class Item:
    id: str
    nome: str
    descricao: str
    tipo: str          # "arma", "armadura", "consumivel", "misc"
    preco: int         # preço base em ouro
    valor: int = 0     # dano, defesa ou cura, dependendo do tipo

    def __str__(self):
        return f"{self.nome} ({self.tipo}) - {self.preco} ouro"


# ---------- Catálogo ----------
CATALOGO = {
    "espada_ferro": Item("espada_ferro", "Espada de Ferro", "Uma espada simples, mas confiável.", "arma", 50, valor=8),
    "adaga":        Item("adaga", "Adaga", "Leve e rápida.", "arma", 25, valor=4),
    "escudo_mad":   Item("escudo_mad", "Escudo de Madeira", "Melhor que nada.", "armadura", 30, valor=3),
    "pocao_vida":   Item("pocao_vida", "Poção de Vida", "Recupera 20 de vida.", "consumivel", 15, valor=20),
    "pao":          Item("pao", "Pão", "Recupera 5 de vida.", "consumivel", 3, valor=5),
    "tocha":        Item("tocha", "Tocha", "Ilumina lugares escuros.", "misc", 5),
    "corda":        Item("corda", "Corda", "Útil para escalar.", "misc", 8),
}


def buscar_item(item_id):
    """Retorna o Item do catálogo ou None se não existir."""
    return CATALOGO.get(item_id)


# ---------- Inventário ----------
class Inventario:
    def __init__(self, ouro=0, capacidade=20):
        self.itens = {}          # item_id -> quantidade
        self.ouro = ouro
        self.capacidade = capacidade

    def total_itens(self):
        return sum(self.itens.values())

    def adicionar(self, item_id, qtd=1):
        item = buscar_item(item_id)
        if not item:
            return False, f"Item '{item_id}' não existe."
        if self.total_itens() + qtd > self.capacidade:
            return False, "Seu inventário está cheio."
        self.itens[item_id] = self.itens.get(item_id, 0) + qtd
        return True, f"Você pegou {qtd}x {item.nome}."

    def remover(self, item_id, qtd=1):
        if self.itens.get(item_id, 0) < qtd:
            return False, "Você não tem itens suficientes."
        self.itens[item_id] -= qtd
        if self.itens[item_id] == 0:
            del self.itens[item_id]
        return True, f"Removido {qtd}x {buscar_item(item_id).nome}."

    def tem(self, item_id, qtd=1):
        return self.itens.get(item_id, 0) >= qtd

    def listar(self):
        if not self.itens:
            return f"Inventário vazio. Ouro: {self.ouro}"
        linhas = [f"=== Inventário ({self.total_itens()}/{self.capacidade}) ==="]
        for item_id, qtd in self.itens.items():
            linhas.append(f"  {qtd}x {buscar_item(item_id).nome}")
        linhas.append(f"Ouro: {self.ouro}")
        return "\n".join(linhas)


if __name__ == "__main__":
    inv = Inventario(ouro=100)
    print(inv.adicionar("espada_ferro")[1])
    print(inv.adicionar("pocao_vida", 3)[1])
    print(inv.remover("pocao_vida")[1])
    print(inv.listar())
