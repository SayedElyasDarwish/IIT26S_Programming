def showOptions() -> None:
    print("Options:")
    print("1 - Read values")
    print("2 - Amount of values")
    print("3 - Calculate sum of values")
    print("4 - Calculate average of values")
    print("0 - Exit")


def askChoice() -> int:
    feed = input("Your choice: ")
    if feed.isdigit():
        return int(feed)
    return -1


def readValues(PFilename: str) -> list[float]:
    values = []
    try:
        with open(PFilename, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip() != "":
                    values.append(float(line))
    except FileNotFoundError:
        print("File not found.")
    return values


def sumValues(PValues: list[float]) -> float:
    return sum(PValues)


def averageValues(PValues: list[float]) -> float:
    if len(PValues) == 0:
        return 0.0
    return sumValues(PValues) / len(PValues)


def main() -> None:
    values = []
    print("Program starting.")

    while True:
        showOptions()
        choice = askChoice()

        if choice == 1:
            filename = input("Insert filename: ")
            values = readValues(filename)
        elif choice == 2:
            print(f"Amount of values {len(values)}")
        elif choice == 3:
            print(f"Sum of values {round(sumValues(values), 1)}")
        elif choice == 4:
            print(f"Average of values {round(averageValues(values), 1)}")
        elif choice == 0:
            print("Exiting program.")
        else:
            print("Unknown option.")

        print()
        if choice == 0:
            break

    print("Program ending.")


if __name__ == "__main__":
    main()
