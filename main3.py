a = int(input("entervalue1 :"))
b = int(input("entervalue2 :"))
c = int(input("entervalue3 :"))

avg = (a+b+c)/3
print(avg)
if avg > a and avg > b and avg > c:
    print("average %.2f is higher than %d,%d,%d" %(avg,a,b,c))
elif avg >a and avg >b:
    print("average %.2f is higher than %d and %d" %(avg,a,b))
elif avg > b and avg > c:
    print("average %.2f is higher than %d and %d" %(avg,b,c))
elif avg > c and avg > a:
    print("average %.2f is higher than %d and %d" %(avg,c,a))
else:
    print("invalid input")
    
    

    

