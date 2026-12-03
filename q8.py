current_floor = 5
needed_floor = int(input("Enter your requested floor: "))
if needed_floor > current_floor:
    print("Lift should go up")
elif needed_floor < current_floor:
    print("Lift should go down")
else:
    print("Lift should stay at current floor")