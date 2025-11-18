import json
import os

class StudentManager:
    def __init__(self):
        self.students = {}

    # -------------------------------
    # Add a new student
    # -------------------------------
    def add_student(self, name):
        if name in self.students:
            print(f"{name} already exists.")
        else:
            self.students[name] = []
            print(f"Added student {name}.")

    # -------------------------------
    # Add grade for a student
    # -------------------------------
    def add_grade(self, name, grade):
        if name not in self.students:
            print(f"Student '{name}' not found. Please add the student first.")
            return
        if not (0 <= grade <= 100):
            print("Invalid grade. Must be between 0 and 100.")
            return
        self.students[name].append(grade)
        print(f"Added grade {grade} for {name}.")

    # -------------------------------
    # Display the student's average 
    # -------------------------------
    def show_average(self, name):
        if name not in self.students:
            print(f"Student '{name}' not found.")
            return
        grades = self.students[name]
        if not grades:
            print(f"{name} has no grades yet.")
        else:
            avg = sum(grades) / len(grades)
            print(f"Average for {name}: {avg:.2f}")

    # -------------------------------
    # Diplay all students and grades
    # -------------------------------
    def show_all(self):
        if not self.students:
            print("No students available.")
            return
        for name, grades in self.students.items():
            avg = sum(grades) / len(grades) if grades else 0
            print(f"{name}: Grades={grades} | Average={avg:.2f}")

    # -------------------------------
    # Student is deleted
    # -------------------------------
    def delete_student(self, name):
        if name in self.students:
            del self.students[name]
            print(f"Deleted student {name}.")
        else:
            print(f"Student '{name}' not found.")

    # -------------------------------
    # A certain grade is deleted
    # -------------------------------
    def delete_grade(self, name, grade):
        if name not in self.students:
            print(f"Student '{name}' not found.")
            return
        if grade in self.students[name]:
            self.students[name].remove(grade)
            print(f"Removed grade {grade} for {name}.")
        else:
            print(f"Grade {grade} not found for {name}.")

    # ---------------------------------
    # In JSON file, the data is saved
    # ---------------------------------
    def save_to_file(self, filename):
        with open(filename, 'w') as f:
            json.dump(self.students, f, indent=4)
        print(f"Data saved to {filename}.")

    # ---------------------------------------
    # using the JSON file the data is loaded
    # ---------------------------------------
    def load_from_file(self, filename):
        if not os.path.exists(filename):
            print(f"File '{filename}' not found.")
            return
        with open(filename, 'r') as f:
            self.students = json.load(f)
        print(f"Data loaded from {filename}.")

    # -------------------------------------------------
    # the top 3 students based on average is showed
    # -------------------------------------------------
    def show_top_students(self):
        if not self.students:
            print("No student data available.")
            return
        averages = []
        for name, grades in self.students.items():
            if grades:
                avg = sum(grades) / len(grades)
                averages.append((name, avg))
        if not averages:
            print("No grades available to rank students.")
            return
        top3 = sorted(averages, key=lambda x: x[1], reverse=True)[:3]
        print("Top 3 Students:")
        for i, (name, avg) in enumerate(top3, 1):
            print(f"{i}. {name} - Average: {avg:.2f}")

# ======================================================
# Menu for Command Line Interface 
# ======================================================
def main():
    manager = StudentManager()
    filename = "students.json"

    print("Welcome to Grade Manager!")
    while True:
        print("\nMenu:")
        print("1. Add student")
        print("2. Add grade")
        print("3. Show average")
        print("4. Show all")
        print("5. Save")
        print("6. Load")
        print("7. Delete student")
        print("8. Delete grade")
        print("9. Show top 3 students")
        print("10. Exit")

        choice = input("\nChoose an option: ").strip()
        
        if choice == "1":
            name = input("Enter name: ").strip()
            manager.add_student(name)

        elif choice == "2":
            name = input("Enter name: ").strip()
            try:
                grade = float(input("Enter grade: "))
                manager.add_grade(name, grade)
            except ValueError:
                print("Invalid input. Grade must be a number.")

        elif choice == "3":
            name = input("Enter name: ").strip()
            manager.show_average(name)

        elif choice == "4":
            manager.show_all()

        elif choice == "5":
            manager.save_to_file(filename)

        elif choice == "6":
            manager.load_from_file(filename)

        elif choice == "7":
            name = input("Enter name to delete: ").strip()
            manager.delete_student(name)

        elif choice == "8":
            name = input("Enter name: ").strip()
            try:
                grade = float(input("Enter grade to delete: "))
                manager.delete_grade(name, grade)
            except ValueError:
                print("Invalid input. Grade must be a number.")

        elif choice == "9":
            manager.show_top_students()

        elif choice == "10":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
