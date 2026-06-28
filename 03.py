def manage_marks():
    marks = []
    print("Enter marks of 5 subjects :")

    while len(marks) < 5:
        try:
            mark = float(input(f"Subject {len(marks)+1}:"))
            marks.append(mark)

        except ValueError:
            print("Value error, Please enter numeric values.")

    average = sum(marks) / len(marks)

    highest = max(marks)
    lowest = min(marks)

    marks.sort(reverse=True)

    print("\nMarks List :", marks)
    print("Average Marks :", average)
    print("Highest Marks :", highest)
    print("Lowest Marks :", lowest)


manage_marks()