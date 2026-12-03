password = input("Enter a sample password: ")

if len(password) < 6:
    print("Password Strength: Weak")

elif len(password) < 10:
    print("Password Strength: Medium")

else:
    print("Password Strength: Strong")