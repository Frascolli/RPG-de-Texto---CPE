"""
Sistema de Mundo - locais, descrições, movimentação e mapa.

Layout atual (norte pra cima):

                    [ Caverna ]
    [Flor. Oeste]   [Floresta ]   [Flor. Leste]
                    [  Vila   ]   [   Loja    ]
"""
from dataclasses import dataclass, field
from itens import buscar_item


@dataclass
class Local:
    id: str
    nome: str
    curto: str                                   # nome curto usado no mapa
    descricao: str
    pos: tuple                                   # (x, y) no mapa; y cresce pro norte
    saidas: dict = field(default_factory=dict)   # direção -> id do local
    itens: list = field(default_factory=list)    # ids de itens no chão
    tem_loja: bool = False
    visitado: bool = False


# Atalhos aceitos -> direção
DIRECOES = {
    "n": "norte", "s": "sul", "l": "leste", "o": "oeste",
    "norte": "norte", "sul": "sul", "leste": "leste", "oeste": "oeste",
}
SIGLA = {"norte": "n", "sul": "s", "leste": "l", "oeste": "o"}
OPOSTO = {"norte": "sul", "sul": "norte", "leste": "oeste", "oeste": "leste"}
ORDEM = ["oeste", "norte", "leste", "sul"]   # ordem em que as opções aparecem


class Mundo:
    def __init__(self, locais, inicio):
        self.locais = {loc.id: loc for loc in locais}
        self.atual = self.locais[inicio]
        self.atual.visitado = True
        self.ultima_direcao = None   # usada pra saber qual direção é "voltar"

    # ---------- Textos ----------
    def direcao_voltar(self):
        """Direção oposta à última escolhida (None no início do jogo)."""
        return OPOSTO[self.ultima_direcao] if self.ultima_direcao else None

    def opcoes(self):
        """Ex.: 'Você pode ir para: Floresta Oeste (o), Caverna (n), Floresta Leste (l), voltar (s)'"""
        voltar = self.direcao_voltar()
        partes = []
        for d in ORDEM:
            if d in self.atual.saidas and d != voltar:
                destino = self.locais[self.atual.saidas[d]]
                partes.append(f"{destino.nome} ({SIGLA[d]})")
        if voltar in self.atual.saidas:
            partes.append(f"voltar ({SIGLA[voltar]})")
        return "Você pode ir para: " + ", ".join(partes)

    def descrever(self, completa=True):
        loc = self.atual
        texto = [f"\n== {loc.nome} =="]
        if completa:
            texto.append(loc.descricao)
        if loc.itens:
            nomes = [buscar_item(i).nome if buscar_item(i) else i for i in loc.itens]
            texto.append("Você vê aqui: " + ", ".join(nomes))
        if loc.tem_loja:
            texto.append("Há uma loja aqui.")
        texto.append(self.opcoes())
        return "\n".join(texto)

    # ---------- Movimento ----------
    def mover(self, comando):
        comando = comando.lower().strip()
        if comando in ("voltar", "v"):
            direcao = self.direcao_voltar()
            if not direcao:
                return False, "Não há para onde voltar ainda."
        else:
            direcao = DIRECOES.get(comando)
            if not direcao:
                return False, "Direção inválida. Use n, s, l, o (ou voltar).\n" + self.opcoes()

        if direcao not in self.atual.saidas:
            return False, "Você não pode ir por aí.\n" + self.opcoes()

        self.atual = self.locais[self.atual.saidas[direcao]]
        self.ultima_direcao = direcao
        primeira_vez = not self.atual.visitado
        self.atual.visitado = True
        return True, f"Agora você chegou em {self.atual.nome}." + self.descrever(completa=primeira_vez)

    # ---------- Mapa ----------
    def mapa(self):
        """Mapa em texto. Mostra '?' nos lugares ainda não explorados."""
        por_pos = {loc.pos: loc for loc in self.locais.values()}
        xs = [p[0] for p in por_pos]
        ys = [p[1] for p in por_pos]
        largura = 13
        linhas = ["=== Mapa ==="]
        for y in range(max(ys), min(ys) - 1, -1):
            linha = ""
            for x in range(min(xs), max(xs) + 1):
                loc = por_pos.get((x, y))
                if not loc:
                    linha += " " * (largura + 2)
                    continue
                if loc is self.atual:
                    nome = f"*{loc.curto}*"
                elif loc.visitado:
                    nome = loc.curto
                else:
                    nome = "?"
                linha += f"[{nome:^{largura}}]"
            linhas.append(linha.rstrip())
        linhas.append("(* = você está aqui, ? = não explorado)")
        return "\n".join(linhas)


def criar_mundo():
    locais = [
        Local("vila", "Vila de Pedravale", "Vila",
              "Uma vila pequena e tranquila. Crianças correm entre as casas.",
              pos=(0, 0), saidas={"norte": "floresta", "leste": "loja"}),
        Local("loja", "Loja de Pedravale", "Loja",
              "Prateleiras cheias e um comerciante sorridente atrás do balcão.",
              pos=(1, 0), saidas={"oeste": "vila"}, tem_loja=True),
        Local("floresta", "Floresta", "Floresta",
              "A entrada da floresta. As árvores começam a ficar mais densas.",
              pos=(0, 1), saidas={"sul": "vila", "norte": "caverna",
                                  "oeste": "floresta_o", "leste": "floresta_l"},
              itens=["tocha"]),
        Local("floresta_o", "Floresta Oeste", "Flor. Oeste",
              "Um trecho úmido, com cogumelos estranhos crescendo nos troncos.",
              pos=(-1, 1), saidas={"leste": "floresta"}, itens=["corda"]),
        Local("floresta_l", "Floresta Leste", "Flor. Leste",
              "Uma clareira com restos de uma fogueira antiga.",
              pos=(1, 1), saidas={"oeste": "floresta"}, itens=["pao"]),
        Local("caverna", "Caverna Antiga", "Caverna",
              "Escura e úmida. Dá pra ouvir água pingando lá no fundo.",
              pos=(0, 2), saidas={"sul": "floresta"}, itens=["pocao_vida"]),
    ]
    return Mundo(locais, inicio="vila")


if __name__ == "__main__":
    # Teste rápido: digite n, s, l, o, voltar, mapa ou sair
    mundo = criar_mundo()
    print(mundo.descrever())
    while True:
        cmd = input("\n> ").strip().lower()
        if cmd == "sair":
            break
        if cmd == "mapa":
            print(mundo.mapa())
            continue
        print(mundo.mover(cmd)[1])
