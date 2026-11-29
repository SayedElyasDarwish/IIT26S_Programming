import hashlib

CREDENTIALS_FILE = "credentials.txt"
DELIMITER = ";"


def hashPassword(PPassword: str) -> str:
    return hashlib.md5(PPassword.encode("utf-8")).hexdigest()


def readUsers() -> list:
    users = []
    try:
        with open(CREDENTIALS_FILE, "r", encoding="utf-8") as file:
            for line in file:
                parts = line.strip().split(DELIMITER)
                if len(parts) == 3:
                    users.append(parts)
    except FileNotFoundError:
        pass
    return users


def registerUser(PUsername: str, PPassword: str) -> None:
    users = readUsers()
    newId = 0
    for user in users:
        if int(user[0]) >= newId:
            newId = int(user[0]) + 1

    # check if the file ends without a line break
    needsNewline = False
    try:
        with open(CREDENTIALS_FILE, "r", encoding="utf-8") as file:
            content = file.read()
            needsNewline = content != "" and not content.endswith("\n")
    except FileNotFoundError:
        pass

    with open(CREDENTIALS_FILE, "a", encoding="utf-8") as file:
        if needsNewline:
            file.write("\n")
        file.write(f"{newId}{DELIMITER}{PUsername}{DELIMITER}{hashPassword(PPassword)}\n")


def loginUser(PUsername: str, PPassword: str) -> list:
    passwordHash = hashPassword(PPassword)
    for user in readUsers():
        if user[1] == PUsername and user[2] == passwordHash:
            return user
    return []
