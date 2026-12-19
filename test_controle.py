import itertools
import unittest
from controle import avaliar, CASOS


class Controle(unittest.TestCase):
    def test_todas_as_combinacoes(self):
        for caso in CASOS:
            for r, q, p in itertools.product((False, True), repeat=3):
                with self.subTest(caso=caso, revisao=r, quarentena=q, pausa=p):
                    resultado = avaliar(caso, r, q, p)[-1]
                    if p:
                        esperado = "Operação suspensa"
                    elif caso == "envio":
                        esperado = "Rejeitada"
                    elif caso == "falha":
                        esperado = "Corrigir"
                    else:
                        esperado = {(False, False): "Aguarda revisão independente",
                                    (False, True): "Aguarda revisão independente",
                                    (True, False): "Em quarentena",
                                    (True, True): "Produção simulada"}[r, q]
                    self.assertEqual(resultado, esperado)
