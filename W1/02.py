pw = input()

MESSAGES = [
    'too short',
    'missing uppercase',
    'missing lowercase',
    'missing digit',
    'missing special character',
    'contains space',
    'has 3 repeated characters',
]

missing = []
upper = lower = digit = special = 0
has_space = False

# 1. นับจำนวนตัวอักษรแต่ละประเภท
for char in pw:
    if char.isupper():
        upper += 1
    elif char.islower():
        lower += 1
    elif char.isdigit():
        digit += 1
    elif char.isspace():
        has_space = True
    else:
        # ไม่ใช่ตัวอักษร ไม่ใช่ตัวเลข และไม่ใช่ช่องว่าง = ตัวอักษรพิเศษ
        special += 1

# 2. เช็กตัวอักษรซ้ำติดกัน 3 ตัว
has_repeated = False
count = 1
for i in range(1, len(pw)):
    if pw[i] == pw[i - 1]:
        count += 1
        if count >= 3:
            has_repeated = True
            break
    else:
        count = 1 


if len(pw) < 8:
    missing.append(0)
if upper == 0:
    missing.append(1)
if lower == 0:
    missing.append(2)
if digit == 0:
    missing.append(3)
if special == 0:
    missing.append(4)
if has_space:
    missing.append(5)
if has_repeated:
    missing.append(6)

print(f"Upper: {upper}, Lower: {lower}, Digit: {digit}, Special: {special}")

errors = len(missing)
if errors == 0:
    print("Strength: Strong")
elif errors <= 2:
    print("Strength: Medium")
else:
    print("Strength: Weak")

for i in missing:
    print("-", MESSAGES[i])