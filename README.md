# project-08: Cryptography

Classic ciphers implemented from scratch for learning.

Three complete, standalone Python 3 applications. Standard library only — no dependencies to install.

| Application | What it does | Run |
| --- | --- | --- |
| [caesar_cipher](caesar_cipher/) | Encrypt and decrypt text with a shift cipher, plus automatic shift brute-forcing. | `cd caesar_cipher && python3 caesar_cipher.py --help` |
| [vigenere_cipher](vigenere_cipher/) | Polyalphabetic encryption and decryption driven by a repeating keyword. | `cd vigenere_cipher && python3 vigenere_cipher.py --help` |
| [xor_crypt](xor_crypt/) | Encrypt UTF-8 text with a repeating-key XOR stream and encode the result as hex or base64. | `cd xor_crypt && python3 xor_crypt.py --help` |

## Test everything in this repo

```sh
for d in */; do (cd "$d" && python3 -m unittest discover -p 'test_*.py'); done
```
