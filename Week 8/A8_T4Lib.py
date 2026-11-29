from datetime import datetime

# format of one row in the data file, for example 2000-04-03 12:30
DATE_FORMAT = "%Y-%m-%d %H:%M"

MONTHS = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
)

WEEKDAYS = (
    "Monday", "Tuesday", "Wednesday", "Thursday",
    "Friday", "Saturday", "Sunday"
)


def readTimestamps(PFilename: str, PTimestamps: list[datetime]) -> None:
    with open(PFilename, "r", encoding="utf-8") as file:
        for line in file:
            row = line.strip()
            if row != "":
                PTimestamps.append(datetime.strptime(row, DATE_FORMAT))


def calculateYears(PYear: int, PTimestamps: list[datetime]) -> int:
    amount = 0
    for timestamp in PTimestamps:
        if timestamp.year == PYear:
            amount += 1
    return amount


def calculateMonths(PMonth: str, PTimestamps: list[datetime]) -> int:
    amount = 0
    for timestamp in PTimestamps:
        if MONTHS[timestamp.month - 1] == PMonth:
            amount += 1
    return amount


def calculateWeekdays(PWeekday: str, PTimestamps: list[datetime]) -> int:
    amount = 0
    for timestamp in PTimestamps:
        if WEEKDAYS[timestamp.weekday()] == PWeekday:
            amount += 1
    return amount
