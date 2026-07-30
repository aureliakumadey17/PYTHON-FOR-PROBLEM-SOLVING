#Login system for students to check grades
print("=================================")
print("\nUG GRADE CALCULATOR PORTAL\n")
print("=================================")
print("")
print("Hello User!")
print("Create an Account\n")

email = input("Enter your email address: ")
password = input("Enter password: ")
print("REGISTRATION SUCCESSFUL!")
print("")

print("LOG IN ")
print("Log in to your account ")

login_email = input("Enter your email : ")
login_password = input("Enter your password : ")

if login_email == email and login_password == password:
    print("Log In Successful!")
    print("\n=== GRADE CALCULATOR ===")


    grade = int(input("Enter your exam score( 1 - 100 ): "))

    if grade < 0 or grade > 100:
        print("Invalid input! Enter a grade within 1 and 100")

    elif grade >= 80:
        print("Grade A")

    elif grade >= 75:
        print("Grade B+")

    elif grade >= 70:
        print("Grade B")

    elif grade >= 65:
        print("Grade C+")

    elif grade >= 60:
        print("Grade C")

    elif grade >= 55:
        print("Grade D+")

    elif grade >= 50:
        print("Grade D")

    elif grade >= 45:
        print("Grade E")

    else:
        print("Grade F")


else:
    print("Access denied! Invalid email or password!")