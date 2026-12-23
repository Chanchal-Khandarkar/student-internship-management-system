
from abc import ABC, abstractmethod
from datetime import date


class Person(ABC):
    def __init__(self, name, email, phone):
        self.name = name
        self.email = email
        self.phone = phone

    @abstractmethod
    def details(self):
        """Return a printable description."""

    def __str__(self):
        return self.details()


class Student(Person):
    college_count = 0                             # class variable

    def __init__(self, sid, name, email, phone, branch, year,
                 marks=None, attendance=None, internships=None, registered_on=None):
        super().__init__(name, email, phone)
        self.sid = sid                            # instance variables
        self.branch = branch
        self.year = year
        self.__marks = marks or {}                # private (encapsulation)
        self.attendance = attendance or {}        # {"2026-12-23": "P"}
        self.internships = internships or []
        self.registered_on = registered_on or date.today().isoformat()
        Student.college_count += 1

    @property
    def marks(self):
        return dict(self.__marks)                 # read-only copy

    def set_mark(self, subject, score):
        if not 0 <= score <= 100:
            raise ValueError("Marks must be between 0 and 100")
        self.__marks[subject] = score

    def percentage(self):
        return sum(self.__marks.values()) / len(self.__marks) if self.__marks else 0.0

    def grade(self):
        if not self.__marks:
            return "N/A"
        score = self.percentage()
        if score >= 75:
            return "Distinction"
        elif score >= 60:
            return "First Class"
        elif score >= 40:
            return "Pass"
        else:
            return "Fail"

    def attendance_percent(self):
        if not self.attendance:
            return 0.0
        present = [d for d, status in self.attendance.items() if status == "P"]
        return len(present) * 100 / len(self.attendance)

    def details(self):                            # method overriding
        return (f"ID: {self.sid} | {self.name} | {self.branch} Year {self.year}\n"
                f"  Email: {self.email} | Phone: {self.phone} | Registered: {self.registered_on}")

    def to_dict(self):
        return {"sid": self.sid, "name": self.name, "email": self.email,
                "phone": self.phone, "branch": self.branch, "year": self.year,
                "marks": self.marks, "attendance": self.attendance,
                "internships": self.internships, "registered_on": self.registered_on}


class Internship:
    def __init__(self, code, title, company, weeks):
        self.info = (code, title, company, weeks)  # tuple

    def details(self):                             # polymorphism
        code, title, company, weeks = self.info    # unpacking
        return f"{code}: {title} at {company} ({weeks} weeks)"

    def __str__(self):
        return self.details()


PROGRAMS = {p.info[0]: p for p in (                # dictionary comprehension
    Internship("PY01", "Python Developer", "TechNova", 8),
    Internship("DS02", "Data Science", "DataMinds", 12),
    Internship("WD03", "Web Development", "WebCraft", 6),
)}
