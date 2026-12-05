########################################################
# Task A10_T3
# Developer Sayed Elyas Darwish
# Date 2026-12-05
########################################################

import sys

def bubbleSort(PValues, PAsc=True):
    n = len(PValues)
    for iteration in range(n):
        for i in range(n - iteration - 1):
            if PAsc:
                wrong = PValues[i] > PValues[i + 1]
            else:
                wrong = PValues[i] < PValues[i + 1]
            if wrong:
                temp = PValues[i]
                PValues[i] = PValues[i + 1]
                PValues[i + 1] = temp
    return None

def readValues(filename):
    values = []
    file = open(filename, "r")
    for row in file:
        row = row.strip()
        if row != "":
            values.append(int(row))
    file.close()
    return values

def toText(values):
    return ", ".join(str(value) for value in values)

def main():
    print("Program starting.")
    if len(sys.argv) == 2:
        filename = sys.argv[1]
        print("The filename '{}' was passed via CLI.".format(filename))
    else:
        filename = input("Insert filename: ")
    values = readValues(filename)
    print("Raw '{}' -> {}".format(filename, toText(values)))

    ascending = values.copy()
    bubbleSort(ascending)
    print("Ascending '{}' -> {}".format(filename, toText(ascending)))

    descending = values.copy()
    bubbleSort(descending, False)
    print("Descending '{}' -> {}".format(filename, toText(descending)))
    print("Program ending.")

main()