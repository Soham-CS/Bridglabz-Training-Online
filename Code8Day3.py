
day = 28
month = 2
year = 2024

is_leap_year = (
    year % 400 == 0
    or (year % 4 == 0 and year % 100 != 0)
)

if month in (1, 3, 5, 7, 8, 10, 12):
    days_in_month = 31

elif month in (4, 6, 9, 11):
    days_in_month = 30

else:
    if is_leap_year:
        days_in_month = 29
    else:
        days_in_month = 28

if day < days_in_month:
    day += 1

else:
    day = 1

    if month == 12:
        month = 1
        year += 1
    else:
        month += 1

print(f"Next Date: {day:02d}-{month:02d}-{year:04d}")
