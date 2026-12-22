password = input("Enter password: ")
score = 0
tips = []

checks = [
    (len(password) >= 8, "Use at least 8 characters"),
    (any(c.isupper() for c in password), "Add an uppercase letter"),
    (any(c.islower() for c in password), "Add a lowercase letter"),
    (any(c.isdigit() for c in password), "Add a number"),
    (any(not c.isalnum() for c in password), "Add a symbol like @ # !"),
]

for passed, tip in checks:
    if passed:
        score += 1
    else:
        tips.append(tip)

common = ["password", "12345678", "qwerty123", "password1"]
if password.lower() in common:
    score = 0
    tips.append("This password is very common!")

if score <= 2 or len(password) < 8:
    strength = "Weak"
elif score <= 4:
    strength = "Medium"
else:
    strength = "Strong"

print("Strength:", strength)
print("Score:", score, "/ 5")
for tip in tips:
        print("-", tip)