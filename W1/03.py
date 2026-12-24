def to_minutes(t):
    time = t.split(":")
    Hour = int(time[0])
    Min = int(time[1])
    Min_Since_night = (Hour*60)+Min
    if (Min < 0 or Min > 59) or not (420 <= Min_Since_night <= 1380) or len(time) != 2:
        return "error"
    return Min_Since_night

t_in, t_out = input().split()

if not(":" in t_in and ":" in t_out):
    print("Invalid")
    exit()
if (to_minutes(t_out)=="error" or to_minutes(t_in)=="error") or (to_minutes(t_out)-to_minutes(t_in) < 0):
    print("Invalid")
    exit()


Min_Parking = to_minutes(t_out) - to_minutes(t_in)
hr,mi=divmod(Min_Parking,60)


print(f"Duration: {hr} hr {mi} min")


if Min_Parking <= 15:
    print("Fee: 0 Baht")
elif Min_Parking > 15 and Min_Parking <= 180:
    if mi != 0:
        print(f"Fee: {(hr*10)+10} Baht")
        exit()
    print(f"Fee: {hr*10} Baht")
elif 360 >= Min_Parking > 180:
    if mi != 0:
        print(f"Fee: {30+((hr-3)*20)+20} Baht")
        exit()
    print(f"Fee: {30+((hr-3)*20)} Baht")
else:
    print("Fee: 200 Baht")