########################################################
# Task A9_T4
# Developer First_name Last_name
# Date 2026-12-05
########################################################

TEMP_MIN = -273.15
TEMP_MAX = 10000

def collectCelsius():
    feed = input("Insert Celsius: ")
    celsius = float(feed)
    if celsius < TEMP_MIN or celsius > TEMP_MAX:
        raise Exception("{} temperature out of range.".format(celsius))
    return celsius

print("Program starting.")
try:
    celsius = collectCelsius()
    print("You inserted {} °C".format(celsius))
except Exception as e:
    print(e)
print("Program ending.")