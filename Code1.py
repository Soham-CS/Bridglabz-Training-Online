
units = [180, 220, 195, 310, 275, 200]

total = 0
peak_units = units[0]
peak_month = 1
above_average_count = 0

for month, unit in enumerate(units, start=1):
    total += unit

    if unit > peak_units:
        peak_units = unit
        peak_month = month

average = total / len(units)

for unit in units:
    if unit > average:
        above_average_count += 1

print(f"6-Month Average : {average:.2f} units")
print(f"Peak Month : Month {peak_month} ({peak_units} units)")
print(f"Above-Average Mos : {above_average_count}")
