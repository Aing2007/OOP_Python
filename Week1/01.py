num1, num2 = map(int,input().split())
count = 0
num = []
if num1 > num2:
    for num2 in range(num2,num1+1) :
        if (num2 % 7 == 0 or "7" in str(num2)) and num2 % 5 != 0:
            count += 1
            num.append(str(num2))
        num2 +=1
if num1 < num2:
    for num1 in range(num1,num2+1):
        if (num1 % 7 == 0 or "7" in str(num1)) and num1 % 5 != 0:
            count += 1
            num.append(str(num1))
        num1 +=1
print(",".join(num))
print("Total :",count)
    
              