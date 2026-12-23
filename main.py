from sims import services as sv
from sims.storage import load

MENU = ("Register student", "View all students", "Search by ID", "Update student",
        "Delete student", "Internship registration", "Mark attendance",
        "Enter marks", "Performance report", "Recent activity", "Exit")


def main():
    students = load()
    while True:
        print("\n===== Student & Internship Management System =====")
        for number, option in enumerate(MENU, start=1):
            print(f"{number:>2}. {option}")
        try:
            match input("Choice: ").strip():
                case "1": sv.register(students)
                case "2": sv.view(students)
                case "3": sv.search(students)
                case "4": sv.update(students)
                case "5": sv.delete(students)
                case "6": sv.internship(students)
                case "7": sv.attendance(students)
                case "8": sv.performance(students)
                case "9": sv.report(students)
                case "10": sv.activity(students)
                case "11": break
                case "": pass                 
                case _: print("Invalid choice.")
        except OSError as error:
            print("File error:", error)
        except (KeyboardInterrupt, EOFError):
            break
    print("Goodbye!")


if __name__ == "__main__":
    main()
