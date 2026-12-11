import bcrypt
from pathlib import Path

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"

def hash_password(password):
    # Convert password into bytes
    password_bytes = password.encode("utf-8")

    # Generate a random salt
    general_salt = bcrypt.gensalt()

    # Hash the password
    hashed_password = bcrypt.hashpw(password_bytes, general_salt)

    # Return the hashed password as text
    return hashed_password.decode("utf-8")
def login_user(username, password):
    with open(USERS_FILE, "r") as f:
        for line in f:
            stored_username, stored_hashed_password = line.strip().split(",")
            if stored_username == username:
                if is_vaild_password(password, stored_hashed_password):
                    print(f"User '{username}' logged in successfully.")
                    return True
                else:
                    print("Invalid password.")
                    return False
        print("Username not found.")
        return False

def register_user(username, password):
    with open(USERS_FILE, "a") as f:
        f.write(f"{username},{hash_password(password)}\n")
    print(f"User ' {username}' registered successfully.")

def is_vaild_password (password, hashed):
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))
if __name__ == "__main__":
    while True:
        choice = input("Enter: (1) to register a new user or (2) login or (3) to exit: ")

        if choice == "1":
            username = input("Enter your username: ")
            password = input("Enter your password: ")
            register_user(username, password)

        elif choice == "2":
            # Login functionality will be added here
            username = input("Enter your username: ")
            password = input("Enter your password: ")
            login_user(username, password)

        elif choice == "3":
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please try again.")

with open(USERS_FILE, "r") as f:
    for line in f:
        user_name, user_hashed_password = line.strip().split(",")
        if user_name == "Tosin":
            if is_vaild_password("Tosin123", user_hashed_password):
                print("Password is valid for Tosin.")
            else:
                print("Password is invalid for Tosin.")