username = input("Enter your username: ")
print("Username: " , username)

password = input("Enter your password: ")
print("Password: " , password)

if username.lower() == "admin" and password == "1234":
    print("Login Successful")
else:
    print("Invalid Credentials")
