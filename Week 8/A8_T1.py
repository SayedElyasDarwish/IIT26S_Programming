import time

duration = 0

print("Program starting.")

while True:
    print("Options:")
    print("1 - Set pause duration")
    print("2 - Activate pause")
    print("0 - Exit")
    choice = input("Your choice: ")

    if choice == "1":
        duration = float(input("Insert pause duration (s): "))
        print()
    elif choice == "2":
        print("Pausing for", duration, "seconds.")
        time.sleep(duration)
        print("Unpaused.")
        print()
    elif choice == "0":
        print("Exiting program.")
        print()
        break
    else:
        print("Unknown option.")
        print()

print("Program ending.")