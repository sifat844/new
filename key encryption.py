# This program will encrypt and decrypt with the same key

import random
import string

chars= " " + string.ascii_letters + string.punctuation + string.digits
chars = list(chars)

def gen_key():
    key = chars.copy()
    random.shuffle(key)
    return key

def make_encrypt_dict:
    encrypt_msg


def encrypt_msg(message,key):
    encrypt = ""
    for char in message:
        index = chars.index(char)
        encrypt += key[index]
    return encrypt


def decrypt_msg(msg_decrypt,key):
    decrypt= ""
    for char in msg_decrypt:
        index = key.index(char)
        decrypt += chars[index]
    return decrypt

def main():
    key = gen_key()
    message = input("Enter the message: ")
    print(encrypt_msg(message, key))
    msg_decrypt = input("Enter a message to decrypt: ")
    print(decrypt_msg(msg_decrypt, key))




if __name__ == "__main__":

    main()






