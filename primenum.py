n=int(input())
if n>=1:
    print("Prime")
else:
    for i in range(2,n):
         if n%i==0:
             print("Not Prime")
         