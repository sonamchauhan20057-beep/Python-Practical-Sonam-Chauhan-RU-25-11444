# Name: Sonam Chauhan
# Roll Number: RU-25-11444
# Unit: 1
# Question: 1.2
# Program: Text Forensics & Password Policy Auditor

import string

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = paragraph.split()
# Count sentence-ending punctuation marks.
sentence_count = sum(paragraph.count(mark) for mark in ".!?")

upper_count = sum(ch.isupper() for ch in paragraph)
lower_count = sum(ch.islower() for ch in paragraph)
digit_count = sum(ch.isdigit() for ch in paragraph)
space_count = sum(ch.isspace() for ch in paragraph)
special_count = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

print("\n===== TEXT FORENSICS REPORT =====")
print("Word count:", len(words))
print("Sentence count:", sentence_count)
print("Character count:", len(paragraph))
print("Uppercase:", upper_count)
print("Lowercase:", lower_count)
print("Digits:", digit_count)
print("Special symbols:", special_count)
print("Spaces:", space_count)

clean_words = [word.strip(string.punctuation) for word in words]
palindromes = [word for word in clean_words
               if len(word) > 1 and word.lower() == word[::-1].lower()]
print("Palindrome words:", palindromes if palindromes else "None")
print("Reversed words:", [word[::-1] for word in words])

# Demonstration masking of an email address and phone number.
email = "student@example.com"
phone = "9876543210"
masked_email = email[:2] + "****" + email[email.index("@"):]
masked_phone = phone[:2] + "*" * (len(phone) - 4) + phone[-2:]
print("Masked email:", masked_email)
print("Masked phone:", masked_phone)

checks = [
    ("Length at least 10", len(password) >= 10),
    ("Mixed uppercase and lowercase", any(c.isupper() for c in password)
     and any(c.islower() for c in password)),
    ("Contains a digit", any(c.isdigit() for c in password)),
    ("Contains a symbol", any(c in string.punctuation for c in password)),
    ("Contains no spaces", not any(c.isspace() for c in password))
]

score = 0
print("\n===== PASSWORD POLICY REPORT =====")
for rule, passed in checks:
    print(f"{rule}: {'Passed' if passed else 'Failed'}")
    score += int(passed)

print(f"Password strength score: {score}/5")
if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Moderate")
else:
    print("Strength: Weak")
