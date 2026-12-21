# Jogo da Forca — Filmes 🎬

![Jogo da Forca](docs/capa.svg)

[![testes](https://github.com/ARGENTUM21/jogo-da-forca/actions/workflows/testes.yml/badge.svg)](https://github.com/ARGENTUM21/jogo-da-forca/actions/workflows/testes.yml) ![licença MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-green) ![testes](https://img.shields.io/badge/testes-15%20testes-brightgreen)

Jogo da forca no terminal, em Python puro (sem dependências). Começou em
2022 como um exercício com 3 filmes; agora está completo: 25 filmes,
outras categorias, desenho da forca, placar e jogar de novo.

## Como jogar

```bash
python jogo_da_forca.py
```

Uma palavra secreta é sorteada. A cada rodada você chuta **uma letra**
ou a **palavra inteira**:

- Acertou a letra → ela é revelada em todas as posições.
- Errou → uma parte do boneco aparece na forca.
- Completou **6 erros** → enforcado. 💀
- Acertou todas as letras (ou a palavra inteira) → venceu. 🏆
- Letra repetida e chute inválido não custam erro.
- Acentos não atrapalham: chutar `a` revela `Á`, `À` e `Ã`.
- Digite `sair` para desistir da partida.

### Opções

```bash
python jogo_da_forca.py --categoria animais     # filmes, animais, profissoes, frutas
python jogo_da_forca.py --erros 4               # modo difícil: só 4 erros
python jogo_da_forca.py --listar-categorias
```

O arquivo original continua funcionando: `python Jogo_da_forca.py`.

## Exemplo de partida

```text
Jogo da Forca

Categoria: filmes. Você pode errar até 6 vezes.
Chute uma letra ou a palavra inteira. Digite 'sair' para desistir.

 ______
 |    |
 |
 |
 |
 |
_|_

_ _ _ _   _ _ _ _
Erros: 0/6
Qual o seu chute? a
Acertou!
...
S T A R   W A R S
Você ganhou o jogo! A palavra era: Star Wars

Placar: 1 vitória(s) x 0 derrota(s)
Jogar de novo? [s/N]
```

## Estrutura

| Arquivo | O que é |
|---|---|
| `jogo_da_forca.py` | Lógica (`JogoDaForca`), palavras, desenho e CLI |
| `Jogo_da_forca.py` | Ponto de entrada original de 2022 |
| `test_jogo_da_forca.py` | Testes automatizados (unittest) |
| `pyproject.toml` | Metadados e comando `jogo-da-forca` |

A lógica do jogo fica separada da entrada/saída, então dá para testar
sem simular o terminal — e reaproveitar a classe `JogoDaForca` em outra
interface depois.

## Testes

```bash
python -m unittest -v
```

## Licença

MIT — veja [LICENSE](LICENSE).
