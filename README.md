# A Lenda de Pedravale

RPG de texto em Python, feito em dupla. Você cria um herói, explora Pedravale, luta contra monstros, compra equipamentos e sobe de nível até enfrentar o Dragão.

## Como jogar no VS Code

1. Abra esta pasta no VS Code (**Arquivo > Abrir Pasta...**).
2. Se o VS Code sugerir a extensão **Python** da Microsoft, instale.
3. Aperte **F5** e escolha **▶ Jogar (main.py)**. O jogo abre no terminal, embaixo.

Também dá para abrir o `main.py` e clicar no botão ▶ no canto superior direito, ou rodar no terminal:

```
python main.py
```

Outras opções do F5:
- **Demo da parte A (arena):** só personagem, inimigos e combate.
- **Testar o arquivo aberto:** roda o teste que fica no final de cada arquivo `.py`.

## Quem fez o quê

| Parte | Arquivo | O que faz |
|---|---|---|
| **A** (personagem e combate) | `personagem.py` | classes, status, XP, nível, usar e equipar itens |
| | `inimigos.py` | lista de inimigos, sorteio por nível e o chefe |
| | `combate.py` | a batalha por turnos |
| | `demo_parte_a.py` | arena para testar a parte A sozinha |
| **B** (mundo, itens e loja) | `mundo.py` | os 6 lugares, movimentação, `voltar` e `mapa` |
| | `itens.py` | catálogo de itens e inventário |
| | `loja.py` | comprar e vender |
| **Juntos** | `main.py` | liga as duas partes e roda o jogo |

## Comandos do jogo

| Comando | O que faz |
|---|---|
| `n` `s` `l` `o` | andar (norte, sul, leste, oeste) |
| `voltar` ou `v` | voltar pelo caminho de onde veio |
| `mapa` | ver os lugares já explorados |
| `olhar` | descrever o lugar |
| `pegar` | pegar os itens do chão |
| `status` / `inv` | ver o personagem / o inventário |
| `usar` / `equipar` | usar um item de cura / equipar arma ou armadura |
| `loja` | abrir a loja (na Loja de Pedravale) |
| `chefe` | enfrentar o Dragão (na Caverna Antiga) |
| `ajuda` / `sair` | ver os comandos / fechar o jogo |

## Pastas

```
main.py, personagem.py, ...   código do jogo
docs/roteiro_apresentacao.md  roteiro da apresentação
docs/mapa_pedravale.html      mapa ilustrado (abra no navegador)
dist/LendaDePedravale.exe     o jogo pronto para Windows
.vscode/                      configurações do VS Code (F5 e tarefas)
```

## Gerar o .exe de novo

Depois de mudar o código, o `.exe` precisa ser gerado outra vez:

1. Uma vez só, no terminal: `python -m pip install pyinstaller`
2. No VS Code: **Terminal > Executar Tarefa... > Gerar .exe**

O arquivo novo aparece em `dist/LendaDePedravale.exe`.
