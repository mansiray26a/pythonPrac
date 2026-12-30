n = 153
p = len(str(n))

def arm(x):
    if x == 0:
        return 0 
    return(x % 10) ** p + arm(x//10)

if arm(n)==n :
    print("ARMSTRONG NUMBER")
else:
    print("NOT AN ARMSTRONG NUMBER")