students = []

while True:

    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        name = input("Enter Name: ")
        roll = input("Enter Roll Number: ")

        student = {
            "Name": name,
            "Roll": roll
        }

        students.append(student)

        print("Student Added Successfully!")

    elif choice == "2":

        print("\nStudent List")

        for student in students:
            print(student)

    elif choice == "3":

        print("Thank You!")
        break

    else:
        print("Invalid Choice")