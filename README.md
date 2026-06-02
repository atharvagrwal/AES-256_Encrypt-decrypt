# 🔐 Universal AES Encryption & Decryption Project

## 📌 Overview

This project is a **Python-based AES encryption and decryption tool** that demonstrates how symmetric encryption works in practice.

It supports **multiple encryption formats** to simulate real-world scenarios where different users or systems may implement AES differently.

The system can:

* Encrypt messages using AES-256 (CBC mode)
* Decrypt messages from multiple formats automatically
* Handle different key derivation methods
* Work with or without passwords/keys depending on the format

---

# 🧠 Why Multiple Formats Are Used

In real-world cryptography, different systems often use different standards. If two systems don’t match exactly, decryption fails even if both use AES.

This project simulates that problem and solves it using **multi-format support + auto-detection**.

## Supported Formats

### 1. MYV1 (Custom Format)

* Key: SHA256(password)
* Padding: Zero padding + padding length byte
* Structure:

```
IV + padding_length + ciphertext
```

👉 Used to simulate a simple custom encryption system.

---

### 2. NEI1 (Neighbour Format)

* Key: Raw 32-byte AES key
* Padding: PKCS7
* Structure:

```
IV + ciphertext
```

👉 Used to simulate another user’s independent implementation.

---

### 3. STD1 (Standard Format)

* Key: PBKDF2(password, salt)
* Padding: PKCS7
* Structure:

```
salt + IV + ciphertext
```

👉 This represents a more secure real-world encryption standard.

---

# ⚙️ How It Works

The program uses a **safe auto-detection system**:

1. It tries each known decryption method
2. If one succeeds, it returns the plaintext
3. If all fail, it reports an error safely

This avoids needing to know the format in advance.

---

# 💻 Installation Instructions

## 1. Install Python (if not installed)

Check version:

```bash
python3 --version
```

---

## 2. Install required library

This project uses PyCryptodome.

### Install via pip:

```bash
python3 -m pip install pycryptodome
```

or

```bash
pip install pycryptodome
```

---

# 🚀 How to Run the Project

## Step 1: Run the script

```bash
python3 aes_demo-ex2.py
```

---

## Step 2: Choose an option

You will see:

```
1. Encrypt (MY format)
2. Encrypt (STD format)
3. Decrypt (AUTO-DETECT ANY FORMAT)
```

---

## Step 3: Usage

### 🔐 Encrypt a message

* Choose option `1` or `2`
* Enter message
* Enter password
* Copy the encrypted output

---

### 🔓 Decrypt a message

* Choose option `3`
* Paste encrypted message
* Enter password or key

The program will automatically try all supported formats.

---

# 📤 Example Usage

## Encrypt

```
Message: hello
Password: test123
```

Output:

```
Encrypted: ...base64 string...
```

---

## 🔑 Neighbour Format Example (NEI1)

My neighbour gave me:

```
Encrypted message:
D4sSHOuxaxygNxzf0KtEzNA2/yIVglZ6JMYxYLaMHeA=

Key:
Snv6aPgOV2wD6gwVfmGhESSbbMMVTex0
```

To decrypt:

* Choose option `3`
* Paste encrypted message
* Enter the key exactly as given

Expected output:

```
Decrypted: message
```

---

## 🔓 Standard Decrypt Example

```
Encrypted message: ...
Password: test123
```

Output:

```
Decrypted: hello
```

---

# ⚠️ Important Notes

* AES encryption only works if **both sides agree on the same format**
* A password alone is NOT enough — key derivation and padding must match
* This project is for **educational purposes only**

---

# 🧪 Key Learning Outcomes

This project demonstrates:

* Symmetric encryption (AES-256)
* Importance of key derivation (SHA256 vs PBKDF2)
* Padding schemes (PKCS7 vs custom padding)
* IV usage in CBC mode
* Why encryption standards matter
* Real-world interoperability issues

---

# 🔐 Conclusion

This system shows why cryptographic protocols must be standardized. Without shared rules, even correct passwords cannot decrypt data.

The universal decryptor solves this by attempting multiple formats automatically and selecting the correct one when possible.
