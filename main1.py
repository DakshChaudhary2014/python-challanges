print("enter a numerator")
num = int(input())
print("enter a denomination")
numd = int(input())

if num%numd == 0:
    print("they are divisible")
else:
    print("they are not divisible")