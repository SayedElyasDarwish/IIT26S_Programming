########################################################
# Task A9_T3
# Developer First_name Last_name
# Date 2026-12-05
########################################################

import sys

print("Program starting.")
filename = input("Insert filename: ")

try:
    file = open(filename, "r")
except:
    print("Couldn't read file \"{}\".".format(filename))
    sys.exit(1)

print("## {} ##".format(filename))
print(file.read())
print("## {} ##".format(filename))
file.close()

print("Program ending.")