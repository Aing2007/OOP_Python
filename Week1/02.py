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
# TODO: นับ upper, lower, digit, special
strenge = 0
missing = []
if len(pw)<8:
    missing.append(0)
for i in range(0,len(pw)):
    if pw[i].isupper():

# TODO: ตรวจกฎทั้ง 7 ข้อ เก็บข้อความของข้อที่ไม่ผ่านไว้ใน list

# TODO: แสดงผลตามรูปแบบ