########################################################
# Task A9_T6
# Developer First_name Last_name
# Date 2026-12-05
########################################################

def saveLines(lines, filename):
    file = open(filename, "w")
    for line in lines:
        file.write(line + "\n")
    file.close()

print("Program starting.")
lines = []

try:
    while True:
        print("Options:")
        print("1 - Insert line")
        print("2 - Save lines")
        print("0 - Exit")
        choice = input("Your choice: ")
        if choice == "1":
            text = input("Insert text: ")
            lines.append(text)
        elif choice == "2":
            filename = input("Insert filename: ")
            saveLines(lines, filename)
        elif choice == "0":
            break
        else:
            print("Unknown option!")
        print()
except KeyboardInterrupt:
    if len(lines) == 0:
        print("Closing suddenly.")
    else:
        print("Keyboard interrupt and unsaved progress!")
        answer = input("Save before quit(y/n)?: ")
        if answer == "y":
            filename = input("Insert filename: ")
            saveLines(lines, filename)

print("Program ending.")
