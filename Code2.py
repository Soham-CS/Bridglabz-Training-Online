
readings = [4, -15, 6, 9, 7, 11]

for position, temp in enumerate(readings, start=1):

    if temp < -10:
        print(f"Skipped Glitch : {temp} C")
        continue

    if temp > 8:
        print(f"Danger Spike Halted at Reading #{position} ({temp} C)")
        break

else:
    print("All Safe")
