import math
import svgwrite
from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle, Polygon


def showOptions() -> None:
    print("Options:")
    print("1 - Draw square")
    print("2 - Draw circle")
    print("3 - Draw hexagon")
    print("4 - Save svg")
    print("0 - Exit")


def askChoice() -> int:
    feed = input("Your choice: ")
    if feed.isdigit():
        return int(feed)
    return -1


def drawSquare(PDwg: Drawing) -> None:
    print("Insert square")
    left = int(input("- Left edge position: "))
    top = int(input("- Top edge position: "))
    side = int(input("- Side length: "))
    fill = input("- Fill color: ")
    stroke = input("- Stroke color: ")
    PDwg.add(Rect(insert=(left, top), size=(side, side), fill=fill, stroke=stroke))
    return None


def drawCircle(PDwg: Drawing) -> None:
    print("Insert circle")
    x = int(input("- Center X coord: "))
    y = int(input("- Center Y coord: "))
    radius = int(input("- Radius: "))
    fill = input("- Fill color: ")
    stroke = input("- Stroke color: ")
    PDwg.add(Circle(center=(x, y), r=radius, fill=fill, stroke=stroke))
    return None


def drawHexagon(PDwg: Drawing) -> None:
    print("Insert hexagon details:")
    x = float(input("Middle point X: "))
    y = float(input("Middle point Y: "))
    apothem = float(input("Apothem length: "))
    fill = input("Insert fill: ")
    stroke = input("Insert stroke: ")

    # circumradius = distance from the center to a corner
    radius = apothem / math.cos(math.radians(30))
    points = []
    # top right, right, bottom right, bottom left, left, top left
    for angle in (300, 0, 60, 120, 180, 240):
        pointX = x + radius * math.cos(math.radians(angle))
        pointY = y + radius * math.sin(math.radians(angle))
        points.append((round(pointX), round(pointY)))

    PDwg.add(Polygon(points=points, fill=fill, stroke=stroke))
    return None


def saveSvg(PDwg: Drawing) -> None:
    filename = input("Insert filename: ")
    print(f'Saving file to "{filename}"')
    proceed = input("Proceed (y/n)?: ")
    if proceed == "y":
        PDwg.filename = filename
        PDwg.save(pretty=True, indent=2)
        print("Vector saved successfully!")
    return None


def main() -> None:
    Dwg = svgwrite.Drawing()
    print("Program starting.")

    while True:
        showOptions()
        choice = askChoice()

        if choice == 1:
            drawSquare(Dwg)
        elif choice == 2:
            drawCircle(Dwg)
        elif choice == 3:
            drawHexagon(Dwg)
        elif choice == 4:
            saveSvg(Dwg)
        elif choice == 0:
            print("Exiting program.")
        else:
            print("Unknown option.")

        print()
        if choice == 0:
            break

    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
