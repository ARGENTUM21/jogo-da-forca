"""Jogo da Forca — Filmes (e outras categorias).

Jogo de terminal em Python: uma palavra secreta é sorteada, você chuta
letras e a cada erro uma parte do boneco aparece na forca. Acerte todas
as letras (ou chute a palavra inteira) antes de completar 6 erros.

Uso:
    python jogo_da_forca.py
    python jogo_da_forca.py --categoria animais
    python jogo_da_forca.py --listar-categorias

Acentos não atrapalham: chutar "a" revela "Á", "À" e "Ã" também.
"""

from __future__ import annotations

import argparse
import random
import sys
import unicodedata

CATEGORIAS: dict[str, list[str]] = {
    "filmes": [
        "Star Wars",
        "Aladdin",
        "Karate Kid",
        "O Poderoso Chefão",
        "Cidade de Deus",
        "Interestelar",
        "A Origem",
        "Titanic",
        "Avatar",
        "Coringa",
        "Parasita",
        "Toy Story",
        "Procurando Nemo",
        "O Rei Leão",
        "Homem-Aranha",
        "Batman",
        "Matrix",
        "Gladiador",
        "Forrest Gump",
        "Pulp Fiction",
        "Clube da Luta",
        "A Viagem de Chihiro",
        "Central do Brasil",
        "Tropa de Elite",
        "O Auto da Compadecida",
    ],
    "animais": [
        "Elefante", "Girafa", "Canguru", "Tartaruga", "Borboleta",
        "Golfinho", "Pinguim", "Coruja", "Jacaré", "Hipopótamo",
        "Onça-pintada", "Arara-azul", "Tucano", "Capivara", "Bicho-preguiça",
    ],
    "profissoes": [
        "Professor", "Engenheiro", "Médico", "Bombeiro", "Programador",
        "Arquiteto", "Jornalista", "Eletricista", "Veterinário", "Designer",
    ],
    "frutas": [
        "Banana", "Morango", "Abacaxi", "Maracujá", "Melancia",
        "Açaí", "Manga", "Laranja", "Uva", "Pêssego",
    ],
}

MAX_ERROS_PADRAO = 6

# Desenho da forca por número de erros (0 a 6), no espírito do original.
DESENHOS = [
    """
     ______
     |    |
     |
     |
     |
     |
    _|_
    """,
    """
     ______
     |    |
     |    O
     |
     |
     |
    _|_
    """,
    """
     ______
     |    |
     |    O
     |    |
     |    |
     |
    _|_
    """,
    """
     ______
     |    |
     |    O
     |   /|
     |    |
     |
    _|_
    """,
    """
     ______
     |    |
     |    O
     |   /|\\
     |    |
     |
    _|_
    """,
    """
     ______
     |    |
     |    O
     |   /|\\
     |    |
     |   /
    _|_
    """,
    """
     ______
     |    |
     |    O
     |   /|\\
     |    |
     |   / \\
    _|_
    """,
]


def normalizar(texto: str) -> str:
    """Remove acentos e passa para maiúsculas, para comparar chutes."""
    sem_acento = unicodedata.normalize("NFKD", texto)
    sem_acento = "".join(c for c in sem_acento if not unicodedata.combining(c))
    return sem_acento.upper().strip()


class JogoDaForca:
    """Lógica do jogo, separada da entrada/saída para poder testar."""

    def __init__(self, palavra_secreta: str, max_erros: int = MAX_ERROS_PADRAO):
        if not normalizar(palavra_secreta).replace(" ", "").replace("-", ""):
            raise ValueError("A palavra secreta não pode ser vazia.")
        if max_erros < 1:
            raise ValueError("max_erros precisa ser pelo menos 1.")
        self.palavra_secreta = palavra_secreta.strip()
        self.max_erros = max_erros
        self.letras_chutadas: set[str] = set()   # normalizadas
        self.erros = 0
        self._acertou_palavra = False

    # -- estado ---------------------------------------------------------
    @property
    def venceu(self) -> bool:
        if self._acertou_palavra:
            return True
        return all(
            not c.isalpha() or normalizar(c) in self.letras_chutadas
            for c in self.palavra_secreta
        )

    @property
    def perdeu(self) -> bool:
        return self.erros >= self.max_erros and not self.venceu

    @property
    def acabou(self) -> bool:
        return self.venceu or self.perdeu

    def mascara(self) -> str:
        """Palavra com letras não chutadas escondidas: 'S T A R   _ _ _ _'."""
        partes = []
        for c in self.palavra_secreta:
            if not c.isalpha():
                partes.append(c)
            elif self.venceu or normalizar(c) in self.letras_chutadas:
                partes.append(c.upper())
            else:
                partes.append("_")
        return " ".join(partes)

    def desenho(self) -> str:
        indice = min(self.erros, len(DESENHOS) - 1)
        # Com max_erros diferente de 6, escala proporcionalmente.
        if self.max_erros != MAX_ERROS_PADRAO and self.max_erros > 0:
            indice = round(self.erros / self.max_erros * (len(DESENHOS) - 1))
        return DESENHOS[indice].rstrip("\n")

    # -- chutes ---------------------------------------------------------
    def chutar_letra(self, letra: str) -> str:
        """Retorna: 'acerto', 'erro', 'repetida' ou 'invalida'."""
        letra_norm = normalizar(letra)
        if len(letra_norm) != 1 or not letra_norm.isalpha():
            return "invalida"
        if letra_norm in self.letras_chutadas:
            return "repetida"
        self.letras_chutadas.add(letra_norm)
        if letra_norm in normalizar(self.palavra_secreta):
            return "acerto"
        self.erros += 1
        return "erro"

    def chutar_palavra(self, palpite: str) -> bool:
        """Chute da palavra inteira. Errar custa um erro."""
        if normalizar(palpite) == normalizar(self.palavra_secreta):
            self._acertou_palavra = True
            return True
        self.erros += 1
        return False


