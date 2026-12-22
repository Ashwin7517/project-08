"""Tests for vigenere_cipher."""
import unittest
import vigenere_cipher as vc


class VigenereTests(unittest.TestCase):
    def test_known_vector(self):
        self.assertEqual(vc.encrypt("Attack at dawn", "lemon"), "Lxfopv ef rnhr")
        self.assertEqual(vc.decrypt("Lxfopv ef rnhr", "lemon"), "Attack at dawn")

    def test_empty_key(self):
        with self.assertRaises(ValueError):
            vc.encrypt("abc", "123")


if __name__ == "__main__":
    unittest.main()
