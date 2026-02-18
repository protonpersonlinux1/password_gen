import random
print("Starting password generator...")
chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*()_+"
password_length  = int(input("Enter the length of the password: "))
password = []
for i in range(password_length):
    password.append(random.choice(chars))
print("Generated password:", "".join(password))