import sys
sys.path.append(r"C:\Users\scorpio\AppData\Local\Programs\Python\Python310\Lib\site-packages") #pip install pycryptodomex UG ILISI AND FILE PATH

from Cryptodome.Cipher import Blowfish
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

def blowfish_encrypt(plaintext, key):
    cipher = Blowfish.new(key, Blowfish.MODE_CBC)
    padded_plaintext = pad(plaintext.encode(), Blowfish.block_size)
    ciphertext = cipher.encrypt(padded_plaintext)
    return cipher.iv, ciphertext
    
def blowfish_decrypt(iv, ciphertext, key):
    cipher = Blowfish.new(key, Blowfish.MODE_CBC, iv)
    decrypted_padded = cipher.decrypt(ciphertext)
    decrypted_message = unpad(decrypted_padded, Blowfish.block_size).decode()
    return decrypted_message
    
def main():
    print("Blowfish Encryption and Decryption Program")
    message = input("Enter your message: ")
    key = input("Enter the encryption key (8-56 characters): ").encode()
    if len(key) < 8 or len(key) > 56:
        print("Invalid key length! Blowfish requires a key between 8 and 56 bytes.")
        return
    iv, encrypted_message = blowfish_encrypt(message, key)
    print(f"Encrypted message: {encrypted_message.hex()}")
    print(f"IV (Initialization Vector): {iv.hex()}")
    decrypted_message = blowfish_decrypt(iv, encrypted_message, key)
    print(f"Decrypted message: {decrypted_message}")
    
if __name__ == "__main__":
    main()