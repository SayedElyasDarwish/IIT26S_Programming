########################################################
# Task A10_T1
# Developer Sayed Elyas Darwish
# Date 2026-12-05
########################################################

print("Program starting.")
filename = input("Insert filename: ")

values = []
file = open(filename, "r")
for row in file:
    row = row.strip()
    if row != "":
        values.append(row)
file.close()

print("# --- Vertically --- #")
for value in values:
    print(value)
print("# --- Vertically --- #")

print("# --- Horizontally --- #")
print(", ".join(values))
print("# --- Horizontally --- #")

print("Program ending.")
