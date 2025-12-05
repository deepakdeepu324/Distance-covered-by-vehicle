def distance():
    speed=float(input("Enter the speed of vehicle: "))
    time=int(input("Enter the time of  vehicle: "))
    Distance_covered=speed*time
    return Distance_covered
dis=distance()
print(f'\nDistance covered by a vehicle is: {int(dis)}')