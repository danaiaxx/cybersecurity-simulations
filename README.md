## 📂 Repository Structure

```text
Cybersecurity-Simulations/
│
├── microsoft-store.zip
├── shopeeapp.zip
│
├── AES.py
├── RSA.py
├── blowfish.py
├── tripleDES.py
├── md5.py
│
└── password.exe
```

---

# File Descriptions

## microsoft-store.zip

A phishing simulation package designed to imitate a legitimate software distribution source.

### Purpose

This archive demonstrates how attackers may disguise malicious content as trusted applications or software downloads. The package contains web resources and nested archives that simulate multi-stage payload delivery techniques commonly observed in social engineering campaigns.

---

## shopeeapp.zip

A phishing simulation package themed around an e-commerce application.

### Purpose

This archive showcases how threat actors may leverage familiar brands and services to increase the likelihood of user interaction with malicious downloads.

---

## Nested Archive Structure

Both phishing packages contain additional compressed archives that simulate staged malware deployment.

### Purpose

The nested archive design demonstrates how malicious payloads may be concealed within multiple layers of files to evade casual inspection and encourage user execution.

The final stage contains an executable component that represents the ransomware deployment phase of the simulation.

---

## password.exe

A ransomware simulation executable included as part of the educational attack chain.

### Purpose

This executable represents the final stage of the simulated attack. When executed within a controlled environment, it demonstrates how ransomware can encrypt files within a designated test directory and present a ransom notification.

The simulation is restricted to predefined locations to support safe experimentation and defensive learning.

### Concepts Demonstrated

* Ransomware behavior
* File encryption
* Post-compromise activity
* Incident response scenarios

---

## AES.py

Demonstrates the implementation of the Advanced Encryption Standard (AES) algorithm.

### Concepts Demonstrated

* Symmetric cryptography
* Data confidentiality
* Encryption and decryption processes

---

## RSA.py

Demonstrates the implementation of the RSA cryptographic algorithm.

### Concepts Demonstrated

* Public-key cryptography
* Key pair generation
* Asymmetric encryption

---

## blowfish.py

Demonstrates the Blowfish symmetric encryption algorithm.

### Concepts Demonstrated

* Symmetric-key encryption
* Block cipher operations
* Cryptographic fundamentals

---

## tripleDES.py

Demonstrates the Triple DES (3DES) encryption algorithm.

### Concepts Demonstrated

* Legacy encryption systems
* Multiple-encryption techniques
* Block cipher concepts

---

## md5.py

Demonstrates the MD5 hashing algorithm.

### Concepts Demonstrated

* Cryptographic hashing
* Data integrity verification
* Hash generation

---

## Educational Objectives

This repository aims to help learners:

* Understand phishing and social engineering techniques.
* Examine staged malware delivery mechanisms.
* Explore common cryptographic algorithms.
* Observe ransomware behavior in controlled environments.
* Develop awareness of modern cyberattack workflows.

---
