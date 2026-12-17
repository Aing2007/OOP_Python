pw = input()
# ข้อความของกฎแต่ละข้อ เรียงตามลำดับที่ต้องตรวจ
MESSAGES = [
    'too short',
    'missing uppercase',
    'missing lowercase',
    'missing digit',
    'missing special character',
    'contains space',
    'has 3 repeated characters',
]
STRENGTH = ["Week","Medium","Strong"]
missing = []
Strenght = 0
Upper=Lower=Digit=Spacial=0
has_Upper = any(char.isupper() for char in pw)
has_Lower = any(char.islower() for char in pw)
has_Digit = any(char.isdigit() for char in pw)
has_Space = 1
has_Spacial = not(pw.isalnum()) #ถ้าไม่ได้มีแค่ตัวอักษรปกติ (ตัวพิเศษ)
last = 0
Duplicate = 0
for i in range(0,len(pw)):
    if pw[i].isupper():
        Upper += 1
    if pw[i].islower():
        Lower += 1
    if pw[i].isdigit():
        Digit += 1
    if not(pw[i].isalnum()):
        Spacial += 1
    if pw[i].isspace():
        has_Space = 0
for i in range(0,len(pw)):
    if pw[i] == pw[last]:
        Duplicate += 1
    else:
        last = i
    
    
if len(pw)<8:
    missing.append(0)
if has_Upper != 1: #ถ้าไม่มี ให้เก็บข้อผิดพลาดไว้
    missing.append(1)
    Strenght += 1
if has_Lower != 1:
    missing.append(2)
    Strenght += 1
if has_Digit != 1:
    missing.append(3)
    Strenght += 1
if has_Spacial != 1:
    missing.append(4)
    Strenght += 1
if has_Space != 1:
    missing.append(5)
    Strenght += 1
if Duplicate >= 3:
    missing.append(6)
    Strenght += 1
# TODO: แสดงผลตามรูปแบบ
print(f"Upper: {Upper}, Lower: {Lower}, Digit: {Digit}, Special: {Spacial}")
if Strenght >= 3:
    print("Strength: Weak")
elif Strenght == 0:
    print("Strength: Strong")
elif Strenght >= 1 or Strenght <= 2:
    print("Strength: Medium")
for i in missing:
    print("-",MESSAGES[i])