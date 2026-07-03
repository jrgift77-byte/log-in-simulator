
correct_username = "Junior"
correct_password = "Jr1234"

print("=== Login Simulator ===")


username = input("Enter username: ")
password = input("Enter password: ")


if username == correct_username and password == correct_password:
    print("\nLogin Successful!")
    print("Welcome,", username)
else:
    print("\nLogin Failed!")
    print("Incorrect username or password.")