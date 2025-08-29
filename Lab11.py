def create_file():
    with open("users.txt", "w") as file:
        pass  # This creates/clears the file

def add_user(username):
    with open("users.txt", "a") as file:
        file.write(username + "\n")

def update_user(old_username, new_username):
    try:
        with open("users.txt", "r") as file:
            users = file.readlines()
        with open("users.txt", "w") as file:
            for user in users:
                user = user.strip()
                if user == old_username:
                    file.write(new_username + "\n")
                else:
                    file.write(user + "\n")
    except FileNotFoundError:
        print("File not found. Please create the file first.")

def remove_user(username):
    try:
        with open("users.txt", "r") as file:
            users = file.readlines()
        with open("users.txt", "w") as file:
            for user in users:
                if user.strip() != username:
                    file.write(user)
    except FileNotFoundError:
        print("File not found. Please create the file first.")