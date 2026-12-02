"""Personnalite Jarvis (sobre) : preset disponible et reconnu a la voix."""
import unittest

from core import personnalite


class JarvisTest(unittest.TestCase):
    def test_preset_se_presente_comme_jarvis(self):
        self.assertIn("Jarvis", personnalite.persona("jarvis"))
        self.assertNotIn("Tony Stark", personnalite.persona("jarvis"))

    def test_ancien_nom_heimdall_garde_le_meme_caractere(self):
        self.assertEqual(personnalite.persona("heimdall"), personnalite.persona("jarvis"))

    def test_formulations_vocales(self):
        for dit in ("jarvis", "passe en mode Jarvis", "mode sobre", "mode Heimdall"):
            self.assertEqual(personnalite.normaliser(dit), "jarvis")

    def test_majordome_sarcastique_toujours_accessible(self):
        for dit in ("mode sarcastique", "mode Iron Man", "mode majordome"):
            self.assertEqual(personnalite.normaliser(dit), "jarvis_sarcastique")
        self.assertEqual(personnalite.normaliser("neutre"), "neutre")


if __name__ == "__main__":
    unittest.main()
