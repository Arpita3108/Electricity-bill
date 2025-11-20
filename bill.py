import sys

RATE = 5  # Cost per unit

# Check if units are passed as command-line arguments
if len(sys.argv) >= 2:
    units = float(sys.argv[1])
    print("Using command-line units:", units)
else:
    units = 100.0   # default units
    print("No input given - using default units:", units)

# Calculate bill
bill_amount = units * RATE

print("Rate per unit = ₹", RATE)
print("Total Units =", units)
print("Final Electricity Bill = ₹", bill_amount)
