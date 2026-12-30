a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

if a > b and a > c:
    print("Biggest:", a)
elif b > c:
    print("Biggest:", b)
else:
    print("Biggest:", c)