"""
Sistema de Loja - comprar e vender itens.
Depende de itens.py.
"""
from itens import buscar_item, Inventario


class Loja:
    def __init__(self, nome, estoque, taxa_venda=0.5):
        self.nome = nome
        self.estoque = estoque          # item_id -> quantidade
        self.taxa_venda = taxa_venda    # a loja paga 50% do preço quando você vende

    def preco_venda(self, item_id):
        return int(buscar_item(item_id).preco * self.taxa_venda)

    def listar(self):
        linhas = [f"=== {self.nome} ==="]
        for item_id, qtd in self.estoque.items():
            item = buscar_item(item_id)
            linhas.append(f"  [{item_id}] {item.nome} - {item.preco} ouro (estoque: {qtd})")
        return "\n".join(linhas)

    def comprar(self, inv: Inventario, item_id, qtd=1):
        item = buscar_item(item_id)
        if not item or self.estoque.get(item_id, 0) < qtd:
            return False, "A loja não tem esse item (ou não tem o suficiente)."
        custo = item.preco * qtd
        if inv.ouro < custo:
            return False, f"Ouro insuficiente. Custa {custo}, você tem {inv.ouro}."

        ok, msg = inv.adicionar(item_id, qtd)
        if not ok:
            return False, msg
        inv.ouro -= custo
        self.estoque[item_id] -= qtd
        return True, f"Você comprou {qtd}x {item.nome} por {custo} ouro."

    def vender(self, inv: Inventario, item_id, qtd=1):
        if not inv.tem(item_id, qtd):
            return False, "Você não tem esse item pra vender."
        ganho = self.preco_venda(item_id) * qtd
        inv.remover(item_id, qtd)
        inv.ouro += ganho
        self.estoque[item_id] = self.estoque.get(item_id, 0) + qtd
        return True, f"Você vendeu {qtd}x {buscar_item(item_id).nome} por {ganho} ouro."


def criar_loja_mercado():
    return Loja("Loja do Mercado", {
        "espada_ferro": 2,
        "adaga": 3,
        "escudo_mad": 2,
        "pocao_vida": 10,
        "pao": 20,
        "corda": 5,
    })


if __name__ == "__main__":
    inv = Inventario(ouro=100)
    loja = criar_loja_mercado()
    print(loja.listar())
    print(loja.comprar(inv, "espada_ferro")[1])
    print(loja.comprar(inv, "pocao_vida", 2)[1])
    print(loja.vender(inv, "pocao_vida")[1])
    print(loja.comprar(inv, "espada_ferro", 2)[1])
    print(inv.listar())
