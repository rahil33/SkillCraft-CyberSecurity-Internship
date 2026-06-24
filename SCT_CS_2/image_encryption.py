# =================================================
# SkillCraft Technology
# Cyber Security Internship
# Task 02 - Image Encryption Tool
# Author: Mohammed Rahil
# =================================================

from PIL import Image


def encrypt_decrypt(input_file, output_file, key):

    image = Image.open(input_file)
    pixels = image.load()

    width, height = image.size

    for x in range(width):
        for y in range(height):

            r, g, b = pixels[x, y][:3]

            pixels[x, y] = (
               
                r ^ key,
                g ^ key,
                b ^ key
            )

    image.save(output_file)


print("""
===================================
 Image Encryption Security Tool
 SkillCraft Cyber Security Task 02
===================================
""")

while True:

    print("\n1. Encrypt Image")
    print("2. Decrypt Image")
    print("3. Exit")

    choice = input("\nChoose Option: ")

    if choice == "1":

        key = int(input("Enter encryption key (1-255): "))

        encrypt_decrypt(
            "images/original.png",
            "images/encrypted.png",
            key
        )

        print("\n[+] Image encrypted successfully!")
        print("[+] Saved as images/encrypted.png")


    elif choice == "2":

        key = int(input("Enter decryption key: "))

        encrypt_decrypt(
            "images/encrypted.png",
            "images/decrypted.png",
            key
        )

        print("\n[+] Image decrypted successfully!")
        print("[+] Saved as images/decrypted.png")


    elif choice == "3":
        print("Closing Tool...")
        break


    else:
        print("Invalid Option")
