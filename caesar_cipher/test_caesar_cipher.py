"""Tests for caesar_cipher."""
import unittest
import caesar_cipher as cc


class CaesarTests(unittest.TestCase):
    def test_encrypt_decrypt(self):
        self.assertEqual(cc.encrypt("Hello, World!", 3), "Khoor, Zruog!")
        self.assertEqual(cc.decrypt("Khoor, Zruog!", 3), "Hello, World!")

    def test_preserves_non_letters(self):
        self.assertEqual(cc.encrypt("123 !@#", 7), "123 !@#")
        self.assertEqual(len(cc.brute_force("Ab")), 26)


if __name__ == "__main__":
    unittest.main()
