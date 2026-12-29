p = int(input("principal amount:"))
r = int(input("rate of interest:"))
t = int(input("time in years:"))

Amt = p * (pow((1 + r / 100), t))

CI = Amt - p

print("COMPOUND INTYEREST:",CI)
