########################################################
# Task A9_T5
# Developer First_name Last_name
# Date 2026-12-05
########################################################

def collectByte(color):
    value = input("Insert {}: ".format(color))
    try:
        number = int(value)
    except ValueError:
        raise Exception('"{}" is non-numeric value.'.format(value))
    if number < 0 or number > 255:
        raise Exception('Value "{}" is out of the range 0-255.'.format(value))
    return number

print("Program starting.")
try:
    red = collectByte("red")
    green = collectByte("green")
    blue = collectByte("blue")
    print("RGB Details:")
    print("- Red {}".format(red))
    print("- Green {}".format(green))
    print("- Blue {}".format(blue))
    print("- Hex #{:02x}{:02x}{:02x}".format(red, green, blue))
except Exception as e:
    print(e)
    print("Couldn't perform the designed task due to the invalid input values.")
print("Program ending.")