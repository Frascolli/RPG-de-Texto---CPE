<div align="center">

# ⚔️ A Lenda de Pedravale

**Um RPG de texto feito do zero em Python, jogado inteiro no terminal.**

Crie um herói, explore Pedravale, enfrente monstros, compre equipamentos e suba de nível até ter coragem de encarar o Dragão da Caverna Antiga.

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![Sem dependências](https://img.shields.io/badge/depend%C3%AAncias-nenhuma-2ea44f)
![Windows](https://img.shields.io/badge/.exe-Windows-0078D6?logo=windows&logoColor=white)
![Feito em dupla](https://img.shields.io/badge/feito%20em-dupla-8A5A12)

</div>

---

## 📜 Sobre o jogo

*A Lenda de Pedravale* é um RPG de texto por turnos. Tudo acontece por comandos digitados: você anda pelo mapa com `n`, `s`, `l` e `o`, entra na loja, pega itens do chão e luta contra os monstros que aparecem pelo caminho.

O projeto foi feito em dupla, usando apenas **Python básico**: listas, dicionários, funções, laços, `random` e `import` entre arquivos. Nenhuma biblioteca externa é necessária para jogar.

```
Ana           [##################--] 108/120
Goblin        [########------------] 14/35

[1] Atacar   [2] Defender   [3] Usar item   [4] Fugir
> 1
*** ACERTO CRÍTICO! ***
Você atacou Goblin e causou 24 de dano!

Você derrotou o Goblin!
Ganhou 10 de ouro.
+18 XP
```

## ✨ O que dá para fazer

- 🧙 **Escolher uma classe:** Guerreiro, Mago ou Arqueiro, cada uma com atributos e crescimento próprios.
- 🗺️ **Explorar 6 lugares**, da Vila de Pedravale até a Caverna Antiga, com o comando `mapa` para ver o que já foi descoberto.
- ⚔️ **Lutar por turnos:** atacar, defender, usar itens ou fugir, com dano variável e 10% de chance de acerto crítico.
- 📈 **Subir de nível:** cada vitória dá XP, e monstros mais fortes passam a aparecer conforme você evolui.
- 🛒 **Comprar e vender** armas, armaduras e poções na loja.
- 🎒 **Gerenciar o inventário:** pegar itens do chão, equipar armas e usar poções no meio da luta.
- 🐉 **Enfrentar o chefe final**, o Dragão, que encerra o jogo quando é derrotado.

## 🚀 Como jogar

### Opção 1: baixar o .exe (Windows, sem precisar de Python)

1. Baixe o arquivo [`dist/LendaDePedravale.exe`](dist/LendaDePedravale.exe) (botão **Download raw file** na página do arquivo).
2. Dê dois cliques para abrir.

> **Aviso:** como o programa não tem assinatura digital, o Windows pode mostrar *"O Windows protegeu o computador"*. Clique em **Mais informações > Executar assim mesmo**.

### Opção 2: rodar com Python

```bash
git clone https://github.com/Frascolli/RPG-de-Texto---CPE.git
cd RPG-de-Texto---CPE
python main.py
```

### Opção 3: pelo VS Code

1. Abra a pasta do projeto no VS Code e instale a extensão **Python** da Microsoft, se ele sugerir.
2. Aperte **F5** e escolha **▶ Jogar (main.py)**.

O F5 também tem a opção **Demo da parte A (arena)**, para testar só o combate, e a opção **Testar o arquivo aberto**, que roda o teste do final de cada arquivo `.py`.

## 🎮 Comandos

| Comando | O que faz |
|---|---|
| `n` `s` `l` `o` | andar para norte, sul, leste ou oeste |
| `voltar` ou `v` | voltar pelo caminho de onde veio |
| `mapa` | ver o mapa dos lugares já explorados |
| `olhar` | descrever o lugar onde você está |
| `pegar` | pegar os itens do chão |
| `status` | ver o seu personagem |
| `inv` | ver o inventário e o ouro |
| `usar` | usar um item de cura |
| `equipar` | equipar uma arma ou armadura |
| `loja` | abrir a loja (na Loja de Pedravale) |
| `chefe` | enfrentar o Dragão (na Caverna Antiga) |
| `ajuda` | mostrar a lista de comandos |
| `sair` | fechar o jogo |

## 🧙 Classes

| Classe | Vida | Ataque | Defesa | Ao subir de nível |
|---|:---:|:---:|:---:|---|
| **Guerreiro** | 120 | 10 | 6 | +20 vida · +2 ataque · +3 defesa |
| **Mago** | 80 | 15 | 2 | +10 vida · +4 ataque · +1 defesa |
| **Arqueiro** | 100 | 12 | 4 | +15 vida · +3 ataque · +2 defesa |

Para subir de nível, é preciso juntar **nível × 50** de XP. A cada nível novo, a vida enche de novo.

## 🗂️ Estrutura do projeto

O jogo foi dividido em duas partes, e cada pessoa da dupla ficou responsável por uma delas. O `main.py` junta as duas.

```
📁 RPG-de-Texto---CPE
├── main.py            → junta as duas partes e roda o jogo
│
├── personagem.py      ┐
├── inimigos.py        │ Parte A: personagem, inimigos e combate
├── combate.py         │
├── demo_parte_a.py    ┘
│
├── mundo.py           ┐
├── itens.py           │ Parte B: mundo, itens e loja
├── loja.py            ┘
│
├── dist/
│   └── LendaDePedravale.exe
└── .vscode/           → configurações do F5 e da tarefa "Gerar .exe"
```

| Arquivo | Responsabilidade |
|---|---|
| `personagem.py` | criação do herói, classes, status, XP, nível, usar e equipar itens |
| `inimigos.py` | lista de monstros, sorteio conforme o nível e o chefe final |
| `combate.py` | batalha por turnos: dano, crítico, defesa, itens e fuga |
| `mundo.py` | os 6 lugares, movimentação, `voltar` e `mapa` |
| `itens.py` | catálogo de itens e inventário |
| `loja.py` | compra e venda de itens |
| `main.py` | menu de comandos, batalhas aleatórias, loja, chefe e fim de jogo |

## 🛠️ Gerar o .exe

Depois de mudar o código, o `.exe` precisa ser gerado de novo:

1. Uma vez só, instale o PyInstaller:
   ```bash
   python -m pip install pyinstaller
   ```
2. No VS Code: **Terminal > Executar Tarefa... > Gerar .exe**

O arquivo novo aparece em `dist/LendaDePedravale.exe`.

## 📚 O que usamos de Python

`dicionários` · `listas` · `funções` · `if / elif / else` · `while` · `for` · `input()` e `print()` · `f-strings` · `random` · `import` entre arquivos · `if __name__ == "__main__"` · `classes` e `dataclasses` (no inventário, na loja e no mundo)
