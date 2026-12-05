########################################################
# Task A9_T2
# Developer First_name Last_name
# Date 2026-12-05
########################################################

import sys

print("Program starting.")
code = int(input("Insert exit code(0-255): "))

if code == 0:
    print("Clean exit")
else:
    print("Exit with error code {}".format(code))

sys.exit(code)