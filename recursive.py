#factorial using recursive function 

def fact(n):
    if n < 0:
        return "Factorial i not defined for negative numbers"
    return 1 if n == 0 else n * fact(n-1)
print(fact(90))
print(fact(-9))