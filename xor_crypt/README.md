# XOR Stream Cipher

Encrypt UTF-8 text with a repeating-key XOR stream and encode the result as hex or base64.

## Run

```sh
python3 xor_crypt.py "secret message" --key mykey
```

## Test

```sh
python3 -m unittest discover -p 'test_*.py'
```

Part of the project-08 collection.
