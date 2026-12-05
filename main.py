# Import modules for checking whether the data file exists and validating password symbols.
import os
import string

# Store usernames that are already reserved before accepting a new username.
all_user_names = ["Micheal", "John", "Robert","Chris", "Tom"]

# Load usernames from the existing data file, when one is available.
if os.path.exists("users.txt"):
    with open("users.txt", "r") as file:
        for line in file:
            # Look for a saved username in each account record.
            if "User_Name: " in line:
                saved_username = line.split("User Name: ")[1].split(",")[0].strip()
                if saved_username and saved_username not in all_user_names:
                    all_user_names.append(saved_username)

# Display a welcome message and collect the user's first name.
Wel = ("Welcome, let's get started! ")
print(Wel)
name = input("Please enter first name: ")

# Keep asking until the user enters a username that is not already in the list.
while True:
    user_name = input(f"Hello {name}! Let's create an username: ")
    if user_name in all_user_names:
        print(f"Username {user_name} has already been taken, Try Something New: ")
    elif user_name not in all_user_names:
        print(f"{name}, your username is set to {user_name}")
        print("Now let's create a passward")
        break
    else:
        print(f"{user_name} is not a valid username, Try again")

# Prepare the set of punctuation characters accepted as special symbols.
special_symbols = set(string.punctuation)

# Keep asking until the password meets all three basic requirements.
while True:
    password = input("Create a Strong Password which contains atleast one Number and one Special charecter: ")
    if password == "":
        print("Please Enter a Valid Password: ")
        continue
    has_lenght = len(password) >= 10
    has_digits = any(ch.isdigit() for ch in password)
    has_symbols = any(ch in special_symbols for ch in password)
    if has_lenght and has_digits and has_symbols:
        print("Password Set Successfully")
        print("Account Created Successfully, Enjoy.....")
        break

    # Explain each requirement that the entered password does not satisfy.
    if not has_lenght:
        print("Password is Too short !!! ")
    if not has_digits:
        print("Password should contain atleast  one Number !!!")
    if not has_symbols:
        print("Password should atleast contain one Special Charecter !!!")

# Append the new account details to the local users file.
with open("users.txt", "a") as file:
    file.write(f"Name: {name}, User Name: {user_name}, PassWord : {password}\n")

# Add the newly selected username to the in-memory list.
all_user_names.append(user_name)
