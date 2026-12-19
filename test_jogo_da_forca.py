"""Testes do Jogo da Forca. Rode com: python -m unittest -v"""

import random
import unittest

from jogo_da_forca import CATEGORIAS, JogoDaForca, normalizar, sortear_palavra


class TestNormalizar(unittest.TestCase):
    def test_remove_acentos_e_maiusculas(self):
        self.assertEqual(normalizar("Chefão"), "CHEFAO")
        self.assertEqual(normalizar(" açaí "), "ACAI")


class TestJogoDaForca(unittest.TestCase):
    def test_mascara_inicial_esconde_letras_mas_mostra_espacos(self):
        jogo = JogoDaForca("Star Wars")
        self.assertEqual(jogo.mascara(), "_ _ _ _   _ _ _ _")

    def test_acerto_revela_todas_as_ocorrencias(self):
        jogo = JogoDaForca("Banana")
        self.assertEqual(jogo.chutar_letra("a"), "acerto")
        self.assertEqual(jogo.mascara(), "_ A _ A _ A")
        self.assertEqual(jogo.erros, 0)

    def test_erro_conta_e_desenha(self):
        jogo = JogoDaForca("Avatar")
        self.assertEqual(jogo.chutar_letra("z"), "erro")
        self.assertEqual(jogo.erros, 1)
        self.assertIn("O", jogo.desenho())

    def test_letra_repetida_nao_custa_erro(self):
        jogo = JogoDaForca("Avatar")
        jogo.chutar_letra("z")
        self.assertEqual(jogo.chutar_letra("Z"), "repetida")
        self.assertEqual(jogo.erros, 1)

    def test_entrada_invalida(self):
        jogo = JogoDaForca("Avatar")
        for chute in ("", "1", "ab", "!"):
            self.assertEqual(jogo.chutar_letra(chute), "invalida")
        self.assertEqual(jogo.erros, 0)

    def test_acento_e_revelado_pela_letra_sem_acento(self):
        jogo = JogoDaForca("O Rei Leão")
        self.assertEqual(jogo.chutar_letra("a"), "acerto")
        self.assertIn("Ã", jogo.mascara())

    def test_vitoria_completando_as_letras(self):
        jogo = JogoDaForca("Nemo")
        for letra in "nemo":
            jogo.chutar_letra(letra)
        self.assertTrue(jogo.venceu)
        self.assertTrue(jogo.acabou)
        self.assertEqual(jogo.mascara(), "N E M O")

    def test_vitoria_chutando_a_palavra_inteira(self):
        jogo = JogoDaForca("O Poderoso Chefão")
        self.assertTrue(jogo.chutar_palavra("o poderoso chefao"))
        self.assertTrue(jogo.venceu)

    def test_palavra_errada_custa_um_erro(self):
        jogo = JogoDaForca("Avatar")
        self.assertFalse(jogo.chutar_palavra("Titanic"))
        self.assertEqual(jogo.erros, 1)
        self.assertFalse(jogo.acabou)

    def test_derrota_ao_completar_os_erros(self):
        jogo = JogoDaForca("Avatar", max_erros=3)
        for letra in "zqx":
            jogo.chutar_letra(letra)
        self.assertTrue(jogo.perdeu)
        self.assertTrue(jogo.acabou)

    def test_hifen_aparece_na_mascara(self):
        jogo = JogoDaForca("Homem-Aranha")
        self.assertIn("-", jogo.mascara())

    def test_palavra_vazia_e_rejeitada(self):
        with self.assertRaises(ValueError):
            JogoDaForca("   ")


class TestCategorias(unittest.TestCase):
    def test_filmes_tem_os_originais_corrigidos(self):
        self.assertIn("Star Wars", CATEGORIAS["filmes"])
        self.assertIn("Aladdin", CATEGORIAS["filmes"])
        self.assertIn("Karate Kid", CATEGORIAS["filmes"])
        self.assertGreaterEqual(len(CATEGORIAS["filmes"]), 20)

    def test_sorteio_respeita_a_categoria(self):
        rng = random.Random(42)
        for _ in range(20):
            self.assertIn(sortear_palavra("frutas", rng), CATEGORIAS["frutas"])


if __name__ == "__main__":
    unittest.main()
