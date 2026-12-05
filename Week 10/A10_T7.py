########################################################
# Task A10_T7
# Developer Sayed Elyas Darwish
# Date 2026-12-05
########################################################

import random
random.seed(1234)

def layMines(PMineField, PMines):
    rows = len(PMineField)
    cols = len(PMineField[0])
    placed = 0
    while placed < PMines:
        r = random.randint(0, rows - 1)
        c = random.randint(0, cols - 1)
        if PMineField[r][c] != 9:
            PMineField[r][c] = 9
            placed += 1
    return None

def calculateNearbys(PMineField):
    rows = len(PMineField)
    cols = len(PMineField[0])
    for r in range(rows):
        for c in range(cols):
            if PMineField[r][c] != 9:
                count = 0
                for dr in range(-1, 2):
                    for dc in range(-1, 2):
                        nr = r + dr
                        nc = c + dc
                        if nr >= 0 and nr < rows and nc >= 0 and nc < cols:
                            if PMineField[nr][nc] == 9:
                                count += 1
                PMineField[r][c] = count
    return None

def generateMinefield(PMineField, PRows, PCols, PMines):
    if PRows < 1 or PCols < 1:
        raise ValueError("Rows and columns must be at least 1.")
    if PMines < 0 or PMines > PRows * PCols:
        raise ValueError("Mines must be between 0 and {}.".format(PRows * PCols))
    PMineField.clear()
    for i in range(PRows):
        PMineField.append([])
        for _ in range(PCols):
            PMineField[i].append(0)
    layMines(PMineField, PMines)
    calculateNearbys(PMineField)
    return None

def saveMinefield(PMineField, PFilename):
    file = open(PFilename, "w", encoding="UTF-8")
    for row in PMineField:
        values = []
        for value in row:
            values.append(str(value))
        file.write(",".join(values) + "\n")
    file.close()

def main():
    mineField = []
    print("Program starting.")
    while True:
        print("Options:")
        print("1 - Generate minesweeper board")
        print("2 - Show generated board")
        print("3 - Save generated board")
        print("0 - Exit")
        choice = input("Your choice: ")
        if choice == "1":
            try:
                rows = int(input("Insert rows: "))
                cols = int(input("Insert columns: "))
                mines = int(input("Insert mines: "))
                generateMinefield(mineField, rows, cols, mines)
            except ValueError as e:
                print(e)
        elif choice == "2":
            if len(mineField) == 0:
                print("Generate a board first.")
            else:
                for row in mineField:
                    print(row)
        elif choice == "3":
            if len(mineField) == 0:
                print("Generate a board first.")
            else:
                filename = input("Insert filename: ")
                saveMinefield(mineField, filename)
        elif choice == "0":
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option!")
        print()
    mineField.clear()
    print("Program ending.")

if __name__ == "__main__":
    main()