import A8_T5Lib


def showMainMenu() -> None:
    print("Options:")
    print("1 - Login")
    print("2 - Register")
    print("0 - Exit")


def showUserMenu() -> None:
    print("User menu:")
    print("1 - View profile")
    print("2 - Change password")
    print("0 - Logout")


def askChoice() -> int:
    feed = input("Your choice: ")
    if feed.isdigit():
        return int(feed)
    return -1


def userMenu(PUser: list) -> None:
    while True:
        showUserMenu()
        choice = askChoice()

        if choice == 1:
            print(f"Profile ID {PUser[0]} - {PUser[1]}")
        elif choice == 2:
            print("Change password is not implemented.")
        elif choice == 0:
            print("Logging out...")
        else:
            print("Unknown option.")

        print()
        if choice == 0:
            break


def main() -> None:
    print("Program starting.")

    while True:
        showMainMenu()
        choice = askChoice()

        if choice == 1:
            username = input("Insert username: ")
            password = input("Insert password: ")
            user = A8_T5Lib.loginUser(username, password)
            if user:
                print("Authentication successful!")
                print()
                userMenu(user)
            else:
                print("Authentication failed!")
                print()
        elif choice == 2:
            username = input("Insert username: ")
            password = input("Insert password: ")
            A8_T5Lib.registerUser(username, password)
            print("User registration completed!")
            print()
        elif choice == 0:
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option.")
            print()

    print("Program ending.")


if __name__ == "__main__":
    main()
