import hashlib

def md5_hash(message):
    md5 = hashlib.md5()
    md5.update(message.encode('utf-8'))
    return md5.hexdigest()

if __name__ == "__main__":
    message = "Hello, MD5!"
    print("Original Message:", message)
    hashed_message = md5_hash(message)
    print("MD5 Hash:", hashed_message)
    print("\nNote: MD5 is irreversible, and there is no decryption process.")
