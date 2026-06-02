# aes_demo-ex2.py
# Interactive AES-256 encryption/decryption with password
# Install with: python3 -m pip install pycryptodome

import base64
import hashlib

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes


def encrypt_binary(data: bytes, password: str) -> bytes:
    plain = data

    padding_length = 16 - len(plain) % 16
    padding = b"\0" * padding_length

    padded_plain = plain + padding

    key = hashlib.sha256(password.encode("utf-8")).digest()

    iv = get_random_bytes(16)

    aes = AES.new(key, AES.MODE_CBC, iv)

    cipher = aes.encrypt(padded_plain)

    encrypted_data = iv + padding_length.to_bytes(length=1) + cipher

    return encrypted_data


def decrypt_binary(encrypted_data: bytes, password: str) -> bytes:
    iv = encrypted_data[:16]

    padding_length = int.from_bytes(encrypted_data[16:17])

    cipher = encrypted_data[17:]

    key = hashlib.sha256(password.encode("utf-8")).digest()

    aes = AES.new(key, AES.MODE_CBC, iv)

    padded_plain = aes.decrypt(cipher)

    plain = padded_plain[:-padding_length]

    return plain


def encrypt_string(data: str, password: str) -> str:
    encrypted_data = encrypt_binary(data.encode("utf-8"), password)
    return base64.b64encode(encrypted_data).decode("utf-8")


def decrypt_string(encrypted_data: str, password: str) -> str:
    decrypted_data = decrypt_binary(base64.b64decode(encrypted_data), password)
    return decrypted_data.decode("utf-8")


def main():
    print("Select 1 to encrypt and 2 to decrypt.")
    choice = input().strip()

    if choice == "1":
        # Encrypt
        print("write your message -")
        message = input().strip()

        print("write your password -")
        password = input().strip()

        encrypted = encrypt_string(message, password)
        print("\nEncrypted message:")
        print(encrypted)
        print("\nSend this encrypted string to your neighbour.")
        print("They must use the same password to decrypt it.")

    elif choice == "2":
        # Decrypt
        print("enter encrypted message -")
        encrypted_message = input().strip()

        print("enter the password for the encrypted message -")
        password = input().strip()

        try:
            decrypted = decrypt_string(encrypted_message, password)
            print("\nDecrypted message:")
            print(decrypted)
        except Exception as e:
            print("\nDecryption failed. Possible reasons:")
            print("- Wrong password")
            print("- Corrupted / incorrect encrypted message")
            print("- Invalid Base64 data")
            print("Error:", e)

    else:
        print("Invalid choice. Please run again and enter 1 or 2.")


if __name__ == "__main__":
    main()
