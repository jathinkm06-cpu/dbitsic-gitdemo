def login():
    username = input("Enter newname: ")
    password = input("Enter password: ")

    if username == "admin" and password == "1234":
        print("Login successful")
    else:
        print("Invalid credentials")

login()
