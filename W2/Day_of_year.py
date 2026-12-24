
def is_leap(year):
 if (year % 4 == 0 and year % 100 != 0):
    return True
 if(year % 100 == 0):
    if(year % 400 == 0):
        return True
    else:
        return False
 else:
    return False
def day_of_year(day, month, year):
    Month = {
    "1": 31, "2": 28, "3": 31, "4": 30,
    "5": 31, "6": 30, "7": 31, "8": 31,
    "9": 30, "10": 31, "11": 30, "12": 31,
    }
    D = 0
    if(31 >= day >= 0 and 12 >= month > 0 and year>0):
        if(is_leap(year) == True):
            Month["2"] = 29
            D = day
            for i in range(1,month):
               D += Month[str(i)]
            return D
        else:
            D += day 
            for i in range(1,month):
                D += Month[str(i)]
            return D
    else:
        return "Invalid"
print(day_of_year(31, 12, 2023))  # 365
print(day_of_year(31, 12, 2025))  # 365
print(day_of_year(31, 12, 1900))  # 365  หาร 100 ลงตัว แต่หาร 400 ไม่ลงตัว
print(day_of_year(31, 12, 2100))  # 365  กรณีเดียวกับ 1900