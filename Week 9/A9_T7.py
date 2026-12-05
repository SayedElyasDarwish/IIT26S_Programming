########################################################
# Task A9_T7
# Developer First_name Last_name
# Date 2026-12-05
########################################################

import sys
import os

def showHelp():
    print("Invalid amount of arguments.")
    print("[USAGE] python A9_T7.py src_file dst_file")

def copyFile(srcFile, dstFile):
    proceed = False
    print('Copying file "{}" to "{}".'.format(srcFile, dstFile))
    if os.path.exists(dstFile):
        print('Destination file "{}" already exists.'.format(dstFile))
        answer = input("Do you want to overwrite it? (y/n): ")
        if answer == "y":
            proceed = True
    else:
        proceed = True
    if proceed:
        try:
            src = open(srcFile, "r")
            content = src.read()
            src.close()
            dst = open(dstFile, "w")
            dst.write(content)
            dst.close()
        except:
            print('Couldn\'t copy "{}" to "{}".'.format(srcFile, dstFile))
            print("Exiting program.")
            sys.exit(-1)

def main():
    print("Program starting.")
    if len(sys.argv) == 3:
        srcFile = sys.argv[1]
        dstFile = sys.argv[2]
        print('Source file "{}"'.format(srcFile))
        print('Destination file "{}"'.format(dstFile))
        copyFile(srcFile, dstFile)
    else:
        showHelp()
    print("Program ending.")

main()