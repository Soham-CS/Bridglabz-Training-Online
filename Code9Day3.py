
# Input time
hour = 3
minute = 30

# Calculate the hour hand angle
hour_angle = (hour % 12) * 30 + minute * 0.5

# Calculate the minute hand angle
minute_angle = minute * 6

# Calculate the absolute difference
angle = abs(hour_angle - minute_angle)

# Find the smaller angle
if angle > 180:
    angle = 360 - angle

print(f"Smaller Hand Angle at {hour}:{minute:02d} -> {angle:.1f} degrees")
