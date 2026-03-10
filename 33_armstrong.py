n = int(input("Enter a number : "))

sum = 0

temp = n

while temp != 0:
    digit = temp %10
    sum = sum + digit * digit * digit
    temp = temp // 10


if sum == n:
    print(n,"is an  armstrong number")
else:
    print(n,"is an npt armstrong number")