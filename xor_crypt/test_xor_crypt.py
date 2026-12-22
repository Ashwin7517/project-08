"""Tests for xor_crypt."""
import unittest
import xor_crypt as xc


class XorCryptTests(unittest.TestCase):
    def test_roundtrip_hex_and_base64(self):
        for enc in ("hex", "base64"):
            c = xc.encrypt("Hello ₹", "secret", enc)
            self.assertEqual(xc.decrypt(c, "secret", enc), "Hello ₹")

    def test_empty_key(self):
        with self.assertRaises(ValueError):
            xc.xor_bytes(b"abc", b"")


if __name__ == "__main__":
    unittest.main()
