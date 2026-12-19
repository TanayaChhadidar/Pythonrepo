email = "student@example.com"
valid = email.count("@") == 1 and "." in email.split("@")[-1]
print("Valid" if valid else "Invalid")
