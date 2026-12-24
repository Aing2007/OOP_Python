def is_leap(year):
 if (year % 4 == 0):
    return "true"
 if(year % 100 == 0):
    if(year % 400 == 0):
        return "true"
    else:
        return "false"
 else:
    return "false"
#def day_of_year(day, month, year):
 
print(is_leap(1900))