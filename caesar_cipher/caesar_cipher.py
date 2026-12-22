"""Classic Caesar shift cipher with brute-force decoding."""
import argparse


def shift_text(text, shift):
    out = []
    for ch in text:
        if "a" <= ch <= "z":
            out.append(chr((ord(ch) - 97 + shift) % 26 + 97))
        elif "A" <= ch <= "Z":
            out.append(chr((ord(ch) - 65 + shift) % 26 + 65))
        else:
            out.append(ch)
    return "".join(out)


def encrypt(text, shift):
    return shift_text(text, shift % 26)


def decrypt(text, shift):
    return shift_text(text, -(shift % 26))


def brute_force(text):
    return [(s, decrypt(text, s)) for s in range(26)]


def main():
    p = argparse.ArgumentParser(description="Caesar cipher")
    p.add_argument("text")
    p.add_argument("--shift", type=int, default=3)
    p.add_argument("--decrypt", action="store_true")
    p.add_argument("--brute", action="store_true")
    a = p.parse_args()
    if a.brute:
        for s, candidate in brute_force(a.text):
            print(f"{s:2d}: {candidate}")
    else:
        print(decrypt(a.text, a.shift) if a.decrypt else encrypt(a.text, a.shift))


if __name__ == "__main__":
    main()
