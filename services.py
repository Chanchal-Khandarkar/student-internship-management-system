from datetime import date

from .models import Student, PROGRAMS
from .storage import save, read_log
from .validators import ask, ask_number


class StudentIterator:
    def __init__(self, students):
        self._items = sorted(students.values(), key=lambda s: s.sid)  
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._items):
            raise StopIteration
        student = self._items[self._index]
        self._index += 1
        return student


def binary_search(ids, target, low=0, high=None):   
    high = len(ids) - 1 if high is None else high
    if low > high:
        return False
    mid = (low + high) // 2
    if ids[mid] == target:
        return True
    if ids[mid] < target:
        return binary_search(ids, target, mid + 1, high)
    return binary_search(ids, target, low, mid - 1)


def find(students):
    sid = ask("Student ID (e.g. C51): ", "sid")
    if binary_search(sorted(students), sid):
        return students[sid]
    print("Student not found.")
    return None


def register(students):
    sid = ask("New ID (letter + digits, e.g. C51): ", "sid")
    if sid in students:
        print("That ID already exists.")
        return
    students[sid] = Student(
        sid,
        ask("Name: ", "name").title(),
        ask("Email: ", "email").lower(),
        ask("Phone (10 digits): ", "phone"),
        ask("Branch: ").title(),
        ask_number("Year (1-4): ", low=1, high=4),
    )
    save(students, f"Registered {sid}")
    print("Student registered.")


def view(students):
    if not students:
        print("No records yet.")
        return
    for student in StudentIterator(students):
        print(student)
    branches = {s.branch for s in students.values()}   
    print(f"Total: {len(students)} | Branches: {', '.join(sorted(branches))}")


def search(students):
    if student := find(students):
        print(student)
        print("  Internships:", ", ".join(student.internships) or "None")


def update(students):
    if not (s := find(students)):
        return
    print("Press Enter to keep the current value.")
    s.name = ask(f"Name [{s.name}]: ", "name", default=s.name)
    s.email = ask(f"Email [{s.email}]: ", "email", default=s.email)
    s.phone = ask(f"Phone [{s.phone}]: ", "phone", default=s.phone)
    s.branch = ask(f"Branch [{s.branch}]: ", default=s.branch)
    save(students, f"Updated {s.sid}")
    print("Record updated.")


def delete(students):
    if not (s := find(students)):
        return
    if ask(f"Delete {s.name}? (y/n): ").lower() == "y":
        del students[s.sid]
        save(students, f"Deleted {s.sid}")
        print("Record deleted.")


def internship(students):
    if not (s := find(students)):
        return
    available = set(PROGRAMS) - set(s.internships)     
    if not available:
        print("Already registered for every program.")
        return
    for code in sorted(available):
        print(" ", PROGRAMS[code])
    code = ask("Program code: ").upper()
    if code in available:
        s.internships.append(code)
        save(students, f"{s.sid} joined {code}")
        print("Internship registered.")
    else:
        print("Invalid or already registered code.")


def attendance(students):
    if not students:
        print("No records yet.")
        return
    today = date.today().isoformat()
    for s in StudentIterator(students):
        while True:
            status = ask(f"{s.sid} {s.name} - P/A (S to skip): ").upper()
            if status == "S":
                break
            if status in ("P", "A"):
                s.attendance[today] = status
                break
            print("  Enter P, A or S.")
        if status == "S":
            continue
        print(f"  Overall attendance: {s.attendance_percent():.1f}%")
    save(students, f"Attendance marked for {today}")


def performance(students):
    if not (s := find(students)):
        return
    for number in range(1, ask_number("How many subjects (1-8): ", low=1, high=8) + 1):
        subject = ask(f"Subject {number} name: ").title()
        s.set_mark(subject, ask_number("Marks (0-100): ", cast=float))
    save(students, f"Marks updated for {s.sid}")
    print("Marks saved.")


def report(students):
    if not students:
        print("No records yet.")
        return
    for s in StudentIterator(students):
        print(f"\n{s.sid} {s.name}: {s.percentage():.2f}% ({s.grade()}), "
              f"attendance {s.attendance_percent():.1f}%")
        for subject, score in s.marks.items():          # nested loop
            print(f"    {subject:<20}{score:>6.1f}")
    top = max(students.values(), key=lambda s: s.percentage())
    if top.marks:
        print(f"\nTopper: {top.name} ({top.percentage():.2f}%)")


def activity(students):
    lines = list(read_log())[-10:]
    print("\n".join(lines) or "No activity yet.")
