import sys

if len(sys.argv) == 2:
    units = float(sys.argv[1])
    print("User provided units:", units)
else:
    units = 120
    print("No input given - using default units:", units)

rate = 5
bill = units * rate

print("Electricity Bill (₹):", bill)
