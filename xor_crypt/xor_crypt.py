"""Repeating-key XOR encryption with hex/base64 output."""
import argparse
import base64


def xor_bytes(data, key):
    if not key:
        raise ValueError("key must not be empty")
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def encrypt(text, key, encoding="hex"):
    raw = xor_bytes(text.encode("utf-8"), key.encode("utf-8"))
    if encoding == "base64":
        return base64.b64encode(raw).decode("ascii")
    return raw.hex()


def decrypt(ciphertext, key, encoding="hex"):
    raw = base64.b64decode(ciphertext) if encoding == "base64" else bytes.fromhex(ciphertext)
    return xor_bytes(raw, key.encode("utf-8")).decode("utf-8")


def main():
    p = argparse.ArgumentParser(description="Repeating-key XOR cipher")
    p.add_argument("text")
    p.add_argument("--key", required=True)
    p.add_argument("--encoding", choices=["hex", "base64"], default="hex")
    p.add_argument("--decrypt", action="store_true")
    a = p.parse_args()
    try:
        print(decrypt(a.text, a.key, a.encoding) if a.decrypt else encrypt(a.text, a.key, a.encoding))
    except (ValueError, UnicodeDecodeError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
