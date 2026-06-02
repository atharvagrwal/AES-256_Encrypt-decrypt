from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from Crypto.Protocol.KDF import PBKDF2
import hashlib
import base64


# =========================
# YOUR FORMAT
# =========================

def decrypt_my(data, password):
    raw = base64.b64decode(data)

    iv = raw[:16]
    pad_len = raw[16]
    ct = raw[17:]

    key = hashlib.sha256(password.encode()).digest()

    cipher = AES.new(key, AES.MODE_CBC, iv)
    padded = cipher.decrypt(ct)

    return padded[:-pad_len].decode()


# =========================
# NEIGHBOUR FORMAT
# =========================

def decrypt_nei(data, key):
    raw = base64.b64decode(data)

    iv = raw[:16]
    ct = raw[16:]

    key_bytes = key.encode()

    cipher = AES.new(key_bytes, AES.MODE_CBC, iv)
    pt = unpad(cipher.decrypt(ct), 16)

    return pt.decode()


# =========================
# STANDARD FORMAT (PBKDF2)
# =========================

def decrypt_std(data, password):
    raw = base64.b64decode(data)

    salt = raw[:16]
    iv = raw[16:32]
    ct = raw[32:]

    key = PBKDF2(password, salt, dkLen=32)

    cipher = AES.new(key, AES.MODE_CBC, iv)
    pt = unpad(cipher.decrypt(ct), 16)

    return pt.decode()


# =========================
# SAFE AUTO-DETECT ENGINE
# =========================

def safe_decrypt(message, secret):
    raw = base64.b64decode(message)

    errors = []

    # 1. Try MY format
    try:
        if len(raw) > 17:
            pad_len = raw[16]
            if 0 < pad_len <= 16:
                return decrypt_my(message, secret)
    except Exception as e:
        errors.append(("MYV1", str(e)))

    # 2. Try STANDARD format (salt-based)
    try:
        if len(raw) > 32:
            return decrypt_std(message, secret)
    except Exception as e:
        errors.append(("STD1", str(e)))

    # 3. Try NEIGHBOUR format (raw key)
    try:
        return decrypt_nei(message, secret)
    except Exception as e:
        errors.append(("NEI1", str(e)))

    # If all fail
    print("\nAll decryption attempts failed.")
    print("Debug info:")
    for t, err in errors:
        print(f"- {t}: {err}")

    raise Exception("Unable to decrypt message with any known format")


# =========================
# ENCRYPT (optional helpers)
# =========================

def encrypt_my(msg, password):
    key = hashlib.sha256(password.encode()).digest()
    iv = get_random_bytes(16)

    padded = pad(msg.encode(), 16)

    cipher = AES.new(key, AES.MODE_CBC, iv)
    ct = cipher.encrypt(padded)

    pad_len = len(padded) - len(msg.encode())

    data = iv + bytes([pad_len]) + ct

    return base64.b64encode(data).decode()


def encrypt_std(msg, password):
    salt = get_random_bytes(16)
    key = PBKDF2(password, salt, dkLen=32)

    iv = get_random_bytes(16)

    cipher = AES.new(key, AES.MODE_CBC, iv)

    ct = cipher.encrypt(pad(msg.encode(), 16))

    data = salt + iv + ct

    return base64.b64encode(data).decode()


# =========================
# MAIN UI
# =========================

print("1. Encrypt (MY format)")
print("2. Encrypt (STD format)")
print("3. Decrypt (AUTO-DETECT ANY FORMAT)")

choice = input("Choice: ")

if choice == "1":
    m = input("Message: ")
    p = input("Password: ")
    print("\nEncrypted:")
    print(encrypt_my(m, p))

elif choice == "2":
    m = input("Message: ")
    p = input("Password: ")
    print("\nEncrypted:")
    print(encrypt_std(m, p))

elif choice == "3":
    m = input("Encrypted message: ")
    s = input("Password or key: ")

    try:
        print("\nDecrypted:")
        print(safe_decrypt(m, s))
    except Exception as e:
        print("\nFailed:", e)

else:
    print("Invalid choice")
