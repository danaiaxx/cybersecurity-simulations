import sys
sys.path.append(r"C:\Users\scorpio\AppData\Local\Programs\Python\Python310\Lib\site-packages") #pip install pycryptodomex UG ILISI AND FILE PATH

from Cryptodome.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import binascii

def aes_encrypt(plaintext, key):
    cipher = AES.new(key, AES.MODE_CBC)
    padded_data = pad(plaintext.encode(), AES.block_size)
    ciphertext = cipher.encrypt(padded_data)
    return cipher.iv, ciphertext

def aes_decrypt(ciphertext, key, iv):
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted_data = cipher.decrypt(ciphertext)
    return unpad(decrypted_data, AES.block_size).decode()

def main():
    key = get_random_bytes(16)
    plaintext = "This is a secret message."
    
    print(f"Original Plaintext: {plaintext}")
    
    iv, ciphertext = aes_encrypt(plaintext, key)
    print(f"Ciphertext (hex): {binascii.hexlify(ciphertext).decode()}")
    
    decrypted_text = aes_decrypt(ciphertext, key, iv)
    print(f"Decrypted Plaintext: {decrypted_text}")

if __name__ == "__main__":
    main()
