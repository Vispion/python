# Python compound interest calculator

while True:
    p = float(input("Enter the Principal Amount: "))
    if p < 0:
        print("Principal Amount can't be less than zero.")
    else:
        break
while True:
    r = float(input("Enter the Rate of Interest: "))
    if r < 0:
        print("Rate of Interest can't be less than zero.")
    else:
        break
while True:
    t = int(input("Enter the Time (in yrs): "))
    if t < 0:
        print("Time can't be less than zero.")
    else:
        break
a = p * (1 + r / 100) ** t

print(f"Compound Interest: ${a : .2f}")
