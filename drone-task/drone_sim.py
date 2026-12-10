drone_name = input("Enter drone name: ")
battery = float(input("Enter starting battery %: "))
altitude = 0.0

while True:
    print("\n1. Climb | 2. Descend | 3. Status | 4. Exit")
    choice = input("Choose (1-4): ").strip()

    if choice == "1":
        if battery <= 5.0:
            print(f"[{drone_name}] Low battery ({battery}%)! Land first.")
        else:
            m = float(input("Meters to climb: "))
            if m > 0:
                altitude = round(altitude + m, 2)
                battery = max(0.0, round(battery - 5.0, 2))
                print(f"[{drone_name}] Altitude: {altitude}m | Battery: {battery}%")
    elif choice == "2":
        m = float(input("Meters to descend: "))
        if m > 0:
            altitude = max(0.0, round(altitude - m, 2))
            battery = max(0.0, round(battery - 2.0, 2))
            print(f"[{drone_name}] Altitude: {altitude}m | Battery: {battery}%")
    elif choice == "3":
        print(f"Drone: {drone_name} | Altitude: {altitude}m | Battery: {battery}%")
    elif choice == "4":
        print("Exiting simulation.")
        break
    else:
        print("Enter 1, 2, 3, or 4.")
