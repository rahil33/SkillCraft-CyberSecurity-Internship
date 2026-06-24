# SCT_CS_2 - Image Encryption Tool

## SkillCraft Technology Cyber Security Internship

### Task 02

Develop a simple image encryption tool using pixel manipulation techniques. The program modifies pixel values to encrypt and decrypt images securely.

---

## Project Overview

This project demonstrates basic image encryption using pixel-level manipulation.

The tool applies XOR operations on RGB pixel values with a user-defined secret key. The same key is required to decrypt and recover the original image.

This project helps understand:

- Image Security
- Cryptography Fundamentals
- Pixel Manipulation
- Symmetric Encryption Concepts
- Python Security Development

---

## Features

✔ Image Encryption  
✔ Image Decryption  
✔ Secret Key Based Protection  
✔ Pixel-Level RGB Manipulation  
✔ XOR Based Transformation  
✔ Command Line Interface

---

## Technologies Used

- Python 3
- Kali Linux
- Pillow Library
- Terminal Environment

---

## Project Structure

SCT_CS_2/

├── image_encryption.py
│
├── images/
│ ├── original.png
│ ├── encrypted.png
│ └── decrypted.png
│
├── screenshots/
│
└── README.md

---

## Installation

Install required library:

```bash
sudo apt install python3-pil -y

git clone <repository-url>

cd SCT_CS_2

python3 image_encryption.py

#Usage
Encryption

Select:

#1. Encrypt Image

Enter secret key:

123

#Output:

Image encrypted successfully

#Decryption

#Select:

2. Decrypt Image

#Enter same secret key:

123

#Output:

Image decrypted successfully

#Security Concept

This tool uses XOR-based symmetric encryption where every image pixel RGB value is transformed using a secret key.

#Encryption:

Original Pixel + Secret Key → Encrypted Pixel

#Decryption:

Encrypted Pixel + Same Secret Key → Original Pixel

#Learning Outcome

Through this task, I gained practical knowledge of image encryption methods, pixel manipulation, and implementing basic cryptographic concepts using Python.

#Author

Mohammed Rahil
Cyber Security Intern
SkillCraft Technology
