
seals = [1, 2, 4, 5, 6]

n = len(seals) + 1

expected_sum = n * (n + 1) // 2

actual_sum = 0

for seal in seals:
    actual_sum += seal

missing_seal = expected_sum - actual_sum

print(f"Missing Seal Number: {missing_seal}")
