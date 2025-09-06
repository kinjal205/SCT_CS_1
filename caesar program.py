# Caesar Cipher Program
# Internship Task1 - SkillCraft Technology
# Author: Kinjal Varmora

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():  
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char  
    return result


def decrypt(cipher_text, shift):
    return encrypt(cipher_text, -shift)


if __name__ == "__main__":
    print("==> Caesar Cipher Program <==")
    message = input("Enter your message: ")
    shift = int(input("Enter shift value like.,2,3,4..: "))

    encrypted = encrypt(message, shift)
    print(f"\nEncrypted Message: {encrypted}")

    decrypted = decrypt(encrypted, shift)
    print(f"\nDecrypted Message: {decrypted}")
