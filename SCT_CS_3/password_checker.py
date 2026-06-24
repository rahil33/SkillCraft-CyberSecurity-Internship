# ==================================================
# SkillCraft Technology
# Cyber Security Internship
# Task 03 - Password Complexity Checker
# Author: Mohammed Rahil
# ==================================================

import re
import getpass


def check_password(password):

    score = 0
    feedback = []


    # Length check

    if len(password) >= 12:
        score += 2

    elif len(password) >= 8:
        score += 1

    else:
        feedback.append(
            "Increase password length to minimum 8 characters"
        )


    # Uppercase

    if re.search(r"[A-Z]", password):
        score += 1

    else:
        feedback.append(
            "Add uppercase letters"
        )


    # Lowercase

    if re.search(r"[a-z]", password):
        score += 1

    else:
        feedback.append(
            "Add lowercase letters"
        )


    # Numbers

    if re.search(r"[0-9]", password):
        score += 1

    else:
        feedback.append(
            "Include numbers"
        )


    # Special characters

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    else:
        feedback.append(
            "Include special characters"
        )


    return score, feedback



print("""
=====================================
 Password Complexity Checker
 SkillCraft Cyber Security Task 03
=====================================
""")


password = getpass.getpass(
    "Enter Password To Analyze: "
)


score, feedback = check_password(password)


print("\nPassword Analysis Result\n")


if score >= 6:

    print("[+] Strength: STRONG")

elif score >= 4:

    print("[!] Strength: MEDIUM")

else:

    print("[-] Strength: WEAK")



print("\nSecurity Recommendations:")


if feedback:

    for item in feedback:
        print("-", item)

else:

    print("Password follows strong security practices")


print("\nAnalysis Completed")
