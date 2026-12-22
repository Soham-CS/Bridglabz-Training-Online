zone = 'E'
weight = 60
hazardous = True
priority = True

if zone == 'N':
    rate = 12
elif zone == 'S':
    rate = 15
elif zone == 'E':
    rate = 18
elif zone == 'W':
    rate = 14
else:
    print("Invalid destination zone")
    exit()

base_charge = weight * rate

heavy_fee = 0

if weight > 50:
    heavy_fee = base_charge * 0.10

hazard_fee = 0

if hazardous:
    hazard_fee = 500.00

total_charge = base_charge + heavy_fee + hazard_fee

if priority:
    total_charge *= 1.25

print(f"Zone Base Charge : Rs {base_charge:.2f}")
print(f"Heavy Fee (10%) : Rs {heavy_fee:.2f}")
print(f"Hazard Escort Fee : Rs {hazard_fee:.2f}")
print(f"Priority Total : Rs {total_charge:.2f}")
