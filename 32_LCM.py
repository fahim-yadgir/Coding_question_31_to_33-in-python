a = int(input("enter a number : "))
b = int(input("Enter a number : "))

i = 1

while True:
    if i%a==0 and i%b==0:
        print(i)
        break
    i+=1