def sortear_palavra(categoria: str, rng: random.Random | None = None) -> str:
    palavras = CATEGORIAS[categoria]
    return (rng or random).choice(palavras)


def jogar_uma_partida(categoria: str, max_erros: int,
                      entrada=input, saida=print) -> bool:
    """Roda uma partida no terminal. Retorna True se o jogador venceu."""
    jogo = JogoDaForca(sortear_palavra(categoria), max_erros=max_erros)
    saida(f"\nCategoria: {categoria}. Você pode errar até {max_erros} vezes.")
    saida("Chute uma letra ou a palavra inteira. Digite 'sair' para desistir.")

    while not jogo.acabou:
        saida(jogo.desenho())
        saida(f"\n{jogo.mascara()}")
        if jogo.letras_chutadas:
            saida("Letras chutadas: " + ", ".join(sorted(jogo.letras_chutadas)))
        saida(f"Erros: {jogo.erros}/{jogo.max_erros}")
        try:
            chute = entrada("Qual o seu chute? ").strip()
        except (EOFError, KeyboardInterrupt):
            saida("\nAté logo!")
            return False

        if not chute:
            saida("Chute vazio não vale — digite uma letra ou a palavra.")
            continue
        if normalizar(chute) == "SAIR":
            saida(f"Você desistiu. A palavra era: {jogo.palavra_secreta}")
            return False

        if len(normalizar(chute)) == 1:
            resultado = jogo.chutar_letra(chute)
            if resultado == "invalida":
                saida("Isso não é uma letra. Tente de novo.")
            elif resultado == "repetida":
                saida("Você já chutou essa letra — sem custo, tente outra.")
            elif resultado == "acerto":
                saida("Acertou!")
            else:
                saida("Errou!")
        else:
            if jogo.chutar_palavra(chute):
                saida("Palavra certa!")
            else:
                saida("Palavra errada — custou um erro.")

    saida(jogo.desenho())
    saida(f"\n{jogo.mascara()}")
    if jogo.venceu:
        saida(f"Você ganhou o jogo! A palavra era: {jogo.palavra_secreta}")
    else:
        saida("Game Over, você foi enforcado!")
        saida(f"A palavra era: {jogo.palavra_secreta}")
    return jogo.venceu


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="jogo-da-forca",
        description="Jogo da Forca no terminal (tema padrão: filmes).",
    )
    parser.add_argument(
        "--categoria", choices=sorted(CATEGORIAS), default="filmes",
        help="categoria das palavras (padrão: filmes)",
    )
    parser.add_argument(
        "--erros", type=int, default=MAX_ERROS_PADRAO,
        help=f"número máximo de erros (padrão: {MAX_ERROS_PADRAO})",
    )
    parser.add_argument(
        "--listar-categorias", action="store_true",
        help="lista as categorias e quantas palavras cada uma tem",
    )
    args = parser.parse_args(argv)

    if args.listar_categorias:
        for nome, palavras in sorted(CATEGORIAS.items()):
            print(f"{nome}: {len(palavras)} palavras")
        return 0
    if args.erros < 1:
        parser.error("--erros precisa ser pelo menos 1")

    print("Jogo da Forca")
    vitorias = derrotas = 0
    while True:
        if jogar_uma_partida(args.categoria, args.erros):
            vitorias += 1
        else:
            derrotas += 1
        print(f"\nPlacar: {vitorias} vitória(s) x {derrotas} derrota(s)")
        try:
            de_novo = input("Jogar de novo? [s/N] ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nAté logo!")
            break
        if de_novo not in ("s", "sim"):
            print("Até logo!")
            break
    return 0


if __name__ == "__main__":
    sys.exit(main())
