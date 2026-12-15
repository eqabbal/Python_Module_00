def  ft_water_reminder():
    D = int(input("Days since last watering: "))
    if D > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
