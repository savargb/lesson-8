num = int(input("Enter a number: "))

sum =  0

temp = num
while temp > 0:
    digit = temp % 10
    sum+= digit **3
    temp //= 0

if num==sum:
    print(num,"Is an armstrong number")
else:
    print(num,"Is not an armstrong number")
