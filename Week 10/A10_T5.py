########################################################
# Task A10_T5
# Developer Sayed Elyas Darwish
# Date 2026-12-05
########################################################

def recursiveFactorial(PNum):
    if PNum <= 1:
        return 1
    return PNum * recursiveFactorial(PNum - 1)

def main():
    print("Program starting.")
    try:
        num = int(input("Insert factorial: "))
        if num < 0:
            print("Factorial is not defined for negative numbers.")
        else:
            result = recursiveFactorial(num)
            parts = []
            for i in range(1, num + 1):
                parts.append(str(i))
            if len(parts) == 0:
                parts.append("1")
            print("Factorial {}!".format(num))
            print("{} = {}".format("*".join(parts), result))
    except ValueError:
        print("Invalid number.")
    print("Program ending.")

if __name__ == "__main__":
    main()