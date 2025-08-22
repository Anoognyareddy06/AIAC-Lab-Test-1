class SRU_Student:
    def __init__(self, name, roll_no, department):
        self.name = name
        self.roll_no = roll_no
        self.department = department

    def Student_Data(self, filename="student_data.txt"):
        try:
            with open(filename, "a") as file:  # Append mode to add multiple students
                file.write(f"Name: {self.name}\n")
                file.write(f"Roll No: {self.roll_no}\n")
                file.write(f"Department: {self.department}\n")
                file.write("-" * 30 + "\n")
            print(f"Student details saved successfully in '{filename}'.")
        except Exception as e:
            print(f"Error writing to file: {e}")


# Example Usage
student1 = SRU_Student("Anognya Reddy", "2403A52244", "CSE-AIML")
student1.Student_Data()

student2 = SRU_Student("Dhruva", "2403A5555", "CSE-AIML")
student2.Student_Data()

