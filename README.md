---

# **Digital Signature System using RSA and SHA-256**

This project implements a complete digital signature system using **RSA public-key cryptography** 
and the **SHA-256 hashing algorithm**. 
It demonstrates how digital signatures can be used to ensure **data integrity**, **authentication**,
and **non-repudiation** in secure communication.

 **Features**

* **Key Generation:** Creates a 2048-bit RSA key pair (private and public keys).
* **File Signing:** Uses the private key to generate a secure digital signature for any input file.
* **Signature Verification:** Uses the public key to verify the integrity and authenticity of the signed file.
* **Secure Padding:** Implements **RSA-PSS** padding and **MGF1-SHA256** for strong cryptographic security.
* **SHA-256 Hashing:** Ensures that even the smallest change in the file invalidates the signature.

## **How It Works**

1. The user generates an RSA key pair and stores them in PEM files.
2. The private key is used to sign the file by creating a hash of its contents and encrypting it.
3. The signature is stored in a separate `.sig` file.
4. The verification process:

   * Reads the original file and recomputes its hash.
   * Uses the public key to verify the signature.
   * If the file has been modified, verification fails.

## **Purpose**

This project is designed for educational use and demonstrates the core principles behind digital signatures,
public-key cryptography, and secure hashing. It is a useful introduction for students and developers who want to learn
how secure signing and verification mechanisms work in real applications.

---
