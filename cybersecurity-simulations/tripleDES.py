import sys
sys.path.append(r"C:\Users\scorpio\AppData\Local\Programs\Python\Python310\Lib\site-packages") #pip install pycryptodomex UG ILISI AND FILE PATH

from Cryptodome.Cipher import DES3

from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

def triple_des_encrypt(plaintext, key):
    if len(key) not in [16, 24]:
        raise ValueError("Key must be either 16 or 24 bytes long.")
    
    cipher = DES3.new(key, DES3.MODE_CBC)
    padded_plaintext = pad(plaintext.encode(), DES3.block_size)
    ciphertext = cipher.encrypt(padded_plaintext)
    
    return cipher.iv, ciphertext

def triple_des_decrypt(iv, ciphertext, key):
    cipher = DES3.new(key, DES3.MODE_CBC, iv)
    decrypted_padded = cipher.decrypt(ciphertext)
    decrypted_message = unpad(decrypted_padded, DES3.block_size).decode()
    
    return decrypted_message

def main():
    print("Triple-DES Encryption and Decryption Program")

    message = input("Enter your message: ")
    
    key = input("Enter the encryption key (at least 8 characters): ").encode()

    if len(key) < 16:
        key = key.ljust(16, b' ')
    elif len(key) > 16 and len(key) < 24:
        key = key.ljust(24, b' ')
    elif len(key) > 24:
        key = key[:24]  
        
    iv, encrypted_message = triple_des_encrypt(message, key)
    print(f"Encrypted message: {encrypted_message.hex()}")
    print(f"IV (Initialization Vector): {iv.hex()}")

    decrypted_message = triple_des_decrypt(iv, encrypted_message, key)
    print(f"Decrypted message: {decrypted_message}")

if __name__ == "__main__":
    main()

