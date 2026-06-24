def caesar_cipher(text, shift, mode):
    result = ""

    if mode == "decrypt":
        shift = -shift

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')

            result += chr(
                (ord(char) - start + shift) % 26 + start
            )
        else:
            result += char

    return result


print("""
=================================
 Caesar Cipher Encryption Tool
 SkillCraft Cyber Security Task 1
=================================
""")

while True:

    print("\n1. Encrypt")
    print("2. Decrypt")
    print("3. Exit")

    choice = input("\nSelect Option: ")

    if choice == "1":
        message = input("Enter Message: ")
        shift = int(input("Enter Shift Value: "))

        print(
            "Encrypted Text:",
            caesar_cipher(message, shift, "encrypt")
        )

    elif choice == "2":
        message = input("Enter Cipher Text: ")
        shift = int(input("Enter Shift Value: "))

        print(
            "Decrypted Text:",
            caesar_cipher(message, shift, "decrypt")
        )

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid Choice")
