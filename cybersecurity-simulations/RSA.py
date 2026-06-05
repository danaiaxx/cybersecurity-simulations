import random
import sys
sys.path.append("C:\\Users\\scorpio\\AppData\\Local\\Programs\\Python\\Python310\\Lib\\site-packages")
from sympy import isprime

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def mod_inverse(a, m):
    m0, x0, x1 = m, 0, 1
    if m == 1:
        return 0
    while a > 1:
        q = a // m
        m, a = a % m, m
        x0, x1 = x1 - q * x0, x0
    if x1 < 0:
        x1 += m0
    return x1

def generate_keys(bits=8):
    p = q = 1
    while not isprime(p):
        p = random.getrandbits(bits)
    while not isprime(q) or p == q:
        q = random.getrandbits(bits)
    
    n = p * q
    phi_n = (p - 1) * (q - 1)

    e = 65537
    while gcd(e, phi_n) != 1:
        e = random.randrange(2, phi_n)
    
    d = mod_inverse(e, phi_n)
    
    public_key = (e, n)
    private_key = (d, n)
    return public_key, private_key

def encrypt(message, public_key):
    e, n = public_key
    M = int.from_bytes(message.encode(), 'big')
    C = pow(M, e, n)
    return C

def decrypt(ciphertext, private_key):
    d, n = private_key
    M = pow(ciphertext, d, n)
    decrypted_message = M.to_bytes((M.bit_length() + 7) // 8, 'big').decode()
    return decrypted_message

if __name__ == "__main__":
    public_key, private_key = generate_keys(bits=8)
    print("Public Key:", public_key)
    print("Private Key:", private_key)

    message = "Hello, RSA!"
    print("\nOriginal Message:", message)

    encrypted_message = encrypt(message, public_key)
    print("\nEncrypted Message (Ciphertext):", encrypted_message)

    decrypted_message = decrypt(encrypted_message, private_key)
    print("\nDecrypted Message:", decrypted_message)
