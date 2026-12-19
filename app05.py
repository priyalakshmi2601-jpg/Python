speeds = list(map(int, input("Enter motor speeds separated by spaces: ").split()))

rated_speed = int(input("Enter the rated speed: "))

above_rated = [speed for speed in speeds if speed > rated_speed]

print("Motors operating above rated speed:", above_rated)
