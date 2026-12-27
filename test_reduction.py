import unittest

import mini_reduction


class RemiseTest(unittest.TestCase):
    def controler(self, entree, attendu):
        obtenu = mini_reduction.calculer_total(*entree)
        for valeur, reference in zip(obtenu, attendu):
            self.assertAlmostEqual(valeur, reference)

    def test_aucune_remise(self):
        self.controler((80, False, 0), (0, 80))

    def test_remise_etudiant(self):
        self.controler((80, True, 0), (8, 72))

    def test_remise_fidelite(self):
        self.controler((80, False, 5), (12, 68))

    def test_prime_seule(self):
        self.controler((150, False, 0), (5, 145))

    def test_cumul_complet(self):
        self.controler((150, True, 5), (42.5, 107.5))

    def test_limites_non_atteintes(self):
        self.controler((100, False, 4), (0, 100))

    def test_palier_depasse(self):
        self.controler((101, False, 0), (5, 96))


if __name__ == "__main__":
    unittest.main()
