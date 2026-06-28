# Function to manage student database

def student_database():

    students = {}

    while True:
        print("\n------ Student Database ------")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Display All Students")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))

            # Add Student
            if(choice == 1):
                roll_no = int(input("Enter Roll Number: "))
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
                city = input("Enter City: ")

                students.update({
                    roll_no: {
                        "Name": name,
                        "Age": age,
                        "City": city
                    }
                })

                print("Student added successfully!")

            # Search Student
            elif(choice == 2):
                roll_no = int(input("Enter Roll Number to Search: "))

                student = students.get(roll_no)

                if student:
                    print("\nStudent Found")
                    print("Name :", student["Name"])
                    print("Age :", student["Age"])
                    print("City :", student["City"])
                else:
                    print("Student not found!")

            # Display All Students
            elif(choice == 3):
                if len(students) == 0:
                    print("No student records available.")
                else:
                    print("\nStudent Records")
                    for roll_no, details in students.items():
                        print("----------------------")
                        print("Roll No :", roll_no)
                        print("Name :", details["Name"])
                        print("Age :", details["Age"])
                        print("City :", details["City"])

            # Exit
            elif(choice == 4):
                print("Exiting Program...")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Invalid input! Please enter numeric values where required.")


student_database()