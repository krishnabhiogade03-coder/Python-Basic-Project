class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks_list = []

    def add_mark(self, mark):
        try:
            mark = float(mark)

            if(mark < 0 or mark > 100):
                raise ValueError("Marks should be between 0 to 100.")
            
            self.marks_list.append(mark)
            print("Mark added successfully.")

        except ValueError as e:
            print("Invalid input :", e)

    def get_average(self):
        if(len(self.marks_list) == 0):
            return 0
        return sum(self.marks_list) / len(self.marks_list)
    
    def display_info(self):
        print("\n---**--- Student Details ---**---")
        print("Name :", self.name)
        print("Roll_no :", self.roll_no)
        print("Marks :", self.marks_list)
        print("Average :", self.get_average())

name = input("Enter a Name :")
roll = input("Enter a roll no :")

s1 = Student(name, roll)

print("\nEnter marks for 5 subject :")

for i in range(5):
    mark = input(f"Subject {i+1}: ")
    s1.add_mark(mark)

s1.display_info()