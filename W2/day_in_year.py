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


def day_in_year(year):
    if(is_leap(year) == True):
        return 366
    else :
        return 365

def date_diff(date1, date2):
    Day1 = date1.split("-")
    Day2 = date2.split("-")
    if(Day1[0][1:] == "0" or Day1[1][1:] == "0"):
        Day1[0] = Day1[0].lstrip("0")
        Day1[1] = Day1[1].lstrip("0")
    DiffOfDate = day_of_year(int(Day2[0]),int(Day2[1]),int(Day2[2]))-day_of_year(int(Day1[0]),int(Day1[1]),int(Day1[2]))
    for i in range(int(Day1[2]),int(Day2[2])):
        DiffOfDate += day_in_year(i)
    return DiffOfDate+1

print(date_diff("1-1-2018", "1-1-2020"))