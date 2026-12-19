import math


apparent_power = lambda P, Q: math.sqrt(P**2 + Q**2)
power_factor = lambda P, S: P / S

P = float(input("Enter active power P (W): "))
Q = float(input("Enter reactive power Q (VAR): "))


S = apparent_power(P, Q)
PF = power_factor(P, S)


print("Apparent Power (S) =", S, "VA")
print("Power Factor =", PF)
