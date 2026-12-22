"""Vigenere cipher with an alphabetic keyword."""
import argparse


def _shift(text, key, direction):
    key = "".join(c.lower() for c in key if c.isalpha())
    if not key:
        raise ValueError("key must contain letters")
    out, kidx = [], 0
    for ch in text:
        if ch.isalpha():
            base = 97 if ch.islower() else 65
            offset = ord(key[kidx % len(key)]) - 97
            out.append(chr((ord(ch) - base + direction * offset) % 26 + base))
            kidx += 1
        else:
            out.append(ch)
    return "".join(out)


def encrypt(text, key):
    return _shift(text, key, 1)


def decrypt(text, key):
    return _shift(text, key, -1)


def main():
    p = argparse.ArgumentParser(description="Vigenere cipher")
    p.add_argument("text")
    p.add_argument("--key", required=True)
    p.add_argument("--decrypt", action="store_true")
    a = p.parse_args()
    try:
        print(decrypt(a.text, a.key) if a.decrypt else encrypt(a.text, a.key))
    except ValueError as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
