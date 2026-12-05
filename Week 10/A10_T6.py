########################################################
# Task A10_T6
# Developer Sayed Elyas Darwish
# Date 2026-12-05
########################################################

import copy
import time

def readValues(PFilename, PValues):
    PValues.clear()
    try:
        file = open(PFilename, "r")
    except:
        print("Couldn't read file '{}'.".format(PFilename))
        return False
    for row in file:
        row = row.strip()
        if row != "":
            PValues.append(int(row))
    file.close()
    return True

def bubbleSort(PNums):
    n = len(PNums)
    for iteration in range(n):
        for i in range(n - iteration - 1):
            if PNums[i] > PNums[i + 1]:
                temp = PNums[i]
                PNums[i] = PNums[i + 1]
                PNums[i + 1] = temp
    return PNums

def quickSort(PNums):
    if len(PNums) <= 1:
        return PNums
    pivot = PNums[len(PNums) // 2]
    less = []
    equal = []
    more = []
    for num in PNums:
        if num < pivot:
            less.append(num)
        elif num == pivot:
            equal.append(num)
        else:
            more.append(num)
    return quickSort(less) + equal + quickSort(more)

def measureSortingTime(PSortingAlgorithm, PArr):
    startTime = time.perf_counter_ns()
    PSortingAlgorithm(PArr)
    endTime = time.perf_counter_ns()
    return endTime - startTime

def main():
    values = []
    results = []
    filename = ""
    print("Program starting.")
    while True:
        print("Options:")
        print("1 - Read dataset values")
        print("2 - Measure speeds")
        print("3 - Save results")
        print("0 - Exit")
        choice = input("Your choice: ")
        if choice == "1":
            filename = input("Insert dataset filename: ")
            readValues(filename, values)
            results.clear()
        elif choice == "2":
            if len(values) == 0:
                print("Read dataset values first.")
            else:
                builtinTime = measureSortingTime(sorted, copy.deepcopy(values))
                bubbleTime = measureSortingTime(bubbleSort, copy.deepcopy(values))
                quickTime = measureSortingTime(quickSort, copy.deepcopy(values))
                results.clear()
                results.append("Measured speeds for dataset '{}':".format(filename))
                results.append(" - Built-in sorted {} ns".format(builtinTime))
                results.append(" - Buble sort {} ns".format(bubbleTime))
                results.append(" - Quick sort {} ns".format(quickTime))
                for line in results:
                    print(line)
        elif choice == "3":
            if len(results) == 0:
                print("Measure speeds first.")
            else:
                resultsFilename = input("Insert results filename: ")
                file = open(resultsFilename, "w", encoding="UTF-8")
                for line in results:
                    file.write(line + "\n")
                file.close()
        elif choice == "0":
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option!")
        print()
    values.clear()
    results.clear()
    print("Program ending.")

if __name__ == "__main__":
    main()