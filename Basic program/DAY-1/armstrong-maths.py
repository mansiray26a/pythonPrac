#Python Program to Check Armstrong Number using mathematical approach

n = 153 
t = n
p = len(str(n))
s = 0

while t >0:
    d = t % 10
    s += d ** p
    t //= 10
    
if s == n :
    print("Armstrong number")
else:
    print ("not an Armstrong number")