n = int(input("Enter number: "))
s = 0
temp = n

while n > 0:
    r = n % 10
    s = s + r**3
    n = n // 10

if s == temp:
    print("Armstrong")
else:
    print("Not Armstrong")