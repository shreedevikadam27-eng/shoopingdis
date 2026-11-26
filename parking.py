vehicle_no = input("enter vehicle number:")
vehicle = input("Enter vehicle type: ")
hours = int(input("Enter parking hours: "))

if vehicle.lower() == "two-wheeler":
    rate = 20
elif vehicle.lower() == "four-wheeler":
    rate = 50
elif vehicle.lower() == "heavy vehicle":
    rate = 100
else:
    rate = 0

fee = rate * hours

print("vehicle number:",vehicle_no)
print("Vehicle Type:", vehicle)
print("Parking Duration:", hours, "hours")
print("Total Parking Fee: Rs.", fee)
