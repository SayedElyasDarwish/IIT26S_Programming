import A8_T2Lib


def showOptions() -> None:
    print("Options:")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("0 - Exit")


def askChoice() -> int:
    feed = input("Your choice: ")
    if feed.isdigit():
        return int(feed)
    return -1


def askValue(PPrompt: str) -> float:
    return float(input(PPrompt))


def main() -> None:
    print("Program starting.")

    while True:
        showOptions()
        choice = askChoice()

        if choice == 1:
            a = askValue("Insert first addend value: ")
            b = askValue("Insert second addend value: ")
            print(f"{a} + {b} = {A8_T2Lib.add(a, b)}")
        elif choice == 2:
            a = askValue("Insert minuend value: ")
            b = askValue("Insert subtrahend value: ")
            print(f"{a} - {b} = {A8_T2Lib.subtract(a, b)}")
        elif choice == 3:
            a = askValue("Insert multiplicant value: ")
            b = askValue("Insert multiplier value: ")
            print(f"{a} * {b} = {A8_T2Lib.multiply(a, b)}")
        elif choice == 4:
            a = askValue("Insert dividend value: ")
            b = askValue("Insert divisor value: ")
            if b == 0:
                print("Cannot divide by zero.")
            else:
                print(f"{a} / {b} = {A8_T2Lib.divide(a, b)}")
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
