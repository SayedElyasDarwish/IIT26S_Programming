########################################################
# Task A10_T2
# Developer Sayed Elyas Darwish
# Date 2026-12-05
########################################################

import sys

def readValues(filename, values):
    try:
        file = open(filename, "r")
    except:
        print('Couldn\'t read file "{}".'.format(filename))
        sys.exit(1)
    for row in file:
        row = row.strip()
        if row != "":
            values.append(int(row))
    file.close()

def sumOfValues(values):
    total = 0
    for value in values:
        total += value
    return total

def productOfValues(values):
    product = 1
    for value in values:
        product *= value
    return product

def main():
    values = []
    print("Program starting.")
    filename = input("Insert filename: ")
    readValues(filename, values)
    total = sumOfValues(values)
    product = productOfValues(values)
    print("# --- Sum of numbers --- #")
    print(total)
    print("# --- Sum of numbers --- #")
    print("# --- Product of numbers --- #")
    print(product)
    print("# --- Product of numbers --- #")
    values.clear()
    print("Program ending.")

main()