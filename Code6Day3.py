
annual_income = 2500000.00

base_tax = 0

if annual_income <= 300000:
    base_tax = 0

elif annual_income <= 700000:
    base_tax = (annual_income - 300000) * 0.05

elif annual_income <= 1200000:
    base_tax = (
        400000 * 0.05
        + (annual_income - 700000) * 0.10
    )

else:
    base_tax = (
        400000 * 0.05
        + 500000 * 0.10
        + (annual_income - 1200000) * 0.15
    )

cess = base_tax * 0.04
total_tax = base_tax + cess

net_income = annual_income - total_tax

print(f"Base Tax : Rs {base_tax:.2f}")
print(f"Cess (4%) : Rs {cess:.2f}")
print(f"Total Tax : Rs {total_tax:.2f}")
print(f"Net Take-Home : Rs {net_income:.2f}")
